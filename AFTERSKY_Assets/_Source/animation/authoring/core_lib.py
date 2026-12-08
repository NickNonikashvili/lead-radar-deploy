"""AFTERSKY core player-animation authoring library (locomotion, combat, weapon movesets).

Used by core_*.py authoring scripts. Writes JSON in the shared format (see ../FORMAT.md).

What it gives you:
  * FK that matches preview_anim.py / Roblox Motor6D maths exactly (Roblox space: X right, Y up, Z back).
  * Leg IK: plant feet on the floor at given (x, z) positions while LowerTorso drops / leans / turns.
  * Arm IK: put a hand's grip point at a world position, optionally pointing the held weapon in a direction
    (numeric least squares, regularised toward a seed pose so the arm stays natural).
  * Two-handed grips: the left hand is solved onto the weapon handle of the right hand.
  * Anim builder with overlapping action: LowerTorso/legs lead, UpperTorso leads a little, arms land on the
    authored time, the head lags and stabilises (auto counter-rotation unless the head is given explicitly).
  * Validation: key range, loop closure, masks, >170 degree slerp hazards, feet through the floor / floating,
    marker vocabulary and required markers.
"""
import json
import math
import os
import sys

import numpy as np

ROOT = os.environ.get("AK_OUT", "/workspace/lead-radar-deploy/AFTERSKY_Assets")
DATA = os.path.join(ROOT, "Animations", "Data")

# ----------------------------------------------------------------------------------------------- rig
# joint: (parent, pivot)  -- identical to preview_anim.py
RIG = {
    "LowerTorso": (None, (0, -0.8, 0)),
    "UpperTorso": ("LowerTorso", (0, -0.6, 0)),
    "Head": ("UpperTorso", (0, 1.0, 0)),
    "RightUpperArm": ("UpperTorso", (1.5, 0.75, 0)),
    "RightLowerArm": ("RightUpperArm", (1.5, -0.15, 0)),
    "RightHand": ("RightLowerArm", (1.5, -0.95, 0)),
    "LeftUpperArm": ("UpperTorso", (-1.5, 0.75, 0)),
    "LeftLowerArm": ("LeftUpperArm", (-1.5, -0.15, 0)),
    "LeftHand": ("LeftLowerArm", (-1.5, -0.95, 0)),
    "RightUpperLeg": ("LowerTorso", (0.5, -1.0, 0)),
    "RightLowerLeg": ("RightUpperLeg", (0.5, -2.0, 0)),
    "RightFoot": ("RightLowerLeg", (0.5, -2.75, 0)),
    "LeftUpperLeg": ("LowerTorso", (-0.5, -1.0, 0)),
    "LeftLowerLeg": ("LeftUpperLeg", (-0.5, -2.0, 0)),
    "LeftFoot": ("LeftLowerLeg", (-0.5, -2.75, 0)),
}
ORDER = list(RIG.keys())
UPPER_JOINTS = {"UpperTorso", "Head", "RightUpperArm", "RightLowerArm", "RightHand", "LeftUpperArm",
                "LeftLowerArm", "LeftHand"}
LOWER_JOINTS = set(ORDER) - UPPER_JOINTS
PIV = {j: np.array(v[1], float) for j, v in RIG.items()}
BOX = {  # joint: (centre, size) -- preview_anim.py boxes, used for floor checks
    "LowerTorso": ((0, -0.8, 0), (2, 0.4, 1)), "UpperTorso": ((0, 0.2, 0), (2, 1.6, 1)),
    "Head": ((0, 1.6, 0), (1.15, 1.15, 1.15)),
    "RightUpperArm": ((1.5, 0.4, 0), (0.9, 1.1, 0.9)), "RightLowerArm": ((1.5, -0.55, 0), (0.85, 0.8, 0.85)),
    "RightHand": ((1.5, -1.1, 0), (0.8, 0.3, 0.8)), "LeftUpperArm": ((-1.5, 0.4, 0), (0.9, 1.1, 0.9)),
    "LeftLowerArm": ((-1.5, -0.55, 0), (0.85, 0.8, 0.85)), "LeftHand": ((-1.5, -1.1, 0), (0.8, 0.3, 0.8)),
    "RightUpperLeg": ((0.5, -1.5, 0), (0.95, 1.0, 0.95)), "RightLowerLeg": ((0.5, -2.375, 0), (0.9, 0.75, 0.9)),
    "RightFoot": ((0.5, -2.875, -0.15), (0.9, 0.25, 1.2)), "LeftUpperLeg": ((-0.5, -1.5, 0), (0.95, 1.0, 0.95)),
    "LeftLowerLeg": ((-0.5, -2.375, 0), (0.9, 0.75, 0.9)), "LeftFoot": ((-0.5, -2.875, -0.15), (0.9, 0.25, 1.2)),
}
CORNERS = {j: [np.array(c, float) + np.array((sx * s[0], sy * s[1], sz * s[2])) / 2
               for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)
               if not ("LowerLeg" in j and sy < 0)] for j, (c, s) in BOX.items()}  # shin: knee end only


