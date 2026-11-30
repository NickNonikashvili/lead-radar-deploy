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


BUILDERS = [
    ("Work_Gloves", work_gloves),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
