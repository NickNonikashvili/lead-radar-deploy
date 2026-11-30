"""Shared authoring library for the CLASS skill animations (classes_*.py).

Output: Animations/Data/Classes/<Class>/<Name>.json in the shared format of _Source/animation/FORMAT.md
(Roblox space: X = character right, Y = up, Z = back, the character faces -Z; Euler order = CFrame.Angles(x, y, z)).

Poses are written as INTENT, not raw Euler angles, and resolved here with the same Motor6D maths as preview_anim.py:
  root=(drop, pitch, yaw, roll)   LowerTorso: p.y and r (pitch: - = lean forward, yaw: + = turn left)
  chest=(pitch, yaw, roll)        UpperTorso (waist) rotation
  R= / L= arm(d, f, e, t, u)      d = upper-arm direction, f = the way the forearm folds when the elbow bends,
                                  e = elbow bend (deg), t = held-tool direction, u = tool 'up' (axe head / scythe
                                  blade / gun sight side). Directions are WORLD (root) vectors written as strings:
                                  F/B forward/back, U/D up/down, R/L the character's right/left, e.g. "F+.5U-.2R".
  look=(yaw, pitch) / head=...    head aim in world terms; by default the head stabilises against the torso.
  feet=((x, z, yaw, lift), (x, z, yaw, lift))  right/left ankle targets on the floor; legs are solved with
                                  two-bone IK so planted feet never slide or sink. Moving a foot between two keys
                                  inserts a lifted mid-step and a Footstep marker automatically.
Overlapping action: on keys with lag>0 the arms (and the weapon) arrive `lag` seconds after the torso.
"""
import json, math, os, re
import numpy as np

ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets"
DATA_DIR = os.path.join(ROOT, "Animations", "Data", "Classes")
SPEC_PATH = os.path.join(ROOT, "Animations", "Spec", "Classes.md")

UPPER = ["UpperTorso", "Head", "RightUpperArm", "RightLowerArm", "RightHand", "LeftUpperArm", "LeftLowerArm",
         "LeftHand"]
ARMS = ["RightUpperArm", "RightLowerArm", "RightHand", "LeftUpperArm", "LeftLowerArm", "LeftHand"]
LEGS = ["RightUpperLeg", "RightLowerLeg", "RightFoot", "LeftUpperLeg", "LeftLowerLeg", "LeftFoot"]
ALL = ["LowerTorso"] + UPPER + LEGS
WEAPONS = {"none", "sword", "katana", "greatsword", "axe", "hammer", "dagger", "dual_dagger", "spear", "scythe", "bow",
           "crossbow", "pistol", "dual_pistol", "musket", "fist", "staff", "lantern", "tome", "sword_shield"}
STYLES = {"Historical", "Fable", "God Tier", "???"}
PRIORITIES = {"Core", "Idle", "Movement", "Action", "Action2", "Action3", "Action4"}

# Telegraph bands (seconds from the start of the animation to the first HitStart / Release).
# light/heavy/ultimate are the FORMAT.md bands; 'medium' fills the 0.20-0.35 gap FORMAT.md leaves open
# (standard cooldown skills); 'defense' = stances/i-frames that must come up fast; 'reaction' = auto-triggered
# overlays (capstone procs) with no telegraph of their own.
TIERS = {"light": (0.12, 0.20), "medium": (0.20, 0.35), "heavy": (0.35, 0.60), "ultimate": (0.60, 1.20),
         "defense": (0.0, 0.20), "reaction": (0.0, 0.20), "idle": None}

# joint: (parent, pivot) -- identical to preview_anim.py
J = {
    "LowerTorso": (None, (0, -0.8, 0)), "UpperTorso": ("LowerTorso", (0, -0.6, 0)), "Head": ("UpperTorso", (0, 1.0, 0)),
    "RightUpperArm": ("UpperTorso", (1.5, 0.75, 0)), "RightLowerArm": ("RightUpperArm", (1.5, -0.15, 0)),
    "RightHand": ("RightLowerArm", (1.5, -0.95, 0)), "LeftUpperArm": ("UpperTorso", (-1.5, 0.75, 0)),
    "LeftLowerArm": ("LeftUpperArm", (-1.5, -0.15, 0)), "LeftHand": ("LeftLowerArm", (-1.5, -0.95, 0)),
    "RightUpperLeg": ("LowerTorso", (0.5, -1.0, 0)), "RightLowerLeg": ("RightUpperLeg", (0.5, -2.0, 0)),
    "RightFoot": ("RightLowerLeg", (0.5, -2.75, 0)), "LeftUpperLeg": ("LowerTorso", (-0.5, -1.0, 0)),
    "LeftLowerLeg": ("LeftUpperLeg", (-0.5, -2.0, 0)), "LeftFoot": ("LeftLowerLeg", (-0.5, -2.75, 0)),
}
ORDER = list(J.keys())
ANKLE_Y = -2.75          # ankle pivot height when the foot is flat on the floor (floor = -3.0)

# ------------------------------------------------------------------------------------------------ maths
D2R, R2D = math.pi / 180.0, 180.0 / math.pi


def rx(a):
    c, s = math.cos(a * D2R), math.sin(a * D2R)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def ry(a):
    c, s = math.cos(a * D2R), math.sin(a * D2R)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def rz(a):
    c, s = math.cos(a * D2R), math.sin(a * D2R)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def rot(e):
    return rx(e[0]) @ ry(e[1]) @ rz(e[2])


def euler(m):
    """M = Rx(a) Ry(b) Rz(c) -> (a, b, c) degrees."""
    b = math.asin(max(-1.0, min(1.0, m[0, 2])))
    if abs(m[0, 2]) < 0.99999:
        a = math.atan2(-m[1, 2], m[2, 2])
        c = math.atan2(-m[0, 1], m[0, 0])
    else:  # gimbal: put everything in a
        a = math.atan2(m[2, 1], m[1, 1])
        c = 0.0
    return [a * R2D, b * R2D, c * R2D]


def unwrap(e, prev):
    """Equivalent XYZ Euler triple closest to prev, so previews interpolate the short way (like Roblox slerp)."""
    if prev is None:
        return e
    best, bd = e, 1e9
    for cand in (list(e), [e[0] + 180, 180 - e[1], e[2] + 180]):
        c = [x + 360 * round((p - x) / 360) for x, p in zip(cand, prev)]
        d = sum(abs(x - p) for x, p in zip(c, prev))
        if d < bd:
            best, bd = c, d
    return best


