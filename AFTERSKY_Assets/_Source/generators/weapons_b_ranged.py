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


# =================================================================================================
# GUNS
# =================================================================================================
def pipe_pistol():
    """Common. 'Loud and unreliable.' Zip gun: pipe barrel clamped to a plank, rubber-band striker."""
    p = []
    bz = 0.44
    p += barrel(0.22, -1.2, 0.072, z=bz, color="wpnb_galv", bore=0.048)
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
    p.append(box((0.2, 1.05, 0.14), loc=(0, -0.25, 0.305), color="wood", bevel=0.02))
    p.append(box((0.2, 0.34, 0.92), loc=(0, 0.09, -0.12), rot=(14, 0, 0), color="wood", bevel=0.03))
    p.append(box((0.21, 0.16, 0.12), loc=(0, 0.03, 0.25), rot=(14, 0, 0), color="wood_dark", bevel=0.015))
    for z in (-0.25, 0.05):
        p.append(rivet((0.1, 0.09 - z * 0.25, z), d=(1, 0, 0), r=0.022, h=0.02, color="steel"))
    p.append(band(0.115, 0.185, 0.16, 0.012, loc=(0, 0.04, 0.12), rot=(14, 0, 0), color="tape_grey", p=4))
    p.append(band(0.115, 0.185, 0.12, 0.012, loc=(0, 0.13, -0.28), rot=(10, 0, 0), color="tape_grey", p=4))
    # hose clamps
    for y in (-0.62, -0.05):
        p += clamp_y(y, 0.36, 0.118, 0.155, color="steel")
    # copper wire over a split in the barrel
    w = helix(0.078, -0.92, -0.78, 6, tr=0.007, color="copper", per_turn=16)
    K.move(w, rot=ROT_Y_FWD)
    K.move(w, loc=(0, 0, bz))
    p.append(w)
    # trigger (bent strip) + wire guard
    p.append(tube([(0, -0.2, 0.25), (0, -0.23, 0.17), (0, -0.2, 0.09), (0, -0.16, 0.06)], radius=0.016, flat=2.2,
                  color="steel", segs=6, smooth=3))
    p.append(tube([(0, -0.42, 0.24), (0, -0.45, 0.1), (0, -0.35, 0.0), (0, -0.16, -0.02), (0, -0.06, 0.02)],
                  radius=0.016, color="iron", segs=6, smooth=3))
    # sights: weld blob front, bent tab rear
    p.append(box((0.025, 0.07, 0.05), loc=(0, -1.1, bz + 0.085), color="steel_dark", bevel=0.008))
    p.append(box((0.08, 0.03, 0.05), loc=(0, -0.05, 0.535), color="steel", bevel=0.006))
    K.export_asset(p, safe_name("Pipe Pistol"), GN, origin=(0, 0, 0), roblox=GUN_NOTE,
                   notes="Common. Zip gun: galvanised pipe on a plank, hose clamps, rubber-band striker, taped grip.")


BUILDERS = [
    ("PVC_Bow", pvc_bow),
    ("Pipe_Pistol", pipe_pistol),
]

if __name__ == "__main__":
    K.run_batch(BUILDERS)
    dedupe_manifest([BW, GN])
