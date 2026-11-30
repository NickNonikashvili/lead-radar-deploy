"""Shared helpers for the Fable constellation animation generators (const_fable_*.py).

Conventions follow _Source/animation/FORMAT.md (Roblox space: X right, Y up, Z back, character faces -Z).
Pose helpers use a MIRRORED convention so left and right read the same:
  arm(side, fwd, out, elbow, tw, hand)  fwd = shoulder flexion (+X), out = raise away from the body
                                        (+Z right / -Z left), tw = raw Y twist mirrored (+ = arm swings forward
                                        when raised out to the side), elbow = +X bend.
  aim(side, out, up, fwd, elbow, tw)    point the upper arm along a direction in the torso frame
                                        (out is mirrored), tw = twist about the arm (+ folds the forearm inward).
  legs(...)                             two-bone IK so planted feet stay on the floor under root bobs/leans.
"""
import json, math, os, re

ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets"
DATA_DIR = os.path.join(ROOT, "Animations", "Data", "Constellations", "Fable")
SPEC_PATH = os.path.join(ROOT, "Animations", "Spec", "Constellations_Fable.md")

UPPER = ["UpperTorso", "Head", "RightUpperArm", "RightLowerArm", "RightHand", "LeftUpperArm", "LeftLowerArm", "LeftHand"]
LOWER = ["LowerTorso", "RightUpperLeg", "RightLowerLeg", "RightFoot", "LeftUpperLeg", "LeftLowerLeg", "LeftFoot"]
ALL = LOWER[:1] + UPPER + LOWER[1:]
WEAPONS = {"none", "sword", "katana", "greatsword", "axe", "hammer", "dagger", "dual_dagger", "spear", "scythe", "bow",
           "crossbow", "pistol", "dual_pistol", "musket", "fist", "staff", "lantern", "tome", "sword_shield"}
PRIORITIES = {"Core", "Idle", "Movement", "Action", "Action2", "Action3", "Action4"}
EASES = {"Linear", "Constant", "Cubic", "Elastic", "Bounce"}
DIRS = {"In", "Out", "InOut"}
LEAD = 0.033          # torso leads the arms by ~2 frames (overlapping action)

# ----------------------------------------------------------------------------------------------- maths
D2R, R2D = math.pi / 180.0, 180.0 / math.pi


def _rx(a):
    c, s = math.cos(a), math.sin(a)
    return [[1, 0, 0], [0, c, -s], [0, s, c]]


def _ry(a):
    c, s = math.cos(a), math.sin(a)
    return [[c, 0, s], [0, 1, 0], [-s, 0, c]]


def _rz(a):
    c, s = math.cos(a), math.sin(a)
    return [[c, -s, 0], [s, c, 0], [0, 0, 1]]


def _mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def _mv(m, v):
    return [sum(m[i][k] * v[k] for k in range(3)) for i in range(3)]


def _mtv(m, v):  # transpose(m) * v
    return [sum(m[k][i] * v[k] for k in range(3)) for i in range(3)]


def _euler_xyz(m):
    """Decompose M = Rx(a) Ry(b) Rz(c) (Roblox CFrame.Angles order) -> degrees."""
    b = math.asin(max(-1.0, min(1.0, m[0][2])))
    a = math.atan2(-m[1][2], m[2][2])
    c = math.atan2(-m[0][1], m[0][0])
    return [a * R2D, b * R2D, c * R2D]


def _clamp(x, lo, hi):
    return max(lo, min(hi, x))


# ----------------------------------------------------------------------------------------------- pose parts
def _j(r=None, p=None):
    d = {}
    if r is not None:
        d["r"] = [float(x) for x in r]
    if p is not None:
        d["p"] = [float(x) for x in p]
    return d


def T(x=0, y=0, z=0):
    """UpperTorso (waist). -x lean forward, +y turn left, -z tilt to its right."""
    return {"UpperTorso": _j([x, y, z])}


def H(x=0, y=0, z=0):
    """Head (neck). -x look down, +y look left."""
    return {"Head": _j([x, y, z])}


def _side(s):
    s = s.upper()[0]
    return ("Right", 1) if s == "R" else ("Left", -1)


def arm(side, fwd=0, out=0, elbow=0, tw=0, hand=None):
    n, s = _side(side)
    d = {f"{n}UpperArm": _j([fwd, tw * s, out * s]), f"{n}LowerArm": _j([elbow, 0, 0])}
    if hand is not None:
        d[f"{n}Hand"] = _j([hand[0], hand[1] * s, hand[2] * s])
    return d