_VEC = {"F": (0, 0, -1), "B": (0, 0, 1), "U": (0, 1, 0), "D": (0, -1, 0), "R": (1, 0, 0), "L": (-1, 0, 0)}


def V(s):
    """'F+.5U-.2R' -> normalised world vector. Also accepts a 3-sequence."""
    if not isinstance(s, str):
        v = np.array(s, float).copy()
    else:
        v = np.zeros(3)
        for sign, num, ax in re.findall(r"([+-]?)\s*(\d*\.?\d*)\s*\*?\s*([FBUDRL])", s.replace(" ", "")):
            k = float(num) if num not in ("", ".") else 1.0
            v += (-k if sign == "-" else k) * np.array(_VEC[ax], float)
    n = np.linalg.norm(v)
    if n < 1e-9:
        raise ValueError(f"zero vector {s!r}")
    return v / n


def frame(fwd, up):
    """Rotation whose -Z column = fwd and +Y column = up (orthogonalised)."""
    z = -V(fwd)
    y = V(up)
    y = y - z * float(np.dot(y, z))
    if np.linalg.norm(y) < 1e-6:
        y = np.array([0, 0, 1.0]) if abs(z[1]) > 0.9 else np.array([0, 1.0, 0])
        y = y - z * float(np.dot(y, z))
    y /= np.linalg.norm(y)
    x = np.cross(y, z)
    return np.column_stack([x, y, z])


def M4(R=np.eye(3), t=(0, 0, 0)):
    m = np.eye(4)
    m[:3, :3] = R
    m[:3, 3] = t
    return m


def joint_world(Wp, j, r, p=(0, 0, 0)):
    piv = np.array(J[j][1], float)
    return Wp @ M4(t=piv) @ M4(rot(r), np.array(p, float)) @ M4(t=-piv)


def fk(pose):
    """pose: {joint: {'r':..., 'p':...}} -> world 4x4 per joint (preview maths)."""
    W = {}
    for j in ORDER:
        par = J[j][0]
        Wp = W[par] if par else np.eye(4)
        v = pose.get(j, {})
        W[j] = joint_world(Wp, j, v.get("r", (0, 0, 0)), v.get("p", (0, 0, 0)))
    return W


def wpos(W, j, local):
    return (W[j] @ np.array([*local, 1.0]))[:3]


# ------------------------------------------------------------------------------------------------ pose intent
def arm(d, f="U", e=0, t=None, u=None, tw=0):
    """Upper arm along world dir d, forearm folds toward f by elbow e; tool along t with its 'up' toward u."""
    return {"d": d, "f": f, "e": e, "t": t, "u": u, "tw": tw}


def at(x, y, z):
    """Tool direction that aims the weapon at a world (root-space) point: reach(..., t=at(0, -3.0, -4))."""
    return ("at", (x, y, z))


WEAPON_LEN = {"sword": 3.8, "sword_shield": 3.8, "katana": 3.7, "greatsword": 6.0, "axe": 4.6, "hammer": 5.0,
              "dagger": 1.6, "dual_dagger": 1.6, "spear": 6.85, "scythe": 5.0, "staff": 5.0, "musket": 3.8}


def ground(weapon, az="F", y=-3.1, back=False):
    """Tool direction that puts the weapon TIP (or the butt with back=True) at height y along heading az."""
    return ("ground", weapon, az, y, back)


def reach(pt, hint="D+B", t=None, u=None, frame="torso"):
    """Put the hand's grip point on pt. frame='torso': pt in the UpperTorso frame (moves with the body:
    face ~ (0, 1.5, -0.7), chest ~ (0, 0.4, -0.8), right hip ~ (1.1, -0.9, -0.3)); frame='world': root space
    (floor = y -3.0). hint = which way the elbow points (world)."""
    return {"reach": tuple(pt), "hint": hint, "t": t, "u": u, "frame": frame}


def grip2(offset=-0.7, hint="D+L", t=None):
    """Left hand on the right hand's weapon handle, `offset` studs along the weapon (- = toward the pommel)."""
    return {"grip2": offset, "hint": hint, "t": t}


def raw(upper=(0, 0, 0), lower=(0, 0, 0), hand=(0, 0, 0)):
    return {"raw": (upper, lower, hand)}


def stance(r=(0.55, -0.15, -5, 0), l=(-0.55, 0.15, 8, 0)):
    return (tuple(r) + (0,) * (4 - len(r)), tuple(l) + (0,) * (4 - len(l)))


ST = {   # named foot placements: (x, z, yaw, lift) per foot -- z < 0 is forward
    "square": stance((0.55, -0.1, -5), (-0.55, 0.1, 5)),
    "fwd": stance((0.6, -0.75, -10), (-0.6, 0.65, 25)),       # right foot forward fighting stance
    "lfwd": stance((0.6, 0.65, -25), (-0.6, -0.75, 10)),      # left foot forward (shield / bow side)
    "wide": stance((1.15, 0.0, -25), (-1.15, 0.0, 25)),       # horse stance
    "lunge": stance((0.6, -1.05, -5), (-0.6, 0.9, 30)),
    "llunge": stance((0.6, 0.9, -30), (-0.6, -1.05, 5)),
    "side": stance((0.75, 0.45, -70), (-0.75, -0.45, -60)),   # body turned right, left shoulder to the target
    "narrow": stance((0.35, 0.0, -3), (-0.35, 0.0, 3)),
    "kneel": stance((0.6, -0.9, -5), (-0.6, 0.85, 10)),       # with a deep root drop -> left knee near the floor
}


def P(base=None, **kw):
    """A pose-intent dict; P(base, R=...) copies base and overrides."""
    d = dict(base) if base else {}
    d.update(kw)
    return d


def _arm_local(spec, side, Rt, Rpre=None):
    """-> (upper, lower, hand) local Euler for an arm spec, given the UpperTorso world rotation Rt."""
    if "raw" in spec:
        return [list(x) for x in spec["raw"]]
    Rpre = np.eye(3) if Rpre is None else Rpre
    d = Rpre @ V(spec["d"])
    f = Rpre @ V(spec["f"])
    f = f - d * float(np.dot(f, d))
    if np.linalg.norm(f) < 1e-6:
        f = V("F") - d * float(np.dot(V("F"), d))
        if np.linalg.norm(f) < 1e-6:
            f = V("U") - d * float(np.dot(V("U"), d))
    f /= np.linalg.norm(f)
    y = -d
    z = -f
    x = np.cross(y, z)
    Rw = np.column_stack([x, y, z])                       # upper arm world rotation
    if spec.get("tw"):
        Rw = Rw @ ry(spec["tw"])
    Ru = Rt.T @ Rw
    e = float(spec["e"])
    Rl = Rw @ rx(e)                                        # lower arm world rotation
    H = _hand_rot(Rl, spec.get("t"), spec.get("u"), Rpre)
    return [euler(Ru), [e, 0, 0], euler(H)]


