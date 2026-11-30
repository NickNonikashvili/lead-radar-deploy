"""Shared authoring helpers for the AFTERSKY *Historical* constellation animations.

Everything here follows _Source/animation/FORMAT.md:
  * Roblox space: X = character's right, Y = up, Z = back (the character faces -Z).
  * Joint rotation r = CFrame.Angles(x, y, z) = Rx * Ry * Rz applied in the parent's frame at the joint pivot.
  * The rig pivots/lengths below are the same R15 proportions that preview_anim.py renders.

Parametric helpers:
  Pose.root / Pose.feet   leg IK that keeps the feet planted while the hips drop, lean or turn
  Pose.arm                arm IK: put a hand's grip at a point (chest or root space) and aim the held weapon
  Pose.head               head that stabilises against torso rotation (eyes stay on the opponent)
  Anim.at                 beats; arms lag the torso and the head lags half as much (overlapping action)
  Anim.build              mask filtering, loop closing, validation (key times, 180-degree flips, in-place root)
  Registry + write_spec   one Markdown spec generated from the same data as the JSON notes
"""
import json
import math
import os

ROOT = os.environ.get("AK_OUT", "/workspace/lead-radar-deploy/AFTERSKY_Assets")
DATA = os.path.join(ROOT, "Animations", "Data", "Constellations", "Historical")
SPEC = os.path.join(ROOT, "Animations", "Spec", "Constellations_Historical.md")

JOINTS = ["LowerTorso", "UpperTorso", "Head", "RightUpperArm", "RightLowerArm", "RightHand", "LeftUpperArm",
          "LeftLowerArm", "LeftHand", "RightUpperLeg", "RightLowerLeg", "RightFoot", "LeftUpperLeg",
          "LeftLowerLeg", "LeftFoot"]
UPPER = {"UpperTorso", "Head", "RightUpperArm", "RightLowerArm", "RightHand", "LeftUpperArm", "LeftLowerArm",
         "LeftHand"}
LOWER = set(JOINTS) - UPPER
ARMS = {"RightUpperArm", "RightLowerArm", "RightHand", "LeftUpperArm", "LeftLowerArm", "LeftHand"}
PARENT = {"LowerTorso": None, "UpperTorso": "LowerTorso", "Head": "UpperTorso",
          "RightUpperArm": "UpperTorso", "RightLowerArm": "RightUpperArm", "RightHand": "RightLowerArm",
          "LeftUpperArm": "UpperTorso", "LeftLowerArm": "LeftUpperArm", "LeftHand": "LeftLowerArm",
          "RightUpperLeg": "LowerTorso", "RightLowerLeg": "RightUpperLeg", "RightFoot": "RightLowerLeg",
          "LeftUpperLeg": "LowerTorso", "LeftLowerLeg": "LeftUpperLeg", "LeftFoot": "LeftLowerLeg"}
PIV = {"LowerTorso": (0, -0.8, 0), "UpperTorso": (0, -0.6, 0), "Head": (0, 1.0, 0),
       "RightUpperArm": (1.5, 0.75, 0), "RightLowerArm": (1.5, -0.15, 0), "RightHand": (1.5, -0.95, 0),
       "LeftUpperArm": (-1.5, 0.75, 0), "LeftLowerArm": (-1.5, -0.15, 0), "LeftHand": (-1.5, -0.95, 0),
       "RightUpperLeg": (0.5, -1.0, 0), "RightLowerLeg": (0.5, -2.0, 0), "RightFoot": (0.5, -2.75, 0),
       "LeftUpperLeg": (-0.5, -1.0, 0), "LeftLowerLeg": (-0.5, -2.0, 0), "LeftFoot": (-0.5, -2.75, 0)}
THIGH, SHIN = 1.0, 0.75
UARM, FARM, GRIP = 0.9, 0.8, 0.25
WEAPONS = {"none", "sword", "katana", "greatsword", "axe", "hammer", "dagger", "dual_dagger", "spear", "scythe",
           "bow", "crossbow", "pistol", "dual_pistol", "musket", "fist", "staff", "lantern", "tome", "sword_shield"}
