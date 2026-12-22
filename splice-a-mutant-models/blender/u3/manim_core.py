"""
Update 3 - mutant animation sets (all 64 bodies).

Builds on the walk rigs (blender/anim): same bones, same joints, same creature frame.
    creature frame C: X = right, Y = up, Z = back; (pitch, yaw, roll) degrees; R = Ry * Rx * Rz at the joint
    +pitch = nose up / a hanging limb forward; +yaw = turn left; +roll = lean left (right side up)

Mut(rig, ctx)     measures one body (walk plan, run plan, limbs, size, ground samples)
GEN[name]         animation generators: gen(M, t) -> Pose
finalize(M, s)    Pose -> {bone: (R 3x3, t Vector)} with planted feet (IK legs) and rigid legs kept still
sample(M, spec)   the keys of one animation
"""
import math
import os
import re
import sys

from mathutils import Matrix, Quaternion, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ANIM = os.path.join(os.path.dirname(HERE), "anim")
for _p in (os.path.dirname(HERE), ANIM):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import common as C  # noqa: E402
import walks as W  # noqa: E402
from walks import IKLeg, TAU, leg_pose, parse_side, rot_c, solve_ik  # noqa: E402
from knees import shape_prims  # noqa: E402

# ------------------------------------------------------------------------------------------------ tables
_TABLE = """
Blob hop Quadruped Default
Ant insect6 MultiLeg Pincer
Beetle insect6 MultiLeg Default
Gecko sprawl Quadruped Tongue
Rat biped Biped ClawBite
Slug glide Snake Default
Mole biped Biped ClawBite
Scorpion arach8 MultiLeg Pincer
Hornet float Flyer Dive
Crab arach8 MultiLeg Pincer
Piranha swim Swimmer Ram
Spider arach8 MultiLeg Web
Porcupine quad Quadruped Spikes
Frog hop Quadruped Tongue
Owl bird Flyer Dive
Mantis insect4 MultiLeg Pincer
Cobra rear Snake Strike
Shark biped Biped Ram
Raptor biped Biped ClawBite
Bat flapwalk Flyer Dive
Jellyfish float Swimmer Electric
Wolf quad Quadruped ClawBite
Panther quad Quadruped ClawBite
Angel float Flyer Dive
Demon biped Biped ClawBite
Worm rear Snake Ram
Mammoth quad Quadruped Slam
Axolotl sprawl Quadruped Tongue
Yeti ape Biped Slam
Basilisk sprawl Quadruped Strike
Kraken tentacle Swimmer Slam
Minotaur biped Biped Ram
Griffin quad Quadruped ClawBite
Hydra quad Quadruped Strike
Kitsune quad Quadruped ClawBite
Manticore quad Quadruped Spikes
Dragon quad Quadruped ClawBite
Unicorn quad Quadruped Default
Phoenix bird Flyer Dive
Cerberus quad Quadruped ClawBite
Thunderbird bird Flyer Dive
Wyvern flapwalk Flyer Dive
Reaper float Swimmer Sword
Prismstag quad Quadruped Default
Shardback march Quadruped Spikes
Golem ape Biped Slam
Glasswing insect4 Flyer Dive
Qilin quad Quadruped Default
Haloray swim Swimmer Electric
Sunscarab insect6 MultiLeg Pincer
Orbweaver arach8 MultiLeg Web
Moonmoth insect4 Flyer Dive
Skyserpent swim Snake Ram
Starwhale swim Swimmer Ram
Moonbear ape Biped Slam
Leviathan rear Snake Ram
Singularity float Swimmer Electric
Sentinel march Biped Sword
Quasar quad Quadruped Electric
Ouroboros roll Snake Ram
Chronowyrm quad Quadruped ClawBite
Worldroot march Biped Slam
Null float Swimmer Electric
Glitch quad Quadruped ClawBite
"""
BODY_TYPE, ATTACK, FAMILY_OF = {}, {}, {}
for _ln in _TABLE.strip().splitlines():
    _b, _f, _t, _a = _ln.split()
    FAMILY_OF[_b], BODY_TYPE[_b], ATTACK[_b] = _f, _t, _a