def _hand_rot(Rl, t, u, Rpre=None):
    Rpre = np.eye(3) if Rpre is None else Rpre
    spec = {"t": t, "u": u}
    if spec.get("t") is not None:
        t = V(spec["t"]) if isinstance(spec["t"], np.ndarray) else Rpre @ V(spec["t"])
        tl = Rl.T @ t
        if spec.get("u") is not None:
            H = frame(tl, Rl.T @ (Rpre @ V(spec["u"])))
        else:  # minimal rotation from the default grip direction (-Z) to t
            a = np.array([0, 0, -1.0])
            c = np.cross(a, tl)
            s, co = np.linalg.norm(c), float(np.dot(a, tl))
            if s < 1e-8:
                H = np.eye(3) if co > 0 else rx(180)
            else:
                k = c / s
                K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
                ang = math.atan2(s, co)
                H = np.eye(3) + math.sin(ang) * K + (1 - math.cos(ang)) * K @ K
    else:
        H = np.eye(3)
    return H


A_UP, A_LO = 0.9, 1.05     # shoulder->elbow, elbow->grip point (straight wrist)


def _reach_dfe(S, G, hint, a_lo=A_LO):
    """Two-bone arm IK in world space -> (d, f, e) for arm(). a_lo = elbow->target length."""
    v = np.array(G, float) - S
    dist = float(np.linalg.norm(v))
    A_LO_ = a_lo
    dist_c = max(0.35, min(A_UP + A_LO_ - 0.02, dist))
    w = v / max(dist, 1e-9)
    h = V(hint)
    h = h - w * float(np.dot(h, w))
    if np.linalg.norm(h) < 1e-6:
        h = V("D") - w * float(np.dot(V("D"), w))
    h /= np.linalg.norm(h)
    ca = (A_UP ** 2 + dist_c ** 2 - A_LO_ ** 2) / (2 * A_UP * dist_c)
    al = math.acos(max(-1.0, min(1.0, ca)))
    d = w * math.cos(al) + h * math.sin(al)
    E = S + A_UP * d
    fd = (S + w * dist_c) - E
    fd /= np.linalg.norm(fd)
    e = math.degrees(math.acos(max(-1.0, min(1.0, float(np.dot(d, fd))))))
    f = fd - d * float(np.dot(fd, d))
    if np.linalg.norm(f) < 1e-6:
        f = h
    return d, f / np.linalg.norm(f), e


def _leg_ik(side, W0, target, foot_yaw, root_yaw, toe=0.0, knee_dir=None):
    """Analytic two-bone IK. The knee bends (law of cosines) in the plane that holds the hip->ankle line and the
    foot's forward direction, so knees track the toes. Unreachable targets straighten the leg toward them."""
    s = 1 if side == "Right" else -1
    up, lo = side + "UpperLeg", side + "LowerLeg"
    A1, A2 = 1.0, 0.75
    hip = (W0 @ np.array([0.5 * s, -1.0, 0, 1.0]))[:3]
    tgt = np.array(target, float)
    v = tgt - hip
    dist = float(np.linalg.norm(v))
    cosk = max(-1.0, min(1.0, (dist * dist - (A1 * A1 + A2 * A2)) / (2 * A1 * A2)))
    k = math.degrees(math.acos(cosk))
    k = max(4.0, min(150.0, k))                       # keep a hint of bend: never hyper-extend or lock
    v_loc = np.array([0.0, -A1 - A2 * math.cos(math.radians(k)), A2 * math.sin(math.radians(k))])
    a_l = v_loc / np.linalg.norm(v_loc)
    x_l = np.array([1.0, 0, 0])
    c_l = np.cross(x_l, a_l)
    w = v / max(dist, 1e-9)
    kf = ry(foot_yaw) @ np.array([0, 0, -1.0]) if knee_dir is None else V(knee_dir)
    kf = kf - w * float(np.dot(kf, w))
    if np.linalg.norm(kf) < 1e-6:
        kf = np.array([0, 0, -1.0]) - w * float(np.dot([0, 0, -1.0], w))
    kf /= np.linalg.norm(kf)
    best = None
    for sign in (1, -1):
        x_w = sign * np.cross(w, kf)
        x_w /= np.linalg.norm(x_w)
        c_w = np.cross(x_w, w)
        R = np.column_stack([x_w, w, c_w]) @ np.column_stack([x_l, a_l, c_l]).T
        knee = R @ np.array([0, -1.0, 0])
        score = float(np.dot(knee, kf))
        if best is None or score > best[0]:
            best = (score, R)
    R = best[1]
    Rhip = W0[:3, :3].T @ R
    hip_e = euler(Rhip)
    W1 = joint_world(W0, up, hip_e)
    W2 = joint_world(W1, lo, (-k, 0, 0))
    ankle = (W2 @ np.array([0.5 * s, ANKLE_Y, 0, 1.0]))[:3]
    Rf = W2[:3, :3].T @ (ry(foot_yaw) @ rx(toe))
    return {up: hip_e, lo: [-k, 0, 0], side + "Foot": euler(Rf)}, float(np.linalg.norm(ankle - tgt))