PRIORITIES = {"Core", "Idle", "Movement", "Action", "Action2", "Action3", "Action4"}
WARNINGS = []

# ----------------------------------------------------------------------------------------------- vector maths
I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def add(*vs):
    return tuple(sum(c) for c in zip(*vs))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def scl(a, s):
    return tuple(x * s for x in a)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def norm(a):
    return math.sqrt(dot(a, a))


def unit(a, fallback=(0, 0, -1)):
    n = norm(a)
    return scl(a, 1 / n) if n > 1e-9 else unit(fallback) if fallback != a else (0, 0, -1)


def perp(a, n):
    """Component of a perpendicular to unit vector n."""
    return sub(a, scl(n, dot(a, n)))


def mm(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)) for i in range(3))


def mv(A, v):
    return tuple(sum(A[i][k] * v[k] for k in range(3)) for i in range(3))


def tr(A):
    return tuple(tuple(A[j][i] for j in range(3)) for i in range(3))


def cols(x, y, z):
    return tuple((x[i], y[i], z[i]) for i in range(3))


def _rx(a):
    c, s = math.cos(a), math.sin(a)
    return ((1, 0, 0), (0, c, -s), (0, s, c))


def _ry(a):
    c, s = math.cos(a), math.sin(a)
    return ((c, 0, s), (0, 1, 0), (-s, 0, c))


def _rz(a):
    c, s = math.cos(a), math.sin(a)
    return ((c, -s, 0), (s, c, 0), (0, 0, 1))


def E(x, y, z):
    """Roblox CFrame.Angles(rad x, rad y, rad z) as a 3x3 matrix (Rx * Ry * Rz)."""
    return mm(mm(_rx(math.radians(x)), _ry(math.radians(y))), _rz(math.radians(z)))


def to_euler(R):
    sb = max(-1.0, min(1.0, R[0][2]))
    b = math.asin(sb)
    if abs(sb) < 0.99999:
        a = math.atan2(-R[1][2], R[2][2])
        c = math.atan2(-R[0][1], R[0][0])
    else:
        a = math.atan2(R[2][1], R[1][1])
        c = 0.0
    return (math.degrees(a), math.degrees(b), math.degrees(c))


def rot_angle(R1, R2):
    R = mm(tr(R1), R2)
    c = (R[0][0] + R[1][1] + R[2][2] - 1) / 2
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


