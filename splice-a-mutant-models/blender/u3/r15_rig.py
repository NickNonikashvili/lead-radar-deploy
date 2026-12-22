"""
R15 dummy rig, forward and inverse kinematics, and a key sampler for the Update 3 player animations.

Everything is in Roblox space: X = the character's right, Y = up, Z = back (the character faces -Z).
The HumanoidRootPart sits at (0, 3, 0) (HipHeight 2), feet on Y = 0.

A pose is a dict  joint name -> (R 3x3, t 3)  = Motor6D.Transform, so
    Part1.CFrame = Part0.CFrame * C0 * Transform * C1:Inverse()
Every C0 and C1 of this rig has no rotation (like the R15 block dummy), so a Transform rotation is a rotation
about the joint in the parent part's axes. Only the Root joint (LowerTorso) ever gets a translation.

Rotation helpers use degrees. E(pitch, yaw, roll) = Ry(yaw) Rx(pitch) Rz(roll).
    +pitch swings a hanging limb forward, +yaw turns left (seen from above), +roll swings a hanging limb to +X.
"""
import math

import numpy as np

# ------------------------------------------------------------------ rig (R15 block dummy, rounded)
# name: (centre, size)
PARTS = {
    "HumanoidRootPart": ((0, 3.0, 0), (2, 2, 1)),
    "LowerTorso": ((0, 2.2, 0), (2, 0.4, 1)),
    "UpperTorso": ((0, 3.2, 0), (2, 1.6, 1)),
    "Head": ((0, 4.6, 0), (1.2, 1.2, 1.2)),
}
for s, side in ((1, "Right"), (-1, "Left")):
    PARTS[side + "UpperArm"] = ((1.5 * s, 3.369, 0), (1, 1.169, 1))
    PARTS[side + "LowerArm"] = ((1.5 * s, 2.776, 0), (1, 1.052, 1))
    PARTS[side + "Hand"] = ((1.5 * s, 2.15, 0), (1, 0.3, 1))
    PARTS[side + "UpperLeg"] = ((0.5 * s, 1.55, 0), (1, 1.217, 1))
    PARTS[side + "LowerLeg"] = ((0.5 * s, 0.78, 0), (1, 1.193, 1))
    PARTS[side + "Foot"] = ((0.5 * s, 0.15, 0), (1, 0.3, 1))

# (joint, Part0, Part1, pivot in rest space), parents before children
JOINTS = [
    ("Root", "HumanoidRootPart", "LowerTorso", (0, 2.0, 0)),
    ("Waist", "LowerTorso", "UpperTorso", (0, 2.4, 0)),
    ("Neck", "UpperTorso", "Head", (0, 4.0, 0)),
]
for s, side in ((1, "Right"), (-1, "Left")):
    JOINTS += [
        (side + "Shoulder", "UpperTorso", side + "UpperArm", (1.0 * s, 3.763, 0)),
        (side + "Elbow", side + "UpperArm", side + "LowerArm", (1.5 * s, 3.035, 0)),
        (side + "Wrist", side + "LowerArm", side + "Hand", (1.5 * s, 2.275, 0)),
        (side + "Hip", "LowerTorso", side + "UpperLeg", (0.5 * s, 2.0, 0)),
        (side + "Knee", side + "UpperLeg", side + "LowerLeg", (0.5 * s, 1.15, 0)),
        (side + "Ankle", side + "LowerLeg", side + "Foot", (0.5 * s, 0.3, 0)),
    ]
JOINT = {j[0]: j for j in JOINTS}
PART_JOINT = {j[2]: j[0] for j in JOINTS}          # Part1 -> joint
UPPER_JOINTS = ["Waist", "Neck"] + [s + p for s in ("Right", "Left") for p in ("Shoulder", "Elbow", "Wrist")]
LOWER_JOINTS = ["Root"] + [s + p for s in ("Right", "Left") for p in ("Hip", "Knee", "Ankle")]


def c0(j):
    _, p0, _, piv = JOINT[j]
    return np.array(piv, float) - np.array(PARTS[p0][0], float)


def c1(j):
    _, _, p1, piv = JOINT[j]
    return np.array(piv, float) - np.array(PARTS[p1][0], float)


