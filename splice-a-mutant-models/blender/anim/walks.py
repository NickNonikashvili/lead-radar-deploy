"""
Walk cycles for the 32 mutant rigs.

pose(plan, p) gives, for phase p in [0, 1), every bone's joint transform in the CREATURE frame
(X = creature right, Y = up, Z = back): (pitch, yaw, roll) in degrees and a translation in studs.
  +pitch about X = nose up / a hanging foot forward;  +yaw about Y = turn left;  +roll about Z = lean left
  (the creature's right side goes up). R = Ry(yaw) * Rx(pitch) * Rz(roll), applied at the joint, in the
  parent's frame. Translation is applied before the rotation's pivot: joint = T(t) * R.
make_plan(rig) measures the rig (leg lengths, feet, the Ouroboros ring) once.

Legs: stance (foot on the ground, sweeping back) for the first `beta` of a leg's own phase, swing (lifted,
coming forward) for the rest. Legs hanging under the body swing by pitch (with a small drop so the foot
stays on the ground through the arc); legs sprawled out to the side swing by yaw. Natural speed is the
foot's backward sweep in stance divided by the stance time, so at that speed the feet do not slide.
"""
import math
import re
from statistics import median

from mathutils import Matrix, Vector

from common import B2C
from knees import shape_prims

TAU = 2 * math.pi

FAMILY = {
    # legged walkers
    "quad":     dict(T=0.72, beta=0.62, A=28, lift=0.12, swing="pitch", gait="alt",
                     bob=0.028, roll=1.4, pitch=0.8, head=3.0, tail=14, wing=6, wingf=1),
    "sprawl":   dict(T=0.9, beta=0.66, A=27, lift=0.09, swing="yaw", gait="walk4",
                     bob=0.015, body_yaw=6, head=2.0, head_yaw=-5, tail=20, wing=5, wingf=1),
    "insect6":  dict(T=0.56, beta=0.52, A=20, lift=0.09, swing="yaw", gait="alt",
                     bob=0.015, roll=1.0, head=1.5, head_yaw=4, tail=8, wing=6, wingf=2),
    "insect4":  dict(T=0.66, beta=0.56, A=21, lift=0.09, swing="yaw", gait="alt",
                     bob=0.02, roll=1.2, head=2.0, head_yaw=5, tail=8, wing=10, wingf=1, arm=5),
    "arach8":   dict(T=0.62, beta=0.52, A=17, lift=0.09, swing="yaw", gait="alt",
                     bob=0.015, roll=1.0, head=1.5, tail=5, wing=6, wingf=2, arm=6),
    "biped":    dict(T=0.8, beta=0.6, A=26, lift=0.11, swing="pitch", gait="alt",
                     bob=0.035, roll=3.0, body_yaw=3, head=2.5, head_yaw=-2.5, tail=12, wing=7, wingf=1, arm=18),
    "bird":     dict(T=0.7, beta=0.6, A=26, lift=0.12, swing="pitch", gait="alt",
                     bob=0.03, roll=2.5, head=3.0, head_push=0.07, tail=6, wing=9, wingf=1),
    "march":    dict(T=0.9, beta=0.6, A=22, lift=0.08, swing="pitch", gait="alt",
                     bob=0.04, roll=1.5, body_yaw=2.5, head=2.0, head_yaw=-3, tail=8, wing=5, wingf=1, arm=14),
    "flapwalk": dict(T=0.7, beta=0.6, A=22, lift=0.09, swing="pitch", gait="alt",
                     bob=0.04, roll=3.0, head=3.0, tail=8, wing=16, wingf=1),
    "ape":      dict(T=0.95, beta=0.62, A=22, lift=0.1, swing="pitch", gait="alt",
                     bob=0.045, roll=3.0, body_yaw=2.5, head=2.0, head_yaw=-3, tail=8, wing=5, wingf=1),
    # no stepping
    "hop":      dict(T=0.9, H=0.55, tilt=7, arm=28, wing=12, tail=10, speed=2.2),
    "glide":    dict(T=1.4, surge=0.03, stalk=9, tail=6, wing=4, speed=1.6),
    "tentacle": dict(T=1.3, bob=0.06, roll=2.5, tent=15, tent_pitch=7, head=2, tail=6, wing=5, speed=2.4),
    "rear":     dict(T=1.5, body_yaw=6.5, roll=3.5, head=5.0, head_yaw=-10, tail=12, wing=5, speed=2.4),
    "float":    dict(T=1.8, bob=0.11, lean=2.5, roll=1.5, arm=7, leg=5, head=2.5, tail=8, wing=13, wingf=1,
                     speed=3.2),
    "swim":     dict(T=2.0, bob=0.09, pitch=3.0, tail=16, fin=16, head=0, wing=8, wingf=1, speed=3.2),
    "roll":     dict(T=2.4),
}