STEPPING = {"quad", "sprawl", "insect6", "insect4", "arach8", "biped", "bird", "march", "flapwalk", "ape"}
STYLE = {f: "legs" for f in STEPPING}
STYLE.update(hop="hop", glide="glide", rear="serpent", tentacle="tentacle", float="float", swim="swim", roll="roll")
HEAVY = {"Mammoth", "Golem", "Worldroot", "Shardback", "Moonbear", "Yeti", "Kraken", "Leviathan", "Starwhale",
         "Sentinel", "Minotaur", "Porcupine"}
GALLOP = {"Wolf", "Panther", "Griffin", "Kitsune", "Dragon", "Unicorn", "Cerberus", "Prismstag", "Qilin", "Quasar",
          "Chronowyrm", "Glitch", "Hydra", "Manticore"}
INSECT_FLIP = {"insect6", "arach8"}      # these die on their backs, legs curled up

# run settings on top of the walk family (factors of the walk value, or plain values)
RUN = {
    "quad":     dict(Tf=0.62, beta=0.40, Af=1.18, liftf=1.5),
    "sprawl":   dict(Tf=0.58, beta=0.5, Af=1.12, liftf=1.3, gait="alt"),
    "insect6":  dict(Tf=0.6, beta=0.46, Af=1.15, liftf=1.3),
    "insect4":  dict(Tf=0.6, beta=0.48, Af=1.15, liftf=1.3),
    "arach8":   dict(Tf=0.6, beta=0.46, Af=1.15, liftf=1.3),
    "biped":    dict(Tf=0.66, beta=0.4, Af=1.25, liftf=1.8),
    "bird":     dict(Tf=0.62, beta=0.42, Af=1.2, liftf=1.6),
    "march":    dict(Tf=0.72, beta=0.48, Af=1.12, liftf=1.4),
    "flapwalk": dict(Tf=0.64, beta=0.42, Af=1.2, liftf=1.6),
    "ape":      dict(Tf=0.68, beta=0.44, Af=1.15, liftf=1.5),
    "hop":      dict(Tf=0.78, Hf=1.35, speedf=1.9),
    "glide":    dict(Tf=0.55, speedf=1.8),
    "tentacle": dict(Tf=0.6, speedf=1.8),
    "rear":     dict(Tf=0.6, speedf=1.8),
    "float":    dict(Tf=0.6, speedf=1.9),
    "swim":     dict(Tf=0.55, speedf=1.9),
    "roll":     dict(Tf=0.6),
}

KEYS_PER_SEC = 15          # one-shots and slow loops
KEYS_FAST = 20             # wing flaps (Hover, Fly, Run of flyers)


# ------------------------------------------------------------------------------------------------ curves
def clamp01(x):
    return 0.0 if x < 0 else 1.0 if x > 1 else x


def smooth(x):
    x = clamp01(x)
    return x * x * (3 - 2 * x)


def seg(t, a, b):
    return clamp01((t - a) / (b - a)) if b > a else (1.0 if t >= b else 0.0)


def bump(t, a, b):
    """0 -> 1 -> 0 over [a, b] (sine)"""
    u = seg(t, a, b)
    return math.sin(math.pi * u) if 0 < u < 1 else 0.0


def _ease(u, mode):
    u = clamp01(u)
    if mode == "lin":
        return u
    if mode == "in":
        return u * u * u
    if mode == "out":
        return 1 - (1 - u) ** 3
    if mode == "back":                     # overshoot, then settle
        s = 1.9
        v = u - 1
        return 1 + v * v * ((s + 1) * v + s)
    if mode == "snap":                     # very fast start
        return 1 - (1 - u) ** 5
    return u * u * (3 - 2 * u)


def kf(t, pts):
    """pose-to-pose curve: pts = [(time, value[, ease into this key])], held before the first and after the last."""
    if t <= pts[0][0]:
        return pts[0][1]
    for i in range(1, len(pts)):
        if t <= pts[i][0]:
            t0, v0 = pts[i - 1][0], pts[i - 1][1]
            t1, v1 = pts[i][0], pts[i][1]
            mode = pts[i][2] if len(pts[i]) > 2 else "smooth"
            u = _ease((t - t0) / (t1 - t0) if t1 > t0 else 1.0, mode)
            return v0 + (v1 - v0) * u
    return pts[-1][1]