def lowest(W, who=False):
    """(lowest y of any body part, lowest y of the feet[, name of the lowest part])."""
    lo, lf, wj = 99.0, 99.0, None
    for j, cs in CORNERS.items():
        R, t = W[j]
        y = min((R @ c + t)[1] for c in cs)
        if y < lo:
            lo, wj = y, j
        if "Foot" in j:
            lf = min(lf, y)
    return (lo, lf, wj) if who else (lo, lf)
GRIP = {"R": np.array((1.5, -1.2, 0.0)), "L": np.array((-1.5, -1.2, 0.0))}
FLOOR = -3.0
ANKLE_Y = -2.75
SOLE_PTS = [np.array((dx, -3.0, dz)) for dx in (-0.45, 0.45) for dz in (-0.75, 0.45)]  # foot corners (rel x)

# weapon -> (two_handed, left-hand offset along the blade axis from the right grip; + = toward pommel)
TWO_HAND = {"greatsword": 0.75, "axe": 0.55, "hammer": 0.55, "spear": -1.6, "scythe": -1.7, "staff": -1.8,
            "musket": -1.5, "crossbow": -1.3}

PRIORITIES = ["Core", "Idle", "Movement", "Action", "Action2", "Action3", "Action4"]
WEAPONS = ["none", "sword", "katana", "greatsword", "axe", "hammer", "dagger", "dual_dagger", "spear", "scythe",
           "bow", "crossbow", "pistol", "dual_pistol", "musket", "fist", "staff", "lantern", "tome", "sword_shield"]
MARKERS = {"HitStart", "HitEnd", "ParryStart", "ParryEnd", "IFrameStart", "IFrameEnd", "ComboWindow", "Release",
           "Footstep", "FeintWindowEnd",
           # AFTERSKY core extensions (documented in Spec/AFTERSKY_Animation_Design.md)
           "ChargeHold", "ChargeFull", "BlockStart", "BlockEnd", "GrabStart", "GrabEnd", "SuperArmorStart",
           "SuperArmorEnd", "CancelWindow", "RecoverWindow", "Impact", "Land",
           "AmmoLoaded", "InteractComplete", "Throw", "Exposed", "ExposedEnd",
           # v5 power stages and contact hitstop (Spec/Ability_Upgrades.md)
           "StageEnd", "RecastOpen", "RecastClose", "TailStart", "Payoff",
           "Hitstop_Light", "Hitstop_Medium", "Hitstop_Heavy", "Hitstop_Ultimate",
           # FORMAT.md additions
           "PropDetach", "PropAttach", "ModelSwap", "Teleport"}


def rx(a):
    c, s = math.cos(a), math.sin(a)
    return np.array(((1, 0, 0), (0, c, -s), (0, s, c)))


def ry(a):
    c, s = math.cos(a), math.sin(a)
    return np.array(((c, 0, s), (0, 1, 0), (-s, 0, c)))


def rz(a):
    c, s = math.cos(a), math.sin(a)
    return np.array(((c, -s, 0), (s, c, 0), (0, 0, 1)))


def euler(r):
    """degrees [x,y,z] -> matrix, CFrame.Angles order (Rx*Ry*Rz)."""
    return rx(math.radians(r[0])) @ ry(math.radians(r[1])) @ rz(math.radians(r[2]))


def to_euler(R):
    """matrix -> degrees [x,y,z] with R = Rx*Ry*Rz."""
    b = math.asin(max(-1.0, min(1.0, R[0, 2])))
    if abs(R[0, 2]) < 0.9999:
        a = math.atan2(-R[1, 2], R[2, 2])
        c = math.atan2(-R[0, 1], R[0, 0])
    else:
        a = math.atan2(R[2, 1], R[1, 1])
        c = 0.0
    return [math.degrees(a), math.degrees(b), math.degrees(c)]


def rot_angle(R1, R2):
    R = R1.T @ R2
    return math.degrees(math.acos(max(-1.0, min(1.0, (np.trace(R) - 1) / 2))))


def local(j, r, p):
    Re = euler(r)
    piv = PIV[j]
    return Re, piv + np.array(p, float) - Re @ piv


def fk(pose):
    """pose: {joint: {"r":[..], "p":[..]}} -> {joint: (R, t)} world (HRP frame)."""
    W = {}
    for j in ORDER:
        par = RIG[j][0]
        v = pose.get(j, {})
        Rl, tl = local(j, v.get("r", (0, 0, 0)), v.get("p", (0, 0, 0)))
        if par is None:
            W[j] = (Rl, tl)
        else:
            Rp, tp = W[par]
            W[j] = (Rp @ Rl, Rp @ tl + tp)
    return W


def wpt(W, j, q):
    R, t = W[j]
    return R @ np.asarray(q, float) + t