def resolve(intent, mask, default_feet):
    """Pose intent -> {joint: {'r':[], 'p':[]}} (plus IK error)."""
    out = {}
    drop, pitch, yaw, roll = (list(intent.get("root", (0, 0, 0, 0))) + [0, 0, 0, 0])[:4]
    cp, cy, cr = (list(intent.get("chest", (0, 0, 0))) + [0, 0, 0])[:3]
    Rlow = rot((pitch, yaw, roll)) if mask == "full" else np.eye(3)
    if mask == "full":
        out["LowerTorso"] = {"r": [pitch, yaw, roll], "p": [0, drop, 0]}
    out["UpperTorso"] = {"r": [cp, cy, cr]}
    Rt = Rlow @ rot((cp, cy, cr))
    # head: look world direction, default = stabilised (follows 30% of torso yaw / 35% of pitch)
    if "head_raw" in intent:
        out["Head"] = {"r": list(intent["head_raw"])}
    else:
        tyaw, tpitch = (yaw if mask == "full" else 0) + cy, (pitch if mask == "full" else 0) + cp
        ly, lp = intent.get("look", (0.3 * tyaw, 0.35 * tpitch))
        if intent.get("heading"):
            ly += tyaw * (0.7 if "look" not in intent else 1.0)
        Rh = Rt.T @ (ry(ly) @ rx(lp))
        out["Head"] = {"r": euler(Rh)}
    W0 = joint_world(np.eye(4), "LowerTorso", (pitch, yaw, roll), (0, drop, 0)) if mask == "full" else np.eye(4)
    W1 = joint_world(W0, "UpperTorso", (cp, cy, cr))
    rgrip = rtool = None
    Rpre = ry(((yaw if mask == "full" else 0) + cy)) if intent.get("heading") else np.eye(3)
    for side in ("Right", "Left"):
        spec = intent.get(side[0])
        if spec is None:
            spec = raw((0, 0, 0), (0, 0, 0), (0, 0, 0))
        sx = 1.5 if side == "Right" else -1.5
        S = (W1 @ np.array([sx, 0.75, 0, 1.0]))[:3]
        if "reach" in spec or "grip2" in spec:
            if "grip2" in spec:
                G = rgrip + rtool * spec["grip2"]
            elif spec.get("frame") == "world":
                G = np.array(spec["reach"], float)
            else:
                G = (W1 @ np.array([*spec["reach"], 1.0]))[:3]
            t = spec.get("t")
            if isinstance(t, tuple) and t and t[0] == "at":     # aim the weapon at a world point
                t = np.array(t[1], float) - G
            elif isinstance(t, tuple) and t and t[0] == "ground":
                _, wpn, az, yy, back = t
                Lw = {"spear": 2.5, "staff": 2.0, "greatsword": 1.0, "scythe": 1.2}.get(wpn, 0.6) if back \
                    else WEAPON_LEN[wpn]
                hz = Rpre @ V(az)
                hz = np.array([hz[0], 0, hz[2]])
                hz /= np.linalg.norm(hz)
                s = max(-1.0, min(1.0, (G[1] - yy) / Lw))
                t = math.sqrt(1 - s * s) * hz - s * np.array([0, 1.0, 0])
                if back:
                    t = -t
            if t is not None and not isinstance(t, np.ndarray):
                t = Rpre @ V(t)
            u_ = spec.get("u")
            u_ = None if u_ is None else Rpre @ V(u_)
            hint = Rpre @ V(spec["hint"])
            Wt = G - V(G - S) * 0.25                          # wrist target, refined so the ROTATED grip hits G
            for _ in range(4):
                d, f, e = _reach_dfe(S, Wt, hint, 0.8)
                ff = f - d * float(np.dot(f, d))
                ff /= np.linalg.norm(ff)
                Rw = np.column_stack([np.cross(-d, -ff), -d, -ff])
                Rl = Rw @ rx(e)
                H = _hand_rot(Rl, t, u_)
                Wt = G - Rl @ H @ np.array([0, -0.25, 0])
            spec = arm(d, f, e, t, u_)
            u, l, h = _arm_local(spec, side, Rt)
        else:
            u, l, h = _arm_local(spec, side, Rt, Rpre)
        out[side + "UpperArm"], out[side + "LowerArm"], out[side + "Hand"] = {"r": u}, {"r": l}, {"r": h}
        if side == "Right":
            Wu = joint_world(W1, "RightUpperArm", u)
            Wl = joint_world(Wu, "RightLowerArm", l)
            Wh = joint_world(Wl, "RightHand", h)
            rgrip = (Wh @ np.array([1.5, -1.2, 0, 1.0]))[:3]
            rtool = Wh[:3, :3] @ np.array([0, 0, -1.0])
    err = 0.0
    if mask == "full":
        if "legs" in intent:
            for j, r in intent["legs"].items():
                out[j] = {"r": list(r)}
        else:
            feet = intent.get("feet", default_feet)
            if isinstance(feet, str):
                feet = ST[feet]
            spin = intent.get("spin_feet", False)
            for side, fspec in zip(("Right", "Left"), feet):
                x, z, fy, lift = (list(fspec) + [0, 0, 0, 0])[:4]
                toe = intent.get("toe", {}).get(side, 0.0)
                if spin:   # feet pivot with the body (spins): rotate the placement by the root yaw
                    pos = ry(yaw) @ np.array([x, 0, z])
                    x, z, fy = pos[0], pos[2], fy + yaw
                res, e = _leg_ik(side, W0, (x, ANKLE_Y + lift, z), fy, yaw, toe, intent.get("knees", {}).get(side))
                out.update({k: {"r": v} for k, v in res.items()})
                err = max(err, e)
    return out, err


# ------------------------------------------------------------------------------------------------ animation
EASE = {"in": ("Cubic", "In"), "out": ("Cubic", "Out"), "io": ("Cubic", "InOut"), "lin": ("Linear", None),
        "const": ("Constant", None), "elastic": ("Elastic", "Out"), "bounce": ("Bounce", "Out")}