def aim(side, out=0.0, up=0.0, fwd=0.0, elbow=0, tw=0, hand=None):
    """Point the upper arm along (out, up, fwd) in the torso frame (out mirrored per side)."""
    n, s = _side(side)
    v = [out * s, up, -fwd]
    l = math.sqrt(sum(x * x for x in v)) or 1.0
    d = [x / l for x in v]
    c = math.asin(_clamp(d[0], -1, 1))
    a = math.atan2(-d[2], -d[1]) if abs(math.cos(c)) > 1e-6 else 0.0
    m = _mm(_mm(_rx(a), _rz(c)), _ry(tw * s * D2R))
    r = _euler_xyz(m)
    out_d = {f"{n}UpperArm": _j(r), f"{n}LowerArm": _j([elbow, 0, 0])}
    if hand is not None:
        out_d[f"{n}Hand"] = _j([hand[0], hand[1] * s, hand[2] * s])
    return out_d


L1, L2 = 1.0, 0.75
ROOT_PIV = [0.0, -0.8, 0.0]


def _leg_ik(s, p, rr, target):
    hip = [0.5 * s, -1.0, 0.0]
    rm = _mm(_mm(_rx(rr[0] * D2R), _ry(rr[1] * D2R)), _rz(rr[2] * D2R))
    w = [target[i] - ROOT_PIV[i] - p[i] for i in range(3)]
    loc = [x + ROOT_PIV[i] for i, x in enumerate(_mtv(rm, w))]
    t = [loc[i] - hip[i] for i in range(3)]
    dist = math.sqrt(sum(x * x for x in t))
    excess = dist - (L1 + L2)
    D = _clamp(dist, 0.3, L1 + L2 - 1e-4)
    k = math.acos(_clamp((D * D - L1 * L1 - L2 * L2) / (2 * L1 * L2), -1, 1))
    m = L1 + L2 * math.cos(k)
    n = L2 * math.sin(k)
    c = math.asin(_clamp(t[0] / m, -1, 1))
    a = math.atan2(t[2], t[1]) - math.atan2(n, -m * math.cos(c))
    a = (a + math.pi) % (2 * math.pi) - math.pi
    ad, kd, cd = a * R2D, k * R2D, c * R2D
    fx = -(rr[0] + ad - kd)
    if excess > 0:                       # floating: point the toes (storybook tiptoe)
        fx -= min(35.0, excess / 0.25 * 35.0)
    fz = -(rr[2] + cd)
    return ad, kd, cd, fx, fz


def legs(y=0.0, rx=0.0, ry=0.0, rz=0.0, w=0.1, rf=0.0, lf=0.0, rl=0.0, ll=0.0, rw=None, lw=None,
         rfree=None, lfree=None, px=0.0):
    """Root + both legs. Planted feet are solved with IK.
    y: root height offset; rx/ry/rz: root (whole-body) rotation; w: stance half-width extra (out from rest);
    rf/lf: foot forward offset (studs, + = forward); rl/ll: foot lift; rw/lw: per-foot width override;
    rfree/lfree: (hip_fwd, hip_out, knee, foot) raw angles for an airborne leg (knee negative = bent)."""
    d = {"LowerTorso": _j([rx, ry, rz], [px, y, 0])}
    for name, s, f, lift, ww, free in (("Right", 1, rf, rl, rw, rfree), ("Left", -1, lf, ll, lw, lfree)):
        if free is not None:
            hx, ho, kn, ft = (list(free) + [0, 0, 0, 0])[:4]
            d[f"{name}UpperLeg"] = _j([hx, 0, ho * s])
            d[f"{name}LowerLeg"] = _j([kn, 0, 0])
            d[f"{name}Foot"] = _j([ft, 0, 0])
            continue
        wid = w if ww is None else ww
        tgt = [s * (0.5 + wid), -2.75 + lift, -f]
        a, k, c, fx, fz = _leg_ik(s, [px, y, 0], [rx, ry, rz], tgt)
        d[f"{name}UpperLeg"] = _j([a, 0, c])
        d[f"{name}LowerLeg"] = _j([-k, 0, 0])
        d[f"{name}Foot"] = _j([fx, 0, fz])
    return d


def rA(fwd=0, out=0, elbow=0, tw=0, hand=None):
    return arm("R", fwd, out, elbow, tw, hand)


def lA(fwd=0, out=0, elbow=0, tw=0, hand=None):
    return arm("L", fwd, out, elbow, tw, hand)


def bA(fwd=0, out=0, elbow=0, tw=0, hand=None):
    return P(arm("R", fwd, out, elbow, tw, hand), arm("L", fwd, out, elbow, tw, hand))