# ------------------------------------------------------------------------------------------- leg IK
def solve_leg(side, lt_R, lt_t, target, foot_yaw=0.0, foot_pitch=0.0, foot_roll=0.0):
    """Place the ankle pivot at world `target`; foot sole stays flat (plus pitch/roll/yaw, degrees)."""
    S = "Right" if side == "R" else "Left"
    h = PIV[S + "UpperLeg"]
    d = lt_R.T @ (np.asarray(target, float) - lt_t) - h
    L1, L2 = 1.0, 0.75
    dl = float(np.linalg.norm(d))
    dl = min(dl, L1 + L2 - 1e-4)
    c = (dl * dl - L1 * L1 - L2 * L2) / (2 * L1 * L2)
    c = max(-1.0, min(1.0, c))
    k = -math.acos(c)  # knee bends backward (negative X)
    cy = -L1 - L2 * math.cos(k)
    cz = -L2 * math.sin(k)
    sb = max(-1.0, min(1.0, -d[0] / cy))
    b = math.asin(sb)
    y1, z1 = math.cos(b) * cy, cz
    a = math.atan2(d[2], d[1]) - math.atan2(z1, y1)
    a = (a + math.pi) % (2 * math.pi) - math.pi
    R_hip = rx(a) @ rz(b)
    R_tgt = ry(math.radians(foot_yaw)) @ rx(math.radians(foot_pitch)) @ rz(math.radians(foot_roll))
    R_foot = (lt_R @ R_hip @ rx(k)).T @ R_tgt
    return {S + "UpperLeg": {"r": [math.degrees(a), 0.0, math.degrees(b)]},
            S + "LowerLeg": {"r": [math.degrees(k), 0.0, 0.0]},
            S + "Foot": {"r": to_euler(R_foot)}}


# ------------------------------------------------------------------------------------------- arm IK
def _arm_chain(side, ut_W, sh, el, wr):
    S = "Right" if side == "R" else "Left"
    Ru, tu = ut_W
    out = {}
    W = (Ru, tu)
    for j, r in ((S + "UpperArm", sh), (S + "LowerArm", (el, 0, 0)), (S + "Hand", wr)):
        Rl, tl = local(j, r, (0, 0, 0))
        W = (W[0] @ Rl, W[0] @ tl + W[1])
        out[j] = W
    return out


LIMITS = {  # side R; for L, y and z are mirrored
    "sh": ((-80, 215), (-100, 100), (-75, 175)),
    "el": (0, 150),
    "wr": ((-95, 95), (-90, 90), (-50, 50)),
}


_IK_CACHE = {}
LAST_SEED = {"R": None, "L": None}   # previous solution per side: continuity between consecutive keys


def _alt_euler(r):
    """The other Euler triple for the same rotation."""
    return [r[0] + 180.0, 180.0 - r[1], r[2] + 180.0]


def _wrap_near(r, ref):
    out = []
    for a, b in zip(r, ref):
        while a - b > 180:
            a -= 360
        while a - b < -180:
            a += 360
        out.append(a)
    return out


def closest_euler(r, ref):
    """Pick the Euler representation of rotation r nearest (component-wise) to ref - keeps keys continuous."""
    c1 = _wrap_near(list(r), ref)
    c2 = _wrap_near(_alt_euler(r), ref)
    d1 = sum((a - b) ** 2 for a, b in zip(c1, ref))
    d2 = sum((a - b) ** 2 for a, b in zip(c2, ref))
    return c1 if d1 <= d2 else c2


def solve_arm(side, ut_W, grip=None, aim=None, seed=None, use_wrist=True, edge=None, w_aim=1.6, reg=0.035):
    """Cached wrapper; returns joint dict plus "_err" (grip position error in studs)."""
    if seed is None and LAST_SEED.get(side) is not None:
        seed = LAST_SEED[side]
    key = (side, tuple(np.round(ut_W[0], 4).ravel()), tuple(np.round(ut_W[1], 4)),
           None if grip is None else tuple(np.round(np.asarray(grip, float), 4)),
           None if aim is None else tuple(np.round(np.asarray(aim, float), 4)),
           None if edge is None else tuple(np.round(np.asarray(edge, float), 4)),
           json.dumps(seed, default=float), use_wrist, w_aim, reg)
    if key not in _IK_CACHE:
        best = _solve_arm(side, ut_W, grip, aim, seed, use_wrist, edge, w_aim, reg)
        if best["_err"] > 0.3:
            m = 1 if side == "R" else -1
            for sd in ((60, 0, 20 * m, 60, (0, 0, 0)), (120, 0, 30 * m, 40, (0, 0, 0)), (20, 0, -30 * m, 90, (0, 0, 0)),
                       (160, 0, 10 * m, 30, (0, 0, 0)), (-20, 0, 15 * m, 40, (0, 0, 0))):
                cand = _solve_arm(side, ut_W, grip, aim, sd, use_wrist, edge, w_aim, reg)
                if cand["_err"] < best["_err"] - 0.05:
                    best = cand
        _IK_CACHE[key] = best
    out = json.loads(json.dumps(_IK_CACHE[key]))
    S = "Right" if side == "R" else "Left"
    if seed is not None:
        out[S + "UpperArm"]["r"] = closest_euler(out[S + "UpperArm"]["r"], seed[0:3])
    LAST_SEED[side] = (out[S + "UpperArm"]["r"][0], out[S + "UpperArm"]["r"][1], out[S + "UpperArm"]["r"][2],
                       out[S + "LowerArm"]["r"][0], tuple(out[S + "Hand"]["r"]))
    return out