class Anim:
    def __init__(self, cls, name, length, weapon, tier, mask="full", style="Historical", loop=False,
                 priority="Action", feet="fwd", desc="", vfx="", sfx="", cam="", skill="", embed=0.2):
        assert weapon in WEAPONS, weapon
        assert style in STYLES, style
        assert tier in TIERS, tier
        self.cls, self.name, self.length, self.weapon, self.tier = cls, name, float(length), weapon, tier
        self.mask, self.style, self.loop, self.priority, self.feet = mask, style, loop, priority, feet
        self.desc, self.vfx, self.sfx, self.cam, self.skill = desc, vfx, sfx, cam, skill
        self.embed = embed
        self.keys, self.markers = [], []

    # keys ---------------------------------------------------------------------------------------------
    def key(self, t, pose, ease="io", lag=0.0):
        self.keys.append({"t": float(t), "pose": pose, "ease": ease, "lag": lag})
        return self

    def hold(self, t, ease="io"):
        """Repeat the previous key's pose at t (a held pose / hit-stop)."""
        return self.key(t, self.keys[-1]["pose"], ease)

    # markers ------------------------------------------------------------------------------------------
    def mark(self, t, name):
        self.markers.append({"t": round(float(t), 3), "name": name})
        return self

    def hit(self, t0, t1):
        return self.mark(t0, "HitStart").mark(t1, "HitEnd")

    def release(self, t):
        return self.mark(t, "Release")

    def iframe(self, t0, t1):
        return self.mark(t0, "IFrameStart").mark(t1, "IFrameEnd")

    def parry(self, t0, t1):
        return self.mark(t0, "ParryStart").mark(t1, "ParryEnd")

    def vfx_(self, t, name):
        return self.mark(t, "VFX_" + name)

    def sfx_(self, t, name):
        return self.mark(t, "SFX_" + name)

    # weapon arcs ---------------------------------------------------------------------------------------
    @staticmethod
    def _hand_state(pose, side):
        W = fk(pose)
        sx = 1.5 if side == "Right" else -1.5
        hand, ua = side + "Hand", side + "UpperArm"
        G = wpos(W, hand, (sx, -1.2, 0))
        Rh = W[hand][:3, :3]
        S = wpos(W, ua, (sx, 0.75, 0))
        E = wpos(W, ua, (sx, -0.15, 0))
        return G, Rh @ np.array([0, 0, -1.0]), Rh @ np.array([0, 1.0, 0]), E - (S + G) / 2

    @staticmethod
    def _slerp(a, b, s):
        a, b = a / np.linalg.norm(a), b / np.linalg.norm(b)
        om = math.acos(max(-1.0, min(1.0, float(np.dot(a, b)))))
        if om < 1e-4:
            return a
        if om > math.pi - 0.05:     # opposite: go over the top
            b = b + np.array([0, 0.2, 0])
            b /= np.linalg.norm(b)
            om = math.acos(max(-1.0, min(1.0, float(np.dot(a, b)))))
        return (math.sin((1 - s) * om) * a + math.sin(s * om) * b) / math.sin(om)

    def _mid_intent(self, ia, ib, pa, pb, al):
        ra = (list(ia.get("root", (0, 0, 0, 0))) + [0] * 4)[:4]
        rb = (list(ib.get("root", (0, 0, 0, 0))) + [0] * 4)[:4]
        ca = (list(ia.get("chest", (0, 0, 0))) + [0] * 3)[:3]
        cb = (list(ib.get("chest", (0, 0, 0))) + [0] * 3)[:3]
        Ga, ta, ua, ha = self._hand_state(pa, "Right")
        Gb, tb, ub, hb = self._hand_state(pb, "Right")
        hint = (1 - al) * ha + al * hb
        if np.linalg.norm(hint) < 1e-3:
            hint = np.array([1.0, -1.0, 0.0])
        mid = P(ib, root=tuple(x + (y - x) * al for x, y in zip(ra, rb)),
                chest=tuple(x + (y - x) * al for x, y in zip(ca, cb)),
                R=reach(tuple((1 - al) * Ga + al * Gb), hint=hint, t=self._slerp(ta, tb, al),
                        u=self._slerp(ua, ub, al), frame="world"))
        mid.pop("look", None)
        mid.pop("head_raw", None)
        Lb = ib.get("L")
        if not (isinstance(Lb, dict) and "grip2" in Lb):
            GLa, tla, _, hla = self._hand_state(pa, "Left")
            GLb, tlb, _, hlb = self._hand_state(pb, "Left")
            hl = (1 - al) * hla + al * hlb
            if np.linalg.norm(hl) < 1e-3:
                hl = np.array([-1.0, -1.0, 0.0])
            lt = self._slerp(tla, tlb, al) if self.weapon in ("dual_dagger", "dual_pistol") else None
            mid["L"] = reach(tuple((1 - al) * GLa + al * GLb), hint=hl, t=lt, frame="world")
        return mid

    def _arcs(self, keys, resolved, ang_tol=30.0, pos_tol=0.45, depth=3):
        out = []

        def inv_ease(al, st, di):
            lo, hi = 0.0, 1.0
            for _ in range(30):
                m = (lo + hi) / 2
                if _ease(m, st, di) < al:
                    lo = m
                else:
                    hi = m
            return (lo + hi) / 2

        def rec(ia, ib, pa, pb, a0, a1, lvl, emit):
            am = (a0 + a1) / 2
            mid_i = self._mid_intent(ia, ib, pa, pb, (am - a0) / (a1 - a0))
            pm, _ = resolve(mid_i, self.mask, self.feet)
            test = {j: v for j, v in pm.items() if j not in ARMS}
            for j in ARMS:
                rb_ = unwrap(pb[j]["r"], pa[j]["r"])
                test[j] = {"r": [(x + y) / 2 for x, y in zip(pa[j]["r"], rb_)]}
            Gm, tm_, _, _ = self._hand_state(pm, "Right")
            Gt, tt, _, _ = self._hand_state(test, "Right")
            bad = (math.degrees(math.acos(max(-1.0, min(1.0, float(np.dot(tm_, tt)))))) > ang_tol
                   or float(np.linalg.norm(Gm - Gt)) > pos_tol)
            if self.weapon in ("dual_dagger", "dual_pistol"):
                GLm, tlm, _, _ = self._hand_state(pm, "Left")
                GLt, tlt, _, _ = self._hand_state(test, "Left")
                bad = bad or math.degrees(math.acos(max(-1.0, min(1.0, float(np.dot(tlm, tlt)))))) > ang_tol
            if not bad or lvl >= depth:
                return
            # keep the original intents for recursion (mid intent carries world-frame specs)
            rec(ia, mid_i, pa, pm, a0, am, lvl + 1, emit)
            emit(am, pm)
            rec(mid_i, ib, pm, pb, am, a1, lvl + 1, emit)

        for i in range(len(keys) - 1):
            ka, kb = keys[i], keys[i + 1]
            if kb["pose"].get("heading") or ka["pose"].get("heading") or ka["ease"] == "const":
                continue
            lag_a = ka["lag"] if 0 < i < len(keys) - 1 else 0.0
            lag_b = kb["lag"] if i + 1 < len(keys) - 1 else 0.0
            t0, t1 = ka["t"] + lag_a, kb["t"] + lag_b
            st, di = EASE[ka["ease"]]

            def emit(al, pose, t0=t0, t1=t1, st=st, di=di):
                out.append((t0 + (t1 - t0) * inv_ease(al, st, di), {j: pose[j] for j in ARMS}, "lin"))

            rec(ka["pose"], kb["pose"], resolved[i], resolved[i + 1], 0.0, 1.0, 0, emit)
        return out

    # build --------------------------------------------------------------------------------------------
    def build(self):
        keys = sorted(self.keys, key=lambda k: k["t"])
        L = self.length
        resolved = []
        worst = 0.0
        for k in keys:
            pose, err = resolve(k["pose"], self.mask, self.feet)
            worst = max(worst, err)
            resolved.append(pose)
        self.ik_err = worst
        # leg mid-keys: every full-body segment gets IK legs at its eased midpoint so planted feet stay planted
        # while the root moves; a foot that moves > 0.3 studs is lifted there (a step) + Footstep marker.
        extra = []
        if self.mask == "full":
            for i in range(len(keys) - 1):
                a, b = keys[i], keys[i + 1]
                if b["t"] - a["t"] < 0.06:
                    continue
                if "legs" in a["pose"] or "legs" in b["pose"] or a["pose"].get("spin_feet") or b["pose"].get("spin_feet"):
                    continue
                fa = a["pose"].get("feet", self.feet)
                fb = b["pose"].get("feet", self.feet)
                fa, fb = (ST[fa] if isinstance(fa, str) else fa), (ST[fb] if isinstance(fb, str) else fb)
                moved = [np.hypot(p[0] - q[0], p[1] - q[1]) > 0.3 and p[3] < 0.05 and q[3] < 0.05 for p, q in zip(fa, fb)]
                st, di = EASE[a["ease"]]
                al = 0.0 if st == "Constant" else _ease(0.5, st, di)
                ra = (list(a["pose"].get("root", (0, 0, 0, 0))) + [0] * 4)[:4]
                rb = (list(b["pose"].get("root", (0, 0, 0, 0))) + [0] * 4)[:4]
                if not any(moved) and (max(abs(x - y) for x, y in zip(ra, rb)) < 1e-6 or b["t"] - a["t"] < 0.25
                                       or a["ease"] not in ("io", "lin")):
                    continue
                mid = P(b["pose"])
                mid["root"] = tuple(x + (y - x) * al for x, y in zip(ra, rb))
                mid["feet"] = tuple(
                    tuple(p[k] + (q[k] - p[k]) * (0.5 if mv else al) for k in range(3)) + (0.55 if mv else p[3] + (q[3] - p[3]) * al,)
                    for p, q, mv in zip(fa, fb, moved))
                pose, _ = resolve(mid, self.mask, self.feet)
                extra.append((a["t"] + (b["t"] - a["t"]) * 0.5, {j: pose[j] for j in LEGS}, a["ease"]))
                if any(moved):
                    self.mark(b["t"], "Footstep")
        # weapon-arc subdivision: if the held weapon turns > 100 deg between two keys, insert an arms-only mid key
        # (grip lerped, weapon direction slerped along the short arc) so the swing goes the intended way
        arc_keys = []
        if self.weapon not in ("none", "fist", "bow", "lantern", "tome"):
            arc_keys = self._arcs(keys, resolved)
        # emit keys (arms shifted by lag for overlapping action)
        out = {}   # t -> (ease, pose)

        def put(t, ease, joints):
            t = round(min(L, max(0.0, t)), 3)
            e = out.setdefault(t, [ease, {}])
            e[1].update(joints)

        for i, (k, pose) in enumerate(zip(keys, resolved)):
            lag = k["lag"] if 0 < i < len(keys) - 1 else 0.0
            if lag:
                nxt = keys[i + 1]["t"]
                lag = min(lag, max(0.0, nxt - k["t"] - 0.02))
            body = {j: v for j, v in pose.items() if j not in ARMS}
            arms = {j: v for j, v in pose.items() if j in ARMS}
            put(k["t"], k["ease"], body)
            put(k["t"] + lag, k["ease"], arms)
        for tm, legs, ease in extra:
            put(tm, ease, legs)
        for tm, arms, ease in arc_keys:
            put(tm, ease, arms)
        # unwrap Euler per joint over time
        prev = {}
        frames = []
        for t in sorted(out):
            ease, joints = out[t]
            pj = {}
            for j in ALL:
                if j not in joints:
                    continue
                v = joints[j]
                r = unwrap([float(x) for x in v["r"]], prev.get(j))
                prev[j] = r
                e = {"r": [round(x, 1) + 0.0 for x in r]}
                if "p" in v and any(abs(x) > 1e-6 for x in v["p"]):
                    e["p"] = [round(x, 3) + 0.0 for x in v["p"]]
                pj[j] = e
            fk_ = {"t": t}
            st, di = EASE[ease]
            fk_["ease"] = st
            if di:
                fk_["dir"] = di
            fk_["pose"] = pj
            frames.append(fk_)
        # any joint turning > 150 deg between two keys gets a midpoint key (Euler midpoint = the preview's path),
        # so Roblox's shortest-arc slerp follows the same path as the preview
        for _ in range(2):
            ins = {}
            last = {}
            for f in frames:
                for j, v in f["pose"].items():
                    if j in last:
                        f0 = last[j]
                        r0 = f0["pose"][j]["r"]
                        if max(abs(x - y) for x, y in zip(r0, v["r"])) > 150:
                            tm = round((f0["t"] + f["t"]) / 2, 3)
                            e = ins.setdefault(tm, {"t": tm, "ease": f0["ease"], **({"dir": f0["dir"]} if "dir" in f0 else {}),
                                                    "pose": {}})
                            e["pose"][j] = {"r": [round((x + y) / 2, 1) for x, y in zip(r0, v["r"])]}
                    last[j] = f
            if not ins:
                break
            merged = {f["t"]: f for f in frames}
            for tm, f in ins.items():
                if tm in merged:
                    merged[tm]["pose"].update(f["pose"])
                else:
                    merged[tm] = f
            frames = [merged[t] for t in sorted(merged)]
        if self.loop:   # last key = first key (same CFrames); angles unwrapped so spins stay continuous
            prevj = {}
            for f in frames[:-1]:
                for j, v in f["pose"].items():
                    prevj[j] = v["r"]
            last = json.loads(json.dumps(frames[0]["pose"]))
            for j, v in last.items():
                if j in prevj:
                    v["r"] = [round(x + 360 * round((p - x) / 360), 1) + 0.0 for x, p in zip(v["r"], prevj[j])]
            frames[-1]["pose"] = last
            frames[-1]["t"] = round(L, 3)
        notes = self.desc
        if self.vfx:
            notes += " VFX: " + self.vfx
        if self.sfx:
            notes += " SFX: " + self.sfx
        if self.cam:
            notes += " Camera: " + self.cam
        return {"name": self.name, "length": round(L, 3), "loop": self.loop, "priority": self.priority,
                "mask": self.mask, "weapon": self.weapon, "style": self.style,
                "markers": sorted(self.markers, key=lambda m: (m["t"], m["name"])), "keys": frames,
                "notes": notes.strip()}


