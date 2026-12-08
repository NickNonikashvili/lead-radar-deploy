"""Uniqueness check for v4 power clips: no two abilities may move alike.

  python3 _Source/animation/authoring/v4/uniq.py [--root DIR] [--kit Slug] [--top 30]

Each clip is sampled at 32 moments of its own normalised time; at each moment the world rotation of 11 body parts and
the root's height become a descriptor. The distance between two clips is the mean angle (degrees) between their body
parts over the 32 moments, after letting either clip be mirrored left/right. v3 clips built from one shared base sat
at 6-14 degrees from each other; v4 asks every pair of clips to be at least MIN_DIST apart (Charge loops and the hold
version of a move are compared with everything except their own tap clip).
"""
import glob
import json
import math
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from core_lib import fk, pose_at, tracks  # noqa: E402

JOINTS = ["LowerTorso", "UpperTorso", "Head", "RightUpperArm", "RightLowerArm", "LeftUpperArm", "LeftLowerArm",
          "RightUpperLeg", "RightLowerLeg", "LeftUpperLeg", "LeftLowerLeg"]
MIRROR = {j: j.replace("Right", "#").replace("Left", "Right").replace("#", "Left") for j in JOINTS}
N = 32
MIN_DIST = 22.0
FLIP = np.diag([-1.0, 1.0, 1.0])


def descriptor(d):
    tr = tracks(d)
    L = d["length"]
    R = np.zeros((N, len(JOINTS), 3, 3))
    Rm = np.zeros_like(R)
    h = np.zeros(N)
    for i in range(N):
        W = fk(pose_at(d, L * (i + 0.5) / N, tr))
        for k, j in enumerate(JOINTS):
            R[i, k] = W[j][0]
            Rm[i, JOINTS.index(MIRROR[j])] = FLIP @ W[j][0] @ FLIP
        h[i] = W["LowerTorso"][1][1]
    return R, Rm, h


def dist(a, b):
    """Mean body-part angle between two descriptors (degrees), the better of b and b mirrored."""
    Ra, _, ha = a
    best = 1e9
    for Rb in (b[0], b[1]):
        tr = np.einsum("nkij,nkij->nk", Ra, Rb)            # trace(Ra^T Rb)
        ang = np.degrees(np.arccos(np.clip((tr - 1) / 2, -1, 1)))
        dh = np.abs(ha - b[2]) * 12.0                       # 1 stud of height ~ 12 degrees
        best = min(best, float(ang.mean() + dh.mean() * 0.5))
    return best


def load(root):
    out = {}
    for p in sorted(glob.glob(os.path.join(root, "Animations", "Data", "Constellations", "*", "*", "*.json"))):
        d = json.load(open(p))
        kit = os.path.basename(os.path.dirname(p))
        out[d["name"]] = (kit, d)
    return out


def family(name, kit=None):
    """Clips of one move (tap, its _Charge and _Release, v5 variants and extras tied to it) may share poses. M1 hits
    and extras without a key are their own family."""
    for suf in ("_Charge", "_Release"):
        if name.endswith(suf):
            return name[: -len(suf)]
    if kit and name.startswith(kit + "_"):
        key = name[len(kit) + 1:].split("_")[0]
        if key in ("Z", "X", "C", "V", "F"):
            return kit + "_" + key
    return name


def _skip(name, d):
    """Charge loops (small breathing loops), v5 stage clips (slices of the full tap, which is compared) and
    upper-body overlays are not compared."""
    return name.endswith("_Charge") or re.search(r"_S\d+$", name) is not None or d.get("mask") == "upper"


def report(root, kit=None, top=30, min_dist=MIN_DIST, quiet=False):
    clips = load(root)
    names = [n for n in clips if not _skip(n, clips[n][1])]
    desc = {n: descriptor(clips[n][1]) for n in names}
    pairs = []
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if family(a, clips[a][0]) == family(b, clips[b][0]):
                continue
            if kit and kit not in (clips[a][0], clips[b][0]):
                continue
            pairs.append((dist(desc[a], desc[b]), a, b))
    pairs.sort()
    bad = [p for p in pairs if p[0] < min_dist]
    if not quiet:
        print(f"{len(names)} clips, {len(pairs)} pairs compared; {len(bad)} pairs closer than {min_dist:.0f} deg")
        for dd, a, b in pairs[:top]:
            print(f"  {dd:6.1f}  {a:<40} {b}")
    return bad, pairs


if __name__ == "__main__":
    root = os.path.join(HERE, "_out")
    if "--root" in sys.argv:
        root = sys.argv[sys.argv.index("--root") + 1]
    kit = sys.argv[sys.argv.index("--kit") + 1] if "--kit" in sys.argv else None
    top = int(sys.argv[sys.argv.index("--top") + 1]) if "--top" in sys.argv else 30
    bad, _ = report(root, kit, top)
    sys.exit(1 if bad else 0)
