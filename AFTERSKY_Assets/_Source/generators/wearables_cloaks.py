"""AFTERSKY wearables: Cloak slot (cloaks, capes, ponchos, wings) -> Wearables/Cloaks.
Drapes are built with core.sheet() and a draped shape function (cape_fn), collar at the shoulders,
hanging down the back of the R15 body. Pivot = BodyBackAttachment (0, 0.5, 3.2).
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
     --python _Source/generators/wearables_cloaks.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wearables_common import *

CAT = CAT_CLOAK
NOTE = "Accessory, BodyBackAttachment. Pivot = back of the R15 UpperTorso (0, 0.5, 3.2)."


def hem_tube(fn, v=1.0, r=0.03, color="cloth_red", n=40, off=0.0, u0=0.0, u1=1.0, seg=6):
    """Rolled hem / piping along the v row of a drape function."""
    pts = []
    for i in range(n + 1):
        u = lerp(u0, u1, i / n)
        p = V(fn(u, v)) + fn_normal(fn, u, max(min(v, 0.995), 0.005)) * off
        pts.append(tuple(p))
    return tube(pts, r, color=color, segs=seg)


def edge_tube(fn, u=0.0, r=0.03, color="cloth_red", n=30, off=0.0, v0=0.0, v1=1.0, seg=6):
    pts = []
    for i in range(n + 1):
        v = lerp(v0, v1, i / n)
        p = V(fn(u, v)) + fn_normal(fn, min(max(u, 0.005), 0.995), v) * off
        pts.append(tuple(p))
    return tube(pts, r, color=color, segs=seg)


def throat_tie(p_l, p_r, color, r=0.025, drop=0.32):
    """Cord tie with a bow between two collar points."""
    out = []
    mid = (V(p_l) + V(p_r)) / 2 + V((0, -0.06, -0.08))
    for p in (p_l, p_r):
        out.append(tube([tuple(p), tuple(V(p).lerp(mid, 0.5) + V((0, -0.03, -0.02))), tuple(mid)], r, color=color, segs=6, smooth=3))
    for s in (-1, 1):
        lp = torus(0.075, r * 0.9, loc=(mid.x + s * 0.09, mid.y - 0.01, mid.z + 0.01), rot=(90, 0, s * 25), color=color, seg=12, seg2=6)
        out.append(lp)
        out.append(tube([tuple(mid), (mid.x + s * 0.06, mid.y - 0.03, mid.z - drop * 0.5),
                         (mid.x + s * 0.09, mid.y - 0.02, mid.z - drop)], r * 0.9, color=color, segs=6, smooth=3))
    out.append(sphere(r * 2.0, loc=tuple(mid + V((0, -0.01, 0))), color=color, segs=8, rings=6))
    return out


# ------------------------------------------------------------------------------------------------
def red_hooded_cloak():
    p = []
    col, dark = "wr_redhood", "wr_redhood_dark"
    fn = cape_fn(length=3.4, w_top=1.1, flare=0.6, wrap=0.6, back=0.64, back_flare=0.4, folds=5, fold_amp=0.12,
                 hem_curve=0.3, seed=2, collar_lift=0.08)
    p.append(cape(fn, nx=26, ny=26, thick=0.05, color=col, name="cloak"))
    p.append(hem_tube(fn, 1.0, 0.035, dark, n=48))
    p.append(edge_tube(fn, 0.0, 0.03, dark, v0=0.04))
    p.append(edge_tube(fn, 1.0, 0.03, dark, v0=0.04))
    # hood up, with a short shoulder capelet
    H = Surf(hood_P(peak=0.16, seed=4), closed_u=False, thick=0.05,
             fold=lambda u, v: 0.025 * (0.5 + 0.5 * math.sin(u * TAU * 7 + 1.3)) * (1 - v) ** 1.5)
    p.append(H.build(36, 16, col, "hood"))
    # rolled lining edge around the face opening + back seam
    rim = []
    for i in range(26):
        rim.append(H.at(0.0, 0.8 * (1 - i / 25), 0.0)[0])
    for i in range(1, 26):
        rim.append(H.at(1.0, 0.8 * i / 25, 0.0)[0])
    rim.reverse()
    p.append(tube([tuple(q) for q in rim], 0.04, color=dark, segs=8))
    p.append(welt_on(H, [(0.5, 0.05), (0.5, 0.5), (0.5, 0.97)], 0.016, dark, samples=24))
    p.append(stitch_on(H, [(0.5 - 0.012, 0.08), (0.5 - 0.012, 0.95)], "cloth_white", samples=30, length=0.03, gap=0.03,
                       width=0.01, height=0.006))
    # capelet hem piping
    p.append(tube([tuple(H.at(u / 40, 0.0, 0.0)[0]) for u in range(41)], 0.03, color=dark, segs=6))
    # throat tie
    pl, _ = H.at(0.0, 0.02, 0.0)
    pr, _ = H.at(1.0, 0.02, 0.0)
    p += throat_tie(pl, pr, dark)
    export(p, safe_name("Red Hooded Cloak"), CAT, BODY_BACK, NOTE,
           notes="Uncommon, cosmetic. Plain red wool cloak with the hood up, rolled hems and a throat tie.")


BUILDERS = [
    ("Red_Hooded_Cloak", red_hooded_cloak),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
