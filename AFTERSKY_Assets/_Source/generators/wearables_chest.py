"""AFTERSKY wearables: Chest slot (armor, coats, robes, vests) -> Wearables/Chest.
Rigid shells fitted over the R15 UpperTorso (2 x 1 x 1.6 centred at z=3.2); coats flare to the waist.
Pivot = BodyFrontAttachment (0, -0.5, 3.2).
Run: cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
     --python _Source/generators/wearables_chest.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wearables_common import *

CAT = CAT_CHEST
NOTE = "Accessory, BodyFrontAttachment. Pivot = front of the R15 UpperTorso (0, -0.5, 3.2)."


def u_at_x(P, v, x_target, u_lo, u_hi, it=40):
    """Find u in [u_lo, u_hi] where P(u, v).x == x_target (monotonic segment)."""
    a, b = u_lo, u_hi
    fa = P(a, v)[0] - x_target
    for _ in range(it):
        m = (a + b) / 2
        fm = P(m, v)[0] - x_target
        if (fa < 0) == (fm < 0):
            a, fa = m, fm
        else:
            b = m
    return (a + b) / 2


def front_zip(S, v0, v1, color="steel", tape="cloth_black", u_eps=0.004):
    """Zipper along the front opening (edges at u=0 and u=1)."""
    out = []
    for u in (u_eps, 1 - u_eps):
        out.append(strap_on(S, [(u, v0), (u, v1)], 0.05, 0.008, tape, samples=20, off=-0.002))
        out.append(stitch_on(S, [(u, v0), (u, v1)], color=color, samples=30, off=0.006, length=0.02, gap=0.022,
                             width=0.05, height=0.012))
    return out


# ------------------------------------------------------------------------------------------------
def hi_vis_vest():
    p = []
    gapf = lambda v: 0.006 + 0.07 * sstep(0.62, 0.98, v)
    P = torso_P(z0=2.3, hw=1.1, hd=0.6, nexp=6, flare=0.05, gap=gapf, chest=0.03, neck=(0.7, 0.64), z_neck=4.1)
    fold = lambda u, v: 0.012 * (0.5 + 0.5 * nz(u * 9, v * 6, 0, 3)) + 0.01 * (0.5 + 0.5 * math.sin(u * TAU * 11)) * (1 - v)
    S = Surf(P, False, fold=fold, thick=0.035)
    p.append(S.build(48, 18, "wr_hivis", "vest"))
    # reflective band around the lower torso: orange backing + silver tape
    p.append(S.build(48, 1, "hivis_orange", "band_back", v0=0.205, v1=0.295, off=S.thick - 0.004, thick=0.01))
    p.append(S.build(48, 1, "wr_reflective", "band", v0=0.215, v1=0.285, off=S.thick - 0.002, thick=0.014))
    # vertical stripes up the front, over the shoulders and down the back
    for side in (1, -1):
        if side > 0:
            uf, ub, us = u_at_x(P, 0.5, 0.46, 0.02, 0.24), u_at_x(P, 0.5, 0.46, 0.26, 0.49), 0.25
        else:
            uf, ub, us = u_at_x(P, 0.5, -0.46, 0.76, 0.98), u_at_x(P, 0.5, -0.46, 0.51, 0.74), 0.75
        path = [(uf, 0.25), (uf, 0.78), (lerp(uf, us, 0.55), 0.93), (us, 0.965), (lerp(ub, us, 0.55), 0.93), (ub, 0.78), (ub, 0.25)]
        p.append(strap_on(S, path, 0.2, 0.01, "hivis_orange", samples=28, off=-0.003))
        p.append(strap_on(S, path, 0.15, 0.014, "wr_reflective", samples=28, off=0.0))
    # edge binding: hem, neckline/opening
    p.append(strap_on(S, [(0.0, 0.006), (0.5, 0.006), (1.0, 0.006)], 0.05, 0.012, "wr_mesh_hivis", samples=40))
    p.append(strap_on(S, [(0.0, 0.995), (0.5, 0.995), (1.0, 0.995)], 0.05, 0.012, "wr_mesh_hivis", samples=40))
    p += front_zip(S, 0.03, 0.74, color="plastic_grey", tape="wr_mesh_hivis")
    zp, zn = S.at(0.004, 0.66, 0.012)
    p.append(box((0.05, 0.02, 0.12), loc=zp + V((0.0, 0, -0.06)), color="plastic_black", bevel=0.01))
    # lower pockets with flaps, radio loop, clear ID holder
    for (u0, u1) in ((0.05, 0.17), (0.83, 0.95)):
        p.append(patch(S, u0, u1, 0.03, 0.18, 0.012, "wr_hivis", off=0.0, nu=6, nv=4, name="pocket"))
        p.append(patch(S, u0 - 0.005, u1 + 0.005, 0.16, 0.2, 0.016, "wr_mesh_hivis", off=0.012, nu=6, nv=2, name="flap"))
        p.append(stitch_on(S, [(u0 + 0.006, 0.035), (u0 + 0.006, 0.17)], "plastic_grey", samples=10, off=0.012))
        p.append(stitch_on(S, [(u1 - 0.006, 0.035), (u1 - 0.006, 0.17)], "plastic_grey", samples=10, off=0.012))
    p.append(patch(S, 0.86, 0.94, 0.48, 0.6, 0.006, "paper", off=0.004, nu=4, nv=3, name="card"))
    p.append(patch(S, 0.855, 0.945, 0.47, 0.61, 0.006, "wr_clearglass", off=0.012, nu=4, nv=3, name="badge"))
    p.append(strap_on(S, [(0.12, 0.56), (0.12, 0.66)], 0.05, 0.02, "plastic_black", samples=6, off=0.0))
    export(p, safe_name("Hi-Vis Vest"), CAT, BODY_FRONT, NOTE,
           notes="Common. Reflective safety vest: mesh, silver/orange tape, zip, pockets, ID holder.")


BUILDERS = [
    ("Hi_Vis_Vest", hi_vis_vest),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