# ------------------------------------------------------------------------------------------------ validation
PAIRS = [("HitStart", "HitEnd"), ("IFrameStart", "IFrameEnd"), ("ParryStart", "ParryEnd")]


def phases(d):
    """windup / active / recovery from the markers."""
    ms = d["markers"]
    starts = [m["t"] for m in ms if m["name"] in ("HitStart", "Release", "ParryStart", "IFrameStart")]
    ends = [m["t"] for m in ms if m["name"] in ("HitEnd", "Release", "ParryEnd", "IFrameEnd")]
    if not starts:
        return None
    a, b = min(starts), max(ends + starts)
    return round(a, 3), round(b - a, 3), round(d["length"] - b, 3)


def telegraph(d):
    ms = [m["t"] for m in d["markers"] if m["name"] in ("HitStart", "Release")]
    if not ms:
        ms = [m["t"] for m in d["markers"] if m["name"] in ("ParryStart", "IFrameStart")]
    return min(ms) if ms else None


GR, GL = (1.5, -1.2, 0), (-1.5, -1.2, 0)


def _along(g, z, y=0.0):
    return (g[0], g[1] + y, g[2] + z)


WEAPON_PTS = {   # points on each prop (hand-local, from preview_anim.py PROPS) checked against the floor
    "sword": [("RightHand", _along(GR, -3.8))],
    "katana": [("RightHand", _along(GR, -3.7)), ("RightHand", _along(GR, 0.8))],
    "greatsword": [("RightHand", _along(GR, -6.0)), ("RightHand", _along(GR, 1.0))],
    "axe": [("RightHand", _along(GR, -4.4)), ("RightHand", _along(GR, 0.6)), ("RightHand", _along(GR, -4.0, 1.2)),
            ("RightHand", _along(GR, -4.5, -0.2))],
    "hammer": [("RightHand", _along(GR, -5.0, 0.45)), ("RightHand", _along(GR, -5.0, -0.45)),
               ("RightHand", _along(GR, 0.6))],
    "dagger": [("RightHand", _along(GR, -1.6))],
    "dual_dagger": [("RightHand", _along(GR, -1.6)), ("LeftHand", _along(GL, -1.6))],
    "spear": [("RightHand", _along(GR, -6.85)), ("RightHand", _along(GR, 2.5))],
    "scythe": [("RightHand", _along(GR, -5.0)), ("RightHand", _along(GR, 1.2)), ("RightHand", _along(GR, -5.0, -2.6))],
    "staff": [("RightHand", _along(GR, -5.0)), ("RightHand", _along(GR, 2.0))],
    "crossbow": [("RightHand", _along(GR, -2.4))],
    "musket": [("RightHand", _along(GR, -3.8, 0.2)), ("RightHand", _along(GR, 1.0, 0.2))],
    "bow": [("LeftHand", _along(GL, 0, 2.2)), ("LeftHand", _along(GL, 0, -2.2))],
    "sword_shield": [("RightHand", _along(GR, -3.8))] + [("LeftLowerArm", (-2.05, -0.55 + sy * 1.15, sz * 0.95))
                                                         for sy in (-1, 1) for sz in (-1, 1)],
}
FOOT_PTS = [(s + "Foot", (x * sgn, -3.0, z)) for s, sgn in (("Right", 1), ("Left", -1)) for x in (0.05, 0.95)
            for z in (0.45, -0.75)]