# per-body tweaks (on top of the family)
BODY = {
    "Rat": dict(T=0.46, A=26, arm=12, tail=10),
    "Demon": dict(T=0.82, arm=16, wing=6),
    "Golem": dict(T=1.0, A=20, bob=0.05, roll=3.5),
    "Yeti": dict(T=0.92, A=22),
    "Unicorn": dict(T=0.76, A=26),
    "Dragon": dict(T=0.78, A=26, wing=8),
    "Griffin": dict(T=0.76, wing=8),
    "Hydra": dict(T=0.8, A=26, head=3.0, heads_yaw=7),
    "Glitch": dict(step="constant", keys=10),
    "Frog": dict(T=0.8, H=0.7, speed=2.8),
    "Blob": dict(T=0.95, H=0.5, speed=2.0),
    "Angel": dict(wing=15),
    "Reaper": dict(arm=6, wing=8),
    "Worm": dict(T=1.4),
    "Leviathan": dict(T=1.7, body_yaw=5.0),
    "Moonmoth": dict(wing=12),
    "Bat": dict(wing=18, T=0.58),
    "Sentinel": dict(A=24, T=0.85),
    "Shark": dict(T=0.8, arm=14),
}

try:  # v0.4 bodies: per-body walk settings live next to their rigs (anim/rigs_v04_<x>.py)
    from rigs import WALK_TWEAKS as _v04
    BODY.update(_v04)
except ImportError:
    pass

STEP_KEYS = 24        # keyframes per cycle (plus a final one equal to the first)


def params(body, family):
    d = dict(FAMILY[family])
    d.update(BODY.get(body, {}))
    d.setdefault("step", "linear")
    d.setdefault("keys", STEP_KEYS)
    return d


def rot_c(pitch=0.0, yaw=0.0, roll=0.0):
    r = math.radians
    return (Matrix.Rotation(r(yaw), 3, "Y") @ Matrix.Rotation(r(pitch), 3, "X") @ Matrix.Rotation(r(roll), 3, "Z"))


def c_of(v):
    return B2C @ Vector(v)


def parse_side(name):
    """('L'|'R'|None, index) from LegL2, ArmR, WingL, TailM ..."""
    m = re.match(r"^[A-Za-z]+?([LR])(\d*)$", name)
    if not m:
        return None, 1
    return m.group(1), int(m.group(2) or 1)


