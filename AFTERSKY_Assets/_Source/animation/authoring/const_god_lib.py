"""Parametric helpers for the God Tier and Grade ??? constellation animations (AFTERSKY).

Shared by every const_god_*.py script. Pure Python, no Blender. The maths mirrors preview_anim.py / Roblox
Motor6D exactly (Transform = T(p) * Rx * Ry * Rz, rotation about each joint's pivot in the parent frame), so the
IK helpers below produce Euler angles that read the same in the preview and in Roblox.

Vocabulary
  D(f=, u=, r=)        a direction: f = forward (-Z), u = up (+Y), r = character's right (+X). Normalised.
  Pose()               a pose builder: .root() .torso() .head() .arm() .legs() ... -> dict for a key
  Anim(...)            one animation: .key() .hold() .snap() .mark() .write()
  god_release(...)     God Tier beat: slow build -> held pose -> sudden snap -> hit-stop -> slow settle
  wrongify(...)        Grade ??? treatment: resample to Constant-eased stutter frames, skip and repeat frames
Every Anim also carries structured spec fields (tell, vfx, sfx, cam) that go into the JSON `notes` and into
Animations/Spec/Constellations_God_Tier_and_Unknown.md (written by const_god_build_all.py).
"""
import json
import math
import os
import random

ROOT = os.environ.get("AK_OUT", "/workspace/lead-radar-deploy/AFTERSKY_Assets")
DATA = os.path.join(ROOT, "Animations", "Data", "Constellations")

UPPER = {"UpperTorso", "Head", "RightUpperArm", "RightLowerArm", "RightHand", "LeftUpperArm", "LeftLowerArm",
         "LeftHand"}
JOINTS = UPPER | {"LowerTorso", "RightUpperLeg", "RightLowerLeg", "RightFoot", "LeftUpperLeg", "LeftLowerLeg",
                  "LeftFoot"}
WEAPONS = {"none", "sword", "katana", "greatsword", "axe", "hammer", "dagger", "dual_dagger", "spear", "scythe",
           "bow", "crossbow", "pistol", "dual_pistol", "musket", "fist", "staff", "lantern", "tome", "sword_shield"}
STD_MARKERS = {"HitStart", "HitEnd", "ParryStart", "ParryEnd", "IFrameStart", "IFrameEnd", "ComboWindow",
               "Release", "Footstep", "FeintWindowEnd"}

# ----------------------------------------------------------------------------------------------- small linear algebra
def _rx(a):
    c, s = math.cos(a), math.sin(a)
    return [[1, 0, 0], [0, c, -s], [0, s, c]]


def _ry(a):
    c, s = math.cos(a), math.sin(a)
    return [[c, 0, s], [0, 1, 0], [-s, 0, c]]


def _rz(a):
    c, s = math.cos(a), math.sin(a)
    return [[c, -s, 0], [s, c, 0], [0, 0, 1]]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def mv(a, v):
    return [sum(a[i][k] * v[k] for k in range(3)) for i in range(3)]


def tr(a):
    return [[a[j][i] for j in range(3)] for i in range(3)]


def rot(r):
    """Euler degrees [x, y, z] -> matrix Rx*Ry*Rz (CFrame.Angles)."""
    x, y, z = (math.radians(v) for v in r)
    return mm(_rx(x), mm(_ry(y), _rz(z)))


def euler(R):
    """Matrix -> Euler degrees for Rx*Ry*Rz."""
    sb = max(-1.0, min(1.0, R[0][2]))
    b = math.asin(sb)
    if abs(sb) < 0.9999:
        a = math.atan2(-R[1][2], R[2][2])
        c = math.atan2(-R[0][1], R[0][0])
    else:  # gimbal: fold everything into x
        a = math.atan2(R[2][1], R[1][1])
        c = 0.0
    return [round(math.degrees(v), 1) for v in (a, b, c)]


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def sub(a, b):
    return [x - y for x, y in zip(a, b)]


def scl(a, s):
    return [x * s for x in a]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def norm(a):
    n = math.sqrt(dot(a, a)) or 1.0
    return [x / n for x in a]


def cols(x, y, z):
    return [[x[0], y[0], z[0]], [x[1], y[1], z[1]], [x[2], y[2], z[2]]]


def D(f=0.0, u=0.0, r=0.0):
    """Direction from forward / up / right amounts (Roblox: forward = -Z)."""
    return norm([r, u, -f])