def wave(p, f=1.0, ph=0.0):
    return math.sin(TAU * (f * p + ph))


def decay(t, t0, freq, damp):
    """damped wobble after t0 (starts at 1)"""
    if t < t0:
        return 0.0
    x = t - t0
    return math.exp(-damp * x) * math.cos(TAU * freq * x)


# ------------------------------------------------------------------------------------------------ pose
class Pose:
    __slots__ = ("e", "t", "R", "w", "tuck", "world", "ik", "foot", "clamp")

    def __init__(self, M):
        self.e = {n: [0.0, 0.0, 0.0] for n in M.names}
        self.t = {n: Vector((0.0, 0.0, 0.0)) for n in M.names}
        self.R = {}          # extra rotation (pre-multiplied), e.g. a walk pose
        self.w = {}          # stepping leg -> 0 planted ... 1 carried by the body
        self.tuck = {}       # IK leg -> foot offset in the parent frame when carried
        self.world = {}      # rigid leg -> (R, t) its gait transform in the root frame
        self.ik = {}         # IK leg -> foot target in the root frame (default: the rest foot)
        self.foot = {}       # stepping leg -> foot target offset (root frame)
        self.clamp = False   # keep everything above the ground

    def rot(self, n, pitch=0.0, yaw=0.0, roll=0.0):
        e = self.e.get(n)
        if e is not None:
            e[0] += pitch
            e[1] += yaw
            e[2] += roll

    def move(self, n, x=0.0, y=0.0, z=0.0):
        if n in self.t:
            self.t[n] += Vector((x, y, z))


def finalize(M, s, P=None):
    P = P or M.plan
    res = {}
    for n in M.names:
        R = rot_c(*s.e[n])
        if n in s.R:
            R = s.R[n] @ R
        res[n] = [R, Vector(s.t[n])]
    I3 = Matrix.Identity(3)
    for lg in P.legs:                                   # rigid stepping legs: planted unless carried
        if isinstance(lg, IKLeg):
            continue
        w = s.w.get(lg.name, 0.0)
        Rg, tg = s.world.get(lg.name, (I3, Vector()))
        tg = Vector(tg) + s.foot.get(lg.name, Vector())
        par = P.parent[lg.name]
        if par in P.parent:
            Wp = W._world(P, res, par)
            W0 = W._world(P, res, par, rest=True)
            L2 = Wp.inverted() @ W0 @ W._local(P, lg.name, Rg, tg)
            ppv = P.pivot_c[par]
            Rp, tp = L2.to_3x3(), L2.to_translation() - (P.pivot_c[lg.name] - ppv)
        else:
            Rp, tp = Rg, tg
        if w > 0:
            Rp = Rp.to_quaternion().slerp(Quaternion(), w).to_matrix()
            tp = tp * (1 - w)
        res[lg.name] = [Rp @ rot_c(*s.e[lg.name]), tp + s.t[lg.name]]
    for lg in P.legs:                                   # knee-cut legs: two-bone IK
        if not isinstance(lg, IKLeg):
            continue
        w = s.w.get(lg.name, 0.0)
        par = P.parent[lg.name]
        Wp = W._world(P, res, par) if par in P.parent else Matrix.Identity(4)
        ppv = P.pivot_c.get(par, Vector((0, 0, 0)))
        Hl, Kl, Fl = lg.H - ppv, lg.K - ppv, lg.F - ppv
        tgt = Vector(s.ik.get(lg.name, lg.F)) + s.foot.get(lg.name, Vector())
        T = Wp.inverted() @ tgt
        if w > 0:
            T = T.lerp(Fl + s.tuck.get(lg.name, Vector()), w)
        R1, R2 = solve_ik(lg, Hl, Kl, Fl, T)
        res[lg.name] = [R1 @ rot_c(*s.e[lg.name]), Vector(s.t[lg.name])]
        res[lg.lower] = [R2 @ rot_c(*s.e[lg.lower]), Vector(s.t[lg.lower])]
    return res