def rD(out=0.0, up=0.0, fwd=0.0, elbow=0, tw=0, hand=None):
    return aim("R", out, up, fwd, elbow, tw, hand)


def lD(out=0.0, up=0.0, fwd=0.0, elbow=0, tw=0, hand=None):
    return aim("L", out, up, fwd, elbow, tw, hand)


def bD(out=0.0, up=0.0, fwd=0.0, elbow=0, tw=0, hand=None):
    return P(aim("R", out, up, fwd, elbow, tw, hand), aim("L", out, up, fwd, elbow, tw, hand))


# common gestures (calibrated against previews)
def mouth(side):          # hand cupped at the mouth (shout, whistle, blow, drink)
    return aim(side, -0.4, -0.2, 0.6, 75, 40, (-10, 0, 0))


def brow(side):           # hand shading the eyes
    return aim(side, -1.0, 0.4, 1.0, 45, 0, (-20, 0, 0))


def hiphand(side):        # fist on the hip
    return aim(side, 0.6, -0.8, -0.4, 90, 60, (0, 0, 0))


def chest(side):          # palm on the chest / heart
    return aim(side, -0.2, -0.6, 0.2, 90, 60, (0, 0, 0))


def head_touch(side):     # hand beside the head (ear height: the top of the head is out of reach on R15)
    return aim(side, 0.2, 0.8, 0.0, 90, 90, (0, 0, 0))


def point(side, up=0.1, out=0.1, hand=(-10, 0, 0)):   # straight-arm point at the target
    return aim(side, out, up, 1.0, 5, 0, hand)


def air(y=0.6, rx=0.0, ry=0.0, rz=0.0, r=(40, 5, -70, 20), l=(30, 5, -60, 20)):
    """Airborne root + free legs (hip_fwd, hip_out, knee, foot)."""
    return legs(y=y, rx=rx, ry=ry, rz=rz, rfree=r, lfree=l)


def P(*parts):
    out = {}
    for p in parts:
        for j, v in p.items():
            out[j] = {kk: list(vv) for kk, vv in v.items()}
    return out


def upper(pose):
    return {j: v for j, v in pose.items() if j in UPPER}


def lerp(a, b, w):
    """Blend two poses (joints missing from one side count as rest)."""
    out = {}
    for j in set(a) | set(b):
        va, vb = a.get(j, {}), b.get(j, {})
        d = {}
        for ch in ("r", "p"):
            if ch in va or ch in vb:
                x, y = va.get(ch, [0, 0, 0]), vb.get(ch, [0, 0, 0])
                d[ch] = [x[i] + (y[i] - x[i]) * w for i in range(3)]
        out[j] = d
    return out


def add(pose, delta):
    """Add rotation/position offsets (delta is a pose) on top of pose."""
    out = P(pose)
    for j, v in delta.items():
        cur = out.setdefault(j, {})
        for ch, val in v.items():
            base = cur.get(ch, [0, 0, 0])
            cur[ch] = [base[i] + val[i] for i in range(3)]
    return out


def mirror(pose):
    out = {}
    for j, v in pose.items():
        nj = j.replace("Right", "#").replace("Left", "Right").replace("#", "Left")
        d = {}
        if "r" in v:
            d["r"] = [v["r"][0], -v["r"][1], -v["r"][2]]
        if "p" in v:
            d["p"] = [-v["p"][0], v["p"][1], v["p"][2]]
        out[nj] = d
    return out


# ----------------------------------------------------------------------------------------------- FK (checks)
_PIV = {"LowerTorso": (None, [0, -0.8, 0]), "UpperTorso": ("LowerTorso", [0, -0.6, 0]), "Head": ("UpperTorso", [0, 1.0, 0]),
        "RightUpperArm": ("UpperTorso", [1.5, 0.75, 0]), "RightLowerArm": ("RightUpperArm", [1.5, -0.15, 0]),
        "RightHand": ("RightLowerArm", [1.5, -0.95, 0]), "LeftUpperArm": ("UpperTorso", [-1.5, 0.75, 0]),
        "LeftLowerArm": ("LeftUpperArm", [-1.5, -0.15, 0]), "LeftHand": ("LeftLowerArm", [-1.5, -0.95, 0])}


def fk(pose, joint, local):
    """World position of a point given in the rest frame of `joint` (same maths as preview_anim.py)."""
    chain = []
    j = joint
    while j:
        chain.append(j)
        j = _PIV[j][0]
    R = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    tvec = [0.0, 0.0, 0.0]
    for j in reversed(chain):
        piv = _PIV[j][1]
        v = pose.get(j, {})
        r = v.get("r", [0, 0, 0])
        pp = v.get("p", [0, 0, 0])
        m = _mm(_mm(_rx(r[0] * D2R), _ry(r[1] * D2R)), _rz(r[2] * D2R))
        # W = W * T(piv) * T(p) * m * T(-piv)
        off = [piv[i] + pp[i] - _mv(m, piv)[i] for i in range(3)]
        tvec = [tvec[i] + _mv(R, off)[i] for i in range(3)]
        R = _mm(R, m)
    return [round(x, 2) for x in (_mv(R, local)[i] + tvec[i] for i in range(3))]