def lerp3(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


# ----------------------------------------------------------------------------------------------- pose
class Pose:
    """A full or partial R15 pose. r = Euler degrees per joint, p = studs (LowerTorso only, by convention)."""

    def __init__(self, src=None):
        self.r = dict(src.r) if src else {}
        self.p = dict(src.p) if src else {}
        self.rargs = dict(src.rargs) if src else dict(y=0.0, rx=0.0, ry=0.0, rz=0.0)
        self.fargs = dict(src.fargs) if (src and src.fargs) else None

    def copy(self):
        return Pose(self)

    # -- raw access
    def set(self, j, r=None, p=None):
        assert j in PARENT, j
        if r is not None:
            self.r[j] = tuple(float(v) for v in r)
        if p is not None:
            self.p[j] = tuple(float(v) for v in p)
        elif j not in self.p and j == "LowerTorso":
            self.p[j] = (0.0, 0.0, 0.0)
        return self

    def nudge(self, j, dr=(0, 0, 0), dp=None):
        r = self.r.get(j, (0, 0, 0))
        self.r[j] = add(r, dr)
        if dp is not None:
            self.p[j] = add(self.p.get(j, (0, 0, 0)), dp)
        return self

    def R(self, j):
        return E(*self.r.get(j, (0, 0, 0)))

    def world(self, j, upper_only=False):
        """(R, t) so that a rest-space point x maps to R x + t in HumanoidRootPart space."""
        par = PARENT[j]
        if par is None or (upper_only and j == "UpperTorso"):
            Rp, tp = I3, (0.0, 0.0, 0.0)
        else:
            Rp, tp = self.world(par, upper_only)
        if upper_only and j == "LowerTorso":
            return I3, (0.0, 0.0, 0.0)
        R = self.R(j)
        p = self.p.get(j, (0, 0, 0))
        pv = PIV[j]
        off = add(pv, p, scl(mv(R, pv), -1))
        return mm(Rp, R), add(mv(Rp, off), tp)

    def point(self, j, x, upper_only=False):
        R, t = self.world(j, upper_only)
        return add(mv(R, x), t)

    # -- body
    def root(self, y=0.0, rx=0.0, ry=0.0, rz=0.0):
        """Hip height offset (studs, negative = crouch) and whole-body lean/turn (degrees)."""
        self.rargs = dict(y=y, rx=rx, ry=ry, rz=rz)
        self.set("LowerTorso", r=(rx, ry, rz), p=(0, y, 0))
        return self

    def reroot(self, dy=0.0, drx=0.0, dry=0.0, drz=0.0, **feet_kw):
        """Move the hips relative to the current root and re-solve the planted feet (same targets unless
        overridden). Arms/torso/head are left as they are (re-aim them afterwards if needed)."""
        a = self.rargs
        self.root(a["y"] + dy, a["rx"] + drx, a["ry"] + dry, a["rz"] + drz)
        fa = dict(self.fargs or {})
        fa.update(feet_kw)
        self.feet(**fa)
        return self

    def torso(self, x=0.0, y=0.0, z=0.0):
        self.set("UpperTorso", r=(x, y, z))
        return self

    def feet(self, r=(0, 0, 0), l=(0, 0, 0), w=0.1, ryaw=None, lyaw=None, rpitch=0.0, lpitch=0.0, free=()):
        """Leg IK. r/l = (dx, dz, lift) offsets of each ankle from its rest spot (dz < 0 = forward),
        w = extra half-width of the stance. Feet stay flat (or pitched by r/lpitch) in root space whatever the
        hips do. Joints listed in `free` ('R'/'L') are skipped (set them by hand for kicks and jumps)."""
        self.fargs = dict(r=r, l=l, w=w, ryaw=ryaw, lyaw=lyaw, rpitch=rpitch, lpitch=lpitch, free=free)
        Rlt, tlt = self.world("LowerTorso")
        root_yaw = self.r.get("LowerTorso", (0, 0, 0))[1]
        for side, sgn, off, yaw, pitch in (("Right", 1, r, ryaw, rpitch), ("Left", -1, l, lyaw, lpitch)):
            if side[0] in free:
                continue
            dx, dz, lift = (tuple(off) + (0, 0, 0))[:3]
            tgt = (sgn * (0.5 + w) + dx, -2.75 + lift, dz)
            loc = add(mv(tr(Rlt), sub(tgt, tlt)), (0, 0, 0))
            v = sub(loc, PIV[side + "UpperLeg"])
            d = norm(v)
            if d > THIGH + SHIN - 0.002:
                WARNINGS.append(f"leg {side} overreach {d:.3f} (target {tuple(round(q, 2) for q in tgt)})")
                d = THIGH + SHIN - 0.002
            ck = (d * d - THIGH ** 2 - SHIN ** 2) / (2 * THIGH * SHIN)
            k = math.acos(max(-1.0, min(1.0, ck)))
            A = THIGH + SHIN * math.cos(k)
            c = math.asin(max(-1.0, min(1.0, v[0] / A)))
            yp, zp = -A * math.cos(c), SHIN * math.sin(k)
            a = math.atan2(v[2], v[1]) - math.atan2(zp, yp)
            a = (a + math.pi) % (2 * math.pi) - math.pi
            ul = (math.degrees(a), 0.0, math.degrees(c))
            ll = (-math.degrees(k), 0.0, 0.0)
            self.set(side + "UpperLeg", r=ul)
            self.set(side + "LowerLeg", r=ll)
            fy = root_yaw if yaw is None else yaw
            Rw = mm(mm(Rlt, E(*ul)), E(*ll))
            self.set(side + "Foot", r=to_euler(mm(tr(Rw), E(pitch, fy, 0))))
        return self

    def leg(self, side, hip=(0, 0, 0), knee=0.0, foot=(0, 0, 0)):
        """FK leg for kicks, jumps and seated riding."""
        s = "Right" if side == "R" else "Left"
        self.set(s + "UpperLeg", r=hip)
        self.set(s + "LowerLeg", r=(knee, 0, 0))
        self.set(s + "Foot", r=foot)
        return self

    def arm(self, side, grip, wdir=None, space="chest", pole=None, roll=0.0, hand=None, wspace=None):
        """Arm IK. grip = where the hand's grip point goes; wdir = where the held tool points (None = open hand
        continuing the forearm, or `hand` Euler). space 'chest' = UpperTorso rest space (moves with the torso),
        'root' = HumanoidRootPart space. pole = direction the elbow points (chest space)."""
        sgn = 1 if side == "R" else -1
        s = "Right" if side == "R" else "Left"
        S = PIV[s + "UpperArm"]
        wspace = wspace or space
        Rut, tut = self.world("UpperTorso")
        if space == "root":
            grip = mv(tr(Rut), sub(grip, tut))
        if wdir is not None and wspace == "root":
            wdir = mv(tr(Rut), wdir)
        auto = pole is None
        prev = self.R(s + "UpperArm") if (s + "UpperArm") in self.r else None
        pole = unit(pole if pole is not None else (sgn * 0.7, -0.8, 0.8))
        f = unit(sub(grip, S), (0, -1, 0))
        Zh = Yh = Xh = None
        for it in range(5):
            if auto and prev is not None and it == 2:
                pole = _best_pole(S, wrist, prev, sgn)
            if wdir is not None:
                Zh = scl(unit(wdir), -1)
                Yh = unit(perp(scl(f, -1), Zh), perp((0, 1, 0.01), Zh))
                if roll:
                    Xh0 = cross(Yh, Zh)
                    cr, sr = math.cos(math.radians(roll)), math.sin(math.radians(roll))
                    Yh = add(scl(Yh, cr), scl(Xh0, sr))
                Xh = cross(Yh, Zh)
                wrist = add(grip, scl(Yh, GRIP))
            else:
                wrist = sub(grip, scl(f, GRIP))
            Rs, e, Epos, Wc = _two_bone(S, wrist, pole)
            f = unit(sub(Wc, Epos), f)
        if norm(sub(wrist, S)) > UARM + FARM + 0.08:
            WARNINGS.append(f"arm {side} overreach {norm(sub(wrist, S)):.2f} (grip {tuple(round(q, 2) for q in grip)})")
        self.set(s + "UpperArm", r=to_euler(Rs))
        self.set(s + "LowerArm", r=(math.degrees(e), 0.0, 0.0))
        if wdir is not None:
            Rp = mm(Rs, _rx(e))
            Rh = mm(tr(Rp), cols(Xh, Yh, Zh))
            if not roll and (s + "Hand") in self.r:
                prevh = self.R(s + "Hand")
                best = None
                for deg in range(-180, 180, 10):
                    cr, sr = math.cos(math.radians(deg)), math.sin(math.radians(deg))
                    Y2 = add(scl(Yh, cr), scl(Xh, sr))
                    R2 = mm(tr(Rp), cols(cross(Y2, Zh), Y2, Zh))
                    cost = rot_angle(prevh, R2) + 0.45 * abs(deg)
                    if best is None or cost < best[0]:
                        best = (cost, R2)
                Rh = best[1]
            self.set(s + "Hand", r=to_euler(Rh))
        else:
            self.set(s + "Hand", r=hand if hand is not None else (0, 0, 0))
        return self

    def arm_fk(self, side, ua, la=0.0, hand=(0, 0, 0)):
        s = "Right" if side == "R" else "Left"
        self.set(s + "UpperArm", r=ua)
        self.set(s + "LowerArm", r=(la, 0, 0) if not isinstance(la, (tuple, list)) else la)
        self.set(s + "Hand", r=hand)
        return self

    def head(self, x=0.0, y=0.0, z=0.0, stab=0.75, upper_only=False):
        """Gaze (x pitch, y yaw) in root space, blended with simply riding the torso (stab = how much the head
        counter-rotates the body so the eyes stay on target)."""
        Rb, _ = self.world("UpperTorso", upper_only)
        full = to_euler(mm(tr(Rb), E(x, y, z)))
        self.set("Head", r=tuple(stab * f + (1 - stab) * g for f, g in zip(full, (x, y, z))))
        return self

    def grip_point(self, side):
        s = "Right" if side == "R" else "Left"
        return self.point(s + "Hand", (1.5 if side == "R" else -1.5, -1.2, 0))

    def tool_dir(self, side):
        s = "Right" if side == "R" else "Left"
        R, _ = self.world(s + "Hand")
        return mv(R, (0, 0, -1))


def _best_pole(S, W, prev, sgn):
    """Elbow direction (around the shoulder->wrist axis) whose shoulder rotation is closest to `prev`, with a small
    penalty for unnatural elbows (pointing up or across the body)."""
    vh = unit(sub(W, S), (0, -1, 0))
    a = unit(perp((0, 0, 1), vh), perp((0, -1, 0), vh))
    b = cross(vh, a)
    best = None
    for i in range(24):
        th = 2 * math.pi * i / 24
        pole = add(scl(a, math.cos(th)), scl(b, math.sin(th)))
        Rs = _two_bone(S, W, pole)[0]
        cost = rot_angle(prev, Rs) + 40 * max(0.0, pole[1] - 0.35) + 40 * max(0.0, -sgn * pole[0] - 0.35)
        if best is None or cost < best[0]:
            best = (cost, pole)
    return best[1]


def _two_bone(S, W, pole):
    v = sub(W, S)
    d = max(0.2, min(norm(v), UARM + FARM - 1e-3))
    vh = unit(v, (0, -1, 0))
    ce = (d * d - UARM ** 2 - FARM ** 2) / (2 * UARM * FARM)
    e = math.acos(max(-1.0, min(1.0, ce)))
    cb = (UARM ** 2 + d * d - FARM ** 2) / (2 * UARM * d)
    b = math.acos(max(-1.0, min(1.0, cb)))
    n = unit(perp(pole, vh), perp((0, 0, 1), vh) if abs(vh[2]) < 0.9 else perp((0, -1, 0), vh))
    Edir = add(scl(vh, math.cos(b)), scl(n, math.sin(b)))
    Epos = add(S, scl(Edir, UARM))
    Wc = add(S, scl(vh, d))
    Yw = scl(Edir, -1)
    # local +Z = the side the elbow points to, perpendicular to the upper arm inside the arm plane (stable even
    # when the arm is straight); the forearm bends toward local -Z.
    Zw = unit(add(scl(vh, -math.sin(b)), scl(n, math.cos(b))))
    Xw = cross(Yw, Zw)
    return cols(Xw, Yw, Zw), e, Epos, Wc


# ----------------------------------------------------------------------------------------------- animation
class Anim:
    def __init__(self, const, short, length, loop=False, priority="Action", mask="full", weapon="none", lag=0.04,
                 desc="", tell="", vfx="", sfx="", cam="", phases=None, kind="ability"):
        self.const, self.short = const, short
        self.name = f"{const}_{short}" if short else const
        self.length, self.loop, self.priority, self.mask, self.weapon = length, loop, priority, mask, weapon
        self.lag = lag
        self.beats, self.markers = [], []
        self.desc, self.tell, self.vfx, self.sfx, self.cam = desc, tell, vfx, sfx, cam
        self.phases = phases          # (windup_end, active_end) seconds, for the spec
        self.kind = kind

    def at(self, t, pose, ease="Cubic", dir="InOut", lag=None):
        self.beats.append((round(t, 3), pose.copy(), ease, dir, self.lag if lag is None else lag))
        return self

    def mark(self, t, *names):
        for n in names:
            self.markers.append({"t": round(t, 3), "name": n})
        return self

    # -- assemble
    def _keep(self, j):
        if self.mask == "upper":
            return j in UPPER
        if self.mask == "lower":
            return j in LOWER
        return True

    def build(self):
        L = self.length
        beats = sorted(self.beats, key=lambda b: b[0])
        if self.loop:
            t0, p0, e0, d0, _ = beats[0]
            assert t0 == 0, self.name
            if beats[-1][0] < L - 1e-6:
                beats.append((L, p0.copy(), e0, d0, 0))
        keys = {}

        def put(t, pose, joints, ease, direc):
            t = round(t, 3)
            k = keys.setdefault(t, {"t": t, "ease": ease, "dir": direc, "pose": {}})
            for j in joints:
                if not self._keep(j) or (j not in pose.r and j not in pose.p):
                    continue
                ent = {}
                if j in pose.r:
                    ent["r"] = [round(v, 1) + 0.0 for v in pose.r[j]]
                if j == "LowerTorso" and j in pose.p:
                    ent["p"] = [round(v, 3) + 0.0 for v in pose.p[j]]
                k["pose"][j] = ent

        n = len(beats)
        for i, (t, pose, ease, direc, lag) in enumerate(beats):
            nxt = beats[i + 1][0] if i + 1 < n else L
            if i == 0 or i == n - 1 or t >= L - 1e-6:
                lag = 0.0
            lag = max(0.0, min(lag, nxt - t - 0.02))
            core = [j for j in JOINTS if j not in ARMS and j != "Head"]
            put(t, pose, core, ease, direc)
            put(t + lag, pose, sorted(ARMS), ease, direc)
            put(t + lag * 0.5, pose, ["Head"], ease, direc)
        out = []
        for t in sorted(keys):
            k = keys[t]
            if not k["pose"]:
                continue
            ent = {"t": t}
            if k["ease"] != "Linear" or True:
                ent["ease"] = k["ease"]
                if k["ease"] not in ("Linear", "Constant"):
                    ent["dir"] = k["dir"]
            ent["pose"] = {j: k["pose"][j] for j in JOINTS if j in k["pose"]}
            out.append(ent)
        _euler_continuity(out)
        anim = {"name": self.name, "length": L, "loop": self.loop, "priority": self.priority, "mask": self.mask,
                "weapon": self.weapon, "style": "Historical",
                "markers": sorted(self.markers, key=lambda m: (m["t"], m["name"])), "keys": out,
                "notes": self.notes()}
        validate(anim)
        return anim

    def timing(self):
        """(windup_end, active_end) from the markers (HitStart/End, ParryStart/End, IFrameStart/End), else the
        explicit phases, else the first Release. None for style idles/loops."""
        m = {}
        for mk in sorted(self.markers, key=lambda q: q["t"]):
            m.setdefault(mk["name"], mk["t"])
        for s_, e_ in (("HitStart", "HitEnd"), ("ParryStart", "ParryEnd"), ("IFrameStart", "IFrameEnd")):
            if s_ in m:
                return m[s_], m.get(e_, m[s_])
        if self.phases:
            return self.phases
        if "Release" in m:
            return m["Release"], m["Release"]
        return None

    def notes(self):
        parts = [self.desc.strip()]
        if self.timing():
            w, a = self.timing()
            parts.append(f"Timing: windup 0-{w:.2f}s, active {w:.2f}-{a:.2f}s, recovery {a:.2f}-{self.length:.2f}s.")
        if self.tell:
            parts.append("Tell: " + self.tell.strip())
        if self.vfx:
            parts.append("VFX: " + self.vfx.strip())
        if self.sfx:
            parts.append("SFX: " + self.sfx.strip())
        if self.cam:
            parts.append("Camera: " + self.cam.strip())
        return " ".join(p for p in parts if p)


def _wrap_near(v, ref):
    return v + 360.0 * round((ref - v) / 360.0)


def _euler_continuity(keys):
    """Pick, per joint and key, the Euler triple (of the two equivalent XYZ solutions, +-360 wraps) closest to the
    previous key, so per-component interpolation (preview) matches Roblox's CFrame slerp as closely as possible."""
    prev = {}
    for k in keys:
        for j, v in k["pose"].items():
            if "r" not in v:
                continue
            a, b, c = v["r"]
            if j not in prev:
                best = [(x + 180) % 360 - 180 for x in (a, b, c)]
            else:
                ref = prev[j]
                cands = [(a, b, c), (a + 180, 180 - b, c + 180)]
                best = None
                for cand in cands:
                    w = [_wrap_near(x, rr) for x, rr in zip(cand, ref)]
                    dist = sum(abs(x - rr) for x, rr in zip(w, ref))
                    if best is None or dist < best[0]:
                        best = (dist, w)
                best = best[1]
            v["r"] = [round(x, 1) + 0.0 for x in best]
            prev[j] = v["r"]


def validate(a):
    name, L = a["name"], a["length"]
    assert a["priority"] in PRIORITIES, name
    assert a["weapon"] in WEAPONS, (name, a["weapon"])
    assert a["mask"] in ("full", "upper", "lower"), name
    ts = [k["t"] for k in a["keys"]]
    assert ts == sorted(ts) and len(set(ts)) == len(ts), f"{name}: key times not strictly increasing"
    assert ts[0] == 0 and all(0 <= t <= L + 1e-9 for t in ts), f"{name}: key outside [0, length]"
    for m in a["markers"]:
        assert 0 <= m["t"] <= L + 1e-9, f"{name}: marker {m} outside length"
    for k in a["keys"]:
        for j, v in k["pose"].items():
            assert j in PARENT, (name, j)
            if a["mask"] == "upper":
                assert j in UPPER, f"{name}: upper mask keys {j}"
            if "p" in v:
                assert abs(v["p"][0]) < 1e-6 and abs(v["p"][2]) < 1e-6, f"{name}: root travel in X/Z"
                assert abs(v["p"][1]) <= 2.0, f"{name}: |p.y| > 2"
    if a["loop"]:
        first, last = a["keys"][0], a["keys"][-1]
        assert abs(last["t"] - L) < 1e-6, f"{name}: loop must end on a key at length"
        assert first["pose"] == last["pose"], f"{name}: loop last key != first key"
    if a["mask"] != "upper":
        for k in a["keys"]:
            P = Pose()
            for j, v in k["pose"].items():
                P.set(j, r=v.get("r"), p=v.get("p"))
            for side in ("Right", "Left"):
                if side + "Foot" in k["pose"]:
                    y = min(P.point(side + "Foot", c)[1] for c in ((0.5 if side == "Right" else -0.5, -3.0, z)
                                                                    for z in (0.45, -0.75)))
                    if y < -3.12:
                        WARNINGS.append(f"{name} t={k['t']}: {side} foot {(-3.0 - y):.2f} below the floor")
    tracks = {}
    for k in a["keys"]:
        for j, v in k["pose"].items():
            tracks.setdefault(j, []).append((k["t"], v.get("r", [0, 0, 0])))
    for j, tk in tracks.items():
        for (t0, r0), (t1, r1) in zip(tk, tk[1:]):
            ang = rot_angle(E(*r0), E(*r1))
            assert ang < 170, f"{name}: {j} turns {ang:.0f} deg between {t0} and {t1} (CFrame slerp would flip)"


# ----------------------------------------------------------------------------------------------- registry + IO
REGISTRY = []      # (constellation info dict, [Anim, ...])


def fmt_anim(a):
    """Compact, diff-friendly JSON in the same layout as the reference example."""
    head = {k: a[k] for k in ("name", "length", "loop", "priority", "mask", "weapon", "style")}
    s = "{\n  " + json.dumps(head)[1:-1].replace('"weapon"', '\n  "weapon"', 1) + ",\n"
    s += '  "markers": ' + json.dumps(a["markers"]) + ",\n"
    s += '  "keys": [\n'
    ks = []
    for k in a["keys"]:
        hdr = {x: k[x] for x in ("t", "ease", "dir") if x in k}
        joints = [f'"{j}": {json.dumps(v)}' for j, v in k["pose"].items()]
        rows = []
        for i in range(0, len(joints), 4):
            rows.append(", ".join(joints[i:i + 4]))
        ks.append("    " + json.dumps(hdr)[:-1] + ', "pose": {\n      ' + ",\n      ".join(rows) + "}}")
    s += ",\n".join(ks) + "\n  ],\n"
    s += '  "notes": ' + json.dumps(a["notes"]) + "\n}\n"
    json.loads(s)
    return s


def write_all(info, anims, folder=None):
    folder = folder or info["folder"]
    d = os.path.join(DATA, folder)
    os.makedirs(d, exist_ok=True)
    built = []
    for an in anims:
        a = an.build()
        with open(os.path.join(d, a["name"] + ".json"), "w") as fh:
            fh.write(fmt_anim(a))
        built.append((an, a))
    REGISTRY.append((info, built))
    return built


def report():
    n = sum(len(b) for _, b in REGISTRY)
    print(f"[HIST] wrote {n} animations in {len(REGISTRY)} folders")
    for w in sorted(set(WARNINGS)):
        print("[HIST] WARN", w)


# ----------------------------------------------------------------------------------------------- pose shortcuts
def stance(y=-0.3, rx=0.0, ry=0.0, rz=0.0, r=(0, 0.45, 0), l=(0, -0.45, 0), w=0.12, ut=(0, 0, 0), **kw):
    """Grounded full-body base: hips at y, whole-body lean/turn, planted feet, torso rotation."""
    P = Pose()
    P.root(y, rx, ry, rz)
    P.feet(r, l, w, **kw)
    P.torso(*ut)
    return P


def two_hand(P, grip, wdir, space="chest", gap=0.7, lead="R", rpole=None, lpole=None, roll=0.0):
    """Both hands on one shaft: the lead (prop) hand at grip, the other `gap` studs further back along the
    handle (negative gap = further forward along the shaft, e.g. the front hand on a spear)."""
    if space == "root":
        Rut, tut = P.world("UpperTorso")
        grip, wdir, space = mv(tr(Rut), sub(grip, tut)), mv(tr(Rut), wdir), "chest"
    back = sub(grip, scl(unit(wdir), gap))
    other = "L" if lead == "R" else "R"
    P.arm(lead, grip, wdir, space, rpole if lead == "R" else lpole, roll)
    P.arm(other, back, wdir, space, lpole if lead == "R" else rpole, roll)
    return P


def upper(P):
    """Copy of a pose with only waist-up joints (for upper-mask overlays)."""
    Q = Pose()
    for j in UPPER:
        if j in P.r:
            Q.r[j] = P.r[j]
    return Q


def _arm_spec(P, side, spec):
    if isinstance(spec, dict):
        P.arm(side, **spec)
    else:
        P.arm(side, *spec)


def seed(P, ref):
    """Copy ref's arm rotations into P so the next arm IK solves pick the twist/roll closest to ref."""
    for j in ARMS:
        if j in ref.r:
            P.r[j] = ref.r[j]
    return P


def mod(B, dy=0.0, drx=0.0, dry=0.0, drz=0.0, feet=None, ut=None, R=None, L=None, TH=None, head=(-2, 0),
        stab=0.75, uo=False, legs=None, ref=None):
    """Copy of base pose B with changes. dy/drx/dry/drz move the hips (feet re-solved, planted), feet= overrides
    foot targets, ut = UpperTorso rotation, R/L = arm IK args (grip, wdir, space, pole, ...) as tuple or dict,
    TH = two-handed hold (grip, wdir, space, gap[, lead]), legs = {'R': (hip, knee, foot)} FK overrides,
    head = gaze (pitch, yaw) or None to keep. uo = upper-only (overlay) head stabilisation."""
    P = B.copy()
    if ref is not None:
        seed(P, ref)
    if dy or drx or dry or drz or feet:
        if P.fargs is not None:
            P.reroot(dy, drx, dry, drz, **(feet or {}))
        else:
            a = P.rargs
            P.root(a["y"] + dy, a["rx"] + drx, a["ry"] + dry, a["rz"] + drz)
    if ut is not None:
        P.torso(*ut)
    if legs:
        for side, (hip, knee, foot) in legs.items():
            P.leg(side, hip, knee, foot)
    if TH is not None:
        th = list(TH) + [None] * (5 - len(TH))
        two_hand(P, th[0], th[1], th[2] or "chest", th[3] if th[3] is not None else 0.6, th[4] or "R")
    if R is not None:
        _arm_spec(P, "R", R)
    if L is not None:
        _arm_spec(P, "L", L)
    if head is not None:
        P.head(*head, stab=stab, upper_only=uo)
    return P