def _ease(a, style, direc):    # same stand-in curves as preview_anim.py
    a = max(0.0, min(1.0, a))
    if style == "Constant":
        return 0.0
    if style == "Linear" or not style:
        return a
    f = lambda x: x ** 3
    if direc == "In":
        return f(a)
    if direc == "Out" or not direc:
        return 1 - f(1 - a)
    return f(2 * a) / 2 if a < 0.5 else 1 - f(2 * (1 - a)) / 2


def sample_pose(d, t):
    tr = {}
    for k in d["keys"]:
        for j, v in k["pose"].items():
            tr.setdefault(j, []).append((k["t"], v.get("r", [0, 0, 0]), v.get("p", [0, 0, 0]), k.get("ease"),
                                         k.get("dir")))
    pose = {}
    for j, trk in tr.items():
        if t <= trk[0][0]:
            r, p = trk[0][1], trk[0][2]
        elif t >= trk[-1][0]:
            r, p = trk[-1][1], trk[-1][2]
        else:
            for (t0, r0, p0, e, di), (t1, r1, p1, _, _) in zip(trk, trk[1:]):
                if t0 <= t <= t1:
                    a = _ease((t - t0) / max(t1 - t0, 1e-6), e, di)
                    r = [x + (y - x) * a for x, y in zip(r0, r1)]
                    p = [x + (y - x) * a for x, y in zip(p0, p1)]
                    break
        pose[j] = {"r": r, "p": p}
    return pose


def floor_check(d, fps=30):
    """Lowest weapon point / foot corner over the sampled animation (floor = -3.0)."""
    worst_w, worst_f = (0.0, None), (0.0, None)
    n = max(2, int(d["length"] * fps) + 1)
    for i in range(n):
        t = d["length"] * i / (n - 1)
        W = fk(sample_pose(d, t))
        for j, pt in WEAPON_PTS.get(d["weapon"], []):
            y = wpos(W, j, pt)[1]
            if y + 3.0 < worst_w[0]:
                worst_w = (y + 3.0, round(t, 2))
        if d["mask"] == "full":
            for j, pt in FOOT_PTS:
                y = wpos(W, j, (pt[0], pt[1], pt[2]))[1]
                if y + 3.0 < worst_f[0]:
                    worst_f = (y + 3.0, round(t, 2))
    return worst_w, worst_f