class Leg:
    """A rigid limb swung about the axis through the hip that is square to both the hip->foot line and the
    walking direction, so the foot travels straight fore and aft (hanging legs: pitch; sprawled legs: a
    tilted axis close to yaw)."""

    def __init__(self, name, side, idx, pivot_c, foot_c):
        self.name, self.side, self.idx = name, side, idx
        self.pivot = pivot_c
        self.foot = foot_c - pivot_c          # foot relative to the hip, creature frame
        ax = Vector((0, 0, 1)).cross(self.foot)
        if ax.length < 1e-6:
            ax = Vector((1, 0, 0))
        self.axis = ax.normalized()           # +angle swings the foot forward (-Z)
        self.radius = self.foot.length
        self.n = 1
        self.phase = 0.0
        self.A = 20.0

    def rot(self, th):
        return Matrix.Rotation(math.radians(th), 3, self.axis)

    def z_of(self, th):
        return (self.rot(th) @ self.foot).z

    def stride_of(self, A):
        return self.z_of(-A) - self.z_of(A)        # +Z is back: how far back the foot sweeps

    def fit(self, stride):
        """the swing amplitude that sweeps the foot back by exactly `stride`."""
        lo, hi = 0.5, 70.0
        for _ in range(50):
            mid = (lo + hi) / 2
            if self.stride_of(mid) < stride:
                lo = mid
            else:
                hi = mid
        self.A = (lo + hi) / 2
        self.z0, self.z1 = self.z_of(self.A), self.z_of(-self.A)

    def theta_for(self, u):
        """angle at which the foot is the fraction u of the way through its backward sweep."""
        z = self.z0 + (self.z1 - self.z0) * u
        lo, hi = -self.A, self.A          # z falls as the angle rises
        for _ in range(40):
            mid = (lo + hi) / 2
            if self.z_of(mid) > z:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2


class IKLeg:
    """A leg cut at the knee (knees.py): thigh <name> from the hip H to the knee K, shin <lower> from K to the
    foot F (creature frame). Driven by two-bone IK: the hip stays on the body, the foot follows its target."""

    def __init__(self, name, lower, side, idx, H, K, F, pole):
        self.name, self.lower, self.side, self.idx = name, lower, side, idx
        self.H, self.K, self.F = H, K, F
        self.pivot = H
        self.L1, self.L2 = (K - H).length, (F - K).length
        self.u0 = (F - H).normalized()
        v0 = pole - self.u0 * pole.dot(self.u0)
        self.v0 = v0.normalized()
        self.n0 = self.v0.cross(self.u0).normalized()
        self.rigid = Leg(name, side, idx, H, F)       # only to size the stride like a one-piece leg
        self.foot = F - K                             # foot relative to the shin joint (checks)
        self.foot_bone = lower
        self.n = 1
        self.phase = 0.0
        self.A = 0.0
        self.stride = 0.0
        self.lift = 0.1
        self.zc = F.z                                 # centre of the foot's sweep (fore and aft)

    def stride_of(self, A):
        return self.rigid.stride_of(A)

    def fit(self, stride):
        self.stride = stride

    def reach(self):
        return 0.985 * (self.L1 + self.L2)

    def drop_needed(self, stride, rise):
        """how far the hip must sit below rest so every stance target is in reach while the body rises by `rise`"""
        R = self.reach()
        need = 0.0
        for dz in (-stride / 2, 0.0, stride / 2):
            D = Vector((self.F.x, self.F.y, self.zc + dz)) - (self.H + Vector((0, rise, 0)))
            h2 = D.x * D.x + D.z * D.z
            if h2 >= R * R:
                return None
            need = max(need, -D.y - math.sqrt(R * R - h2))
        return max(0.0, need)

    def target(self, q, k):
        """foot target in the root frame at the leg's own phase q"""
        q %= 1.0
        beta, F, st, zc = k["beta"], self.F, self.stride, self.zc
        if q < beta:                          # planted: sweeps back at the walking speed
            return Vector((F.x, F.y, zc - st / 2 + st * (q / beta)))
        s = (q - beta) / (1 - beta)           # lifted and brought forward
        return Vector((F.x, F.y + self.lift * math.sin(math.pi * s),
                       zc + st / 2 - st * (1 - math.cos(math.pi * s)) / 2))


def _frame(a, n):
    e1 = a.normalized()
    e3 = (n - e1 * n.dot(e1)).normalized()
    return Matrix((e1, e3.cross(e1), e3)).transposed()