def S(side, f=0.0, u=0.0, o=0.0):
    """Side-relative direction: o = outward (to that arm's side), negative o = across the body."""
    return D(f, u, o if side in ("R", "Right", 1) else -o)


# ----------------------------------------------------------------------------------------------- rig (= preview_anim.py)
PIV = {"LowerTorso": [0, -0.8, 0], "UpperTorso": [0, -0.6, 0], "Head": [0, 1.0, 0],
       "RightUpperArm": [1.5, 0.75, 0], "LeftUpperArm": [-1.5, 0.75, 0],
       "RightUpperLeg": [0.5, -1.0, 0], "LeftUpperLeg": [-0.5, -1.0, 0]}
THIGH, SHIN = 1.0, 0.75
ANKLE_Y = -2.75


def _swing(a, b):
    """Minimal rotation taking unit a onto unit b (Rodrigues)."""
    v = cross(a, b)
    c = dot(a, b)
    if c < -0.9999:  # opposite: turn about X (a forward raise carried on overhead)
        return rot([180, 0, 0])
    k = 1.0 / (1.0 + c)
    vx = [[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]
    vx2 = mm(vx, vx)
    return [[(1 if i == j else 0) + vx[i][j] + vx2[i][j] * k for j in range(3)] for i in range(3)]


def _arm_from_dirs(up, fore, hint=None):
    """Upper-arm rotation whose bone points along `up`. The elbow hinge (local X) is the natural one (minimal
    swing from rest, no twist) for near-straight arms, and is turned to bend the forearm onto `fore` once the
    elbow is clearly bent. Keeps Euler values small, so keys interpolate cleanly."""
    up, fore = norm(up), norm(fore)
    flex = math.degrees(math.acos(max(-1, min(1, dot(up, fore)))))
    x = mv(_swing([0, -1, 0], up), [1, 0, 0])
    if flex > 20:
        x = norm(cross(up, fore))
    x = norm(sub(x, scl(up, dot(x, up))))
    y = scl(up, -1)
    z = cross(x, y)
    return cols(x, y, z), min(flex, 150.0)


def _wrist(p):
    """Forearm twist (Y, within +-100) and wrist bend (X, within +-80) that point the hand's -Z along local p.
    Prefers small twists: 0.05 deg of aim error is traded per degree of twist (stops 180-degree flips when the
    tool is nearly in line with the forearm)."""
    exact = math.degrees(math.atan2(-p[0], -p[2]))
    best = None
    for t in [float(x) for x in range(-100, 101, 5)] + ([exact] if abs(exact) <= 100 else []):
        q = mv(_ry(-math.radians(t)), p)
        w = max(-80.0, min(80.0, math.degrees(math.atan2(q[1], -q[2]))))
        d = mv(mm(_ry(math.radians(t)), _rx(math.radians(w))), [0, 0, -1])
        err = math.degrees(math.acos(max(-1, min(1, dot(d, p)))))
        score = err + 0.08 * abs(t)
        if best is None or score < best[0]:
            best = (score, t, w)
    return round(best[1], 1), round(best[2], 1)


def arm_ik(side, up, fore=None, prop=None, frame=None):
    """Arm joints from bone directions given in the UpperTorso frame (or world if `frame` = UpperTorso world
    rotation). `prop` = direction the held tool should point (tools point along the hand's -Z)."""
    s = "Right" if side in ("R", "Right", 1) else "Left"
    if frame is not None:
        ft = tr(frame)
        up = mv(ft, up)
        fore = mv(ft, fore) if fore else None
        prop = mv(ft, prop) if prop else None
    fore = fore or up
    # default hinge: elbow points down/back, so a straight arm bends the forearm forward/up
    Ru, flex = _arm_from_dirs(up, fore)
    if flex <= 3:
        flex = 0.0
    out = {s + "UpperArm": {"r": euler(Ru)}}
    twist, wrist = 0.0, 0.0
    if prop is not None:
        F0 = mm(Ru, rot([flex, 0, 0]))
        twist, wrist = _wrist(mv(tr(F0), norm(prop)))
    out[s + "LowerArm"] = {"r": [round(flex, 1), round(twist, 1), 0]}
    out[s + "Hand"] = {"r": [round(wrist, 1), 0, 0]}
    return out


def leg_ik(side, root_p, root_r, foot=(None, 0.0), lift=0.0, yaw=0.0, toe=0.0, knee_out=0.0):
    """Planted-foot leg IK. foot = (x, z) world ankle target on the floor (x None = hip width), lift = ankle
    height above the floor, yaw = foot turn (deg, +left), toe = foot pitch (deg, + toes down / on tiptoe),
    knee_out = knee splay (deg)."""
    s = "Right" if side in ("R", "Right", 1) else "Left"
    sx = 0.5 if s == "Right" else -0.5
    fx = sx if foot[0] is None else foot[0]
    A = [fx, ANKLE_Y + lift, foot[1]]
    Rl = rot(root_r)
    piv = PIV["LowerTorso"]
    hip_local = PIV[s + "UpperLeg"]
    hip_w = add(add(piv, root_p), mv(Rl, sub(hip_local, piv)))
    v = mv(tr(Rl), sub(A, hip_w))
    d = math.sqrt(dot(v, v))
    d = max(abs(THIGH - SHIN) + 0.05, min(THIGH + SHIN - 0.002, d))
    vh = norm(v)
    cos_a = (THIGH ** 2 + d ** 2 - SHIN ** 2) / (2 * THIGH * d)
    alpha = math.acos(max(-1, min(1, cos_a)))
    k = mv(rot([0, 0, (knee_out if s == "Right" else -knee_out)]), [0, 0, -1])  # knee points forward (-Z)
    k = mv(rot([0, yaw * 0.6, 0]), k)
    u = norm(sub(k, scl(vh, dot(k, vh))))
    dt = add(scl(vh, math.cos(alpha)), scl(u, math.sin(alpha)))
    ds = norm(sub(scl(vh, d), scl(dt, THIGH)))
    bend = math.degrees(math.acos(max(-1, min(1, dot(dt, ds)))))
    if bend > 2:
        x = norm(cross(ds, dt))
    else:
        x = norm(cross(k, scl(dt, -1))) if abs(dot(k, dt)) < 0.99 else [1, 0, 0]
        x = scl(x, -1) if x[0] < 0 else x
    y = scl(dt, -1)
    Rh = cols(x, y, cross(x, y))
    Rk = rot([-bend, 0, 0])
    Rshin_w = mm(Rl, mm(Rh, Rk))
    Rfoot_w = mm(rot([0, yaw, 0]), rot([-toe, 0, 0]))
    Ra = mm(tr(Rshin_w), Rfoot_w)
    return {s + "UpperLeg": {"r": euler(Rh)}, s + "LowerLeg": {"r": [round(-bend, 1), 0, 0]},
            s + "Foot": {"r": euler(Ra)}}


# ----------------------------------------------------------------------------------------------- pose builder
class Pose:
    """Chainable pose builder. Values are degrees / studs, Roblox axes (see FORMAT.md)."""

    def __init__(self, src=None):
        self.j = {k: {kk: list(vv) for kk, vv in v.items()} for k, v in (src.j if src else {}).items()}
        self._root = (list(src._root[0]), list(src._root[1])) if src else ([0, 0, 0], [0, 0, 0])
        self._torso = list(src._torso) if src else [0, 0, 0]
        self._legs = dict(src._legs) if src and src._legs else None
        self._arms = dict(src._arms) if src and src._arms else None

    def copy(self):
        return Pose(self)

    def set(self, joint, r=None, p=None):
        e = self.j.setdefault(joint, {})
        if r is not None:
            e["r"] = [round(float(v), 1) for v in r]
        if p is not None:
            e["p"] = [round(float(v), 3) for v in p]
        return self

    def root(self, y=0.0, rx=0.0, ry=0.0, rz=0.0):
        self._root = ([0, y, 0], [rx, ry, rz])
        return self.set("LowerTorso", r=[rx, ry, rz], p=[0, y, 0])

    def torso(self, rx=0.0, ry=0.0, rz=0.0):
        self._torso = [rx, ry, rz]
        return self.set("UpperTorso", r=[rx, ry, rz])

    def head(self, rx=0.0, ry=0.0, rz=0.0, stab=0.0):
        """stab (0..1) counter-rotates against the torso so the eyes stay on target (overlapping action)."""
        t = self._torso
        return self.set("Head", r=[rx - stab * t[0], ry - stab * t[1], rz - stab * t[2]])

    def frame(self, upper_only=False):
        """World rotation of UpperTorso (for world-space arm directions)."""
        Rt = rot(self._torso)
        return Rt if upper_only else mm(rot(self._root[1]), Rt)

    def arm(self, side, up, fore=None, prop=None, world=False, upper_only=False, prop_world=False):
        """Arm from bone directions in the chest frame (world=True: in world space). prop_world=True gives
        only the tool direction in world space (e.g. a javelin that must point at the target)."""
        if prop_world and not world and prop is not None:
            prop = mv(tr(self.frame(upper_only)), prop)
        fore = fore or up
        if world:
            ft = tr(self.frame(upper_only))
            up, fore = mv(ft, up), mv(ft, fore)
            prop = mv(ft, prop) if prop is not None else None
        self._arms = dict(self._arms or {})
        self._arms["R" if side in ("R", "Right", 1) else "L"] = (norm(up), norm(fore), norm(prop) if prop else None)
        for k, v in arm_ik(side, up, fore, prop).items():
            self.set(k, r=v["r"])
        return self

    def reach(self, side, target, pole=None, prop=None, prop_world=False):
        """Put the hand centre on a point given in chest-local rest coordinates (see FACE, CHEST ...), elbow
        toward `pole` (default down/out/back)."""
        sx = 1.5 if side in ("R", "Right", 1) else -1.5
        sh = [sx, 0.75, 0.0]
        a, b = 0.9, 0.95
        v = sub(list(target), sh)
        d = max(0.35, min(a + b - 0.02, math.sqrt(dot(v, v))))
        vh = norm(v)
        pole = list(pole) if pole else [0.4 * (1 if sx > 0 else -1), -1.0, 0.3]
        u = sub(pole, scl(vh, dot(pole, vh)))
        u = norm(u) if dot(u, u) > 1e-6 else [0, -1, 0]
        ca = max(-1, min(1, (a * a + d * d - b * b) / (2 * a * d)))
        al = math.acos(ca)
        up = add(scl(vh, math.cos(al)), scl(u, math.sin(al)))
        elbow = add(sh, scl(up, a))
        fore = norm(sub(add(sh, scl(vh, d)), elbow))
        return self.arm(side, up, fore, prop, prop_world=prop_world)

    def arm_raw(self, side, u, l=(0, 0, 0), h=(0, 0, 0)):
        s = "Right" if side in ("R", "Right", 1) else "Left"
        return self.set(s + "UpperArm", r=u).set(s + "LowerArm", r=l).set(s + "Hand", r=h)

    def legs(self, r=(None, 0.0), l=(None, 0.0), rlift=0.0, llift=0.0, ryaw=0.0, lyaw=0.0, rtoe=0.0, ltoe=0.0,
             knee_out=0.0):
        self._legs = dict(r=(0.5 if r[0] is None else r[0], r[1]), l=(-0.5 if l[0] is None else l[0], l[1]),
                          rlift=rlift, llift=llift, ryaw=ryaw, lyaw=lyaw, rtoe=rtoe, ltoe=ltoe, knee_out=knee_out)
        p, rr = self._root
        for side, f, lift, yaw, toe in (("R", r, rlift, ryaw, rtoe), ("L", l, llift, lyaw, ltoe)):
            for k, v in leg_ik(side, p, rr, f, lift, yaw, toe, knee_out).items():
                self.set(k, r=v["r"])
        return self

    def leg_raw(self, side, u, l=(0, 0, 0), f=(0, 0, 0)):
        s = "Right" if side in ("R", "Right", 1) else "Left"
        return self.set(s + "UpperLeg", r=u).set(s + "LowerLeg", r=l).set(s + "Foot", r=f)

    def upper(self):
        """Only waist-up joints (for mask = upper)."""
        q = self.copy()
        q.j = {k: v for k, v in q.j.items() if k in UPPER}
        return q

    def nudge(self, joint, dr=(0, 0, 0), dp=None):
        e = self.j.setdefault(joint, {})
        e["r"] = [round(a + b, 1) for a, b in zip(e.get("r", [0, 0, 0]), dr)]
        if dp is not None:
            e["p"] = [round(a + b, 3) for a, b in zip(e.get("p", [0, 0, 0]), dp)]
        return self

    def dict(self):
        out = {}
        for k, v in self.j.items():
            e = {}
            if "r" in v:
                e["r"] = v["r"]
            if "p" in v and any(abs(x) > 1e-6 for x in v["p"]):
                e["p"] = v["p"]
            if "r" not in e and "p" not in e:
                e["r"] = [0, 0, 0]
            out[k] = e
        return out


def _mix(x, y, w):
    if isinstance(x, (tuple, list)):
        return tuple(_mix(a, b, w) for a, b in zip(x, y))
    return x + (y - x) * w


def lerp_pose(a, b, w):
    """Blend two Poses (w may exceed 1 to extrapolate: 'press deeper'). Joints blend in Euler space; if both
    poses were built with .legs(), the legs are re-solved with blended root and foot targets so feet stay
    planted."""
    q = a.copy()
    for k in set(a.j) | set(b.j):
        ea, eb = a.j.get(k, {}), b.j.get(k, {})
        r = [x + (y - x) * w for x, y in zip(ea.get("r", [0, 0, 0]), eb.get("r", [0, 0, 0]))]
        p = [x + (y - x) * w for x, y in zip(ea.get("p", [0, 0, 0]), eb.get("p", [0, 0, 0]))]
        q.set(k, r=r, p=p)
    q._root = (list(_mix(a._root[0], b._root[0], w)), list(_mix(a._root[1], b._root[1], w)))
    q._torso = list(_mix(a._torso, b._torso, w))
    if a._legs and b._legs:
        q.legs(**{k: _mix(a._legs[k], b._legs[k], w) for k in a._legs})
    for side in ("R", "L"):
        ea, eb = (a._arms or {}).get(side), (b._arms or {}).get(side)
        if ea and eb:
            up = norm(_mix(ea[0], eb[0], w))
            fo = norm(_mix(ea[1], eb[1], w))
            pr = norm(_mix(ea[2], eb[2], w)) if ea[2] and eb[2] else None
            q.arm(side, up, fo, pr)
    return q


# ----------------------------------------------------------------------------------------------- common bodies
def stand(depth=0.0, lean=0.0, width=0.0, fwd_foot="R", stride=0.0, turn=0.0):
    """Planted base: root sink `depth` (studs, + = lower), body `lean` (deg, + = forward), stance `width`
    (extra studs per foot), `stride` (front foot forward / back foot back, studs), root `turn` (deg, + = left)."""
    p = Pose().root(y=-depth, rx=-lean, ry=turn)
    fz, bz = -stride, stride * 0.8
    rz, lz = (fz, bz) if fwd_foot == "R" else (bz, fz)
    return p.legs(r=(0.5 + width, rz), l=(-0.5 - width, lz), ryaw=-turn * 0.5 - 8, lyaw=-turn * 0.5 + 8)


def kneel(down="R", depth=1.15, lean=10.0, turn=0.0):
    """One knee down (`down` side), the other foot planted forward."""
    p = Pose().root(y=-depth, rx=-lean, ry=turn)
    back = dict(foot=(0.55, 0.95), lift=0.22, toe=60.0)
    front = dict(foot=(-0.55, -0.75), lift=0.0, toe=0.0)
    if down != "R":
        back["foot"], front["foot"] = (-0.55, 0.95), (0.55, -0.75)
    r, l = (back, front) if down == "R" else (front, back)
    return p.legs(r=r["foot"], l=l["foot"], rlift=r["lift"], llift=l["lift"], rtoe=r["toe"], ltoe=l["toe"],
                  ryaw=-6, lyaw=6)


# chest-local rest-space points for reach()
FACE, MOUTH, CHEST, BELT = (0, 1.5, -0.75), (0, 1.3, -0.75), (0, 0.3, -0.75), (0, -0.45, -0.75)
R_EYE, L_EYE = (0.3, 1.65, -0.75), (-0.3, 1.65, -0.75)
R_TEMPLE, L_TEMPLE = (0.65, 1.7, -0.15), (-0.65, 1.7, -0.15)
R_SHOULDER, L_SHOULDER = (1.1, 0.75, -0.55), (-1.1, 0.75, -0.55)


# ----------------------------------------------------------------------------------------------- animation container
REGISTRY = []      # every Anim written this run, for the spec builder
CONSTELLATIONS = {}  # name -> dict(title, grade, epithet, style, weapon_note, folder)


def constellation(key, title, grade, epithet, style_text, folder, prop_text):
    CONSTELLATIONS[key] = dict(key=key, title=title, grade=grade, epithet=epithet, style=style_text,
                               folder=folder, props=prop_text)


class Anim:
    def __init__(self, name, length, weapon="none", mask="full", priority="Action", style="God Tier",
                 loop=False, group=None, kind="Ability", ability=None, const=None):
        assert weapon in WEAPONS, weapon
        self.name, self.length, self.weapon, self.mask = name, round(length, 3), weapon, mask
        self.priority, self.style, self.loop = priority, style, loop
        self.group, self.kind, self.ability, self.const = group, kind, ability or name, const
        self.keys, self.markers = [], []
        self.intent = self.tell = self.vfx = self.sfx = self.cam = self.timing = ""

    # keys -------------------------------------------------------------------------------------------------
    def key(self, t, pose, ease="Cubic", dir="InOut"):
        d = pose.upper().dict() if self.mask == "upper" else pose.dict()
        self.keys.append({"t": round(min(max(t, 0.0), self.length), 3), "ease": ease, "dir": dir, "pose": d,
                          "_pose": pose})
        return self

    def hold(self, t0, t1, pose, drift=None, ease="Cubic", dir="InOut"):
        """A held pose that stays alive: the second key adds a small `drift` Pose delta (coiling tighter)."""
        self.key(t0, pose, ease, dir)
        self.key(t1, drift if drift is not None else pose, "Linear", "In")
        return self

    def mark(self, t, name):
        self.markers.append({"t": round(min(max(t, 0.0), self.length), 3), "name": name})
        return self

    def spec(self, intent="", tell="", vfx="", sfx="", cam="", timing=""):
        self.intent, self.tell, self.vfx, self.sfx, self.cam = intent, tell, vfx, sfx, cam
        if timing:
            self.timing = timing
        return self

    # output -----------------------------------------------------------------------------------------------
    def _validate(self):
        ks = sorted(self.keys, key=lambda k: k["t"])
        assert ks and ks[0]["t"] == 0.0, f"{self.name}: first key must be t=0"
        assert abs(ks[-1]["t"] - self.length) < 1e-6, f"{self.name}: last key must be t=length"
        for k in ks:
            for j, v in k["pose"].items():
                assert j in JOINTS, f"{self.name}: bad joint {j}"
                if self.mask == "upper":
                    assert j in UPPER, f"{self.name}: lower joint {j} in upper mask"
                for x in v.get("r", []) + v.get("p", []):
                    assert math.isfinite(x)
                if "p" in v:
                    assert all(abs(x) <= 2.0 for x in v["p"]), f"{self.name}: p out of range {v['p']}"
                    if j != "LowerTorso":
                        raise AssertionError(f"{self.name}: p on {j}")
                    assert abs(v["p"][0]) < 1e-6 and abs(v["p"][2]) < 1e-6, f"{self.name}: root travel"
        if self.loop:
            assert ks[0]["pose"] == ks[-1]["pose"], f"{self.name}: loop first != last"
        for m in self.markers:
            n = m["name"]
            assert n in STD_MARKERS or n.startswith("VFX_") or n.startswith("SFX_"), f"{self.name}: marker {n}"
        names = [m["name"] for m in self.markers]
        for a, b in (("HitStart", "HitEnd"), ("IFrameStart", "IFrameEnd"), ("ParryStart", "ParryEnd")):
            assert names.count(a) == names.count(b), f"{self.name}: unpaired {a}/{b}"
        if self.kind == "Ultimate":
            assert 0.8 <= self.length <= 1.5, f"{self.name}: ultimate length {self.length}"
            first = min([m["t"] for m in self.markers if m["name"] in ("Release", "HitStart")] or [99])
            assert 0.6 <= first <= 1.2, f"{self.name}: ultimate telegraph {first}"
        return ks

    def notes(self):
        parts = [self.intent]
        if self.timing:
            parts.append("TIMING: " + self.timing)
        if self.tell:
            parts.append("TELL: " + self.tell)
        if self.vfx:
            parts.append("VFX: " + self.vfx)
        if self.sfx:
            parts.append("SFX: " + self.sfx)
        if self.cam:
            parts.append("CAMERA: " + self.cam)
        return " ".join(p.strip() for p in parts if p)

    @staticmethod
    def _unwrap(prev, e):
        alt = [e[0] + 180, 180 - e[1], e[2] + 180]
        best = None
        for cand in (e, alt):
            c = [v + 360 * round((pv - v) / 360) for v, pv in zip(cand, prev)]
            dd = sum((v - pv) ** 2 for v, pv in zip(c, prev))
            if best is None or dd < best[0] - 1e-6:
                best = (dd, [round(v, 1) for v in c])
        return best[1]

    @staticmethod
    def _swing_deg(pa, pb):
        worst = 0.0
        for side in ("R", "L"):
            ea, eb = (pa._arms or {}).get(side), (pb._arms or {}).get(side)
            if ea and eb:
                for va, vb in zip(ea, eb):
                    if va and vb:
                        worst = max(worst, math.degrees(math.acos(max(-1, min(1, dot(va, vb))))))
        return worst

    def _breakdowns(self, threshold=50.0, passes=2):
        """Insert IK-blended in-betweens where an arm or tool swings more than `threshold` degrees between
        two keys, so Euler interpolation (preview) and CFrame slerp (Roblox) both follow the intended arc. The
        in-between sits where the segment's easing reaches 50%, and the easing is split to keep the timing."""
        split = {("Cubic", "InOut"): (0.5, ("Cubic", "In"), ("Cubic", "Out")),
                 ("Cubic", "Out"): (0.206, ("Linear", "In"), ("Cubic", "Out")),
                 ("Cubic", "In"): (0.794, ("Cubic", "In"), ("Linear", "In")),
                 ("Linear", "In"): (0.5, ("Linear", "In"), ("Linear", "In"))}
        for _ in range(passes):
            ks = sorted(self.keys, key=lambda k: k["t"])
            out = []
            for a, b in zip(ks, ks[1:]):
                out.append(a)
                pa, pb = a.get("_pose"), b.get("_pose")
                sp = split.get((a["ease"], a["dir"]))
                if pa is None or pb is None or sp is None or b["t"] - a["t"] < 0.05:
                    continue
                if self._swing_deg(pa, pb) <= threshold:
                    continue
                frac, e1, e2 = sp
                mid = lerp_pose(pa, pb, 0.5)
                a["ease"], a["dir"] = e1
                d = mid.upper().dict() if self.mask == "upper" else mid.dict()
                out.append({"t": round(a["t"] + (b["t"] - a["t"]) * frac, 3), "ease": e2[0], "dir": e2[1],
                            "pose": d, "_pose": mid})
            out.append(ks[-1])
            self.keys = out

    def _unwrap_keys(self, ks):
        last = {}
        for k in ks:
            for j, v in k["pose"].items():
                if "r" in v:
                    if j in last:
                        v["r"] = self._unwrap(last[j], v["r"])
                    elif any(abs(x) > 180 for x in v["r"]):
                        v["r"] = self._unwrap([0, 0, 0], v["r"])
                    last[j] = v["r"]
        return ks

    def frames(self, seq):
        """Grade ??? helper: (t, Pose) pairs as Constant-eased frames (the pose snaps, nothing travels)."""
        for t, pose in seq:
            self.key(t, pose, "Constant", "In")
        return self

    def write(self):
        self._breakdowns()
        ks = self._validate()
        self._unwrap_keys(ks)
        out = {"name": self.name, "length": self.length, "loop": self.loop, "priority": self.priority,
               "mask": self.mask, "weapon": self.weapon, "style": self.style,
               "markers": sorted(self.markers, key=lambda m: m["t"]),
               "keys": [], "notes": self.notes()}
        for i, k in enumerate(ks):
            e = {"t": k["t"]}
            if i < len(ks) - 1:
                e["ease"] = k["ease"]
                if k["ease"] not in ("Linear", "Constant"):
                    e["dir"] = k["dir"]
            e["pose"] = k["pose"]
            out["keys"].append(e)
        path = os.path.join(DATA, self.group, self.name + ".json")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            json.dump(out, f, indent=1)
        self.path = path
        REGISTRY.append(self)
        return path


# ----------------------------------------------------------------------------------------------- style templates
def god_release(A, t_build, t_hold, t_snap, rest, coil, coil2, strike, settle, hitstop=0.1, snap=0.06,
                end=None):
    """God Tier beat. rest -> (slow Cubic InOut build) -> coil @t_build -> (held, pressing deeper) coil2 @t_hold
    -> (Linear snap, `snap` s) strike @t_snap -> hit-stop hold `hitstop` s -> (slow Cubic Out) settle -> rest.
    Returns the strike time (the Release / HitStart moment)."""
    A.key(0.0, rest, "Cubic", "InOut")
    A.key(t_build, coil, "Cubic", "InOut")
    A.key(t_hold, coil2, "Linear", "In")
    A.key(t_snap, strike, "Linear", "In")
    A.key(t_snap + hitstop, strike, "Cubic", "Out")
    end = A.length if end is None else end
    t_set = t_snap + hitstop + (end - t_snap - hitstop) * 0.55
    A.key(t_set, settle, "Cubic", "InOut")
    A.key(end, rest, "Cubic", "InOut")
    return t_snap


def sample_track(keys, joint, t):
    """Interpolate one joint at time t over sorted keys (same rules as the preview; Cubic approximation)."""
    tr_ = [(k["t"], k["pose"][joint], k["ease"], k["dir"]) for k in keys if joint in k["pose"]]
    if not tr_:
        return None
    if t <= tr_[0][0]:
        return tr_[0][1]
    for (t0, v0, e, d), (t1, v1, _, _) in zip(tr_, tr_[1:]):
        if t0 <= t <= t1:
            a = (t - t0) / max(t1 - t0, 1e-6)
            if e == "Constant":
                a = 0.0
            elif e != "Linear":
                f = lambda x: x ** 3
                a = f(a) if d == "In" else (1 - f(1 - a) if d == "Out" else (f(2 * a) / 2 if a < 0.5 else 1 - f(2 * (1 - a)) / 2))
            out = {}
            for kk in ("r", "p"):
                if kk in v0 or kk in v1:
                    x0, x1 = v0.get(kk, [0, 0, 0]), v1.get(kk, [0, 0, 0])
                    out[kk] = [round(x + (y - x) * a, 1 if kk == "r" else 3) for x, y in zip(x0, x1)]
            return out
    return tr_[-1][1]


def wrongify(A, step=0.06, skip=0.25, repeat=0.12, seed=1, keep=(), until=None):
    """Grade ??? treatment. Resamples A's smooth keys every `step` s (jittered) and turns them into Constant-
    eased stutter frames. A fraction `skip` of frames are dropped (the motion jumps), `repeat` of them show the
    PREVIOUS frame again (a frame that comes back). Times in `keep` (key times, e.g. the impossible holds and the
    release) are always kept exactly so markers stay honest. `until` resamples only [0, until]; later keys are then
    added by hand (usually with Anim.frames)."""
    rng = random.Random(seed)
    A._breakdowns()
    ks = A._unwrap_keys(sorted(A.keys, key=lambda k: k["t"]))
    joints = sorted({j for k in ks for j in k["pose"]})
    end = A.length if until is None else until
    times, t = [0.0], 0.0
    while True:
        t += step * rng.uniform(0.6, 1.5)
        if t >= end - step * 0.5:
            break
        if rng.random() < skip:
            continue
        times.append(round(t, 3))
    times = sorted(set(times) | {round(x, 3) for x in keep} | {round(end, 3)})
    new, prev = [], None
    for t in times:
        pose = {}
        for j in joints:
            v = sample_track(ks, j, t)
            if v is not None:
                pose[j] = v
        if prev is not None and t not in keep and t != end and rng.random() < repeat:
            pose = prev
        new.append({"t": t, "ease": "Constant", "dir": "In", "pose": pose, "_pose": None})
        prev = pose
    # the last motion into the final key stays Constant too: the figure "arrives" without travelling
    A.keys = new
    return A


def beat(A, T, rest, coil, strike, coil2=None, settle=None, build=0.55, hitstop=0.1, snap=0.06, press=1.1,
         t_settle=None, end_pose=None):
    """The God Tier ability beat, release at T: rest -(slow Cubic InOut)-> coil at T*build -(held, pressing
    deeper)-> coil2 -(Linear snap over `snap` s)-> strike at T -(hit-stop `hitstop` s)-> settle -> rest at
    length. coil2 defaults to the coil pushed `press` x further from rest; settle to 40% recovered."""
    L = A.length
    coil2 = coil2 or lerp_pose(rest, coil, press)
    settle = settle or lerp_pose(strike, rest, 0.4)
    t_set = t_settle or (T + hitstop + (L - T - hitstop) * 0.5)
    A.key(0.0, rest, "Cubic", "InOut")
    A.key(T * build, coil, "Cubic", "InOut")
    A.key(T - snap, coil2, "Linear", "In")
    A.key(T, strike, "Linear", "In")
    A.key(T + hitstop, strike, "Cubic", "Out")
    A.key(t_set, settle, "Cubic", "InOut")
    A.key(L, end_pose or rest, "Cubic", "InOut")
    if not A.timing:
        A.timing = (f"{L:.2f} s. Build 0-{T * build:.2f} s, held telegraph to {T - snap:.2f} s, snap release at "
                    f"{T:.2f} s, hit-stop {T:.2f}-{T + hitstop:.2f} s, recovery to {L:.2f} s.")
    return T


def stance_loop(A, poses, ease="Cubic"):
    """Evenly spaced loop through poses, closing on the first (A.loop must be True)."""
    n = len(poses)
    for i, p in enumerate(poses + [poses[0]]):
        A.key(A.length * i / n, p, ease, "InOut")
    if not A.timing:
        A.timing = f"{A.length:.2f} s loop."
    return A
