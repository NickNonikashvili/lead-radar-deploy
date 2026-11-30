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
        v = np.array(s, float)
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


def raw(upper=(0, 0, 0), lower=(0, 0, 0), hand=(0, 0, 0)):
    return {"raw": (upper, lower, hand)}


def stance(r=(0.55, -0.15, -5, 0), l=(-0.55, 0.15, 8, 0)):
    return (tuple(r) + (0,) * (4 - len(r)), tuple(l) + (0,) * (4 - len(l)))


ST = {   # named foot placements: (x, z, yaw, lift) per foot -- z < 0 is forward
    "square": stance((0.55, -0.1, -5), (-0.55, 0.1, 5)),
    "fwd": stance((0.6, -0.75, -10), (-0.6, 0.65, 25)),       # right foot forward fighting stance
    "lfwd": stance((0.6, 0.65, -25), (-0.6, -0.75, 10)),      # left foot forward (shield / bow side)
    "wide": stance((1.15, 0.0, -25), (-1.15, 0.0, 25)),       # horse stance
    "lunge": stance((0.6, -1.45, -5), (-0.6, 1.15, 30)),
    "llunge": stance((0.6, 1.15, -30), (-0.6, -1.45, 5)),
    "side": stance((0.75, 0.45, -70), (-0.75, -0.45, -60)),   # body turned right, left shoulder to the target
    "narrow": stance((0.35, 0.0, -3), (-0.35, 0.0, 3)),
    "kneel": stance((0.6, -0.9, -5), (-0.6, 0.85, 10)),       # with a deep root drop -> left knee near the floor
}


def P(base=None, **kw):
    """A pose-intent dict; P(base, R=...) copies base and overrides."""
    d = dict(base) if base else {}
    d.update(kw)
    return d


def _arm_local(spec, side, Rt):
    """-> (upper, lower, hand) local Euler for an arm spec, given the UpperTorso world rotation Rt."""
    if "raw" in spec:
        return [list(x) for x in spec["raw"]]
    d = V(spec["d"])
    f = V(spec["f"])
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
    if spec.get("t") is not None:
        t = V(spec["t"])
        tl = Rl.T @ t
        if spec.get("u") is not None:
            H = frame(tl, Rl.T @ V(spec["u"]))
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
    return [euler(Ru), [e, 0, 0], euler(H)]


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
        Rh = Rt.T @ (ry(ly) @ rx(lp))
        out["Head"] = {"r": euler(Rh)}
    for side in ("Right", "Left"):
        spec = intent.get(side[0])
        if spec is None:
            spec = raw((0, 0, 0), (0, 0, 0), (0, 0, 0))
        u, l, h = _arm_local(spec, side, Rt)
        out[side + "UpperArm"], out[side + "LowerArm"], out[side + "Hand"] = {"r": u}, {"r": l}, {"r": h}
    err = 0.0
    if mask == "full":
        if "legs" in intent:
            for j, r in intent["legs"].items():
                out[j] = {"r": list(r)}
        else:
            feet = intent.get("feet", default_feet)
            if isinstance(feet, str):
                feet = ST[feet]
            W0 = joint_world(np.eye(4), "LowerTorso", (pitch, yaw, roll), (0, drop, 0))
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
                 priority="Action", feet="fwd", desc="", vfx="", sfx="", cam="", skill=""):
        assert weapon in WEAPONS, weapon
        assert style in STYLES, style
        assert tier in TIERS, tier
        self.cls, self.name, self.length, self.weapon, self.tier = cls, name, float(length), weapon, tier
        self.mask, self.style, self.loop, self.priority, self.feet = mask, style, loop, priority, feet
        self.desc, self.vfx, self.sfx, self.cam, self.skill = desc, vfx, sfx, cam, skill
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
        # automatic stepping: a planted foot that moves > 0.3 studs between keys gets a lifted mid-step
        extra = []
        if self.mask == "full":
            for i in range(len(keys) - 1):
                a, b = keys[i], keys[i + 1]
                if "legs" in a["pose"] or "legs" in b["pose"] or a["pose"].get("spin_feet") or b["pose"].get("spin_feet"):
                    continue
                fa = a["pose"].get("feet", self.feet)
                fb = b["pose"].get("feet", self.feet)
                fa, fb = (ST[fa] if isinstance(fa, str) else fa), (ST[fb] if isinstance(fb, str) else fb)
                moved = [np.hypot(p[0] - q[0], p[1] - q[1]) > 0.3 and p[3] < 0.05 and q[3] < 0.05 for p, q in zip(fa, fb)]
                if not any(moved):
                    continue
                tm = a["t"] + (b["t"] - a["t"]) * 0.5
                mid = P(b["pose"])
                for fld in ("root", "chest"):
                    va = list(a["pose"].get(fld, (0, 0, 0, 0)))
                    vb = list(b["pose"].get(fld, (0, 0, 0, 0)))
                    n = max(len(va), len(vb))
                    va, vb = va + [0] * (n - len(va)), vb + [0] * (n - len(vb))
                    mid[fld] = tuple((x + y) / 2 for x, y in zip(va, vb))
                mid["feet"] = tuple(
                    ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, (p[2] + q[2]) / 2, 0.55 if mv else 0)
                    for p, q, mv in zip(fa, fb, moved))
                pose, _ = resolve(mid, self.mask, self.feet)
                extra.append((tm, {j: pose[j] for j in LEGS}, a["ease"]))
                self.mark(b["t"], "Footstep")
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
        if self.loop:   # last key identical to first
            frames[-1]["pose"] = json.loads(json.dumps(frames[0]["pose"]))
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
    if d["loop"] and d["keys"][0]["pose"] != d["keys"][-1]["pose"]:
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
        if tg is None:
            errs.append("no HitStart/Release/Parry/IFrame marker")
        elif not (band[0] - 1e-6 <= tg <= band[1] + 1e-6):
            errs.append(f"telegraph {tg:.3f}s outside {anim.tier} band {band}")
    if getattr(anim, "ik_err", 0) > 0.06:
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