def _solve_arm(side, ut_W, grip=None, aim=None, seed=None, use_wrist=True, edge=None, w_aim=1.6, reg=0.035):
    """Numeric IK. grip: world point for the hand grip; aim: world direction for the held weapon (hand -Z);
    edge: world direction for the blade edge (hand +Y). seed: (sx, sy, sz, elbow, (wx, wy, wz))."""
    seed = seed or (20, 0, 10 if side == "R" else -10, 30, (0, 0, 0))
    m = 1 if side == "R" else -1
    x0 = np.array([seed[0], seed[1], seed[2], seed[3]] + list(seed[4] if len(seed) > 4 else (0, 0, 0)), float)
    S = "Right" if side == "R" else "Left"
    lim = [LIMITS["sh"][0], tuple(sorted((LIMITS["sh"][1][0] * m, LIMITS["sh"][1][1] * m))),
           tuple(sorted((LIMITS["sh"][2][0] * m, LIMITS["sh"][2][1] * m))), LIMITS["el"],
           LIMITS["wr"][0], tuple(sorted((LIMITS["wr"][1][0] * m, LIMITS["wr"][1][1] * m))),
           tuple(sorted((LIMITS["wr"][2][0] * m, LIMITS["wr"][2][1] * m)))]
    nfree = 7 if use_wrist else 4

    def resid(x):
        ch = _arm_chain(side, ut_W, x[0:3], x[3], x[4:7])
        Rh, th = ch[S + "Hand"]
        res = []
        if grip is not None:
            g = Rh @ GRIP[side] + th
            res += list((g - np.asarray(grip, float)) * 3.0)
        if aim is not None:
            a = np.asarray(aim, float)
            a = a / np.linalg.norm(a)
            res += list((Rh @ np.array((0, 0, -1.0)) - a) * w_aim)
        if edge is not None:
            e = np.asarray(edge, float)
            e = e / np.linalg.norm(e)
            res += list((Rh @ np.array((0, 1.0, 0)) - e) * 0.6)
        for i in range(nfree):
            lo, hi = lim[i]
            v = x[i]
            res.append(max(0.0, lo - v) * 0.2 + max(0.0, v - hi) * 0.2)
            res.append((v - x0[i]) * reg * (0.6 if i >= 4 else 1.0) * 0.1)
        return np.array(res)

    x = x0.copy()
    lam = 1.0
    r = resid(x)
    cost = float(r @ r)
    for _ in range(45):
        if cost < 1e-5:
            break
        J = np.zeros((len(r), nfree))
        for i in range(nfree):
            dx = np.zeros_like(x)
            dx[i] = 0.5
            J[:, i] = (resid(x + dx) - r) / 0.5
        A = J.T @ J + lam * np.eye(nfree)
        step = -np.linalg.solve(A, J.T @ r)
        xn = x.copy()
        xn[:nfree] += step
        rn = resid(xn)
        cn = float(rn @ rn)
        if cn < cost:
            x, r, cost = xn, rn, cn
            lam *= 0.5
            if np.linalg.norm(step) < 0.005:
                break
        else:
            lam *= 4.0
            if lam > 1e7:
                break
    x[3] = min(max(x[3], 0.0), 150.0)
    err = 0.0
    if grip is not None:
        ch = _arm_chain(side, ut_W, x[0:3], x[3], x[4:7])
        Rh, th = ch[S + "Hand"]
        err = float(np.linalg.norm(Rh @ GRIP[side] + th - np.asarray(grip, float)))
    return {S + "UpperArm": {"r": list(x[0:3])}, S + "LowerArm": {"r": [x[3], 0.0, 0.0]},
            S + "Hand": {"r": list(x[4:7])}, "_err": err}


def weapon_frame(W, side="R"):
    S = "Right" if side == "R" else "Left"
    Rh, th = W[S + "Hand"]
    return Rh @ GRIP[side] + th, Rh @ np.array((0, 0, -1.0)), Rh


# ------------------------------------------------------------------------------------------- poses
def _r(v):
    return [round(float(x), 1) + 0.0 for x in v]


def V(*a):
    return np.array(a, float)