def hand_pos(pose, side="R"):
    s = 1 if side == "R" else -1
    return fk(pose, ("Right" if s > 0 else "Left") + "Hand", [1.5 * s, -1.25, 0])


# ----------------------------------------------------------------------------------------------- shared poses
def stand(y=-0.08, **kw):
    return legs(y=y, **kw)


ARMS_REST = P(arm("R", 8, 10, 18), arm("L", 8, 10, 18))
BASE_UP = P(T(0, 0, 0), H(0, 0, 0), ARMS_REST, {"RightHand": _j([0, 0, 0]), "LeftHand": _j([0, 0, 0])})
BASE = P(BASE_UP, stand())


# ----------------------------------------------------------------------------------------------- animation
def _ease_args(args):
    ease, d = "Cubic", "InOut"
    for a in args:
        if a in DIRS:
            d = a
        elif a in EASES:
            ease = a
    return ease, d


def seq(A, *items):
    """items: (t, pose, *ease_words) where ease words are an EasingStyle and/or an EasingDirection."""
    for it in items:
        t, pose, rest = it[0], it[1], it[2:]
        e, d = _ease_args(rest)
        A.k(t, pose, e, d)
    return A


class Anim:
    def __init__(self, name, length, mask="full", weapon="none", priority="Action", loop=False, phases=None,
                 desc="", tell="", vfx="", sfx="", cam="", extra="", lead=LEAD, kind="Ability"):
        assert re.fullmatch(r"[A-Z][A-Za-z0-9]*(_[A-Za-z0-9]+)*", name), name
        assert weapon in WEAPONS and priority in PRIORITIES and mask in ("full", "upper", "lower")
        self.name, self.length, self.mask, self.weapon = name, float(length), mask, weapon
        self.priority, self.loop, self.phases, self.lead, self.kind = priority, loop, phases, lead, kind
        self.meta = dict(desc=desc, tell=tell, vfx=vfx, sfx=sfx, cam=cam, extra=extra)
        self.keys, self.markers = [], []

    def k(self, t, pose, ease="Cubic", dir="InOut"):
        assert ease in EASES and dir in DIRS, (self.name, ease, dir)
        self.keys.append((round(float(t), 3), pose, ease, dir))
        return self

    def m(self, t, *names):
        for n in names:
            self.markers.append({"t": round(float(t), 3), "name": n})
        return self

    # -- build -----------------------------------------------------------------------------------
    def _tracks(self):
        keys = sorted(self.keys, key=lambda k: k[0])
        if self.loop and keys[-1][0] < self.length - 1e-6:
            keys.append((self.length, keys[0][1], keys[0][2], keys[0][3]))
        allowed = set(UPPER) if self.mask == "upper" else set(LOWER) if self.mask == "lower" else set(ALL)
        tracks = {}
        for t, pose, e, d in keys:
            for j, v in pose.items():
                assert j in ALL, (self.name, j)
                if j not in allowed:
                    continue
                tracks.setdefault(j, []).append([t, v, e, d])
        # hands keyed only mid-animation would otherwise hold that value before/after (preview and Roblox alike):
        # pin them to rest on the first and last key so start/end poses match the shared bases.
        t0, t1, e0 = keys[0][0], keys[-1][0], keys[0][2:]
        for j in ("RightHand", "LeftHand"):
            tr = tracks.get(j)
            if not tr:
                continue
            if tr[0][0] > t0 + 1e-6:
                tr.insert(0, [t0, {"r": [0.0, 0.0, 0.0]}, e0[0], e0[1]])
            if tr[-1][0] < t1 - 1e-6:
                tr.append([t1, {"r": [0.0, 0.0, 0.0]}, "Cubic", "InOut"])
        # overlapping action: torso leads the limbs by ~2 frames on interior keys
        if self.lead and "UpperTorso" in tracks:
            tr = tracks["UpperTorso"]
            for i in range(1, len(tr) - 1):
                lo = tr[i - 1][0] + 0.01
                tr[i][0] = round(max(lo, tr[i][0] - self.lead), 3)
        return tracks

    def to_dict(self):
        tracks = self._tracks()
        groups = {}
        for j, tr in tracks.items():
            for t, v, e, d in tr:
                g = groups.setdefault(t, {"t": t, "ease": e, "dir": d, "pose": {}})
                g["pose"][j] = _round_joint(v, j)
        keys = [groups[t] for t in sorted(groups)]
        for kk in keys:
            if kk["ease"] == "Linear":
                kk.pop("dir")
        notes = self.notes()
        out = {"name": self.name, "length": self.length, "loop": self.loop, "priority": self.priority,
               "mask": self.mask, "weapon": self.weapon, "style": "Fable",
               "markers": sorted(self.markers, key=lambda m: m["t"]), "keys": keys, "notes": notes}
        self._validate(out)
        return out

    def notes(self):
        m = self.meta
        parts = [m["desc"]]
        if m["tell"]:
            parts.append("Tell: " + m["tell"])
        if m["vfx"]:
            parts.append("VFX: " + m["vfx"])
        if m["sfx"]:
            parts.append("SFX: " + m["sfx"])
        if m["cam"]:
            parts.append("Camera: " + m["cam"])
        if m["extra"]:
            parts.append(m["extra"])
        return " ".join(p.strip() for p in parts if p)

    def _validate(self, out):
        L = out["length"]
        for kk in out["keys"]:
            assert 0 <= kk["t"] <= L + 1e-9, (self.name, kk["t"])
        for mk in out["markers"]:
            assert 0 <= mk["t"] <= L + 1e-9, (self.name, mk)
        if self.loop:
            first, last = out["keys"][0], out["keys"][-1]
            assert abs(last["t"] - L) < 1e-6 and first["t"] == 0, self.name
            for j, v in first["pose"].items():
                assert last["pose"].get(j) == v, (self.name, "loop mismatch", j)
        if self.mask == "upper":
            for kk in out["keys"]:
                assert all(j in UPPER for j in kk["pose"]), self.name
        names = [m["name"] for m in out["markers"]]
        if self.phases and self.kind != "Stance":
            pass
        if "HitStart" in names:
            assert "HitEnd" in names, self.name
        if "IFrameStart" in names:
            assert "IFrameEnd" in names, self.name

    def write(self, folder):
        d = self.to_dict()
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, self.name + ".json")
        with open(path, "w") as f:
            f.write(_dump(d))
        return path

    def timing(self):
        """(windup, active, recovery) seconds or None."""
        if self.loop or not self.phases:
            return None
        w, a = self.phases
        return (w, a - w, self.length - a)