def solve_ik(lg, Hl, Kl, Fl, T):
    """thigh and shin rotations (thigh in the parent's joint frame, shin in the thigh's) that put the foot on T.
    Hl, Kl, Fl: rest hip, knee and foot in the parent's frame; T: the target in the same frame."""
    a, b = lg.L1, lg.L2
    D = T - Hl
    d = min(max(D.length, abs(a - b) + 1e-3), (a + b) * 0.9995)
    u = D.normalized()
    u0 = (Fl - Hl).normalized()
    v = u0.rotation_difference(u) @ lg.v0
    v = (v - u * v.dot(u)).normalized()
    ca = max(-1.0, min(1.0, (a * a + d * d - b * b) / (2 * a * d)))
    al = math.acos(ca)
    Kn = Hl + (u * math.cos(al) + v * math.sin(al)) * a
    Fn = Hl + u * d
    n_new = v.cross(u).normalized()
    R1 = _frame(Kn - Hl, n_new) @ _frame(Kl - Hl, lg.n0).transposed()
    R2p = _frame(Fn - Kn, n_new) @ _frame(Fl - Kl, lg.n0).transposed()
    return R1, R1.transposed() @ R2p


class Plan:
    pass


def _lowest(prims, band=0.06):
    zs = []
    for ob in prims:
        for v in ob.data.vertices:
            zs.append(v.co.copy())
    if not zs:
        return None
    mz = min(v.z for v in zs)
    pts = [v for v in zs if v.z < mz + band]
    return sum(pts, Vector()) / len(pts)