def pose(lt=(0, 0, 0), lt_p=(0, 0, 0), ut=(0, 0, 0), head=None, head_add=(0, 0, 0),
         ra=None, la=None, rh=None, lh=None, feet=None, legs=None, upper=False,
         R=None, L=None, two_hand=None, weapon=None, stabilise=0.75):
    """Build a full (or upper-only) pose.
    lt/lt_p: LowerTorso rotation/position. ut: UpperTorso rotation. head: explicit Head rotation, otherwise
    auto-stabilised (counter-rotates lt+ut so the gaze stays forward) plus head_add.
    ra/la: (shoulderX, shoulderY, shoulderZ, elbow) arm angles, rh/lh wrist angles.
    R/L: dict(grip=world point, aim=world dir, seed=(sx,sy,sz,el,(wx,wy,wz)), edge=dir) solved with IK.
    two_hand: offset along the right-hand weapon axis (+ toward the pommel) for the left grip, or None. If
    `weapon` is a two-handed type and two_hand is None, the TWO_HAND default is used (pass False to disable).
    feet: {"R": (x, z, lift, pitch, yaw), "L": ...} ankle targets (lift = height above the planted ankle).
    legs: explicit leg rotations dict (overrides IK for the given joints)."""
    P = {}
    errs = {}
    P["LowerTorso"] = {"r": list(lt), "p": list(lt_p)}
    P["UpperTorso"] = {"r": list(ut)}
    if head is None:
        k = stabilise
        w = lambda a: (a + 180.0) % 360.0 - 180.0   # a full roll (-360) must not count as a pitch
        sx, sy, sz = w(lt[0] + ut[0]), w(lt[1] + ut[1]), w(lt[2] + ut[2])
        head = (-sx * 0.55 * k + head_add[0], -sy * k + head_add[1], -sz * 0.6 * k + head_add[2])
    P["Head"] = {"r": list(head)}
    W = fk(P)
    utW = W["UpperTorso"]
    if R is not None and "hl" in R:
        # two-handed: hands centre `hl` and weapon axis `al` are in the UpperTorso frame (chest-relative)
        off = two_hand if two_hand not in (None, False) else TWO_HAND.get(weapon, 0.5)
        Ru, tu = utW
        c = np.array((0.0, 0.4, 0.0)) + np.asarray(R["hl"], float)
        aw = np.asarray(R["al"], float)          # weapon axis: CHARACTER frame (where it points in the world)
        aw = aw / np.linalg.norm(aw)
        av = Ru.T @ aw                            # ...expressed in the chest frame for the reach clamp
        comfort = np.array((0.0, 0.35, -0.75))
        shR, shL = PIV["RightUpperArm"], PIV["LeftUpperArm"]
        for _ in range(40):
            gr, gl = c + av * off / 2, c - av * off / 2
            if max(np.linalg.norm(gr - shR), np.linalg.norm(gl - shL)) <= 1.86:
                break
            c = c + (comfort - c) * 0.12
        gr, gl = c + av * off / 2, c - av * off / 2
        R = dict(grip=Ru @ gr + tu, aim=aw, seed=R.get("seed"))
        if two_hand is not False:
            L = None
            two_hand = off   # left hand is solved onto the ACTUAL handle of the solved right hand below
    for side, arm, wr, spec in (("R", ra, rh, R), ("L", la, lh, L)):
        S = "Right" if side == "R" else "Left"
        if spec is not None and "dir" in spec:
            # grip = shoulder + unit(dir) * ext * arm reach  (always reachable, intuitive to author)
            Ru, tu = utW
            sh = Ru @ PIV[S + "UpperArm"] + tu
            dv = np.asarray(spec["dir"], float)
            spec = dict(spec, grip=sh + dv / np.linalg.norm(dv) * spec.get("ext", 0.9) * 1.93)
        if spec is not None:
            sol = solve_arm(side, utW, grip=spec.get("grip"), aim=spec.get("aim"), seed=spec.get("seed"),
                            edge=spec.get("edge"), use_wrist=spec.get("wrist", True))
            errs[side] = sol.pop("_err")
            P.update(sol)
            if "wr" in spec:
                P[S + "Hand"] = {"r": list(spec["wr"])}
        else:
            arm = arm if arm is not None else ((0, 0, 4, 8) if side == "R" else (0, 0, -4, 8))
            P[S + "UpperArm"] = {"r": [arm[0], arm[1], arm[2]]}
            P[S + "LowerArm"] = {"r": [arm[3], 0, 0]}
            P[S + "Hand"] = {"r": list(wr if wr is not None else (0, 0, 0))}
    if two_hand is None and weapon in TWO_HAND:
        two_hand = TWO_HAND[weapon]
    if two_hand not in (None, False):
        W = fk(P)
        g, a, Rh = weapon_frame(W, "R")
        tgt = g - a * two_hand
        seedL = L.get("seed") if L else (60, 20, -20, 60, (0, 0, 0))
        sol = solve_arm("L", W["UpperTorso"], grip=tgt, seed=seedL, use_wrist=False)
        errs["2H"] = sol.pop("_err")
        P.update(sol)
    if not upper:
        lt_R, lt_t = fk(P)["LowerTorso"]
        ft = {"R": (0.5, 0.0, 0.0, 0.0, None), "L": (-0.5, 0.0, 0.0, 0.0, None)}
        if feet:
            for s, v in feet.items():
                v = tuple(v) + (0.0, 0.0, None)[len(v) - 2:] if len(v) < 5 else tuple(v)
                ft[s] = v
        for s in ("R", "L"):
            x, z, lift, pitch, yaw = ft[s]
            if yaw is None:
                yaw = lt[1] * 0.6
            # lift = height of the LOWEST sole point above the floor (toe when pitched down, heel when up)
            pr = math.radians(pitch)
            toe = -0.25 * math.cos(pr) + 0.75 * math.sin(pr)
            heel = -0.25 * math.cos(pr) - 0.45 * math.sin(pr)
            ay = FLOOR + lift - min(toe, heel)
            P.update(solve_leg(s, lt_R, lt_t, (x, ay, z), foot_yaw=yaw, foot_pitch=pitch))
        if legs:
            for j, v in legs.items():
                P[j] = {"r": list(v)}
    else:
        for j in list(P):
            if j not in UPPER_JOINTS:
                del P[j]
    out = {}
    for j, v in P.items():
        e = {"r": _r(v["r"])}
        if j == "LowerTorso":
            pp = [round(float(x), 2) + 0.0 for x in v.get("p", (0, 0, 0))]
            if any(abs(x) > 1e-9 for x in pp):
                e["p"] = pp
        out[j] = e
    if errs:
        out["_ik"] = errs
    return out