def world_mats(M, res):
    P = M.plan
    out = {}

    def get(n):
        if n in out:
            return out[n]
        par = P.parent[n]
        Mp = get(par) if par in P.parent else Matrix.Identity(4)
        m = Mp @ W._local(P, n, *res[n])
        out[n] = m
        return m

    for n in M.names:
        get(n)
    return out


def lowest(M, res, bones=None):
    wm = world_mats(M, res)
    lo = 1e9
    for n, pts in M.pts.items():
        if bones is not None and n not in bones:
            continue
        m = wm[n]
        piv = M.plan.pivot_c[n]
        for p in pts:
            y = (m @ (p - piv)).y
            if y < lo:
                lo = y
    return lo


def solve(M, s, P=None):
    """finalize, then lift the body if anything went below the ground (s.clamp)"""
    res = finalize(M, s, P)
    if not s.clamp:
        return limit_appendages(M, res)
    # planted feet stay where they are: lifting the body for a toe would only stretch the planted legs
    P0 = P or M.plan
    skip = set()
    for lg in P0.legs:
        if s.w.get(lg.name, 0.0) < 0.5:
            skip.add(lg.lower if isinstance(lg, IKLeg) else lg.name)
    bones = None if not skip else {n for n in M.pts if n not in skip}
    for _ in range(3):
        lo = lowest(M, res, bones)
        dy = M.ground - lo
        if dy <= 1e-4:
            break
        s.t[M.main].y += dy + 1e-4
        res = finalize(M, s, P)
    return limit_appendages(M, res)


def limit_appendages(M, res, tol=0.03):
    """a wing, tail, head or tentacle that swings into the ground keeps only as much of its own turn as fits"""
    cand = [n for n in M.names if n in M.free and n in M.pts]
    if not cand or lowest(M, res, set(cand)) >= M.ground - tol:
        return res
    for n in cand:
        if lowest(M, res, {n}) >= M.ground - tol:
            continue
        R0, t0 = res[n]
        q0 = Matrix(R0).to_quaternion()
        best = None
        for k in (0.8, 0.6, 0.4, 0.2, 0.0):
            res[n] = [q0.slerp(Quaternion(), 1.0 - k).to_matrix(), t0]
            lo = lowest(M, res, {n})
            if best is None or lo > best[0]:
                best = (lo, res[n])
            if lo >= M.ground - tol:
                break
        if best[0] < M.ground - tol and n in M.heads:     # the body itself dips the head: lift the nose
            for a in (10.0, 20.0, 30.0, 45.0):
                res[n] = [rot_c(a, 0.0, 0.0) @ Matrix(R0), t0]
                lo = lowest(M, res, {n})
                if lo > best[0]:
                    best = (lo, res[n])
                if lo >= M.ground - tol:
                    break
        res[n] = best[1]
    return res