def _round_joint(v, j):
    d = {}
    if "r" in v:
        d["r"] = [round(x, 1) + 0.0 for x in v["r"]]
    if "p" in v:
        d["p"] = [round(x, 3) + 0.0 for x in v["p"]]
    return d


def _dump(d):
    head = {k: d[k] for k in ("name", "length", "loop", "priority", "mask", "weapon", "style")}
    s = "{\n"
    s += "  " + json.dumps(head)[1:-1] + ",\n"
    s += '  "markers": ' + json.dumps(d["markers"]) + ",\n"
    s += '  "keys": [\n'
    s += ",\n".join("    " + json.dumps(k) for k in d["keys"])
    s += "\n  ],\n"
    s += '  "notes": ' + json.dumps(d["notes"]) + "\n}\n"
    json.loads(s)
    return s


# ----------------------------------------------------------------------------------------------- registry
class Constellation:
    def __init__(self, name, epithet, style, style_anim, abilities, counterplay, weapon_note="",
                 model_notes="", counter_notes="", weapon="none"):
        self.weapon = weapon                # default preview prop for this constellation's anims
        self.name = name                    # display name, e.g. "The Big Bad Wolf"
        self.folder = name.replace(" ", "_").replace("'", "")
        self.epithet, self.style, self.style_anim = epithet, style, style_anim
        self.abilities, self.counterplay = abilities, counterplay
        self.weapon_note, self.model_notes, self.counter_notes = weapon_note, model_notes, counter_notes
        self.anims = []                     # list of (source, Anim) where source = "Style", "Passive", "Ability 1"...

    def new(self, source, suffix, length, **kw):
        kw.setdefault("weapon", self.weapon)
        a = Anim(f"{self.folder}_{suffix}", length, **kw)
        self.anims.append((source, a))
        return a

    def write(self):
        folder = os.path.join(DATA_DIR, self.folder)
        return [a.write(folder) for _, a in self.anims]


def clean_folder(c):
    folder = os.path.join(DATA_DIR, c.folder)
    if os.path.isdir(folder):
        for f in os.listdir(folder):
            if f.endswith(".json"):
                os.remove(os.path.join(folder, f))