def make_plan(rig):
    fam = rig.family
    P = Plan()
    P.body, P.family = rig.body, fam
    P.k = params(rig.body, fam)
    P.bones = {n: bn for n, bn in rig.bones.items()}
    P.names = list(rig.bones)
    P.tags = {n: set(bn.tags) for n, bn in rig.bones.items()}
    P.pivot_c = {n: c_of(bn.pivot) for n, bn in rig.bones.items()}
    P.parent = {n: bn.parent for n, bn in rig.bones.items()}
    k = P.k
    # ---- stepping limbs
    P.legs = []
    if k.get("swing"):
        for n, bn in rig.bones.items():
            is_leg = "leg" in bn.tags or (fam == "ape" and "arm" in bn.tags)
            if not is_leg or not bn.prims:
                continue
            side, idx = parse_side(n)
            ik = getattr(bn, "ik", None)
            if ik:                                     # cut at the knee: two-bone IK
                P.legs.append(IKLeg(n, ik["lower"], side or "L", idx, c_of(bn.pivot), c_of(ik["knee"]),
                                    c_of(ik["foot"]), B2C @ Vector(ik["pole"])))
                continue
            foot = _lowest(shape_prims(bn.prims))                   # a raised limb (Unicorn's prancing foreleg) still swings
            P.legs.append(Leg(n, side or "L", idx, c_of(bn.pivot), c_of(foot)))
        if fam == "ape":                           # arms are the front pair
            for lg in P.legs:
                lg.idx = 1 if lg.name.startswith("Arm") else 2
        per_side = {}
        for lg in P.legs:
            per_side.setdefault(lg.side, []).append(lg)
        for side, lst in per_side.items():
            lst.sort(key=lambda l: l.idx)
            for i, lg in enumerate(lst, 1):
                lg.idx, lg.n = i, len(lst)
        for lg in P.legs:
            if k["gait"] == "walk4":
                order = {("L", 2): 0.0, ("L", 1): 0.25, ("R", 2): 0.5, ("R", 1): 0.75}
                if lg.n >= 3 and lg.idx == 3:       # a third pair (six-legged sprawlers): opposite the front pair
                    lg.phase = (order[(lg.side, 1)] + 0.5) % 1.0
                else:
                    lg.phase = order.get((lg.side, lg.idx), 0.0)
            else:
                lg.phase = 0.0 if (lg.idx + (0 if lg.side == "L" else 1)) % 2 == 1 else 0.5
        # one stride for every leg (longer legs swing through a smaller angle), so no foot slides
        P.stride = median([lg.stride_of(k["A"]) for lg in P.legs]) if P.legs else 1.0
        for lg in P.legs:
            lg.fit(P.stride)
        P.hip_h = median([lg.pivot.y for lg in P.legs]) if P.legs else 1.0
        # IK legs: sit the body low enough that every foot target stays in reach (a nearly straight leg needs
        # a little bend to step); if that would mean a deep crouch, shorten the stride instead
        P.crouch = 0.0
        iks = [lg for lg in P.legs if isinstance(lg, IKLeg)]
        if iks:
            if k["swing"] == "pitch":           # upright walkers step around the point under the hip
                for lg in iks:
                    lg.zc = lg.H.z + k.get("recentre", 0.25) * (lg.F.z - lg.H.z)
            rise = k.get("bob", 0) + 0.02
            cap = k.get("crouch", 0.1) * P.hip_h

            def drop(st):
                ds = [lg.drop_needed(st, rise) for lg in iks]
                return None if any(d is None for d in ds) else max(ds)

            d = drop(P.stride)
            if d is None or d > cap:
                lo, hi = 0.05, P.stride
                for _ in range(40):
                    mid = (lo + hi) / 2
                    dm = drop(mid)
                    if dm is not None and dm <= cap:
                        lo = mid
                    else:
                        hi = mid
                P.stride = lo
                d = drop(P.stride)
            P.crouch = d or 0.0
            for lg in iks:
                lg.fit(P.stride)
                lg.lift = k["lift"] * max(0.6, lg.H.y)
        P.speed = P.stride / (k["beta"] * k["T"]) if P.legs else 2.0
    else:
        P.speed = k.get("speed", 2.0)
        P.hip_h = 1.0
        P.crouch = 0.0
    # ---- the Ouroboros ring: lowest point for each roll angle, so it rolls on the ground
    if fam == "roll":
        ring = rig.bones["Ring"]
        pv = c_of(ring.pivot)
        pts = []
        for ob in shape_prims(ring.prims):
            vs = ob.data.vertices
            step = max(1, len(vs) // 60)
            for i in range(0, len(vs), step):
                pts.append(c_of(vs[i].co) - pv)
        P.ring_pts = pts
        P.ring_pivot_y = pv.y
        n = 96
        lift = []
        for i in range(n):
            R = rot_c(roll=-360.0 * i / n)
            lo = min((R @ v).y for v in pts)
            lift.append(-pv.y - lo)
        P.ring_lift = lift
        rbar = sum(pv.y + t for t in lift) / n
        P.speed = TAU * rbar / k["T"]
        P.ring_radius = rbar
    return P


def _ring_lift(P, p):
    n = len(P.ring_lift)
    x = (p % 1.0) * n
    i = int(x)
    f = x - i
    return P.ring_lift[i % n] * (1 - f) + P.ring_lift[(i + 1) % n] * f


def leg_pose(lg, q, k):
    """(rotation, translation) of one leg at its own phase q."""
    q %= 1.0
    beta = k["beta"]
    lift = k["lift"] * max(0.6, lg.pivot.y)
    if q < beta:                          # planted: the foot sweeps back at a steady speed
        th = lg.theta_for(q / beta)
        up = 0.0
    else:                                 # lifted and brought forward
        s = (q - beta) / (1 - beta)
        th = -lg.A * math.cos(math.pi * s)
        up = lift * math.sin(math.pi * s)
    R = lg.rot(th)
    t = Vector((0, up, 0))
    f1 = R @ lg.foot                      # keep the foot at ground height and in its lane through the arc
    t.x -= (f1.x - lg.foot.x)
    t.y -= (f1.y - lg.foot.y)
    return R, t


def pose(P, p):
    """{bone: (R 3x3, translation Vector)} in the creature frame."""
    k, fam = P.k, P.family
    out = {n: [[0.0, 0.0, 0.0], Vector((0, 0, 0)), None] for n in P.names}
    s1, c1 = math.sin(TAU * p), math.cos(TAU * p)
    s2, c2 = math.sin(2 * TAU * p), math.cos(2 * TAU * p)

    def add(n, pitch=0.0, yaw=0.0, roll=0.0, t=None):
        if n not in out:
            return
        r = out[n][0]
        r[0] += pitch
        r[1] += yaw
        r[2] += roll
        if t is not None:
            out[n][1] += Vector(t)

    has = lambda t: [n for n in P.names if t in P.tags[n]]
    side = lambda n: parse_side(n)[0]

    # ------------------------------------------------ stepping families
    if k.get("swing"):
        legphase = {}
        for lg in P.legs:
            legphase[(lg.side, lg.idx)] = lg.phase
            if isinstance(lg, IKLeg):
                continue                       # solved last, once the body has moved
            R, t = leg_pose(lg, p + lg.phase, k)
            out[lg.name][2] = R
            add(lg.name, t=t)
        beta = k["beta"]
        main = "Body"
        add(main, t=(0, -k.get("bob", 0) * c2, 0))
        for n in P.names:
            if P.parent[n] == "Root" and P.crouch:
                add(n, t=(0, -P.crouch, 0))
        # weight shift toward the leg in stance (left stance at p ~ beta/2)
        add(main, roll=k.get("roll", 0) * math.cos(TAU * (p - beta / 2)),
            pitch=k.get("pitch", 0) * s2, yaw=k.get("body_yaw", 0) * math.sin(TAU * (p - beta / 2)))
        for n in has("head"):
            sd = side(n)
            add(n, pitch=-k.get("head", 0) * c2, yaw=k.get("head_yaw", 0) * math.sin(TAU * (p - beta / 2)))
            if k.get("heads_yaw") and sd:
                add(n, yaw=k["heads_yaw"] * math.sin(TAU * p + (0 if sd == "L" else math.pi)))
            if k.get("head_push"):
                add(n, t=(0, 0, k["head_push"] * math.cos(2 * TAU * p)))
        if fam != "ape":
            for n in has("arm"):
                sd = side(n)
                if k.get("arm") is None:
                    continue
                if fam in ("biped", "march", "bird", "flapwalk"):
                    # opposite to the same-side leg: arm back while that leg is forward
                    ph = legphase.get((sd, 1), 0.0)
                    add(n, pitch=-k["arm"] * math.cos(TAU * (p + ph)))
                else:
                    add(n, pitch=k["arm"] * math.sin(TAU * p + (0 if sd == "L" else math.pi)))
        if "Chest" in out:
            add("Chest", yaw=3.0 * math.sin(TAU * (p - beta / 2)), pitch=1.0 * s2)
        if "Abdomen" in out:
            add("Abdomen", pitch=2.0 * s2, yaw=2.0 * s1)

    # ------------------------------------------------ hop
    elif fam == "hop":
        a, b = 0.16, 0.74               # take off, land
        H = k["H"]
        if p < a:
            u = p / a
            y = -0.08 * math.sin(math.pi * u)
            air = 0.0
            tilt = -0.4 * k["tilt"] * math.sin(math.pi * u)
        elif p < b:
            s = (p - a) / (b - a)
            y = H * math.sin(math.pi * s)
            air = math.sin(math.pi * s)
            tilt = k["tilt"] * math.cos(math.pi * s)
        else:
            u = (p - b) / (1 - b)
            y = -0.06 * math.sin(math.pi * u)
            air = 0.0
            tilt = -0.5 * k["tilt"] * math.sin(math.pi * u)
        add("Body", pitch=tilt, t=(0, y, 0))
        for n in has("arm"):
            sd = side(n)
            if P.body == "Frog":
                add(n, pitch=k["arm"] * 0.8 * air)                     # reach forward to land
            else:
                add(n, roll=(-1 if sd == "L" else 1) * k["arm"] * air, pitch=8 * air)   # ooze arms fling up
        for n in has("leg"):
            # hind legs kick back on take-off, then tuck
            kick = math.sin(math.pi * min(1.0, max(0.0, (p - a * 0.5) / (b - a * 0.5)))) if p < b else 0.0
            add(n, pitch=-30 * kick)

    # ------------------------------------------------ slug glide
    elif fam == "glide":
        add("Body", pitch=0.8 * math.sin(TAU * p + 1.0), t=(0, 0.012 * s2, k["surge"] * s1))
        for n in P.names:
            if n.startswith("Stalk"):
                sd = side(n)
                ph = 0 if sd == "L" else 1.7
                add(n, pitch=k["stalk"] * math.sin(TAU * p + ph), roll=0.7 * k["stalk"] * math.sin(TAU * p + ph + 1))

    # ------------------------------------------------ kraken
    elif fam == "tentacle":
        add("Body", roll=k["roll"] * s1, yaw=2.5 * math.sin(TAU * p + 0.8), t=(0, k["bob"] * (0.5 - 0.5 * c2), 0))
        tents = sorted([n for n in P.names if n.startswith("Tent")], key=lambda n: int(n[4:]))
        for i, n in enumerate(tents):
            ph = TAU * (p + i / max(1, len(tents)))
            add(n, yaw=k["tent"] * math.sin(ph), pitch=k["tent_pitch"] * math.sin(ph + 1.3))

    # ------------------------------------------------ worm / leviathan
    elif fam == "rear":
        add("Body", yaw=k["body_yaw"] * s1, roll=k["roll"] * math.sin(TAU * p + 0.6))
        for n in has("head"):
            add(n, yaw=k["head_yaw"] * math.sin(TAU * p + 0.4), pitch=-k["head"] * c2)

    # ------------------------------------------------ floaters
    elif fam == "float":
        lift = k["bob"] if k.get("bob_up") else 0.0       # bob_up: bob above the rest pose (trailing tentacles)
        add("Body", pitch=k["lean"] * math.sin(TAU * p + 0.5), roll=k["roll"] * s1, t=(0, k["bob"] * s1 + lift, 0))
        for n in has("head"):
            add(n, pitch=-k["head"] * math.sin(TAU * p + 0.9))
        for n in has("arm"):
            sd = side(n)
            add(n, pitch=k["arm"] * math.sin(TAU * p + (0.3 if sd == "L" else 0.3 + math.pi * 0.5)))
        for n in has("leg"):
            add(n, pitch=k["leg"] * math.sin(TAU * p - 0.6))

    # ------------------------------------------------ starwhale
    elif fam == "swim":
        add("Body", pitch=k["pitch"] * s1, t=(0, k["bob"] * math.sin(TAU * p - 0.8), 0))
        for n in has("arm"):                  # pectoral fins
            sd = side(n)
            add(n, roll=(-1 if sd == "L" else 1) * k["fin"] * math.sin(TAU * p + 0.6))

    # ------------------------------------------------ ouroboros: turn side-on and roll like a hoop
    elif fam == "roll":
        add("Hub", yaw=90.0)
        add("Ring", roll=-360.0 * p, t=(0, _ring_lift(P, p), 0))

    # ------------------------------------------------ shared secondary motion
    if fam != "roll":
        tails = [n for n in P.names if "tail" in P.tags[n]]
        for n in tails:
            m = re.match(r"^Tail(\d+)$", n)
            chain = int(m.group(1)) - 1 if m else 0
            lag = 0.12 * chain
            sd = n[-1] if n in ("TailL", "TailM", "TailR") else None
            extra = {"TailL": 0.0, "TailM": 0.33, "TailR": 0.66}.get(n, 0.0)
            amp = k.get("tail", 0)
            if fam == "swim" and k.get("tail_axis") == "yaw":   # fish and serpents: the tail sweeps sideways
                add(n, yaw=amp * (1 + 0.4 * chain) * math.sin(TAU * (p - 0.2 - lag)))
            elif fam == "swim":                                  # whales and rays: flukes beat up and down
                add(n, pitch=amp * math.sin(TAU * (p - 0.2 - lag)))
            elif P.body == "Scorpion" or k.get("tail_curl"):   # a segmented stinger tail arches and curls
                add(n, pitch=(3 + 3 * chain) * math.sin(TAU * (p - lag)), yaw=3 * math.sin(TAU * (p - lag) + 1))
            else:
                add(n, yaw=amp * (1 + 0.4 * chain) * math.sin(TAU * (p - lag - extra)),
                    pitch=0.25 * amp * math.sin(2 * TAU * (p - lag - extra)))
        for n in P.names:
            if "wing" not in P.tags[n]:
                continue
            sd = side(n)
            f = k.get("wingf", 1)
            amp = k.get("wing", 0)
            up = 0.5 - 0.5 * math.cos(TAU * f * p)
            add(n, roll=(-1 if sd == "L" else 1) * amp * (up - 0.3))
        if fam != "tentacle" and k.get("tent"):  # tentacles on a floater or swimmer (Jellyfish, Null): a slow wave
            tents = sorted([n for n in P.names if re.match(r"^Tent\d+$", n)], key=lambda n: int(n[4:]))
            for i, n in enumerate(tents):
                ph = TAU * (p + i / max(1, len(tents)))
                add(n, yaw=k["tent"] * math.sin(ph), pitch=k.get("tent_pitch", 0.5 * k["tent"]) * math.sin(ph + 1.3))
    res = {}
    for n, (eul, t, Rx) in out.items():
        R = rot_c(*eul)
        if Rx is not None:
            R = Rx @ R
        res[n] = (R, t)
    if k.get("swing") and P.legs:
        _plant(P, res)
        for lg in P.legs:
            if not isinstance(lg, IKLeg):
                continue
            par = P.parent[lg.name]
            Wp = _world(P, res, par) if par in P.parent else Matrix.Identity(4)
            ppv = P.pivot_c.get(par, Vector((0, 0, 0)))
            T = Wp.inverted() @ lg.target(p + lg.phase, k)
            R1, R2 = solve_ik(lg, lg.H - ppv, lg.K - ppv, lg.F - ppv, T)
            res[lg.name] = (R1, Vector((0, 0, 0)))
            res[lg.lower] = (R2, Vector((0, 0, 0)))
    return res


def _local(P, n, R, t):
    par = P.parent[n]
    ppv = P.pivot_c.get(par, Vector((0, 0, 0)))
    return Matrix.Translation(P.pivot_c[n] - ppv + t) @ R.to_4x4()


def _world(P, res, n, rest=False):
    M = Matrix.Identity(4)
    chain = []
    while n in P.parent:
        chain.append(n)
        n = P.parent[n]
    for b in reversed(chain):
        if rest:
            M = M @ _local(P, b, Matrix.Identity(3), Vector((0, 0, 0)))
        else:
            M = M @ _local(P, b, *res[b])
    return M


def _plant(P, res):
    """Stepping legs ignore their parent's sway and bob: each leg moves in the world exactly as its gait
    says (so planted feet stay planted) and the hip slides a few hundredths of a stud inside the body."""
    for lg in P.legs:
        if isinstance(lg, IKLeg):
            continue
        par = P.parent[lg.name]
        if par not in P.parent:          # parent is the Root: nothing to undo
            continue
        Wp = _world(P, res, par)
        W0 = _world(P, res, par, rest=True)
        L = _local(P, lg.name, *res[lg.name])
        L2 = Wp.inverted() @ W0 @ L
        ppv = P.pivot_c[par]
        t2 = L2.to_translation() - (P.pivot_c[lg.name] - ppv)
        res[lg.name] = (L2.to_3x3(), t2)


def matrices(P, p):
    """{bone: (R 3x3, t Vector)} in the creature frame."""
    return pose(P, p)


def key_times(P):
    n = P.k["keys"]
    return [i / n for i in range(n + 1)]
