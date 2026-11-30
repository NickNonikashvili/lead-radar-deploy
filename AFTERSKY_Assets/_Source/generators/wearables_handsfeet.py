"""AFTERSKY wearables: Hands (gloves, bracers) -> Wearables/Hands and Feet (boots) -> Wearables/Feet.
Each item exports as a pair <Name>_L (character's left, +X) and <Name>_R (mirrored, -X).
Hands: pivot = R15 hand centre (+-1.5, 0, 1.7), LeftGripAttachment/RightGripAttachment.
Feet: pivot = sole centre (+-0.5, 0, 0), LeftFootAttachment/RightFootAttachment.
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
     --python _Source/generators/wearables_handsfeet.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wearables_common import *

HX = 1.5          # left hand centre x
GRIP = "GripAttachment"
FOOTA = "FootAttachment"

# ------------------------------------------------------------------------------------------------
# glove skeleton (LEFT hand, palm faces -X toward the body, thumb toward the front -Y)
# ------------------------------------------------------------------------------------------------
FIST_Y = [-0.36, -0.12, 0.12, 0.36]      # index .. little finger (front -> back)
FIST_K = [0.98, 1.0, 0.97, 0.88]          # relative finger size


def glove_shell(z_top=2.4, cuff=0.66, wrist=0.6, palm=0.62, knuck=1.5, z_bot=1.36, nexp=5.0, fold=None, thick=0.04,
                flare=0.0):
    """Glove body around the R15 hand block (1 x 1, bottom ~z 1.4). v = 0 at the cuff top, 1 at the bottom."""
    c = cuff + flare
    prof = [(c, c, c, z_top, 0), (cuff - 0.02, cuff - 0.02, cuff - 0.02, z_top - 0.2, 0),
            (wrist, wrist, wrist, 2.05, 0), (palm - 0.01, palm, palm, 1.85, 0), (palm, palm + 0.01, palm, 1.64, 0),
            (palm - 0.03, palm, palm - 0.02, knuck, 0), (0.42, 0.56, 0.53, z_bot + 0.05, 0.0), (0.0, 0.0, 0.0, z_bot, 0)]
    return Surf(limb_P(prof, HX, 0.0, nexp), True, fold=fold, thick=thick)


def finger_path(i, curl=1.0):
    """Curled fist: knuckle at the outer-bottom edge (+X), fingers wrap under the hand to the palm (-X)."""
    y, k = FIST_Y[i], FIST_K[i]
    return [(HX + 0.3, y, 1.62), (HX + 0.5 * k, y, 1.44), (HX + 0.4 * k, y, 1.2 + 0.04 * (1 - k)),
            (HX + 0.02, y, 1.13 + 0.06 * (1 - k)), (HX - 0.28 * k * curl, y, 1.26)]


def thumb_path():
    return [(HX - 0.38, -0.5, 1.82), (HX - 0.43, -0.67, 1.6), (HX - 0.26, -0.71, 1.37), (HX + 0.04, -0.63, 1.29)]


def fingers(color, r=0.13, thumb_color=None, short=False, tip_color=None, segs=10):
    """Four curled fingers + thumb. short=True: fingerless (stubs end at the first joint)."""
    out = []
    for i in range(4):
        pts = finger_path(i)
        rr = r * FIST_K[i] ** 0.5
        if short:
            q = pts[:2] + [tuple(V(pts[1]).lerp(V(pts[2]), 0.55))]
            out.append(digit(q, [rr, rr, rr * 0.98], color, tip=False, segs=segs))
        else:
            out.append(digit(pts, [rr, rr * 1.02, rr, rr * 0.97, rr * 0.92], color, segs=segs))
            if tip_color:
                a_, b_ = V(pts[3]), V(pts[4])
                out.append(digit([tuple(a_.lerp(b_, 0.2)), tuple(b_)], [rr * 1.07, rr * 0.99], tip_color, segs=segs))
    tp = thumb_path()
    tc = thumb_color or color
    if short:
        q = tp[:2] + [tuple(V(tp[1]).lerp(V(tp[2]), 0.5))]
        out.append(digit(q, [r * 1.08, r * 1.06, r * 1.02], tc, tip=False, segs=segs))
    else:
        out.append(digit(tp, [r * 1.1, r * 1.08, r * 1.02, r * 0.96], tc, segs=segs))
        if tip_color:
            a_, b_ = V(tp[2]), V(tp[3])
            out.append(digit([tuple(a_.lerp(b_, 0.25)), tuple(b_)], [r * 1.1, r * 1.0], tip_color, segs=segs))
    return out


def ribbed_cuff(z0, z1, r, color, ribs=28, depth=0.012, nexp=5.0):
    """Knit rib cuff around the wrist (superellipse ring with vertical ribs)."""
    prof = [(r, r, r, z0, 0), (r, r, r, z1, 0)]
    base = limb_P(prof, HX, 0.0, nexp)

    def P(u, v):
        x, y, z = base(u, v)
        k = 1 + depth * (0.5 + 0.5 * math.cos(u * TAU * ribs)) / r
        return (HX + (x - HX) * k, y * k, z)
    return Surf(P, True, thick=0.045, sign=1.0).build(ribs * 2, 2, color, "cuff")


def limb_band(r, z0, z1, thick, color, cx=HX, nexp=5.0, segs=40, ry=None, name="band"):
    ry = r if ry is None else ry
    return Surf(limb_P([(r, ry, ry, z0, 0), (r, ry, ry, z1, 0)], cx, 0.0, nexp), True, thick=thick, sign=1.0).build(segs, 2, color, name)


# ------------------------------------------------------------------------------------------------
def work_gloves_left():
    p = []
    fold = lambda u, v: 0.012 * (0.5 + 0.5 * nz(u * 8, v * 5, 0, 2))
    S = glove_shell(z_top=2.2, fold=fold)
    p.append(S.build(32, 14, "wr_canvas_work", "glove"))
    # leather palm wrapping the palm side (-X) and the knuckle strip, suede fingers + thumb
    p.append(patch(S, 0.58, 0.95, 0.42, 0.93, 0.02, "wr_suede", off=-0.004, nu=10, nv=8, name="palm"))
    p.append(patch(S, 0.1, 0.42, 0.74, 0.86, 0.018, "wr_suede", off=-0.002, nu=8, nv=2, name="knuckle"))
    p += fingers("wr_canvas_work", tip_color="wr_suede", thumb_color="wr_suede")
    p.append(welt_on(S, [(0.58, 0.42), (0.58, 0.93)], 0.012, "leather_dark", samples=12))
    p.append(welt_on(S, [(0.95, 0.42), (0.95, 0.93)], 0.012, "leather_dark", samples=12))
    p.append(stitch_on(S, [(0.585, 0.44), (0.585, 0.9)], "wr_canvas_work", samples=14, off=0.02, length=0.03, gap=0.025))
    p.append(stitch_on(S, [(0.42, 0.42), (0.1, 0.42)], "leather_dark", samples=16, off=0.0, length=0.03, gap=0.025))
    # knit cuff with a red tracer stripe
    p.append(ribbed_cuff(2.1, 2.42, 0.63, "wr_knit"))
    p.append(limb_band(0.69, 2.3, 2.35, 0.014, "cloth_red"))
    return p


def work_gloves():
    export_pair(work_gloves_left, safe_name("Work Gloves"), CAT_HANDS, HAND_L, GRIP,
                notes="Common. Canvas work gloves with suede palm, fingers and knuckle strip, knit cuff.")



def helix_on(S, v0, v1, turns, off, r, color, samples=80, phase=0.0):
    pts = []
    for i in range(samples + 1):
        t = i / samples
        q, n = S.at((phase + turns * t) % 1.0, lerp(v0, v1, t), off)
        pts.append(tuple(q))
    return tube(pts, r, color=color, segs=6)


def fingerless_gloves_left():
    p = []
    S = glove_shell(z_top=2.25, fold=lambda u, v: 0.01 * (0.5 + 0.5 * math.sin(u * TAU * 30)))
    p.append(S.build(32, 12, "wr_knit_dark", "glove"))
    p += fingers("wr_knit_dark", short=True)
    for i in range(4):
        pts = finger_path(i)
        c = V(pts[1]).lerp(V(pts[2]), 0.55)
        d = (V(pts[2]) - V(pts[1])).normalized()
        p.append(place(torus(0.13 * FIST_K[i] ** 0.5, 0.025, color="wr_knit", seg=12, seg2=5), c, d))
    p.append(patch(S, 0.6, 0.92, 0.45, 0.9, 0.02, "wr_leather_black", off=-0.004, nu=8, nv=6))
    p.append(ribbed_cuff(2.05, 2.28, 0.64, "wr_knit", ribs=22))
    p.append(strap_on(S, [(0.55, 0.22), (0.75, 0.22), (0.95, 0.22), (1.05 % 1.0 + 0.0, 0.22)], 0.1, 0.02, "wr_leather_black", samples=14, off=0.0))
    q, n = S.at(0.0, 0.22, 0.02)
    p.append(button(q, n, 0.04, 0.025, "steel"))
    return p


def cable_wrapped_gloves_left():
    p = []
    S = glove_shell(z_top=2.3)
    p.append(S.build(32, 12, "wr_leather_brown", "glove"))
    p += fingers("wr_leather_brown")
    p.append(helix_on(S, 0.03, 0.78, 3.2, 0.03, 0.035, "wr_copper_wire", 90))
    p.append(helix_on(S, 0.06, 0.6, 2.4, 0.03, 0.04, "rubber", 70, phase=0.5))
    for z0 in (2.12, 1.62):
        p.append(limb_band(0.68, z0, z0 + 0.1, 0.03, "tape_grey"))
    for i in (1, 2):
        pts = finger_path(i)
        c = V(pts[1]).lerp(V(pts[2]), 0.3)
        d = (V(pts[2]) - V(pts[1])).normalized()
        p.append(place(torus(0.15, 0.02, color="wr_copper_wire", seg=12, seg2=5), c, d))
    q, n = S.at(0.3, 0.02, 0.03)
    p.append(tube([tuple(q), tuple(q + V((0.1, 0.05, -0.2))), tuple(q + V((0.18, 0.08, -0.55)))], 0.035, color="wr_copper_wire", segs=6, smooth=2))
    p.append(cyl(0.06, 0.14, loc=tuple(q + V((0.18, 0.08, -0.62))), color="brass", segs=10))
    return p


def glasscutter_gloves_left():
    p = []
    S = glove_shell(z_top=2.3)
    p.append(S.build(32, 12, "wr_leather_black", "glove"))
    p += fingers("wr_leather_black", tip_color="leather_dark")
    p.append(patch(S, 0.12, 0.38, 0.55, 0.85, 0.05, "steel_dark", off=0.0, nu=6, nv=4, lift=lambda a, b: 0.03 * math.sin(math.pi * a)))
    rnd = random.Random(3)
    for i in range(4):
        pts = finger_path(i)
        c = V(pts[1])
        d = (V((1, 0, 0)) + V((0, 0, -0.4))).normalized()
        p.append(place(cone(0.06, 0.22 + rnd.uniform(0, 0.08), color="crystal", segs=4), c + d * 0.08, d))
    for k, (u, v) in enumerate(((0.2, 0.6), (0.3, 0.7), (0.22, 0.78), (0.27, 0.5))):
        q, n = S.at(u, v, 0.05)
        p.append(place(cone(0.05, 0.18, color="glass" if k % 2 else "crystal", segs=4), q, (n + V((0, 0, 0.6))).normalized()))
    p.append(limb_band(0.68, 2.1, 2.22, 0.03, "wr_leather_black"))
    q, n = S.at(0.25, 0.12, 0.03)
    p += buckle(q, n, V((0, 1, 0)), 0.14, 0.12, 0.025, 0.025, "steel")
    return p


def signal_coil_bracers_left():
    p = []
    br = Surf(limb_P([(0.66, 0.66, 0.66, 1.98, 0), (0.64, 0.64, 0.64, 2.4, 0), (0.67, 0.67, 0.67, 2.95, 0)], HX, 0.0, 5.0), True, thick=0.05)
    p.append(br.build(32, 6, "wr_leather_brown", "bracer"))
    p.append(patch(br, 0.15, 0.35, 0.08, 0.92, 0.05, "steel_dark", off=0.0, nu=6, nv=6, lift=lambda a, b: 0.04 * math.sin(math.pi * a)))
    for v in (0.2, 0.8):
        p.append(strap_on(br, [(0.36, v), (0.6, v), (0.9, v), (1.14 % 1.0 + 0.0, v)], 0.1, 0.02, "leather_dark", samples=16, off=0.0))
        q, n = br.at(0.7, v, 0.02)
        p += buckle(q, n, V((0, 1, 0)), 0.13, 0.12, 0.022, 0.022, "brass")
    q, n = br.at(0.25, 0.5, 0.1)
    x, y, z = frame(n, (0, 0, 1))
    p.append(cyl(0.03, 0.8, loc=tuple(q + n * 0.06), color="steel", segs=8))
    coil = [tuple(q + n * 0.06 + V((0, 0, -0.32 + 0.64 * t / 60)) + (V((0, 1, 0)) * math.cos(t * 1.2) + n * math.sin(t * 1.2)) * 0.07) for t in range(61)]
    p.append(tube(coil, 0.016, color="wr_copper_wire", segs=5))
    for zz in (-0.42, 0.42):
        p.append(lathe([(0.0, 0.0), (0.07, 0.0), (0.05, 0.03), (0.07, 0.06), (0.05, 0.09), (0.0, 0.1)], loc=tuple(q + n * 0.06 + V((0, 0, zz - 0.05))),
                       color="wr_insulator", segs=10))
    p.append(cyl(0.012, 0.6, loc=tuple(q + n * 0.06 + V((0, 0, 0.82))), color="steel_light", segs=6))
    p.append(sphere(0.035, loc=tuple(q + n * 0.06 + V((0, 0, 1.12))), color="glow_cyan", segs=8, rings=5))
    q2, n2 = br.at(0.25, 0.1, 0.1)
    p.append(place(cyl(0.05, 0.04, color="glow_cyan", segs=10), q2, n2))
    hand = Surf(limb_P([(0.61, 0.61, 0.61, 1.62, 0), (0.62, 0.62, 0.62, 1.82, 0)], HX, 0.0, 5.0), True, thick=0.03)
    p.append(hand.build(32, 2, "leather_dark", "handstrap"))
    p.append(patch(hand, 0.15, 0.35, 0.0, 1.0, 0.04, "steel_dark", off=0.0, nu=5, nv=2))
    p.append(tube([tuple(hand.at(0.25, 1.0, 0.04)[0]), tuple(br.at(0.25, 0.0, 0.05)[0])], 0.03, color="wr_copper_wire", segs=6))
    return p


def smiths_gloves_left():
    p = []
    S = glove_shell(z_top=2.95, cuff=0.72, flare=0.12, palm=0.64)
    p.append(S.build(32, 14, "wr_leather_tan", "gauntlet"))
    p += fingers("wr_leather_tan", r=0.14)
    p.append(patch(S, 0.12, 0.38, 0.6, 0.86, 0.05, "steel_dark", off=0.0, nu=6, nv=4, lift=lambda a, b: 0.03 * math.sin(math.pi * a)))
    for (u, v) in ((0.14, 0.62), (0.36, 0.62), (0.14, 0.84), (0.36, 0.84)):
        q, n = S.at(u, v, 0.08)
        p.append(rivet(q, n, 0.03, "brass"))
    for (u0, u1, v0, v1) in ((0.6, 0.85, 0.5, 0.9), (0.15, 0.3, 0.05, 0.2), (0.45, 0.55, 0.3, 0.45)):
        p.append(patch(S, u0, u1, v0, v1, 0.008, "soot", off=-0.003, nu=4, nv=3))
    for k in range(12):
        q, n = S.at(k / 12, 0.42, 0.0)
        p.append(rivet(q, n, 0.025, "brass"))
    p.append(welt_on(S, [(0.0, 0.42), (0.5, 0.42), (1.0, 0.42)], 0.014, "leather_dark", samples=30))
    q, n = S.at(0.25, 0.15, 0.0)
    x, y, z = frame(n, (0, 0, 1))
    p.append(place(box((0.06, 0.24, 0.025), color="brass"), q, n, (0, 0, 1)))
    p.append(place(box((0.2, 0.08, 0.03), color="brass"), q + x * 0.1, n, (0, 0, 1)))
    p.append(row_tube_s(S, 0.0, 0.03, "leather_dark"))
    return p


def row_tube_s(S, v, r, color, n=40, off=-0.01):
    pts = [tuple(S.at(i / n, v, off)[0]) for i in range(n + 1)]
    return tube(pts, r, color=color, segs=6)


def ember_grip_gloves_left():
    p = []
    S = glove_shell(z_top=2.3)
    p.append(S.build(32, 12, "wr_char_leather", "glove"))
    p += fingers("wr_char_leather")
    for i in range(4):
        pts = finger_path(i)
        p.append(place(cone(0.055, 0.1, color="obsidian", segs=5), V(pts[1]) + V((0.12, 0, -0.02)), V((1, 0, -0.3)).normalized()))
    rnd = random.Random(6)
    for k in range(5):
        u0, v0 = 0.65 + rnd.uniform(-0.05, 0.05), 0.5 + rnd.uniform(-0.05, 0.05)
        path = [(u0, v0)]
        for j in range(4):
            path.append((path[-1][0] + rnd.uniform(-0.05, 0.05), path[-1][1] + rnd.uniform(0.04, 0.09) * (1 if k % 2 else -0.6)))
        P_, N_ = uv_line(S, [(clamp(a_, 0.55, 0.95), clamp(b_, 0.3, 0.92)) for a_, b_ in path], 12, 0.002, smooth_path=False)
        p.append(tube([tuple(q) for q in P_], 0.016, color="glow_ember", segs=5))
    q, n = S.at(0.75, 0.68, 0.01)
    p.append(place(cyl(0.1, 0.02, color="glow_ember", segs=14), q, n))
    p.append(place(torus(0.11, 0.02, color="copper", seg=14, seg2=5), q, n))
    p.append(helix_on(S, 0.04, 0.26, 2.0, 0.02, 0.022, "copper", 50))
    p.append(limb_band(0.67, 2.18, 2.3, 0.03, "copper"))
    return p


def giants_grip_left():
    p = []
    S = glove_shell(z_top=2.75, cuff=0.82, wrist=0.68, palm=0.74, knuck=1.42, z_bot=1.28, nexp=4.0,
                    fold=lambda u, v: 0.04 * (0.5 + 0.5 * nz(u * 5, v * 4, 0, 9)), thick=0.06)
    p.append(S.build(32, 14, "stone", "gauntlet"))
    rnd = random.Random(2)
    for k in range(9):
        u, v = rnd.uniform(0.0, 1.0), rnd.uniform(0.15, 0.85)
        q, n = S.at(u, v, 0.02)
        p.append(rock(0.17, loc=tuple(q), color="stone_dark", seed=k, subdiv=2, scale=(1.2, 1.2, 0.6)))
    for i in range(4):
        pts = finger_path(i)
        k = FIST_K[i]
        for j in range(3):
            a_, b_ = V(pts[j + 1]), V(pts[j + 2]) if j + 2 < len(pts) else V(pts[-1])
            c = (V(pts[j + 1]) * 0.5 + V(pts[min(j + 2, 4)]) * 0.5)
            p.append(rock(0.15 * k ** 0.5, loc=tuple(c * 1.0 + V((0.08, 0, -0.05))), color="stone", seed=10 + i * 3 + j, subdiv=2, scale=(1.1, 0.95, 1.0)))
            p.append(sphere(0.06, loc=tuple(V(pts[j + 1]) + V((0.08, 0, -0.05))), color="glow_silverblue", segs=8, rings=5))
    tp = thumb_path()
    for j in range(3):
        c = V(tp[j]).lerp(V(tp[j + 1]), 0.5)
        p.append(rock(0.17, loc=tuple(c + V((0, -0.06, 0))), color="stone", seed=30 + j, subdiv=2))
    for (v0, v1) in ((0.3, 0.34), (0.62, 0.65)):
        p.append(S.build(32, 1, "glow_silverblue", "seam", v0=v0, v1=v1, off=0.04, thick=0.012))
    for k in range(3):
        P_, N_ = uv_line(S, [(0.18 + 0.07 * k, 0.4), (0.22 + 0.07 * k, 0.5), (0.18 + 0.07 * k, 0.58)], 8, 0.065, smooth_path=False)
        p.append(tube([tuple(q) for q in P_], 0.018, color="glow_silverblue", segs=4))
    return p


def _pair(fn, name, notes):
    def b():
        export_pair(fn, safe_name(name), CAT_HANDS, HAND_L, GRIP, notes=notes)
    return b


# ------------------------------------------------------------------------------------------------
# FEET (LEFT foot at x = +0.5; foot box 1 x 1.2 x 0.4, leg box 1 x 1 above z 0.4)
# ------------------------------------------------------------------------------------------------
FX = 0.5


def boot_shell(top=1.0, toe=0.9, heel=0.73, hx=0.62, shaft=0.63, flare=0.0, thick=0.045, top_z_fn=None, fold=None, ankle=0.54):
    prof = [(hx - 0.02, toe - 0.04, heel - 0.03, 0.0, 0), (hx, toe, heel, 0.12, 0), (hx - 0.01, toe - 0.06, heel, 0.28, 0),
            (hx - 0.02, max(toe - 0.2, 0.68), heel - 0.01, 0.43, 0), (shaft, 0.65, 0.66, ankle, 0)]
    if top > ankle + 0.15:
        prof.append((shaft, shaft, shaft, lerp(ankle, top, 0.5), 0))
    prof.append((shaft + flare, shaft + flare, shaft + flare, top, 0))
    base = limb_P(prof, FX, 0.0, 4.0)
    if top_z_fn:
        def P(u, v):
            x, y, z = base(u, v)
            return (x, y, z + top_z_fn(u) * sstep(0.6, 1.0, v))
        return Surf(P, True, thick=thick, fold=fold)
    return Surf(base, True, thick=thick, fold=fold)


def sole(color, thick=0.1, scale=1.05, z_top=0.03, toe=0.9, heel=0.73, hx=0.62, segs=32, heel_block=0.0, heel_col=None):
    pts = []
    for i in range(segs):
        x, y = sel(i / segs, hx * scale, toe * scale, heel * scale, 4.0)
        pts.append((FX + x, y))
    out = [slab(pts, thick, loc=(0, 0, z_top - thick / 2), color=color)]
    if heel_block:
        hp = [(FX + x, y) for x, y in pts if y > 0.2]
        out.append(slab([(FX - 0.5, 0.2)] + sorted(hp, key=lambda q: math.atan2(q[1] - 0.45, q[0] - FX)) + [(FX + 0.5, 0.2)],
                        heel_block, loc=(0, 0, z_top - thick - heel_block / 2 + 0.01), color=heel_col or color))
    return out


def laces(S, v0, v1, n, color, du=0.07, off=0.01, r=0.018, eyelet="steel"):
    out = []
    for i in range(n):
        v = lerp(v0, v1, i / max(n - 1, 1))
        qa, na = S.at(du, v, off)
        qb, nb = S.at(1 - du, v, off)
        out.append(grommet(qa, na, 0.026, eyelet))
        out.append(grommet(qb, nb, 0.026, eyelet))
        if i < n - 1:
            v2 = lerp(v0, v1, (i + 1) / max(n - 1, 1))
            qc, _ = S.at(1 - du, v2, off)
            qd, _ = S.at(du, v2, off)
            out.append(tube([tuple(qa), tuple((qa + qc) / 2 + na * 0.02), tuple(qc)], r, color=color, segs=5, smooth=2))
            out.append(tube([tuple(qb), tuple((qb + qd) / 2 + nb * 0.02), tuple(qd)], r, color=color, segs=5, smooth=2))
    return out


def sneakers_left():
    p = []
    S = boot_shell(top=0.62, thick=0.04)
    p.append(S.build(36, 10, "wr_sneaker", "upper"))
    p += sole("wr_sole_white", 0.13, z_top=0.07)
    p.append(patch(S, 0.88, 1.12, 0.0, 0.3, 0.03, "wr_sole_white", off=-0.005, nu=8, nv=3,
                   shape=lambda a, b: (lerp(-0.12, 0.12, a) % 1.0, lerp(0.0, 0.32, b))))
    p.append(patch(S, 0.38, 0.62, 0.0, 0.45, 0.025, "wr_sneaker_red", off=-0.004, nu=6, nv=3))
    p.append(strap_on(S, [(0.12, 0.12), (0.2, 0.25), (0.3, 0.32), (0.4, 0.25)], 0.06, 0.012, "wr_sneaker_red", samples=14, off=0.0))
    p.append(strap_on(S, [(0.88, 0.12), (0.8, 0.25), (0.7, 0.32), (0.6, 0.25)], 0.06, 0.012, "wr_sneaker_red", samples=14, off=0.0))
    p.append(patch(S, 0.95, 1.05, 0.45, 0.98, 0.03, "wr_sneaker", off=0.01, nu=3, nv=4,
                   shape=lambda a, b: (lerp(-0.05, 0.05, a) % 1.0, lerp(0.45, 1.02, b))))
    p += laces(S, 0.5, 0.9, 4, "cloth_white", du=0.06)
    p.append(row_tube_s(S, 1.0, 0.045, "wr_sneaker"))
    q, n = S.at(0.5, 0.95, 0.02)
    p.append(place(box((0.12, 0.2, 0.03), color="wr_sneaker_red", bevel=0.01), q + V((0, 0, 0.04)), n, (1, 0, 0)))
    return p


def steel_toe_boots_left():
    p = []
    S = boot_shell(top=1.05, fold=lambda u, v: 0.012 * (0.5 + 0.5 * nz(u * 7, v * 6, 0, 3)))
    p.append(S.build(36, 14, "wr_leather_tan", "upper"))
    p += sole("rubber", 0.14, z_top=0.06)
    for i in range(18):
        x, y = sel(i / 18, 0.62 * 1.06, 0.9 * 1.06, 0.73 * 1.06, 4.0)
        p.append(box((0.08, 0.08, 0.06), loc=(FX + x, y, -0.05), rot=(0, 0, -i * 20), color="rubber", bevel=0.01))
    p.append(patch(S, 0.9, 1.1, 0.02, 0.26, 0.03, "steel", off=0.0, nu=6, nv=3,
                   shape=lambda a, b: (lerp(-0.1, 0.1, a) % 1.0, lerp(0.02, 0.26, b)), lift=lambda a, b: 0.01))
    p.append(stitch_on(S, [(0.0, 0.03), (0.5, 0.03), (1.0, 0.03)], "wr_leather_tan", samples=40, off=0.0, length=0.03, gap=0.03))
    p += laces(S, 0.32, 0.82, 5, "leather_dark", du=0.07, eyelet="brass")
    for k in range(2):
        for u in (0.07, 0.93):
            q, n = S.at(u, 0.88 + k * 0.05, 0.02)
            p.append(place(torus(0.03, 0.01, color="brass", seg=10, seg2=4), q, n))
    p.append(row_tube_s(S, 1.0, 0.05, "leather_dark"))
    q, n = S.at(0.5, 0.97, 0.0)
    p.append(tube([tuple(q), tuple(q + V((0, 0.04, 0.12))), tuple(q + V((0, 0.0, 0.16)))], 0.04, color="leather_dark", segs=6, flat=0.4, smooth=2))
    return p


def rubber_boots_left():
    p = []
    S = boot_shell(top=1.38, flare=0.05, thick=0.05, fold=lambda u, v: 0.02 * (0.5 + 0.5 * nz(u * 5, v * 6, 0, 4)) * sstep(0.3, 0.6, v))
    p.append(S.build(36, 14, "wr_wellie", "boot"))
    p += sole("rubber", 0.12, z_top=0.05)
    p.append(S.build(36, 1, "wr_rubber_red", "band", v0=0.93, v1=1.0, off=0.04, thick=0.025))
    for k in range(5):
        u = 0.44 + 0.03 * k
        p.append(strap_on(S, [(u, 0.02), (u, 0.3)], 0.03, 0.02, "wr_wellie", samples=6, off=-0.005))
    p.append(patch(S, 0.9, 1.1, 0.0, 0.2, 0.025, "wr_wellie", off=-0.004, nu=6, nv=2,
                   shape=lambda a, b: (lerp(-0.1, 0.1, a) % 1.0, lerp(0.0, 0.22, b))))
    p.append(strap_on(S, [(0.15, 0.86), (0.25, 0.86), (0.35, 0.86)], 0.07, 0.02, "wr_wellie", samples=8, off=0.0))
    q, n = S.at(0.25, 0.86, 0.02)
    p += buckle(q, n, V((0, 1, 0)), 0.1, 0.1, 0.02, 0.02, "steel")
    return p


def crampons_left():
    p = []
    S = boot_shell(top=1.12)
    p.append(S.build(36, 14, "leather_dark", "boot"))
    p += sole("rubber", 0.12, z_top=0.05)
    rim = []
    for i in range(29):
        x, y = sel(i / 28, 0.66, 0.94, 0.76, 4.0)
        rim.append((FX + x, y, -0.06))
    p.append(tube(rim, 0.025, color="wr_ice_steel", segs=6))
    for i in range(10):
        x, y = sel((i + 0.5) / 10, 0.62, 0.84, 0.7, 4.0)
        p.append(cone(0.035, 0.18, loc=(FX + x * 0.95, y * 0.95, -0.14), rot=(180, 0, 0), color="wr_ice_steel", segs=5))
    for dx in (-0.15, 0.15):
        p.append(cone(0.04, 0.24, loc=(FX + dx, -1.0, -0.07), rot=(105, 0, 0), color="wr_ice_steel", segs=5))
    p.append(tube([(FX - 0.6, -0.1, -0.06), (FX, -0.12, -0.08), (FX + 0.6, -0.1, -0.06)], 0.03, color="wr_ice_steel", segs=6))
    for v in (0.22, 0.48):
        p.append(strap_on(S, [(0.05, v), (0.25, v), (0.5, v), (0.75, v), (0.95, v)], 0.07, 0.02, "hivis_orange", samples=20, off=0.0))
        q, n = S.at(0.0, v, 0.02)
        p += buckle(q, n, V((1, 0, 0)), 0.09, 0.09, 0.02, 0.02, "steel")
    p.append(patch(S, 0.92, 1.08, 0.1, 0.3, 0.025, "frost", off=0.0, nu=4, nv=2,
                   shape=lambda a, b: (lerp(-0.08, 0.08, a) % 1.0, lerp(0.1, 0.3, b))))
    p += laces(S, 0.55, 0.88, 4, "cloth_red", du=0.07)
    p.append(row_tube_s(S, 1.0, 0.05, "frost"))
    return p


def gargoyle_talons_left():
    p = []
    S = boot_shell(top=1.15)
    p.append(S.build(36, 14, "leather_dark", "boot"))
    p += sole("wr_gargoyle_dark", 0.1, z_top=0.04)
    p.append(patch(S, 0.85, 1.15, 0.5, 0.95, 0.07, "wr_gargoyle", off=0.0, nu=6, nv=4,
                   shape=lambda a, b: (lerp(-0.15, 0.15, a) % 1.0, lerp(0.5, 0.95, b)), lift=lambda a, b: 0.05 * math.sin(math.pi * a)))
    p.append(patch(S, 0.86, 1.14, 0.12, 0.42, 0.07, "wr_gargoyle", off=0.0, nu=6, nv=3,
                   shape=lambda a, b: (lerp(-0.14, 0.14, a) % 1.0, lerp(0.12, 0.42, b))))
    for dx in (-0.28, 0.0, 0.28):
        base = V((FX + dx, -0.82, 0.2))
        pts = [base, base + V((dx * 0.2, -0.22, 0.02)), base + V((dx * 0.3, -0.42, -0.1)), base + V((dx * 0.35, -0.5, -0.26))]
        p.append(tube([tuple(x) for x in pts], [0.1, 0.08, 0.05, 0.0], color="wr_gargoyle_dark", segs=8, smooth=3))
    bs = V((FX, 0.72, 0.18))
    p.append(tube([tuple(bs), tuple(bs + V((0, 0.2, -0.05))), tuple(bs + V((0, 0.3, -0.22)))], [0.08, 0.05, 0.0], color="wr_gargoyle_dark", segs=8, smooth=2))
    for v in (0.35, 0.65):
        p.append(strap_on(S, [(0.15, v), (0.35, v), (0.5, v), (0.65, v), (0.85, v)], 0.08, 0.02, "leather_brown_alt", samples=18, off=0.0))
    q, n = S.at(0.25, 0.65, 0.02)
    p += buckle(q, n, V((0, 1, 0)), 0.11, 0.1, 0.02, 0.02, "brass")
    return p


def seven_league_boots_left():
    p = []
    S = boot_shell(top=1.45, toe=0.92, fold=lambda u, v: 0.015 * (0.5 + 0.5 * nz(u * 5, v * 8, 0, 5)) * sstep(0.4, 0.6, v))
    p.append(S.build(36, 16, "wr_leather_brown", "boot"))
    p += sole("leather_dark", 0.09, z_top=0.04, toe=0.92)
    p.append(box((0.5, 0.36, 0.1), loc=(FX, 0.48, -0.09), color="leather_dark", bevel=0.02))
    cuff = Surf(limb_P([(0.66, 0.66, 0.66, 1.28, 0), (0.74, 0.74, 0.74, 1.5, 0), (0.86, 0.86, 0.86, 1.7, 0)], FX, 0.0, 3.0),
                True, thick=0.05, fold=lambda u, v: 0.03 * (0.5 - 0.5 * math.cos(u * TAU * 7)) * v)
    p.append(cuff.build(36, 4, "wr_leather_tan", "cuff"))
    p.append(tube([tuple(cuff.at(i / 40, 1.0, -0.02)[0]) for i in range(41)], 0.03, color="wr_leather_tan", segs=6))
    for v in (0.4, 0.55, 0.7):
        p.append(strap_on(S, [(0.1, v), (0.25, v), (0.4, v)], 0.07, 0.02, "leather_dark", samples=10, off=0.0))
        q, n = S.at(0.25, v, 0.02)
        p += buckle(q, n, V((0, 1, 0)), 0.1, 0.09, 0.02, 0.02, "brass")
    q = V((FX, 0.8, 0.1))
    p.append(tube([(FX - 0.3, 0.68, 0.12), (FX, 0.78, 0.12), (FX + 0.3, 0.68, 0.12)], 0.02, color="silver", segs=6, smooth=2))
    p.append(star(q + V((0, 0.08, 0)), (1, 0, 0), 0.08, 0.02, "silver", points=7))
    for k in range(4):
        fe = blade([(0, -0.02), (0.3 - k * 0.04, -0.04), (0.36 - k * 0.05, 0.0), (0.3 - k * 0.04, 0.04), (0, 0.02)], 0.015, spine=0.0, flat=0.6, color="silver")
        move(fe, rot=(90, 0, 0))
        move(fe, rot=(0, -20 - k * 18, 0))
        move(fe, rot=(0, 0, 90))
        move(fe, loc=(FX + 0.6, 0.15, 0.52))
        p.append(fe)
    return p


def glass_slippers_left():
    p = []
    def tz(u):
        c = math.cos(u * TAU)
        return -0.06 * max(0.0, c) + 0.1 * max(0.0, -c) ** 2
    S = boot_shell(top=0.3, toe=1.0, thick=0.035, top_z_fn=tz)
    p.append(S.build(36, 6, "wr_clearglass", "slipper", bevel=False))
    p += sole("wr_clearglass", 0.05, z_top=0.02, toe=1.0)
    p.append(lathe([(0.0, -0.24), (0.06, -0.24), (0.07, -0.12), (0.11, 0.0), (0.0, 0.0)], loc=(FX, 0.55, 0.0), color="wr_clearglass", segs=14))
    p.append(row_tube_s(S, 1.0, 0.022, "wr_clearglass"))
    q, n = S.at(0.0, 0.85, 0.02)
    for s_ in (-1, 1):
        p.append(place(torus(0.07, 0.022, color="wr_clearglass", seg=12, seg2=5, scale=(1, 0.55, 1)), q + V((s_ * 0.08, 0, 0.02)), n, (1, 0, 0)))
    p.append(place(gem(V((0, 0, 0)), (0, 0, 1), 0.05, "diamond"), q + n * 0.02, n))
    return p


def gravity_boots_left():
    p = []
    S = boot_shell(top=1.2)
    p.append(S.build(36, 14, "wr_myth_steel", "boot"))
    p += sole("gunmetal", 0.16, z_top=0.07)
    rim = []
    for i in range(33):
        x, y = sel(i / 32, 0.62 * 1.07, 0.9 * 1.07, 0.73 * 1.07, 4.0)
        rim.append((FX + x, y, -0.02))
    p.append(tube(rim, 0.025, color="glow_purple", segs=6))
    p.append(cyl(0.22, 0.02, loc=(FX, 0.0, -0.095), color="glow_purple", segs=20))
    for (u0, u1, v0, v1) in ((0.88, 1.12, 0.45, 0.95), (0.88, 1.12, 0.05, 0.35), (0.4, 0.6, 0.3, 0.9)):
        p.append(patch(S, 0, 0, 0, 0, 0.05, "steel_light", off=0.0, nu=6, nv=4,
                       shape=lambda a, b, u0=u0, u1=u1, v0=v0, v1=v1: (lerp(u0, u1, a) % 1.0, lerp(v0, v1, b)),
                       lift=lambda a, b: 0.03 * math.sin(math.pi * a)))
    p.append(Surf(limb_P([(0.69, 0.69, 0.69, 0.6, 0), (0.69, 0.69, 0.69, 0.66, 0)], FX, 0.0, 4.0), True, thick=0.02, sign=1.0)
             .build(36, 1, "glow_purple", "anklering"))
    for s_ in (-1, 1):
        fin = slab([(0, 0), (0.3, 0.05), (0.38, 0.22), (0.05, 0.12)], 0.04, color="gunmetal")
        move(fin, rot=(90, 0, 90))
        move(fin, loc=(FX + s_ * 0.25, 0.68, 0.15))
        p.append(fin)
    p.append(row_tube_s(S, 1.0, 0.05, "gunmetal"))
    return p


def boots_of_the_long_walk_left():
    p = []
    S = boot_shell(top=1.3)
    p.append(S.build(36, 14, "wr_celest_silk", "boot"))
    p += sole("wr_whitegold_deep", 0.09, z_top=0.04)
    for k in range(4):
        p.append(patch(S, 0, 0, 0, 0, 0.04, "wr_whitegold", off=0.005 + 0.012 * k, nu=6, nv=2,
                       shape=lambda a, b, k=k: (lerp(-0.14, 0.14, a) % 1.0, lerp(0.02 + 0.09 * k, 0.14 + 0.09 * k, b)),
                       lift=lambda a, b: 0.02 * math.sin(math.pi * a)))
    ridge = lambda a, b: 0.06 * (1 - abs(2 * a - 1))
    p.append(patch(S, 0, 0, 0, 0, 0.05, "wr_whitegold", off=0.0, nu=8, nv=6,
                   shape=lambda a, b: (lerp(-0.16, 0.16, a) % 1.0, lerp(0.42, 1.0, b)), lift=ridge))
    for a_ in (0.0, 1.0):
        pts = [tuple(S.at(lerp(-0.16, 0.16, a_) % 1.0, lerp(0.42, 1.0, i / 10), 0.055)[0]) for i in range(11)]
        p.append(tube(pts, 0.012, color="glow_whitegold", segs=4))
    kn = V((FX, -0.7, 1.38))
    p.append(place(lathe([(0.0, 0.0), (0.24, 0.0), (0.22, 0.08), (0.12, 0.13), (0.0, 0.14)], color="wr_whitegold", segs=18, scale=(1, 0.8, 1)), kn, (0, -1, 0.2)))
    for s_ in (-1, 1):
        q, n = S.at(0.25 if s_ > 0 else 0.75, 0.55, 0.0)
        p.append(setting(q, n, 0.08, 0.04, "wr_whitegold"))
        p.append(star(q + n * 0.045, n, 0.07, 0.025, "glow_star"))
    q, n = S.at(0.0, 0.75, 0.11)
    for k in range(7):
        ang = math.radians(-60 + k * 20)
        x, y, z = frame(n, (0, 0, 1))
        d = x * math.sin(ang) + y * math.cos(ang)
        p.append(tube([tuple(q + y * -0.05), tuple(q + y * -0.05 + d * 0.16)], 0.015, color="wr_whitegold_deep", segs=4))
    p.append(place(cyl(0.03, 0.03, color="wr_whitegold", segs=8), q - frame(n)[1] * 0.05, n))
    for k in range(3):
        fe = blade([(0, -0.02), (0.26 - k * 0.04, -0.035), (0.3 - k * 0.05, 0.0), (0.26 - k * 0.04, 0.035), (0, 0.02)], 0.015, spine=0.0, flat=0.6,
                   color="wr_whitegold")
        move(fe, rot=(90, 0, 0))
        move(fe, rot=(0, -25 - k * 20, 0))
        move(fe, rot=(0, 0, 90))
        move(fe, loc=(FX + 0.55, 0.45, 0.35))
        p.append(fe)
    return p


def _fpair(fn, name, notes):
    def b():
        export_pair(fn, safe_name(name), CAT_FEET, FOOT_L, FOOTA, notes=notes)
    return b


BUILDERS = [
    ("Work_Gloves", work_gloves),
    ("Fingerless_Gloves", _pair(fingerless_gloves_left, "Fingerless Gloves",
                                "Common. Dark knit fingerless gloves, leather palm, finger stubs, ribbed cuff, snap strap.")),
    ("Cable_Wrapped_Gloves", _pair(cable_wrapped_gloves_left, "Cable-Wrapped Gloves",
                                   "Uncommon, Cable Serpent. Leather gloves wound with copper and rubber cable, taped, plug dangling.")),
    ("Glasscutter_Gloves", _pair(glasscutter_gloves_left, "Glasscutter Gloves",
                                 "Rare, Glass-backed Wolf. Black leather gloves with a steel knuckle plate and glass-fang shards.")),
    ("Signal_Coil_Bracers", _pair(signal_coil_bracers_left, "Signal-Coil Bracers",
                                  "Epic, Signal Wraith. Steel-plated forearm bracer with copper coil, insulators, antenna, cyan signal lamp (_Glow).")),
    ("Smiths_Gloves", _pair(smiths_gloves_left, "Smith's Gloves",
                            "Epic, Forge. Heavy scorched leather forging gauntlets, riveted steel knuckles, brass hammer badge.")),
    ("Ember_Grip_Gloves", _pair(ember_grip_gloves_left, "Ember-Grip Gloves",
                                "Legendary, Crater Heart. Charred leather gloves, obsidian knuckles, glowing ember palm cracks (_Glow).")),
    ("Giants_Grip", _pair(giants_grip_left, "Giant's Grip",
                          "Mythic, Driftstone Colossus. Oversized driftstone gauntlet with rock plates and silver-blue glowing seams (_Glow).")),
    ("Sneakers", _fpair(sneakers_left, "Sneakers", "Common, starter. Canvas sneakers, white rubber sole and toe cap, red stripe, laces.")),
    ("Steel_Toe_Boots", _fpair(steel_toe_boots_left, "Steel-Toe Boots",
                               "Common. Tan leather work boots worn through to the steel toe cap, lug sole, speed hooks.")),
    ("Rubber_Boots", _fpair(rubber_boots_left, "Rubber Boots", "Uncommon. Olive rubber wellingtons with a red top band, heel ribs, side strap.")),
    ("Crampons", _fpair(crampons_left, "Crampons", "Rare, Frozen Legion set. Leather boots strapped into steel crampons with front points, frost.")),
    ("Gargoyle_Talons", _fpair(gargoyle_talons_left, "Gargoyle Talons",
                               "Rare, Sky-Diver set. Stone-plated boots ending in three curved gargoyle talons and a heel spur.")),
    ("Seven_League_Boots", _fpair(seven_league_boots_left, "Seven-League Boots",
                                  "Legendary. Tall fairy-tale riding boots, folded cuffs, brass buckles, silver star spur and ankle wings.")),
    ("Glass_Slippers", _fpair(glass_slippers_left, "Glass Slippers", "Legendary, Cinderella. Clear glass heeled slippers with a glass bow and diamond.")),
    ("Gravity_Boots", _fpair(gravity_boots_left, "Gravity Boots",
                             "Mythic, Gravity Wisp. Armoured boots with purple gravity rings round sole and ankle (_Glow), heel fins.")),
    ("Boots_of_the_Long_Walk", _fpair(boots_of_the_long_walk_left, "Boots of the Long Walk",
                                      "Celestial. White-gold sabatons and greaves over white silk, starlight gems (_Glow), scallop badge, heel wings.")),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