def mirror_pose(P):
    out = {}
    for j, v in P.items():
        if j.startswith("_"):
            continue
        mj = j.replace("Right", "#").replace("Left", "Right").replace("#", "Left")
        e = {}
        if "r" in v:
            e["r"] = [v["r"][0], -v["r"][1] + 0.0, -v["r"][2] + 0.0]
        if "p" in v:
            e["p"] = [-v["p"][0] + 0.0, v["p"][1], v["p"][2]]
        out[mj] = e
    return out


def blend(P1, P2, a):
    """Per-component lerp of two poses (joints in either)."""
    out = {}
    for j in set(P1) | set(P2):
        if j.startswith("_"):
            continue
        v1, v2 = P1.get(j, {}), P2.get(j, {})
        e = {}
        for k in ("r", "p"):
            if k in v1 or k in v2:
                x = v1.get(k, [0, 0, 0])
                y = v2.get(k, [0, 0, 0])
                e[k] = [round(xi + (yi - xi) * a, 2) + 0.0 for xi, yi in zip(x, y)]
        out[j] = e
    return out


def add(P, j, r=None, p=None):
    """Add rotation offset to a joint of pose P (returns a copy)."""
    Q = json.loads(json.dumps(P))
    e = Q.setdefault(j, {})
    if r is not None:
        e["r"] = [a + b for a, b in zip(e.get("r", [0, 0, 0]), r)]
    if p is not None:
        e["p"] = [a + b for a, b in zip(e.get("p", [0, 0, 0]), p)]
    return Q


def only(P, joints):
    return {j: v for j, v in P.items() if j in joints}


def strip(P):
    return {j: v for j, v in P.items() if not j.startswith("_")}


# ------------------------------------------------------------------------------------------ sampling
def _ease(a, style, direc):
    a = max(0.0, min(1.0, a))
    style = (style or "Linear").capitalize()
    direc = (direc or "Out").capitalize() if style != "Linear" else "In"
    if style == "Constant":
        return 0.0
    if style == "Linear":
        return a
    f = lambda x: x ** 3
    if direc == "In":
        return f(a)
    if direc == "Out":
        return 1 - f(1 - a)
    return f(2 * a) / 2 if a < 0.5 else 1 - f(2 * (1 - a)) / 2


def tracks(anim):
    tr = {}
    for k in sorted(anim["keys"], key=lambda k: k["t"]):
        for j, v in (k.get("pose") or {}).items():
            tr.setdefault(j, []).append((k["t"], v.get("r", [0, 0, 0]), v.get("p", [0, 0, 0]), k.get("ease"),
                                         k.get("dir")))
    return tr


def sample(track, t):
    if t <= track[0][0]:
        return track[0][1], track[0][2]
    for (t0, r0, p0, e, d), (t1, r1, p1, _, _) in zip(track, track[1:]):
        if t0 <= t <= t1:
            a = _ease((t - t0) / max(t1 - t0, 1e-6), e, d)
            return [x + (y - x) * a for x, y in zip(r0, r1)], [x + (y - x) * a for x, y in zip(p0, p1)]
    return track[-1][1], track[-1][2]


def pose_at(anim, t, tr=None):
    tr = tr or tracks(anim)
    P = {}
    for j, track in tr.items():
        r, p = sample(track, t)
        P[j] = {"r": r, "p": p}
    return P


# ------------------------------------------------------------------------------------------- anim
LEAD = {"core": 0.035, "torso": 0.02, "arms": 0.0, "head": -0.03}


def group_of(j):
    if j == "LowerTorso" or "Leg" in j or "Foot" in j:
        return "core"
    if j == "UpperTorso":
        return "torso"
    if j == "Head":
        return "head"
    return "arms"


ALL_ANIMS = []