# arm: shoulder pivot -> elbow pivot (a), elbow -> wrist (b), wrist -> grip point in the hand (H)
ARM_A = {1: np.array([0.5, -0.728, 0.0]), -1: np.array([-0.5, -0.728, 0.0])}
ARM_L = 0.76
HAND_GRIP = np.array([0.0, -0.175, 0.0])     # hand centre is 0.125 below the wrist; the fist grips 0.05 lower
LEG_A = np.array([0.0, -0.85, 0.0])
LEG_L = 0.85
REST_ANKLE = {1: np.array([0.5, 0.3, 0.0]), -1: np.array([-0.5, 0.3, 0.0])}

# weapon grips in RightHand space (see PLAYER_ANIMATIONS.md): sword blade along hand -Z (out of the thumb side),
# pistol barrel along hand -Y (along the forearm), pistol top toward hand -Z
SWORD_GRIP_POS = np.array([0.0, -0.05, 0.0])
PISTOL_GRIP_POS = np.array([0.0, -0.1, 0.0])


# ------------------------------------------------------------------ rotation maths
def Rx(d):
    a = math.radians(d)
    c, s = math.cos(a), math.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]], float)


def Ry(d):
    a = math.radians(d)
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]], float)


def Rz(d):
    a = math.radians(d)
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], float)


def E(p=0.0, y=0.0, r=0.0):
    return Ry(y) @ Rx(p) @ Rz(r)


I3 = np.eye(3)
Z3 = np.zeros(3)


def unit(v):
    v = np.asarray(v, float)
    n = np.linalg.norm(v)
    return v / n if n > 1e-9 else v


def axis_angle(axis, deg):
    k = unit(axis)
    a = math.radians(deg)
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K


def rot_angle(R):
    return math.degrees(math.acos(max(-1.0, min(1.0, (np.trace(R) - 1) / 2))))


def min_rot(a, b):
    a, b = unit(a), unit(b)
    v = np.cross(a, b)
    c = float(np.dot(a, b))
    if np.linalg.norm(v) < 1e-9:
        if c > 0:
            return np.eye(3)
        perp = unit(np.cross(a, [1, 0, 0] if abs(a[0]) < 0.9 else [0, 1, 0]))
        return axis_angle(perp, 180)
    return axis_angle(v, math.degrees(math.atan2(np.linalg.norm(v), c)))


def frame_from(negz, negy):
    """Rotation whose -Z axis is `negz` and whose -Y axis is as close to `negy` as possible."""
    z = -unit(negz)
    y = -np.asarray(negy, float)
    y = unit(y - np.dot(y, z) * z)
    x = np.cross(y, z)
    return np.column_stack([x, y, z])


def quat(R):
    m = R
    t = np.trace(m)
    if t > 0:
        s = math.sqrt(t + 1.0) * 2
        q = [0.25 * s, (m[2, 1] - m[1, 2]) / s, (m[0, 2] - m[2, 0]) / s, (m[1, 0] - m[0, 1]) / s]
    elif m[0, 0] > m[1, 1] and m[0, 0] > m[2, 2]:
        s = math.sqrt(1.0 + m[0, 0] - m[1, 1] - m[2, 2]) * 2
        q = [(m[2, 1] - m[1, 2]) / s, 0.25 * s, (m[0, 1] + m[1, 0]) / s, (m[0, 2] + m[2, 0]) / s]
    elif m[1, 1] > m[2, 2]:
        s = math.sqrt(1.0 + m[1, 1] - m[0, 0] - m[2, 2]) * 2
        q = [(m[0, 2] - m[2, 0]) / s, (m[0, 1] + m[1, 0]) / s, 0.25 * s, (m[1, 2] + m[2, 1]) / s]
    else:
        s = math.sqrt(1.0 + m[2, 2] - m[0, 0] - m[1, 1]) * 2
        q = [(m[1, 0] - m[0, 1]) / s, (m[0, 2] + m[2, 0]) / s, (m[1, 2] + m[2, 1]) / s, 0.25 * s]
    q = np.array(q)
    return q / np.linalg.norm(q)