# ------------------------------------------------------------------------------------------------ the body
class Mut:
    def __init__(self, rig, ctx=None):
        self.body = rig.body
        self.fam = rig.family
        self.style = STYLE[self.fam]
        self.type = BODY_TYPE[self.body]
        self.attack = ATTACK[self.body]
        self.flyer = self.type == "Flyer"
        self.heavy = self.body in HEAVY
        self.plan = W.make_plan(rig)
        P = self.plan
        self.names, self.parent, self.tags = P.names, P.parent, P.tags
        self.pivot = P.pivot_c
        self.main = "Hub" if self.fam == "roll" else "Body"
        self.run = self._run_plan(rig)
        tg = lambda t: [n for n in self.names if t in self.tags[n] and n not in (self.main, "Ring")]
        self.heads = tg("head")
        self.tails = sorted(tg("tail"), key=lambda n: (self._chain(n), n))
        self.wings = tg("wing")
        self.tents = sorted([n for n in self.names if re.match(r"^Tent\d+$", n)], key=lambda n: int(n[4:]))
        self.stalks = [n for n in self.names if n.startswith("Stalk")]
        self.legs = {lg.name: lg for lg in P.legs}
        lowers = {lg.lower for lg in P.legs if isinstance(lg, IKLeg)}
        self.lowers = lowers
        self.arms = [n for n in tg("arm") if n not in self.legs]
        self.fk_legs = [n for n in tg("leg") if n not in self.legs]           # legs that do not step
        self.shins_free = [n for n in tg("shin") if n not in lowers]          # e.g. Bat's shins on rigid legs
        self.fore = sorted([lg.name for lg in P.legs if lg.idx == 1 and lg.n > 1])
        self.hind = sorted([lg.name for lg in P.legs if lg.idx == lg.n and lg.n > 1])
        # ground samples (creature frame, absolute) per bone, body geometry only
        self.pts = {}
        allp = []
        for n, bn in rig.bones.items():
            obs = [o for o in shape_prims(bn.prims) if self._ground_group(o)]
            pts = []
            for o in obs:
                mw = o.matrix_world
                vs = o.data.vertices
                step = max(1, len(vs) // 40)
                for i in range(0, len(vs), step):
                    pts.append(C.B2C @ (mw @ vs[i].co))
            if pts:
                self.pts[n] = pts
                allp += pts
        xs = [p.x for p in allp]
        ys = [p.y for p in allp]
        zs = [p.z for p in allp]
        self.bmin = Vector((min(xs), min(ys), min(zs)))
        self.bmax = Vector((max(xs), max(ys), max(zs)))
        self.H = self.bmax.y
        self.Lz = self.bmax.z - self.bmin.z
        self.Wx = self.bmax.x - self.bmin.x
        self.size = max(self.H, self.Lz, 0.8)
        self.hip = P.hip_h if P.legs else max(0.4, self.pivot[self.main].y)
        rest = finalize(self, Pose(self))
        self.ground = lowest(self, rest)
        self.free = set(self.wings) | set(self.tails) | set(self.heads) | set(self.tents)
        self.feet_bones = set(lowers) | {n for n in self.legs if not isinstance(self.legs[n], IKLeg)}
        if self.feet_bones:
            self.feet_ground = lowest(self, rest, self.feet_bones)
        else:
            self.feet_ground = self.ground
        self.hover_h = 0.0
        if self.flyer and self.style == "legs":
            self.hover_h = round(0.55 * self.H + 0.5, 2)
        elif self.body == "Kraken":
            self.hover_h = round(0.35 * self.H, 2)
        self.ctx = ctx
        self.head_c = C.B2C @ Vector(ctx["head_c"]) if ctx is not None and "head_c" in ctx else None
        self.head_r = float(ctx["head_r"]) if ctx is not None and "head_r" in ctx else 0.4

    @staticmethod
    def _ground_group(o):
        g = str(o.get("sam_group", ""))
        g = g.split("@")[0]
        return (g == "Body" or g.startswith("BodySlot_")) and g != "BodySlot_ground"

    @staticmethod
    def _chain(n):
        m = re.match(r"^Tail(\d+)$", n)
        return int(m.group(1)) - 1 if m else 0

    def _run_plan(self, rig):
        k0 = W.params(self.body, self.fam)
        r = RUN[self.fam]
        o = dict(T=k0["T"] * r["Tf"])
        if self.fam in STEPPING:
            o.update(beta=r["beta"], A=k0["A"] * r["Af"], lift=k0["lift"] * r["liftf"])
            if r.get("gait"):
                o["gait"] = r["gait"]
            o["bob"] = 0.06 if self.fam != "insect6" else 0.03
            if self.body in HEAVY:
                o.update(T=k0["T"] * 0.76, beta=0.5, A=k0["A"] * 1.08)
        elif self.fam == "hop":
            o.update(H=k0["H"] * r["Hf"], speed=k0["speed"] * r["speedf"])
        elif self.fam != "roll":
            o.update(speed=k0["speed"] * r["speedf"])
        old = W.BODY.get(self.body)

        def plan_with(o):
            W.BODY[self.body] = dict(old or {}, **o)
            try:
                return W.make_plan(rig)
            finally:
                if old is None:
                    del W.BODY[self.body]
                else:
                    W.BODY[self.body] = old

        if self.fam in STEPPING:
            o["crouch"] = max(k0.get("crouch", 0.1), 0.16)    # a run sits a little lower
        RP = plan_with(o)
        if self.fam in STEPPING and RP.speed < 1.5 * self.plan.speed:
            # short legs cannot reach a longer stride: less bob, then a quicker cadence (never under 0.45 x walk T)
            o["bob"] = 0.02
            RP = plan_with(o)
            if RP.speed < 1.5 * self.plan.speed:
                o["T"] = max(0.45 * k0["T"], o["T"] * RP.speed / (1.6 * self.plan.speed))
                RP = plan_with(o)
        if self.fam == "quad" and self.body in GALLOP:      # transverse gallop: hind pair, then fore pair
            ph = {("L", 2): 0.0, ("R", 2): 0.09, ("L", 1): 0.5, ("R", 1): 0.59}
            for lg in RP.legs:
                lg.phase = ph.get((lg.side, lg.idx), lg.phase)
            RP.gallop = True
        else:
            RP.gallop = False
        return RP

    # ---- helpers on a pose
    def side(self, n):
        return parse_side(n)[0]

    def sgn(self, n):
        """+1 for right-side bones, -1 for left (roll by sgn * a lifts a limb outward / up)"""
        sd = self.side(n)
        return 1.0 if sd == "R" else -1.0 if sd == "L" else 0.0

    def wings_flap(self, s, a, sweep=0.0):
        for n in self.wings:
            g = self.sgn(n) or (1.0 if n.endswith("R") else -1.0)
            s.rot(n, roll=g * a, yaw=-g * sweep)

    def heads_rot(self, s, pitch=0.0, yaw=0.0, roll=0.0, spread=0.0):
        for n in self.heads:
            sd = self.side(n)
            extra = 0.0 if not sd else (spread if sd == "L" else -spread)
            s.rot(n, pitch=pitch, yaw=yaw + extra, roll=roll)

    def tails_rot(self, s, yaw=0.0, pitch=0.0, t=0.0, wag=0.0, freq=0.0):
        for n in self.tails:
            c = self._chain(n)
            g = 1.0 + 0.45 * c
            extra = {"TailL": 0.0, "TailM": 0.33, "TailR": 0.66}.get(n, 0.0)
            w = wag * math.sin(TAU * (freq * t - 0.12 * c - extra)) if wag else 0.0
            s.rot(n, yaw=(yaw + w) * g, pitch=pitch * g)

    def arms_rot(self, s, pitch=0.0, out=0.0, yaw=0.0, which=None):
        for n in self.arms:
            if self.parent.get(n) in self.arms:     # hands on arms: follow the arm
                continue
            sd = self.side(n)
            if which and sd != which:
                continue
            g = self.sgn(n)
            s.rot(n, pitch=pitch, roll=g * out, yaw=-g * yaw)

    def tents_wave(self, s, p, amp, pitch_amp=None, curl=0.0, f=1.0):
        for i, n in enumerate(self.tents):
            ph = TAU * (f * p + i / max(1, len(self.tents)))
            pa = 0.5 * amp if pitch_amp is None else pitch_amp
            s.rot(n, yaw=amp * math.sin(ph), pitch=pa * math.sin(ph + 1.3) + curl)

    def tents_out(self, s, a):
        """spread every tentacle outward from the body centre by a degrees (negative: pull in)"""
        c = self.pivot[self.main]
        for n in self.tents:
            d = self.pivot[n] - c
            d.y = 0
            if d.length < 1e-4:
                d = Vector((0, 0, 1))
            d.normalize()
            # outward tip motion: rotate about the horizontal axis square to d
            s.rot(n, pitch=a * d.z, roll=-a * d.x)

    def legs_carry(self, s, w, tuck=(0.0, 0.0, 0.0), names=None, fk=(0.0, 0.0, 0.0)):
        """lift stepping legs off the ground (w = 0 planted .. 1 carried) with a tuck offset (studs, scaled)"""
        for n, lg in self.legs.items():
            if names is not None and n not in names:
                continue
            s.w[n] = max(s.w.get(n, 0.0), w)
            if isinstance(lg, IKLeg):
                tv = Vector(tuck) * self.hip
                s.tuck[n] = s.tuck.get(n, Vector()) + tv
            else:
                s.rot(n, *fk)

    def fk_limbs(self, s, pitch=0.0, out=0.0):
        for n in self.fk_legs:
            s.rot(n, pitch=pitch, roll=self.sgn(n) * out)


# ------------------------------------------------------------------------------------------------ sampling
class Spec:
    def __init__(self, name, gen, length, loop, priority, keys=KEYS_PER_SEC, markers=(), times=None, follow=True,
                 plan=None, easing="Linear"):
        self.name, self.gen, self.length, self.loop = name, gen, length, loop
        self.priority, self.keys, self.markers, self.times = priority, keys, list(markers), times
        self.follow, self.plan, self.easing = follow, plan, easing


FOLLOW_LAG = (0.05, 0.1)


def _follow(M, s, t, gen, L, loop):
    """overlap and follow-through: tails, wings, tentacles and heads trail the body's turns and bounces"""
    def at(tt):
        if loop:
            tt %= L
        return gen(M, tt)
    a = at(t - FOLLOW_LAG[0])
    b = at(t - FOLLOW_LAG[1])
    m = M.main
    e0, e1, e2 = s.e[m], a.e[m], b.e[m]
    vy = (s.t[m].y - a.t[m].y) / FOLLOW_LAG[0] / max(0.6, M.size)
    vz = (s.t[m].z - a.t[m].z) / FOLLOW_LAG[0] / max(0.6, M.size)
    vy = max(-6.0, min(6.0, vy))
    vz = max(-6.0, min(6.0, vz))
    d1 = [e1[i] - e0[i] for i in range(3)]
    d2 = [e2[i] - e0[i] for i in range(3)]
    for n in M.tails:
        c = M._chain(n)
        d = d2 if c >= 1 else d1
        g = 0.7 if c == 0 else 0.45
        s.rot(n, pitch=0.5 * g * d[0] + 4.0 * vy, yaw=g * d[1])
    for n in M.wings:
        g = M.sgn(n) or (1.0 if n.endswith("R") else -1.0)
        s.rot(n, roll=-g * (3.0 * vy) + 0.3 * g * d1[2])
    for n in M.tents:
        s.rot(n, pitch=0.4 * d1[0] + 3.0 * vy, yaw=0.3 * d1[1])
    for n in M.heads:
        s.rot(n, pitch=0.25 * d1[0] - 1.5 * vy, yaw=0.2 * d1[1])
    for n in M.stalks:
        s.rot(n, pitch=0.5 * d1[0] - 4.0 * vy - 3.0 * vz)


BEND_AT_NECK = {"serpent", "glide"}


def pose_at(M, spec, t):
    s = spec.gen(M, t)
    if isinstance(s, dict):          # a finished pose (walk)
        return s
    if spec.follow:
        _follow(M, s, t, spec.gen, spec.length, spec.loop)
    if M.style in BEND_AT_NECK and spec.name not in ("Death", "Run"):
        # snakes and slugs lie on the ground: they bend at the neck instead of tipping the whole body
        e = s.e[M.main]
        moved = 0.65 * e[0]
        e[0] -= moved
        for n in M.heads:
            s.rot(n, pitch=moved)
    if not spec.loop or spec.name in ("Fall", "Hover", "Fly") or (M.style != "legs" and spec.name in ("Idle", "Run")):
        s.clamp = True
    return solve(M, s, spec.plan)


def key_times(spec):
    if spec.times is not None:
        return list(spec.times)
    n = max(2, int(math.ceil(spec.length * spec.keys - 1e-6)) + 1)
    return [spec.length * i / (n - 1) for i in range(n)]


def sample(M, spec):
    """[(time, {bone: (R, t)})] in the creature frame; a loop's last key equals its first"""
    out = []
    ts = key_times(spec)
    for i, t in enumerate(ts):
        if spec.loop and i == len(ts) - 1:
            out.append((t, out[0][1]))
            continue
        out.append((t, pose_at(M, spec, t)))
    return out