class Anim:
    def __init__(self, group, name, length, loop=False, priority="Action", mask="full", weapon="none",
                 style="Core", notes="", overlap=True, grounded=True, airborne=False, damaging=None,
                 projectile=False, dodge=False, lead=None):
        self.group, self.name, self.length, self.loop = group, name, float(length), loop
        self.priority, self.mask, self.weapon, self.style, self.notes = priority, mask, weapon, style, notes
        self.overlap, self.grounded, self.airborne = overlap, grounded, airborne
        self.damaging, self.projectile, self.dodge = damaging, projectile, dodge
        self.phases = []  # (t, pose, ease, dir, overlap_ok)
        self.markers = []
        self.lead = dict(LEAD, **(lead or {}))
        self.warnings = []
        LAST_SEED["R"] = LAST_SEED["L"] = None   # IK continuity restarts per animation (reproducible output)

    def k(self, t, P, ease="Cubic", dir="InOut", hold=False):
        """Add a phase. hold=True: no overlap shift for this phase (e.g. a frozen hit-stop frame)."""
        for s_, e_ in (P.get("_ik") or {}).items():
            lim = 0.3 if s_ == "2H" else 0.2
            if e_ > lim:
                self.warnings.append(f"IK {s_} misses by {e_:.2f} at t={t}")
        P = strip(P)
        self.phases.append((float(t), P, ease, dir, not hold))
        return self

    def m(self, t, name, value=None):
        e = {"t": round(float(t), 3), "name": name}
        if value is not None:
            e["value"] = value
        self.markers.append(e)
        return self

    def close_loop(self, ease="Cubic", dir="InOut"):
        assert self.loop
        self.phases.append((self.length, self.phases[0][1], ease, dir, True))
        return self

    def build_keys(self):
        ph = sorted(self.phases, key=lambda p: p[0])
        n = len(ph)
        keys = {}
        groups = {}
        for i, (t, P, e, d, ok) in enumerate(ph):
            for j, v in P.items():
                groups.setdefault(group_of(j), {}).setdefault(i, {})[j] = v
        for g, per in groups.items():
            idx = sorted(per)
            prev_t = -1.0
            for n_i, i in enumerate(idx):
                t, P, e, d, ok = ph[i]
                tt = t
                first, last = (n_i == 0), (n_i == len(idx) - 1)
                if self.overlap and ok and not first and not last:
                    lead = self.lead[g]
                    nxt = ph[idx[n_i + 1]][0]
                    tt = t - lead
                    tt = max(prev_t + 0.012, min(tt, nxt - 0.012))
                    if lead > 0:
                        tt = min(tt, t)
                tt = round(min(tt, self.length), 3)
                prev_t = tt
                # keys merge only when time AND easing match; different easings at one time stay separate keys
                key = keys.setdefault((tt, e, d), {"t": tt, "ease": e, "dir": d, "pose": {}})
                key["pose"].update(per[i])
        out = []
        for kk in sorted(keys, key=lambda x: (x[0], str(x[1]), str(x[2]))):
            k = keys[kk]
            e = {"t": k["t"]}
            if k["ease"] and k["ease"] != "Linear":
                e["ease"] = k["ease"]
                e["dir"] = k["dir"]
            else:
                e["ease"] = "Linear"
            e["pose"] = k["pose"]
            out.append(e)
        return self.subdivide(out)

    def subdivide(self, keys, limit=150.0):
        """Insert intermediate keys (Euler-lerp of the authored path, same easing) where one joint turns more
        than `limit` degrees between keys, so Roblox's quaternion slerp follows the authored path."""
        tmp = {"keys": keys}
        extra = []
        for j, track in tracks(tmp).items():
            for (t0, r0, p0, e, d), (t1, r1, p1, _, _) in zip(track, track[1:]):
                ang = rot_angle(euler(r0), euler(r1))
                if ang <= limit:
                    continue
                n = int(ang // 100) + 1
                for i in range(1, n):
                    f = i / n
                    a = _ease(f, e, d)
                    t = round(t0 + (t1 - t0) * f, 3)
                    v = {"r": [round(x + (y - x) * a, 1) + 0.0 for x, y in zip(r0, r1)]}
                    if j == "LowerTorso" and any(p0) or any(p1):
                        v["p"] = [round(x + (y - x) * a, 2) + 0.0 for x, y in zip(p0, p1)]
                    extra.append({"t": t, "ease": "Linear", "pose": {j: v}})
        if not extra:
            return keys
        merged = {}
        for k in keys + extra:
            kk = (k["t"], k.get("ease"), k.get("dir"))
            if kk in merged:
                merged[kk]["pose"].update(k["pose"])
            else:
                merged[kk] = {"t": k["t"], "ease": k.get("ease", "Linear"), **({"dir": k["dir"]} if "dir" in k else {}),
                              "pose": dict(k["pose"])}
        return [merged[kk] for kk in sorted(merged, key=lambda x: (x[0], str(x[1]), str(x[2])))]

    def to_json(self):
        d = {"name": self.name, "length": round(self.length, 3), "loop": bool(self.loop),
             "priority": self.priority, "mask": self.mask, "weapon": self.weapon, "style": self.style,
             "markers": sorted(self.markers, key=lambda m: m["t"]), "keys": self.build_keys(),
             "notes": self.notes}
        return d

    # ---------------------------------------------------------------- validation
    def validate(self, d):
        w = []
        L = d["length"]
        if d["priority"] not in PRIORITIES:
            w.append("bad priority")
        if d["weapon"] not in WEAPONS:
            w.append("bad weapon")
        for k in d["keys"]:
            if not (0 <= k["t"] <= L + 1e-9):
                w.append(f"key t {k['t']} out of range")
            for j in k["pose"]:
                if j not in RIG:
                    w.append(f"unknown joint {j}")
                if d["mask"] == "upper" and j not in UPPER_JOINTS:
                    w.append(f"upper mask keys {j}")
                if d["mask"] == "lower" and j in UPPER_JOINTS:
                    w.append(f"lower mask keys {j}")
        if d["keys"][0]["t"] != 0:
            w.append("first key not at 0")
        if abs(d["keys"][-1]["t"] - L) > 1e-6:
            w.append("last key not at length")
        tr = tracks(d)
        if d["loop"]:
            for j, track in tr.items():
                if track[0][0] != 0 or abs(track[-1][0] - L) > 1e-6 or track[0][1] != track[-1][1] or \
                        track[0][2] != track[-1][2]:
                    w.append(f"loop not closed for {j}")
        for j, track in tr.items():
            for a, b in zip(track, track[1:]):
                ang = rot_angle(euler(a[1]), euler(b[1]))
                if ang > 170:
                    w.append(f"{j} rotates {ang:.0f} deg between {a[0]} and {b[0]} (slerp hazard)")
        names = [m["name"] for m in d["markers"]]
        for m in d["markers"]:
            if not (0 <= m["t"] <= L + 1e-9):
                w.append(f"marker {m['name']} out of range")
            if m["name"] not in MARKERS and not m["name"].startswith(("VFX_", "SFX_")):
                w.append(f"non-standard marker {m['name']}")
        for a, b in (("HitStart", "HitEnd"), ("IFrameStart", "IFrameEnd"), ("ParryStart", "ParryEnd")):
            ta = [m["t"] for m in d["markers"] if m["name"] == a]
            tb = [m["t"] for m in d["markers"] if m["name"] == b]
            if len(ta) != len(tb):
                w.append(f"{a}/{b} count mismatch")
            for x, y in zip(sorted(ta), sorted(tb)):
                if not x < y:
                    w.append(f"{a} >= {b}")
        if self.damaging and "HitStart" not in names:
            w.append("damaging anim without HitStart")
        if self.projectile and "Release" not in names and "PropDetach" not in names:
            w.append("projectile anim without Release")
        if self.dodge and "IFrameStart" not in names:
            w.append("dodge without IFrameStart")
        # floor: nothing may sink through it; grounded anims keep a foot (or body) on it
        if d["mask"] == "full" and not self.airborne:
            n = 24
            worst_pen, worst_float, where = 0.0, 0.0, 0.0
            for i in range(n + 1):
                t = L * i / n
                lo, lf, wj = lowest(fk(pose_at(d, t, tr)), True)
                if lo < FLOOR - 0.12 and FLOOR - lo > worst_pen:
                    worst_pen, where = FLOOR - lo, f"{t:.2f} ({wj})"
                if self.grounded and not self.airborne and lo > FLOOR + 0.3:
                    worst_float = max(worst_float, lo - FLOOR)
            if worst_pen:
                w.append(f"body through floor by {worst_pen:.2f} at t={where}")
            if worst_float:
                w.append(f"nothing touches the floor (off by {worst_float:.2f}) in a grounded anim")
        return w

    def save(self, quiet=False):
        d = self.to_json()
        self.warnings = self.warnings + self.validate(d)
        path = os.path.join(DATA, self.group, self.name + ".json")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write(dump(d))
        ALL_ANIMS.append((self.group, self.name, self.warnings))
        if self.warnings and not quiet:
            print(f"  [warn] {self.group}/{self.name}: " + "; ".join(self.warnings[:6]))
        return d


def _num(x):
    if isinstance(x, bool):
        return "true" if x else "false"
    if isinstance(x, int):
        return str(x)
    s = f"{x:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def _val(v):
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return _num(v)
    if isinstance(v, list):
        return "[" + ", ".join(_val(x) for x in v) + "]"
    if isinstance(v, dict):
        return "{" + ", ".join(json.dumps(k) + ": " + _val(x) for k, x in v.items()) + "}"
    return json.dumps(v, ensure_ascii=False)


def dump(d):
    """Readable JSON like the reference example: one key per line block."""
    lines = ["{"]
    head = ", ".join(f'"{k}": {_val(d[k])}' for k in ("name", "length", "loop", "priority", "mask"))
    lines.append("  " + head + ",")
    lines.append(f'  "weapon": {_val(d["weapon"])}, "style": {_val(d["style"])},')
    lines.append(f'  "markers": {_val(d["markers"])},')
    lines.append('  "keys": [')
    ks = []
    for k in d["keys"]:
        hdr = f'{{"t": {_num(k["t"])}, "ease": {_val(k["ease"])}'
        if "dir" in k:
            hdr += f', "dir": {_val(k["dir"])}'
        parts = [f'      {json.dumps(j)}: {_val(v)}' for j, v in k["pose"].items()]
        ks.append("    " + hdr + ', "pose": {\n' + ",\n".join(parts) + "}}")
    lines.append(",\n".join(ks))
    lines.append("  ],")
    lines.append(f'  "notes": {_val(d["notes"])}')
    lines.append("}")
    s = "\n".join(lines) + "\n"
    json.loads(s)  # sanity
    return s


def report():
    bad = [a for a in ALL_ANIMS if a[2]]
    print(f"[core] wrote {len(ALL_ANIMS)} animations, {len(bad)} with warnings")
    return bad


def ground_pose(P, clearance=0.0, centre_z=False):
    """Shift LowerTorso p.y so the lowest body point rests exactly on the floor (+clearance).
    centre_z: also shift p.z so the body's centre stays over the root (rolls, knockdowns)."""
    Q = json.loads(json.dumps(strip(P)))
    lt = Q.setdefault("LowerTorso", {"r": [0, 0, 0]})
    p = list(lt.get("p", [0, 0, 0]))
    for _ in range(3):
        lt["p"] = p
        W = fk(Q)
        lo, _ = lowest(W)
        p[1] += FLOOR + clearance - lo
        if centre_z:
            zs = [(W[j][0] @ np.array(BOX[j][0]) + W[j][1])[2] for j in BOX]
            p[2] -= float(np.mean(zs))
    lt["p"] = [round(x, 2) + 0.0 for x in p]
    return Q