def validate(anim, d):
    errs = []
    L = d["length"]
    for k in d["keys"]:
        if not (0 <= k["t"] <= L + 1e-6):
            errs.append(f"key t {k['t']} outside [0,{L}]")
        for j in k["pose"]:
            if j not in J:
                errs.append(f"unknown joint {j}")
            if d["mask"] == "upper" and j not in UPPER:
                errs.append(f"upper mask keys {j}")
            if j != "LowerTorso" and "p" in k["pose"][j]:
                errs.append(f"p on {j}")
        lt = k["pose"].get("LowerTorso", {}).get("p")
        if lt and (abs(lt[0]) > 1e-6 or abs(lt[2]) > 1e-6 or abs(lt[1]) > 2):
            errs.append(f"root travel {lt}")
    if d["keys"][0]["t"] != 0 or abs(d["keys"][-1]["t"] - L) > 1e-6:
        errs.append("first key must be t=0 and last key t=length")
    if d["loop"]:
        k0, k1 = d["keys"][0]["pose"], d["keys"][-1]["pose"]
        if set(k0) != set(k1) or any(np.abs(rot(k0[j]["r"]) - rot(k1[j]["r"])).max() > 1e-3 or
                                     k0[j].get("p") != k1[j].get("p") for j in k0):
            errs.append("loop: last key != first key")
    names = [m["name"] for m in d["markers"]]
    for m in d["markers"]:
        if not (0 <= m["t"] <= L + 1e-6):
            errs.append(f"marker {m} outside length")
    for a, b in PAIRS:
        sa = sorted(m["t"] for m in d["markers"] if m["name"] == a)
        sb = sorted(m["t"] for m in d["markers"] if m["name"] == b)
        if len(sa) != len(sb) or any(x > y for x, y in zip(sa, sb)):
            errs.append(f"unpaired {a}/{b}: {sa} {sb}")
    band = TIERS[anim.tier]
    if band and not d["loop"]:
        tg = telegraph(d)
        if anim.tier == "defense":
            w = [m["t"] for m in d["markers"] if m["name"] in ("ParryStart", "IFrameStart", "Release")]
            tg = min(w) if w else tg
        if tg is None:
            errs.append("no HitStart/Release/Parry/IFrame marker")
        elif not (band[0] - 1e-6 <= tg <= band[1] + 1e-6):
            errs.append(f"telegraph {tg:.3f}s outside {anim.tier} band {band}")
    (ww, wt), (fw, ft) = floor_check(d)
    if d["mask"] == "full" and ww < -anim.embed:
        errs.append(f"weapon {-ww:.2f} studs under the floor at {wt}s")
    if fw < -0.45:
        errs.append(f"foot {-fw:.2f} studs under the floor at {ft}s")
    if getattr(anim, "ik_err", 0) > 0.15:
        errs.append(f"leg IK error {anim.ik_err:.2f} studs (foot cannot reach)")
    # biggest per-joint jump between consecutive keys (Roblox slerps; previews lerp Euler)
    last = {}
    for k in d["keys"]:
        for j, v in k["pose"].items():
            if j in last:
                jump = max(abs(x - y) for x, y in zip(v["r"], last[j][1]))
                if jump > 170:
                    errs.append(f"{j} rotates {jump:.0f} deg between {last[j][0]} and {k['t']} (ambiguous slerp)")
            last[j] = (k["t"], v["r"])
    return errs


# ------------------------------------------------------------------------------------------------ class registry
class ClassDef:
    def __init__(self, name, weapons, style_text, rhythm, silhouettes, palette):
        self.name, self.weapons, self.style_text = name, weapons, style_text
        self.rhythm, self.silhouettes, self.palette = rhythm, silhouettes, palette
        self.anims = []
        self.skipped = []   # (node, reason)

    def add(self, anim):
        self.anims.append(anim)
        return anim

    def skip(self, node, reason):
        self.skipped.append((node, reason))


def write_class(cd, verbose=True):
    folder = os.path.join(DATA_DIR, cd.name)
    os.makedirs(folder, exist_ok=True)
    keep = set()
    problems = 0
    results = []
    for a in cd.anims:
        d = a.build()
        errs = validate(a, d)
        path = os.path.join(folder, a.name + ".json")
        with open(path, "w") as fh:
            fh.write(dumps(d))
        keep.add(a.name + ".json")
        results.append((a, d))
        if errs:
            problems += 1
            print(f"  [WARN] {a.name}: " + "; ".join(errs))
    for f in os.listdir(folder):   # remove stale files from earlier runs of this generator
        if f.endswith(".json") and f not in keep:
            os.remove(os.path.join(folder, f))
    if verbose:
        print(f"[{cd.name}] wrote {len(results)} animations, {problems} with warnings")
    return results


def dumps(d):
    """Compact but readable JSON: one key per line."""
    head = {k: d[k] for k in ("name", "length", "loop", "priority", "mask", "weapon", "style")}
    s = "{\n" + "\n".join(f'  {json.dumps(k)}: {json.dumps(v)},' for k, v in head.items())
    s += '\n  "markers": ' + json.dumps(d["markers"]) + ",\n"
    s += '  "keys": [\n' + ",\n".join("    " + json.dumps(k, separators=(", ", ": ")) for k in d["keys"]) + "\n  ],\n"
    s += '  "notes": ' + json.dumps(d["notes"]) + "\n}\n"
    return s


# ------------------------------------------------------------------------------------------------ move families
def idle_loop(C, name, weapon, base, inhale, length=2.4, desc="", vfx="", sfx="breathing only"):
    """Class style idle: upper-mask breathing loop base -> inhale -> base."""
    a = C.add(Anim(C.name, name, length, weapon, "idle", mask="upper", loop=True, priority="Idle", desc=desc,
                   vfx=vfx or "none", sfx=sfx, cam="none", skill="Class stance"))
    a.key(0.0, base).key(length / 2, P(base, **inhale)).key(length, base)
    return a


def flurry(a, t0, dt, poses, hit_frac=(0.25, 0.75), ease=("in", "out"), lag=0.0, release=False):
    """Cycle `poses` every dt from t0 (each pose is a strike end-point); marks a hit inside each interval.
    Returns the time of the last pose."""
    t = t0
    for i, p in enumerate(poses):
        a.key(t, p, ease[i % len(ease)], lag=lag)
        if i:
            a.hit(t - dt + dt * hit_frac[0], t - dt + dt * hit_frac[1])
            if release:
                a.release(t - dt * 0.5)
        t += dt
    return t - dt


def spin(a, t0, t1, base, start_yaw=0.0, turns=1.0, step=90.0, ease="lin", lag=0.0, **over):
    """Whole-body spin from t0 to t1 in <=90 deg root-yaw steps (Roblox slerp and the preview agree).
    Negative turns spin clockwise (to the right). The feet pivot with the body."""
    n = max(1, int(round(abs(turns) * 360 / step)))
    sgn = 1 if turns > 0 else -1
    for i in range(n + 1):
        t = t0 + (t1 - t0) * i / n
        r = list(base.get("root", (0, 0, 0, 0))) + [0, 0, 0, 0]
        r[2] = start_yaw + sgn * step * i
        a.key(t, P(base, root=tuple(r[:4]), spin_feet=True, heading=True, **over), ease, lag=lag)
    return start_yaw + sgn * step * n