def mat(q):
    w, x, y, z = q
    return np.array([
        [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
        [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


def slerp_R(A, B, u):
    qa, qb = quat(A), quat(B)
    d = float(np.dot(qa, qb))
    if d < 0:
        qb, d = -qb, -d
    if d > 0.9995:
        q = qa + u * (qb - qa)
    else:
        th = math.acos(d)
        q = (math.sin((1 - u) * th) * qa + math.sin(u * th) * qb) / math.sin(th)
    return mat(q / np.linalg.norm(q))


# ------------------------------------------------------------------ forward kinematics
def fk(pose):
    """pose: joint -> (R, t). Returns part -> (R world, centre world)."""
    W = {"HumanoidRootPart": (np.eye(3), np.array(PARTS["HumanoidRootPart"][0], float))}
    for j, p0, p1, _ in JOINTS:
        R0, P0 = W[p0]
        RT, tT = pose.get(j, (I3, Z3))
        W[p1] = (R0 @ RT, P0 + R0 @ (c0(j) + tT - RT @ c1(j)))
    return W


def joint_world(W, j, pose=None):
    _, p0, _, _ = JOINT[j]
    R0, P0 = W[p0]
    t = pose[j][1] if pose and j in pose else Z3
    return P0 + R0 @ (c0(j) + t)


# ------------------------------------------------------------------ two-bone IK
def wrist_parts(Rw):
    """(bend, twist) in degrees: bend = how far the hand's Y axis leaves the forearm, twist = roll about it."""
    yh = Rw[:, 1]
    bend = math.degrees(math.acos(max(-1.0, min(1.0, yh[1]))))
    Rt = min_rot([0, 1, 0], yh).T @ Rw
    twist = math.degrees(math.atan2(Rt[0, 2], Rt[0, 0]))
    return bend, twist


def wrist_cost(Rw):
    bend, twist = wrist_parts(Rw)
    return (bend / 70.0) ** 2 + 0.1 * (twist / 90.0) ** 2 + (max(0.0, abs(twist) - 80.0) / 40.0) ** 2


def solve_limb(P, a, L, target, bend_sign, max_bend, pole, H=None, hand_off=None, R_prev=None,
               w_pole=1.0, w_wrist=1.0, w_cont=0.6, blade=None, edge=None, w_edge=0.35):
    """In the parent's local space. P: pivot, a: pivot -> middle joint at rest, L: middle -> end length
    (the lower bone points -Y at rest). Bends about the upper bone's X axis (sign +1: forward like an elbow,
    -1: back like a knee). With H (end orientation), `target` is the grip point and hand_off the end joint -> grip
    offset in the end part's space. With `blade` (sword), the hand's -Z is the blade and its roll about the blade
    is chosen to keep the wrist straight, nudged toward `edge`.
    Returns (R_upper, theta, R_end_relative, reach_error)."""
    b0 = np.array([0.0, -L, 0.0])
    pp0 = np.asarray(pole, float)
    if blade is not None:
        H = frame_from(blade, edge if edge is not None else (0, -1, 0))
    out = None
    for it in range(3 if blade is not None else 1):
        b = b0.copy()
        Lb = L
        if H is not None and hand_off is not None:
            W = target - H @ hand_off
        elif hand_off is not None:          # straight wrist: the grip offset lengthens the lower bone
            b = b0 + hand_off
            Lb = float(np.linalg.norm(b))
            W = target
        else:
            W = target
        u = W - P
        d = float(np.linalg.norm(u))
        ay = a[1]
        c = (d * d - a @ a - Lb * Lb) / (-2 * ay * Lb)
        c = max(math.cos(math.radians(max_bend)), min(1.0, c))
        th = bend_sign * math.degrees(math.acos(c))
        v = a + Rx(th) @ b
        R0 = min_rot(v, u)
        uh = unit(u)
        pp = unit(pp0 - np.dot(pp0, uh) * uh)

        def cost(phi, H=H):
            R = axis_angle(uh, phi) @ R0
            e = R @ a
            e = unit(e - np.dot(e, uh) * uh)
            cst = w_pole * (1 - float(np.dot(e, pp)))
            Rw = None
            Hc = H
            if blade is not None:
                F = R @ Rx(th)
                fdir = -F[:, 1]
                bl = unit(blade)
                fy = fdir - np.dot(fdir, bl) * bl
                ey = np.asarray(edge if edge is not None else fy, float)
                ey = ey - np.dot(ey, bl) * bl
                mix = unit(unit(fy) + w_edge * unit(ey)) if np.linalg.norm(fy) > 1e-6 else unit(ey)
                Hc = frame_from(bl, mix)
            if Hc is not None:
                Rw = (R @ Rx(th)).T @ Hc
                cst += w_wrist * wrist_cost(Rw)
            if R_prev is not None:
                cst += w_cont * rot_angle(R.T @ R_prev) / 180.0
            return cst, R, Rw, Hc

        costs = [(cost(float(phi))[0], float(phi)) for phi in range(0, 360, 4)]
        bc, bphi = min(costs)
        for k in np.arange(bphi - 4, bphi + 4.01, 0.5):
            cc = cost(float(k))[0]
            if cc < bc:
                bc, bphi = cc, float(k)
        _, R, Rw, Hc = cost(bphi)
        H = Hc
        out = (R, th, (Rw if Rw is not None else np.eye(3)), float(np.linalg.norm(R @ v - u)))
    return out


# ------------------------------------------------------------------ pose controls -> Transforms
def mirror_e(e, side):
    p, y, r = e
    return (p, y, r) if side > 0 else (p, -y, -r)


SIDES = ((1, "Right", "r"), (-1, "Left", "l"))


def hand_frame(spec, side):
    """Hand orientation (character space) from a key's arm spec, or None for a straight wrist."""
    if "blade" in spec:                       # sword: blade = hand -Z, edge = hand -Y
        return frame_from(spec["blade"], spec.get("edge", (0, -1, 0)))
    if "aim" in spec:                         # pistol: barrel = hand -Y, top of the gun = hand -Z
        aim = unit(spec["aim"])
        top = np.asarray(spec.get("top", (0, 1, 0)), float)
        return _aim_frame(aim, top)
    if "fingers" in spec:                     # open hand: fingers = hand -Y, palm normal given
        fing = unit(spec["fingers"])
        palm = np.asarray(spec.get("palm", (-side, 0, 0)), float)
        x = -side * palm                      # right palm faces -X of the hand, left palm faces +X
        x = unit(x - np.dot(x, fing) * fing)
        y = -fing
        z = np.cross(x, y)
        return np.column_stack([x, y, z])
    return None


def _aim_frame(aim, top):
    y = -aim
    z = -np.asarray(top, float)
    z = unit(z - np.dot(z, y) * y)
    x = np.cross(y, z)
    return np.column_stack([x, y, z])


def spine_e(e):
    """Spine angles: +pitch bends forward (the spine points up, so that is -X rotation), +yaw turns left,
    +roll leans to the right."""
    p, y, r = e
    return E(-p, y, -r)


def solve_key(ctl, prev=None):
    """ctl: dict of controls (see r15_anims.py). Returns pose (joint -> (R, t)) and notes."""
    pose = {}
    notes = []
    hip = ctl.get("hip", (0, 0, 0))
    hipr = ctl.get("hipr", (0, 0, 0))
    pose["Root"] = (spine_e(hipr), np.array(hip, float))
    pose["Waist"] = (spine_e(ctl.get("waist", (0, 0, 0))), Z3)
    pose["Neck"] = (spine_e(ctl.get("neck", (0, 0, 0))), Z3)
    W = fk(pose)
    Rlt, Plt = W["LowerTorso"]
    Rut, Put = W["UpperTorso"]
    # legs
    for s, side, k in SIDES:
        f = ctl.get(k + "f", None)
        if f is None:
            f = (*REST_ANKLE[s], 0.0, 0.0)
        x, y, z, yaw, pitch = (list(f) + [0, 0])[:5]
        Hf = E(pitch, yaw, 0)
        tgt = np.array([x, y, z], float)
        pole_w = Ry(yaw) @ np.array([0.12 * s, 0.0, -1.0])
        tl = Rlt.T @ (tgt - Plt)
        Hl = Rlt.T @ Hf
        polel = Rlt.T @ pole_w
        Rp = prev[side + "Hip"][0] if prev else None
        R, th, Ra, err = solve_limb(c0(side + "Hip"), LEG_A, LEG_L, tl, -1, 150, polel, H=None, R_prev=Rp,
                                    w_cont=0.3)
        Ra = (R @ Rx(th)).T @ Hl
        pose[side + "Hip"] = (R, Z3)
        pose[side + "Knee"] = (Rx(th), Z3)
        pose[side + "Ankle"] = (Ra, Z3)
        if err > 0.04:
            notes.append("%s leg short by %.2f" % (side, err))
    # arms (right first: a left hand can hold the right hand's weapon)
    for s, side, k in SIDES:
        solve_arm(pose, s, side, ctl.get(k + "a", {"fk": (0, 0, 4, 10)}), prev, notes)
    return pose, notes


def solve_arm(pose, s, side, spec, prev, notes):
    W = fk(pose)
    Rut, Put = W["UpperTorso"]
    if "fk" in spec:
        v = list(spec["fk"]) + [0] * 7
        p, y, r, el, wp, wy, wr = v[:7]
        pose[side + "Shoulder"] = (E(*mirror_e((p, y, r), s)), Z3)
        pose[side + "Elbow"] = (Rx(el), Z3)
        pose[side + "Wrist"] = (E(*mirror_e((wp, wy, wr), s)), Z3)
        return
    if "handle" in spec or "gun" in spec:     # left hand placed on the right hand's weapon
        Wn = fk(pose)
        Rh, ch = Wn["RightHand"]
        if "handle" in spec:
            g = ch + Rh @ SWORD_GRIP_POS
            spec = {"ik": tuple(g - (-Rh[:, 2]) * spec["handle"]), "blade": tuple(-Rh[:, 2]),
                    "edge": tuple(-Rh[:, 1]), "we": 0.15, "pole": spec.get("pole", (-0.6, -0.6, 0.6))}
        else:
            o = np.array(spec["gun"], float)
            g = ch + Rh @ (PISTOL_GRIP_POS + o)
            if spec.get("mag"):              # fist round the magazine: roll about it is free
                spec = {"ik": tuple(g), "blade": tuple(-Rh[:, 2]), "edge": tuple(-Rh[:, 1]), "we": 0.05,
                        "pole": spec.get("pole", (-0.5, -0.6, 0.6))}
            else:
                fing = Rh @ np.array(spec.get("gf", (0, -1, 0)), float)
                palm = Rh @ np.array(spec.get("gp", (0, 0, -1)), float)
                spec = {"ik": tuple(g), "fingers": tuple(fing), "palm": tuple(palm),
                        "pole": spec.get("pole", (-0.5, -0.6, 0.6))}
    H = None if "blade" in spec else (spec["H"] if "H" in spec else hand_frame(spec, s))
    tgt = np.array(spec["ik"], float)
    pole = np.array(spec.get("pole", (0.5 * s, -0.4, 0.8)), float)
    tl = Rut.T @ (tgt - Put)
    Hl = Rut.T @ H if H is not None else None
    polel = Rut.T @ pole
    Rp = prev[side + "Shoulder"][0] if prev else None
    bl = Rut.T @ np.array(spec["blade"], float) if "blade" in spec else None
    ed = Rut.T @ np.array(spec.get("edge", (0, -1, 0)), float) if "blade" in spec else None
    R, th, Rw, err = solve_limb(c0(side + "Shoulder"), ARM_A[s], ARM_L, tl, 1, 150, polel, H=Hl,
                                hand_off=HAND_GRIP, R_prev=Rp, w_wrist=spec.get("ww", 1.0), blade=bl, edge=ed,
                                w_edge=spec.get("we", 0.35))
    if Hl is None and "wrist" in spec:
        Rw = E(*mirror_e(spec["wrist"], s))
    pose[side + "Shoulder"] = (R, Z3)
    pose[side + "Elbow"] = (Rx(th), Z3)
    pose[side + "Wrist"] = (Rw, Z3)
    bend, twist = wrist_parts(Rw)
    if bend > 65 or abs(twist) > 110:
        notes.append("%s wrist bend %.0f twist %.0f" % (side, bend, twist))
    if err > 0.05:
        notes.append("%s arm short by %.2f" % (side, err))


# ------------------------------------------------------------------ easing and sampling
def ease(kind, u):
    u = max(0.0, min(1.0, u))
    if kind == "l":
        return u
    if kind == "i":          # accelerate into the key (strikes)
        return u * u * u
    if kind == "i2":
        return u * u
    if kind == "o":          # decelerate into the key (follow-through, settle)
        return 1 - (1 - u) ** 3
    if kind == "o2":
        return 1 - (1 - u) ** 2
    if kind == "h":          # hold, then jump
        return 0.0 if u < 1 else 1.0
    return u * u * (3 - 2 * u)   # "io"


def lerp(a, b, u):
    return tuple(float(x) + (float(y) - float(x)) * u for x, y in zip(a, b))


LOWER_KEYS = ("hip", "hipr", "rf", "lf")
EULER_KEYS = ("waist", "neck")


class Anim:
    """keys: list of (time, controls, ease-into-this-key). Controls inherit from the previous key."""

    def __init__(self, name, length, keys, loop=False, priority="Action2", upper=False, markers=None,
                 uses="", ability="", glow=None, fps=30, desc=""):
        self.name, self.length, self.loop = name, length, loop
        self.priority, self.upper, self.uses, self.ability = priority, upper, uses, ability
        self.markers = markers or []        # list of (name, time)
        self.glow = glow or []              # preview only: list of (time, where, colour, size)
        self.fps, self.desc = fps, desc
        full = []
        cur = {}
        for t, c, e in keys:
            cur = dict(cur)
            cur.update(c)
            full.append((float(t), cur, e))
        if loop and abs(full[-1][0] - length) > 1e-6:
            full.append((length, dict(full[0][1]), full[0][2] if len(full) > 1 else "io"))
        self.keys = full
        self._solved = None

    def solve(self):
        if self._solved is None:
            out = []
            prev = None
            for t, c, e in self.keys:
                pose, notes = solve_key(c, prev)
                out.append(pose)
                for n in notes:
                    print("  note %s @%.2f: %s" % (self.name, t, n))
                prev = pose
            self._solved = out
        return self._solved

    def seg(self, t):
        ks = self.keys
        if t <= ks[0][0]:
            return 0, 0, 0.0
        for i in range(len(ks) - 1):
            if ks[i][0] <= t <= ks[i + 1][0]:
                t0, t1 = ks[i][0], ks[i + 1][0]
                u = (t - t0) / (t1 - t0) if t1 > t0 else 1.0
                return i, i + 1, ease(ks[i + 1][2], u)
        n = len(ks) - 1
        return n, n, 0.0

    def pose_at(self, t, prev=None):
        solved = self.solve()
        i, j, u = self.seg(t)
        ci, cj = self.keys[i][1], self.keys[j][1]
        ctl = {}
        for k in LOWER_KEYS + EULER_KEYS:
            a, b = ci.get(k), cj.get(k)
            if a is None and b is None:
                continue
            if a is None:
                a = _default(k)
            if b is None:
                b = _default(k)
            ctl[k] = lerp(a, b, u)
        # legs and spine re-solved every sample (planted feet); arms slerped between solved keys
        p, _ = solve_key_lower(ctl, prev)
        for jn in [s + q for s in ("Right", "Left") for q in ("Shoulder", "Elbow", "Wrist")]:
            Ra, Rb = solved[i][jn][0], solved[j][jn][0]
            p[jn] = (slerp_R(Ra, Rb, u), Z3)
        la_i, la_j = ci.get("la", {}), cj.get("la", {})
        for kind in ("handle", "gun"):
            if kind in la_i and kind in la_j:
                spec = dict(la_j)
                if kind == "handle":
                    spec["handle"] = la_i["handle"] + (la_j["handle"] - la_i["handle"]) * u
                else:
                    spec["gun"] = lerp(la_i["gun"], la_j["gun"], u)
                solve_arm(p, -1, "Left", spec, prev, [])
        return p


def _default(k):
    if k in ("hip", "hipr", "waist", "neck"):
        return (0, 0, 0)
    s = 1 if k[0] == "r" else -1
    return (*REST_ANKLE[s], 0.0, 0.0)


def solve_key_lower(ctl, prev=None):
    c = dict(ctl)
    c["ra"] = {"fk": (0, 0, 0, 0)}
    c["la"] = {"fk": (0, 0, 0, 0)}
    return solve_key(c, prev)


def sample(anim, fps=None):
    """Frames at fps (default anim.fps): list of (time, pose)."""
    fps = fps or anim.fps
    n = max(1, int(round(anim.length * fps)))
    out = []
    prev = None
    for f in range(n + 1):
        t = min(anim.length, f / fps)
        p = anim.pose_at(t, prev)
        out.append((t, p))
        prev = p
    return out


def upper_only(pose):
    """The pose as an upper-body animation: the pelvis rotation is folded into the Waist so the chest keeps its
    direction relative to the root; Root and the legs are left out."""
    Rr = pose["Root"][0]
    out = {j: pose[j] for j in UPPER_JOINTS}
    out["Waist"] = (Rr @ pose["Waist"][0], Z3)
    return out
