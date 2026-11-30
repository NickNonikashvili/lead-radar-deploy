"""Special rigs: crabs, rat swarm, mounted horseman, Tow-King, Last Train (loco + carriage), Crater Heart, Hollow Choir,
gravity wisp, drone, hut on chicken legs, frog, and mission props (rings, harbour claw, trebuchet, scales, orrery).

DirectSolver channels are named after bones:  "<Bone>" = Euler (Roblox convention, char frame) and "<Bone>@p" = (r,u,f) in
rig-scaled units (studs x height/5).
Helpers lift(b, deg) / yawb(b, deg) / spin(b, deg) rotate a bone about axes derived from its own rest direction, so
arbitrarily oriented parts (coiled legs, crane booms, wheels) move sensibly.
"""
import math
from mathutils import Vector, Matrix
from acore import Keys, merge, eul, fwd, I3, ZERO, clamp, smooth, window, rot_axis, vadd, vscale, swing
from gen_humanoid import A
import gen_humanoid as H
import gen_quadruped as QD

UP = Vector((0, 1, 0))


def lift_axis(rig, b):
    d = rig.ydir[b]
    if abs(d.dot(UP)) > 0.85:
        return Vector((1, 0, 0)) * (1 if d.y > 0 else -1)
    return d.cross(UP).normalized()


class DirectSolver:
    def __init__(self, rig, prof):
        self.rig = rig
        self.prof = prof
        self.s = max(0.5, rig.height / 5.0)
        self.extra_fn = None
        self.damp = {}       # bone -> factor applied to its Euler channel (parts whose skinning tears on big rotations)

    def pose(self, c, t=0.0):
        r = self.rig
        P = {}
        for b in r.names:
            R = I3
            L = ZERO
            if b in c:
                k = self.damp.get(b)
                R = eul(c[b] if k is None else tuple(x * k for x in c[b]))
            if b + "@lift" in c:
                R = rot_axis(lift_axis(r, b), c[b + "@lift"]) @ R
            if b + "@yaw" in c:
                R = rot_axis(UP, c[b + "@yaw"]) @ R
            if b + "@spin" in c:
                R = rot_axis(r.ydir[b], c[b + "@spin"]) @ R
            if b + "@p" in c:
                L = fwd(c[b + "@p"]) * self.s       # positions are in rig-scaled units (s = height / 5)
            P[b] = (R, L)
        if self.extra_fn:
            self.extra_fn(P, c, t)
        return P


def dts(S):
    return clamp((S.rig.height / 6.0) ** 0.3, 0.8, 2.3) * S.prof.get("tmul", 1.0)


def mkfn(S, K, extra=None):
    def fn(t):
        c = K(t)
        if extra:
            c = merge(c, extra(t))
        return S.pose(c, t)
    return fn


def fin(S, name, keys, mk, tele, notes, extra=None, loop=False, prio="Action"):
    K = Keys(keys)
    return A(name, K.end, mkfn(S, K, extra), loop=loop, markers=mk, telegraph=tele, notes=notes, priority=prio)


def loop(S, name, T, extra, notes, mk=(), prio="Idle"):
    return A(name, T, mkfn(S, Keys([(0, {})]), extra), loop=True, markers=list(mk), notes=notes, priority=prio)


TELE = {"light": 0.35, "medium": 0.45, "heavy": 0.62, "boss": 0.85, "boss2": 1.05, "special": 1.5}


def tim(S, power):
    ts = dts(S)
    return ts, TELE[power] * (0.75 + 0.25 * ts), 0.14 * (0.7 + 0.3 * ts)


# ============================================================================================== crab
class CrabSolver(DirectSolver):
    def __init__(self, rig, prof):
        super().__init__(rig, prof)
        r = rig
        self.legs = []
        for n in r.names:
            if n.startswith("Leg") and n.endswith("_Upper"):
                base = n[:-6]
                up, mid, tip = base + "_Upper", base + "_Mid", base + "_Tip"
                if r.has(up, mid, tip):
                    self.legs.append((base, up, mid, tip, r.h[tip].copy()))
        self.legs.sort()
        self.claws = {}
        for side in ("L", "R"):
            ch = [f"Claw{side}_Arm", f"Claw{side}_Wrist", f"Claw{side}_Hand", f"Claw{side}_Pincer"]
            if r.has(*ch):
                sd = "r" if r.h[ch[0]].x > 0 else "l"
                self.claws[sd] = ch
        self.extra_fn = self._legs

    def _legs(self, P, c, t):
        r = self.rig
        # claws: lift (raise), yaw (swing in/out), pinch
        for sd, ch in self.claws.items():
            sg = 1 if sd == "r" else -1
            P[ch[0]] = (rot_axis(UP, sg * c.get("claw_yaw_" + sd, 0.0)) @ rot_axis(lift_axis(r, ch[0]), c.get("claw_" + sd, 0.0)), ZERO)
            P[ch[1]] = (rot_axis(lift_axis(r, ch[1]), c.get("wrist_" + sd, 0.0)), ZERO)
            P[ch[3]] = (rot_axis(lift_axis(r, ch[3]), c.get("pinch_" + sd, 0.0)), ZERO)
        G, Pp = r.fk(P)
        plant = c.get("plant", 1.0)
        for i, (base, up, mid, tip, end) in enumerate(self.legs):
            off = fwd(c.get("leg_" + base, (0, 0, 0))) * self.s
            tw = end + off
            if plant < 0.999:
                tw = r.carry(G, Pp, "Root", end + off).lerp(tw, plant)
            r.ik2(P, G, Pp, up, mid, end, tw, end_bone=tip, end_G=I3 if plant > 0.5 else G["Root"])


def crab_gait(S, t, T, stride, lift):
    out = {}
    for i, (base, up, mid, tip, end) in enumerate(S.legs):
        side = 0 if "L" in base[3:4] else 1
        idx = int("".join(ch for ch in base if ch.isdigit()) or 0)
        ph = 0.5 * ((idx + side) % 2)
        f = ((t / T) + ph) % 1.0
        if f < 0.5:
            u = f / 0.5
            out["leg_" + base] = (0, 0, stride / 2 - stride * u)
        else:
            u = (f - 0.5) / 0.5
            out["leg_" + base] = (0, lift * math.sin(math.pi * u), -stride / 2 + stride * smooth(u))
    return out


def build_crab(rig, spec):
    S = CrabSolver(rig, spec)
    ts = dts(S)
    boss = spec["role"] in ("boss", "world_boss")
    acts = []
    T = 3.0 * ts
    acts.append(loop(S, "Idle", T, lambda t: {"Body@p": (0, 0.03 * math.sin(2 * math.pi * t / T), 0), "Shell": (1.5 * math.sin(2 * math.pi * t / T), 0, 0),
                                              "Eyes": (8 * math.sin(2 * math.pi * t / T * 2), 15 * math.sin(2 * math.pi * t / T), 0),
                                              "pinch_r": 12 + 10 * math.sin(2 * math.pi * t / T * 2), "pinch_l": 12 + 10 * math.sin(2 * math.pi * t / T * 2 + 1.5),
                                              "claw_r": 4 * math.sin(2 * math.pi * t / T), "claw_l": 4 * math.sin(2 * math.pi * t / T + 1)},
                     "Idle: breathing bob under the shell, eyestalks swivelling, pincers flexing."))
    TM = 0.9 * ts

    def mv(t):
        d = crab_gait(S, t, TM, 0.35, 0.22)
        p = 2 * math.pi * t / TM
        d.update({"Body@p": (0, 0.02 * math.sin(2 * p), 0), "Body": (0, 3 * math.sin(p), 2 * math.sin(p)), "Eyes": (0, 8 * math.sin(p), 0),
                  "claw_r": 10.0, "claw_l": 10.0, "pinch_r": 15.0, "pinch_l": 15.0})
        return d
    acts.append(loop(S, "Move", TM, mv, "Scuttle: alternating tripods of legs, claws held up and open, shell rocking.", [(0.0, "Footstep"), (TM / 2, "Footstep")], "Movement"))
    # Attack1: right claw slam
    tsx, ta, st = tim(S, "boss" if boss else "heavy")
    th = ta + st * 1.2
    keys = [(0, {"claw_r": 0.0, "wrist_r": 0.0, "pinch_r": 0.0, "Body": (0, 0, 0), "Body@p": (0, 0, 0)}),
            (ta, {"claw_r": 55.0, "wrist_r": 25.0, "pinch_r": 35.0, "Body": (6, -10, 6), "Body@p": (0, 0.1, -0.1)}, 'hold' if boss else 'snap'),
            (ta + (0.2 * ts if boss else 0.0), {"claw_r": 58.0}, 'snap'),
            (th + (0.2 * ts if boss else 0.0), {"claw_r": -18.0, "wrist_r": -8.0, "pinch_r": 0.0, "Body": (-6, 6, -4), "Body@p": (0, -0.1, 0.2)}, 'out'),
            (th + (0.2 * ts if boss else 0.0) + 1.0 * ts, {"claw_r": 0.0, "wrist_r": 0.0, "pinch_r": 0.0, "Body": (0, 0, 0), "Body@p": (0, 0, 0)}, 'io')]
    thh = th + (0.2 * ts if boss else 0.0)
    mk = [(0.0, "TelegraphStart"), (thh - 0.06, "HitStart"), (thh + 0.12, "HitEnd"), (thh, "VFX_Impact")] + ([(thh, "CameraShake")] if rig.height > 10 else [])
    acts.append(fin(S, "Attack1", keys, mk, (0.0, ta + (0.2 * ts if boss else 0.0)),
                    "Claw slam: raises the big right claw high, pincer gaping, then hammers it down on the target."))
    if boss:
        _, ta2, st2 = tim(S, "boss2")
        th2 = ta2 + st2
        keys = [(0, {"claw_r": 0.0, "claw_l": 0.0, "claw_yaw_r": 0.0, "claw_yaw_l": 0.0, "pinch_r": 0.0, "pinch_l": 0.0, "Body@p": (0, 0, 0)}),
                (ta2, {"claw_r": 25.0, "claw_l": 25.0, "claw_yaw_r": -35.0, "claw_yaw_l": -35.0, "pinch_r": 40.0, "pinch_l": 40.0, "Body@p": (0, 0.1, -0.15)}, 'snap'),
                (th2, {"claw_r": 5.0, "claw_l": 5.0, "claw_yaw_r": 25.0, "claw_yaw_l": 25.0, "pinch_r": 0.0, "pinch_l": 0.0, "Body@p": (0, -0.05, 0.25)}, 'out'),
                (th2 + 1.1 * ts, {"claw_r": 0.0, "claw_l": 0.0, "claw_yaw_r": 0.0, "claw_yaw_l": 0.0, "pinch_r": 0.0, "pinch_l": 0.0, "Body@p": (0, 0, 0)}, 'io')]
        acts.append(fin(S, "Attack2", keys, [(0.0, "TelegraphStart"), (th2 - 0.05, "HitStart"), (th2 + 0.1, "HitEnd")], (0.0, ta2),
                        f"Scissor: spreads both claws wide with pincers open ({ta2:.2f}s telegraph), then scissors them shut in front."))
        _, ta3, _ = tim(S, "special")
        dig = 1.4 * ts
        under = 1.4 * ts
        keys = [(0, {"Root@p": (0, 0, 0), "Body": (0, 0, 0), "claw_r": 0.0, "claw_l": 0.0, "plant": 1.0}),
                (dig * 0.2, {"plant": 0.0}, 'lin'),
                (dig, {"Root@p": (0, -0.55 * S.rig.height / S.s, 0), "Body": (-8, 0, 0), "claw_r": -10.0, "claw_l": -10.0}, 'in2'),
                (dig + under, {"Root@p": (0, -0.55 * S.rig.height / S.s, 0)}, 'io'),
                (dig + under + 0.25 * ts, {"Root@p": (0, 0.15, 0.3), "Body": (12, 0, 0), "claw_r": 50.0, "claw_l": 50.0, "pinch_r": 40.0, "pinch_l": 40.0}, 'out'),
                (dig + under + 1.6 * ts, {"Root@p": (0, 0, 0), "Body": (0, 0, 0), "claw_r": 0.0, "claw_l": 0.0, "pinch_r": 0.0, "pinch_l": 0.0, "plant": 0.0}, 'io')]

        def shake(t):
            k = window(t, 0.0, 0.3, dig, dig + 0.2)
            return {"Body": (0, 0, 3 * k * math.sin(t * 30))}
        er = dig + under
        a = fin(S, "Special", keys, [(0.0, "TelegraphStart"), (0.2 * ts, "VFX_Dig"), (dig, "Submerged"), (dig, "IFrameStart"),
                                     (er - 0.4 * ts, "VFX_EruptWarning"), (er, "IFrameEnd"), (er, "HitStart"), (er + 0.3 * ts, "HitEnd"), (er, "CameraShake")],
                (0.0, dig), f"Burrow: shudders and digs straight down until submerged ({dig:.1f}s), stays under (game code moves her to the target and "
                f"shows bubbles at VFX_EruptWarning, {0.4 * ts:.1f}s before), then erupts claws-first.", shake)
        a["title"] = "Burrow"
        acts.append(a)
        keys = [(0, {"Body": (0, 0, 0), "claw_r": 0.0, "claw_l": 0.0, "claw_yaw_r": 0.0, "claw_yaw_l": 0.0, "pinch_r": 0.0, "pinch_l": 0.0, "Eyes": (0, 0, 0)}),
                (0.9 * ts, {"Body": (22, 0, 0), "claw_r": 55.0, "claw_l": 55.0, "claw_yaw_r": -30.0, "claw_yaw_l": -30.0, "pinch_r": 45.0, "pinch_l": 45.0, "Eyes": (20, 0, 0)}, 'out'),
                (2.6 * ts, {"Body": (20, 0, 0)}, 'io'),
                (3.5 * ts, {"Body": (0, 0, 0), "claw_r": 0.0, "claw_l": 0.0, "claw_yaw_r": 0.0, "claw_yaw_l": 0.0, "pinch_r": 0.0, "pinch_l": 0.0, "Eyes": (0, 0, 0)}, 'io')]
        acts.append(fin(S, "Roar", keys, [(0.0, "IntroStart"), (0.9 * ts, "SFX_Roar"), (0.9 * ts, "CameraShake"), (3.5 * ts, "IntroEnd")], None,
                        "Intro: rears the front of the carapace up, both claws raised wide and gaping, eyestalks erect.",
                        lambda t: {"pinch_r": 10 * window(t, 0.9 * ts, 1.0 * ts, 2.5 * ts, 2.8 * ts) * math.sin(t * 25),
                                   "pinch_l": 10 * window(t, 0.9 * ts, 1.0 * ts, 2.5 * ts, 2.8 * ts) * math.sin(t * 23)}))
    keys = [(0, {"Body": (0, 0, 0), "claw_r": 0.0, "claw_l": 0.0, "Eyes": (0, 0, 0)}),
            (0.07 * ts, {"Body": (6, 0, 8), "claw_r": 18.0, "claw_l": 22.0, "Eyes": (-25, 10, 0)}, 'out'),
            (0.5 * ts, {"Body": (0, 0, 0), "claw_r": 0.0, "claw_l": 0.0, "Eyes": (0, 0, 0)}, 'io')]
    acts.append(fin(S, "Hit", keys, [(0.0, "HitReact")], None, "Jolts; eyestalks duck, claws flinch up."))
    L = 2.2 * ts
    legs_curl = {f"leg_{b}": (0, 0.35, 0) for (b, *_rest) in S.legs}
    keys = [(0, dict({f"leg_{b}": (0, 0, 0) for (b, *_rest) in S.legs}, **{"Root@p": (0, 0, 0), "Body": (0, 0, 0), "claw_r": 0.0, "claw_l": 0.0, "Eyes": (0, 0, 0), "plant": 1.0})),
            (0.4 * ts, {"claw_r": 30.0, "claw_l": 30.0, "Eyes": (20, 0, 0)}, 'out'),
            (0.45 * ts, {"plant": 0.0}, 'lin'),
            (1.2 * ts, dict(legs_curl, **{"Root@p": (0, -0.16 * S.rig.height / S.s, 0), "Body": (-6, 0, 10), "claw_r": -8.0, "claw_l": -6.0, "Eyes": (-40, 0, 0), "plant": 0.0}), 'in2'),
            (L, {"Body": (-8, 0, 12)}, 'io')]
    acts.append(fin(S, "Death", keys, [(0.0, "DeathStart"), (1.2 * ts, "DeathGround"), (L, "DeathEnd")] + ([(1.2 * ts, "CameraShake")] if rig.height > 10 else []), None,
                    "Death: claws jerk up, then the legs give out and curl in; the shell slumps to the ground, eyestalks drooping."))
    return acts


# ============================================================================================== swarm
def build_swarm(rig, spec):
    S = DirectSolver(rig, spec)
    rats = sorted({n.split("_")[0] for n in rig.names if n.startswith("Rat")})
    ts = dts(S) * 0.8

    def rat_pose(t, mode, k=1.0):
        d = {}
        for i, rt in enumerate(rats):
            ph = i * 0.37
            if mode == "idle":
                p = 2 * math.pi * (t / 2.4 + ph)
                d[f"{rt}_Head"] = (6 * math.sin(p * 3) + 4, 15 * math.sin(p), 0)
                d[f"{rt}_Neck"] = (4 * math.sin(p * 2), 0, 0)
                d[f"{rt}_Spine@p"] = (0, 0.015 * math.sin(p * 4), 0)
                d[f"{rt}_Tail1"] = (0, 20 * math.sin(p * 1.3), 0)
                d[f"{rt}_Tail2"] = (0, 25 * math.sin(p * 1.3 - 0.8), 0)
            elif mode == "move":
                p = 2 * math.pi * (t / 0.3 + ph * 2)
                q = 2 * math.pi * (t / 1.2 + ph)
                d[f"{rt}_Spine@p"] = (0.12 * math.sin(q), 0.04 * abs(math.sin(p)), 0.12 * math.cos(q))
                d[f"{rt}_Spine"] = (3 * math.sin(p), 12 * math.cos(q), 0)
                d[f"{rt}_Chest"] = (-4 * math.sin(p), 0, 0)
                for leg, o in (("LegFL", 0.0), ("LegBR", 0.0), ("LegFR", math.pi), ("LegBL", math.pi)):
                    d[f"{rt}_{leg}_Upper"] = (35 * math.sin(p + o), 0, 0)
                d[f"{rt}_Head"] = (-5, 0, 0)
                d[f"{rt}_Tail1"] = (8, 20 * math.sin(p * 0.5), 0)
                d[f"{rt}_Tail2"] = (0, 25 * math.sin(p * 0.5 - 0.8), 0)
        return d
    T = 2.4
    acts = [loop(S, "Idle", T, lambda t: rat_pose(t, "idle"), "Idle: six rats sniffing on their own rhythms, tails flicking.")]
    acts.append(loop(S, "Move", 1.2, lambda t: rat_pose(t, "move"), "Swarm scurry: every rat scampers on its own phase, weaving around the pack centre.",
                     [(0.0, "SFX_Scurry")], "Movement"))
    # attack: staggered lunges
    _, ta, st = tim(S, "medium")
    keys = [(0, {})]
    ks = []
    mk = [(0.0, "TelegraphStart")]
    for i, rt in enumerate(rats):
        t0 = ta * 0.9 + i * 0.06
        ks += [(0, {f"{rt}_Spine@p": (0, 0, 0), f"{rt}_Head": (0, 0, 0), f"{rt}_Spine": (0, 0, 0)}),
               (t0, {f"{rt}_Spine@p": (0, 0.02, -0.15), f"{rt}_Head": (20, 0, 0), f"{rt}_Spine": (8, 0, 0)}, 'snap'),
               (t0 + st, {f"{rt}_Spine@p": (0, 0.05, 0.45), f"{rt}_Head": (-15, 0, 0), f"{rt}_Spine": (-8, 0, 0)}, 'out'),
               (t0 + st + 0.6, {f"{rt}_Spine@p": (0, 0, 0), f"{rt}_Head": (0, 0, 0), f"{rt}_Spine": (0, 0, 0)}, 'io')]
    mk += [(ta * 0.9 + st, "HitStart"), (ta * 0.9 + 5 * 0.06 + st + 0.05, "HitEnd")]
    acts.append(fin(S, "Attack1", ks, mk, (0.0, ta * 0.9), f"Swarm bite: the pack bunches and rears ({ta * 0.9:.2f}s telegraph), then rats lunge in a rippling wave."))
    ks = [(0, {f"{rt}_Spine": (0, 0, 0) for rt in rats}), (0.08, {f"{rt}_Spine": (10, 25 * (1 if i % 2 else -1), 0) for i, rt in enumerate(rats)}, 'out'),
          (0.5, {f"{rt}_Spine": (0, 0, 0) for rt in rats}, 'io')]
    acts.append(fin(S, "Hit", ks, [(0.0, "HitReact")], None, "Pack flinches and scatters a step."))
    ks = [(0, dict({f"{rt}_Spine": (0, 0, 0) for rt in rats}, **{f"{rt}_Spine@p": (0, 0, 0) for rt in rats})),
          (1.4, dict({f"{rt}_Spine": (0, 30 * (i - 2.5), 170 if i % 2 else -170) for i, rt in enumerate(rats)},
                     **{f"{rt}_Spine@p": (0.6 * math.cos(i * 1.1), 0.2, 0.6 * math.sin(i * 1.1)) for i, rt in enumerate(rats)}), 'out'),
          (2.0, {}, 'io')]
    acts.append(fin(S, "Death", ks, [(0.0, "DeathStart"), (1.4, "DeathGround"), (2.0, "DeathEnd")], None,
                    "Death: the rats scatter outward and flip onto their backs."))
    return acts


# ============================================================================================== horseman
class HorsemanSolver:
    def __init__(self, rig, prof):
        self.rig = rig
        self.prof = prof
        self.Q = QD.QuadSolver(rig, prof, prefix="Horse_")
        self.H = H.HumanoidSolver(rig, prof)
        self.H.legs = {}
        self.s = self.H.s

    def pose(self, c, t=0.0):
        P = self.Q.pose(c, t)
        PR = self.H.pose(c, t)
        r = self.rig
        Rs, Ls = P["Horse_Spine"]
        hs = r.h["Horse_Spine"]
        for b, v in PR.items():
            if b.startswith("Horse_") or b == "Root":
                continue
            P[b] = v
        R0, L0 = PR.get("LowerTorso", (I3, ZERO))
        hl = r.h["LowerTorso"]
        moved = hs + Ls + Rs @ (hl - hs)
        P["LowerTorso"] = (Rs @ R0, moved - hl + Rs @ L0)
        P["Root"] = PR.get("Root", (I3, ZERO))
        return P


def build_horseman(rig, spec):
    S = HorsemanSolver(rig, spec)
    Q, Hs = S.Q, S.H
    ts = QD.qts(Q)
    g = QD.GAITS["gallop"]
    acts = []
    T = 3.4 * ts
    acts.append(loop(S, "Idle", T, lambda t: {"chestR": (1.5 * math.sin(2 * math.pi * t / T), 0, 0), "neckR": (4 * math.sin(2 * math.pi * t / T + 1), 6 * math.sin(math.pi * t / T), 0),
                                              "headR": (4 * math.sin(4 * math.pi * t / T), 0, 0), "spine": (2 * math.sin(2 * math.pi * t / T), 6 * math.sin(math.pi * t / T), 0),
                                              "armR": (4 * math.sin(2 * math.pi * t / T), 0, 0), "fl": (0, 0.12 * max(0, math.sin(2 * math.pi * t / T * 2)) ** 6, 0)},
                     "Idle: the horse breathes and paws, the headless rider turns slowly in the saddle as if looking."))
    TM = g["T"] * ts

    def mv(t):
        d = QD.feet(t, TM, g)
        p = 2 * math.pi * t / TM
        d.update({"spineR": (6 * math.sin(p), 0, 0), "chestR": (-6 * math.sin(p + 0.6), 0, 0), "hips": (0, 0.07 * math.sin(p + 1.2), 0),
                  "neckR": (-10 + 8 * math.sin(p + 2.2), 0, 0), "headR": (6 * math.sin(p + 2.6), 0, 0), "tail": 12,
                  "spine": (-12 + 4 * math.sin(p + 1.5), 0, 0), "root": (0, 0.05 * math.sin(p + 1.8), 0), "armR": (25, 0, 10), "elbR": 30.0,
                  "armL": (40, 0, -5), "elbL": 50.0})
        return d
    acts.append(A("Move", TM, mkfn(S, Keys([(0, {})]), mv), loop=True, markers=[(0.0, "Footstep"), (TM * 0.5, "Footstep")], priority="Movement",
                  notes="Gallop: rotary gallop in place; the rider leans forward and rides the rhythm, reins in the left hand."))
    tsx, ta, st = QD.tim(Q, "boss")
    th = ta + st * 1.2
    keys = [(0, {"spine": (0, 0, 0), "armR": (0, 0, 0), "elbR": 0.0, "dwR": 0.0, "dirR": (0.7, 0.4, 0.6), "headR": (0, 0, 0), "neckR": (0, 0, 0)}),
            (ta, {"spine": (6, -45, 0), "dwR": 1.0, "dirR": (0.7, 0.4, 0.6), "elbR": Hs.ER(40), "neckR": (10, 0, 0), "headR": (8, -10, 0)}, 'snap'),
            (ta + st * 0.6, {"dirR": (0.1, -0.2, -1.0), "spine": (-6, 0, 0)}, 'lin'),
            (th, {"spine": (-10, 35, 0), "dirR": (-0.9, -0.3, -0.3), "elbR": Hs.ER(8), "neckR": (-6, 0, 0), "headR": (-4, 10, 0)}, 'out'),
            (th + 1.0 * ts, {"spine": (0, 0, 0), "dwR": 0.0, "elbR": 0.0, "headR": (0, 0, 0), "neckR": (0, 0, 0)}, 'io')]
    acts.append(fin(S, "Attack1", keys, [(0.0, "TelegraphStart"), (ta + st * 0.3, "HitStart"), (th + 0.05, "HitEnd")], (0.0, ta),
                    f"Saddle sweep: the rider twists back with the blade high ({ta:.2f}s telegraph), then cuts a wide low arc from horseback."))
    a2 = QD.atk_rearstomp(Q, "Attack2", "boss2", "Trample")
    fn0 = a2["fn"]
    acts.append(dict(a2, fn=lambda t, f=fn0: f(t)))
    # make the rider lean during the rear (wrap: rider follows the horse spine already through LowerTorso composition)
    acts[-1] = rewrap(S, a2, extra=lambda t: {"spine": (-25 * window(t, 0.2, 0.5, a2["length"] * 0.45, a2["length"] * 0.6), 0, 0),
                                               "armR": (60 * window(t, 0.2, 0.5, a2["length"] * 0.45, a2["length"] * 0.6), 0, 20)})
    sp = QD.sp_charge(Q, "Special", "Midnight Charge")
    acts.append(rewrap(S, sp, extra=lambda t: {"spine": (-18, 0, 0), "dwR": 1.0, "dirR": (0.5, 0.75, -0.4), "elbR": Hs.ER(20)}))
    acts[-1]["notes"] = "Midnight Charge: " + sp["notes"] + " The rider holds the blade high throughout."
    acts[-1]["title"] = "Midnight Charge"
    ro = QD.atk_rearstomp(Q, "Roar", "special", "Rearing neigh")
    acts.append(rewrap(S, ro, extra=lambda t: {"dwR": window(t, 0.3, 0.8, ro["length"] * 0.5, ro["length"] * 0.75), "dirR": (0.3, 1.0, 0.1), "elbR": Hs.ER(10) * window(t, 0.3, 0.8, ro["length"] * 0.5, ro["length"] * 0.75)}))
    acts[-1]["markers"] = [(0.0, "IntroStart"), (0.5, "SFX_Neigh"), (acts[-1]["length"], "IntroEnd")]
    acts[-1]["telegraph"] = None
    acts[-1]["notes"] = "Intro: the horse rears and screams while the rider lifts the blade to the moon, then crashes down."
    acts.append(rewrap(S, QD.hit(Q, True), extra=lambda t: {"spine": (10 * window(t, 0, 0.07, 0.1, 0.5), 0, 0)}))
    d = QD.death(Q)
    acts.append(rewrap(S, d, extra=lambda t: {"spine": (-30 * smooth(t / 1.5), 0, 20 * smooth(t / 1.5)), "armR": (40 * smooth(t / 1.5), 0, 40 * smooth(t / 1.5))}))
    acts[-1]["notes"] = "Death: the horse buckles and rolls onto its side; the rider slumps with it and the ink unravels (VFX)."
    return acts


def rewrap(S, a, extra):
    """Re-run a quadruped action's keys through the horseman solver (horse + rider) with an extra rider layer."""
    K = a.get("_keys")
    base_fn = a["fn"]
    # Quadruped actions are closures over Q; rebuild by sampling their channel dict is not possible, so we evaluate the
    # horse part through S.Q via a channel recorder.
    return dict(a, fn=_compose(S, a, extra))


def _compose(S, a, extra):
    rec = {}
    Q = S.Q
    orig_pose = Q.pose

    def fn(t):
        captured = {}

        def cap(c, tt=0.0):
            captured.update(c)
            return {}
        Q.pose = cap
        try:
            a["fn"](t)
        finally:
            Q.pose = orig_pose
        c = merge(captured, extra(t)) if extra else captured
        return S.pose(c, t)
    return fn


# ============================================================================================== Tow-King
class TowSolver(DirectSolver):
    def __init__(self, rig, prof):
        super().__init__(rig, prof)
        self.arms = {}
        for sd, side in (("l", "L"), ("r", "R")):
            ch = (f"Arm{side}_Upper", f"Arm{side}_Lower", f"Hand{side}")
            if rig.has(*ch):
                self.arms["r" if rig.h[ch[0]].x > 0 else "l"] = ch
        self.wheels = [n for n in rig.names if n.startswith("Wheel")]
        self.extra_fn = self._solve

    def _solve(self, P, c, t):
        r = self.rig
        for w in self.wheels:
            sg = -1 if r.ydir[w].x > 0 else 1      # roll forward: tyre top moves toward -z
            P[w] = (rot_axis(r.ydir[w], sg * c.get("wheels", 0.0)), ZERO)
        G, Pp = r.fk(P)
        for sd, (up, lo, hd) in self.arms.items():
            off = c.get("hand_" + sd, (0, 0, 0))
            end = r.h[hd]
            tgt = end + fwd(off) * self.s
            r.ik2(P, G, Pp, up, lo, end, tgt, end_bone=hd, end_G=rot_axis(Vector((1, 0, 0)), c.get("handpitch_" + sd, 0.0)))


def build_towking(rig, spec):
    S = TowSolver(rig, spec)
    ts = dts(S)
    acts = []
    T = 2.4 * ts
    acts.append(loop(S, "Idle", T, lambda t: {"Body": (0.4 * math.sin(t * 40), 0, 0.5 * math.sin(t * 33)), "Head": (2 * math.sin(2 * math.pi * t / T), 12 * math.sin(math.pi * t / T), 0),
                                              "Jaw@lift": -4 - 4 * math.sin(2 * math.pi * t / T * 2) ** 8, "Boom1@lift": 2 * math.sin(2 * math.pi * t / T),
                                              "Hook": (6 * math.sin(2 * math.pi * t / T + 1), 0, 4 * math.sin(2 * math.pi * t / T)),
                                              "Body@p": (0, 0.02 * math.sin(2 * math.pi * t / T), 0)},
                     "Idle: engine shudder, cab-head scanning with its headlights, bumper-jaw clacking, tow hook swinging."))
    TM = 2.0 * ts

    def mv(t):
        p = 2 * math.pi * t / TM
        d = {}
        for sd, ph in (("r", 0.0), ("l", math.pi)):
            q = p + ph
            u = (math.sin(q) + 1) / 2
            reach = math.cos(q)
            d["hand_" + sd] = (0, 0.45 * max(0, math.sin(q)), 0.9 * reach)
            d["handpitch_" + sd] = 15 * max(0, math.sin(q))
        d.update({"wheels": 360.0 * t / TM, "Body@p": (0, 0.06 * math.sin(2 * p), 0.06 * math.sin(2 * p)), "Body": (1.5 * math.sin(2 * p), 2 * math.sin(p), 2 * math.sin(p)),
                  "Head": (-3 * math.sin(2 * p), -3 * math.sin(p), 0), "Hook": (12 * math.sin(p), 0, 6 * math.sin(p))})
        return d
    acts.append(loop(S, "Move", TM, mv, "Crawl: the hydraulic arms reach and drag alternately while the rear wheels grind round; the cab-head lurches.",
                     [(0.0, "Footstep"), (TM / 2, "Footstep"), (0.0, "CameraShake")], "Movement"))
    _, ta, st = tim(S, "boss")
    th = ta + st * 1.3
    keys = [(0, {"hand_r": (0, 0, 0), "handpitch_r": 0.0, "Body": (0, 0, 0), "Head": (0, 0, 0)}),
            (ta, {"hand_r": (0.3, 2.2, -0.3), "handpitch_r": -40.0, "Body": (4, -8, 6), "Head": (6, -12, 0)}, 'hold'),
            (ta + 0.15 * ts, {"hand_r": (0.3, 2.3, -0.3)}, 'snap'),
            (th + 0.15 * ts, {"hand_r": (-0.2, -0.1, 0.5), "handpitch_r": 10.0, "Body": (-5, 6, -4), "Head": (-4, 6, 0)}, 'out'),
            (th + 0.15 * ts + 1.1 * ts, {"hand_r": (0, 0, 0), "handpitch_r": 0.0, "Body": (0, 0, 0), "Head": (0, 0, 0)}, 'io')]
    thh = th + 0.15 * ts
    acts.append(fin(S, "Attack1", keys, [(0.0, "TelegraphStart"), (thh - 0.08, "HitStart"), (thh + 0.15, "HitEnd"), (thh, "VFX_Shockwave"), (thh, "CameraShake")],
                    (0.0, ta + 0.15 * ts), "Scrap hammer: hauls the right hydraulic arm high, holds, then hammers it down (shockwave)."))
    _, ta2, st2 = tim(S, "boss2")
    th2 = ta2 + st2
    keys = [(0, {"Head": (0, 0, 0), "Jaw@lift": 0.0, "Body@p": (0, 0, 0), "Body": (0, 0, 0), "hand_r": (0, 0, 0), "hand_l": (0, 0, 0)}),
            (ta2, {"Head": (10, 0, 0), "Jaw@lift": -30.0, "Body@p": (0, 0.1, -0.4), "Body": (4, 0, 0)}, 'snap'),
            (th2, {"Head": (-8, 0, 0), "Jaw@lift": -35.0, "Body@p": (0, -0.05, 0.7), "Body": (-3, 0, 0), "hand_r": (0, 0, 0.3), "hand_l": (0, 0, 0.3)}, 'out'),
            (th2 + 0.08, {"Jaw@lift": 0.0}, 'snap'),
            (th2 + 1.0 * ts, {"Head": (0, 0, 0), "Jaw@lift": 0.0, "Body@p": (0, 0, 0), "Body": (0, 0, 0), "hand_r": (0, 0, 0), "hand_l": (0, 0, 0)}, 'io')]
    acts.append(fin(S, "Attack2", keys, [(0.0, "TelegraphStart"), (th2 - 0.05, "HitStart"), (th2 + 0.1, "HitEnd")], (0.0, ta2),
                    f"Bumper bite: rears the cab back, bumper-jaw dropping open ({ta2:.2f}s telegraph), then lunges and crunches it shut."))
    _, ta3, _ = tim(S, "special")
    keys = [(0, {"Boom1@lift": 0.0, "Boom2@lift": 0.0, "Hook": (0, 0, 0), "Body": (0, 0, 0), "Chain": (0, 0, 0)}),
            (ta3, {"Boom1@lift": 18.0, "Boom2@lift": 25.0, "Hook": (40, 0, 0), "Body": (-4, 0, 0)}, 'io'),
            (ta3 + 0.3 * ts, {"Boom1@lift": -35.0, "Boom2@lift": -40.0, "Hook": (-60, 0, 0), "Body": (5, 0, 0)}, 'out'),
            (ta3 + 1.3 * ts, {"Boom1@lift": -33.0, "Boom2@lift": -38.0, "Hook": (-50, 0, 0)}, 'io'),
            (ta3 + 2.3 * ts, {"Boom1@lift": 10.0, "Boom2@lift": 12.0, "Hook": (20, 0, 0), "Body": (-3, 0, 0)}, 'in2'),
            (ta3 + 3.2 * ts, {"Boom1@lift": 0.0, "Boom2@lift": 0.0, "Hook": (0, 0, 0), "Body": (0, 0, 0)}, 'io')]
    rel = ta3 + 0.3 * ts
    a = fin(S, "Special", keys, [(0.0, "TelegraphStart"), (0.0, "VFX_BeaconFlash"), (rel, "Release"), (rel, "HitStart"), (ta3 + 1.3 * ts, "GrabHold"),
                                 (ta3 + 2.3 * ts, "HitEnd")], (0.0, ta3),
            f"Tow Hook: the beacon flashes and the crane boom cranks up and back ({ta3:.2f}s telegraph), then whips forward and down to fling the "
            "hook (Release): a grabbed player is reeled in until HitEnd.")
    a["title"] = "Tow Hook"
    acts.append(a)
    keys = [(0, {"Body": (0, 0, 0), "Head": (0, 0, 0), "Jaw@lift": 0.0, "hand_r": (0, 0, 0), "hand_l": (0, 0, 0), "OutriggerL@lift": 0.0, "OutriggerR@lift": 0.0}),
            (1.0 * ts, {"Body": (12, 0, 0), "Head": (14, 0, 0), "Jaw@lift": -30.0, "hand_r": (0.5, 1.6, 0.0), "hand_l": (-0.5, 1.6, 0.0), "OutriggerL@lift": -20.0, "OutriggerR@lift": -20.0}, 'out'),
            (2.8 * ts, {"Body": (11, 0, 0), "Jaw@lift": -28.0}, 'io'),
            (3.8 * ts, {"Body": (0, 0, 0), "Head": (0, 0, 0), "Jaw@lift": 0.0, "hand_r": (0, 0, 0), "hand_l": (0, 0, 0), "OutriggerL@lift": 0.0, "OutriggerR@lift": 0.0}, 'io')]
    acts.append(fin(S, "Roar", keys, [(0.0, "IntroStart"), (1.0 * ts, "SFX_Horn"), (1.0 * ts, "CameraShake"), (3.8 * ts, "IntroEnd")], None,
                    "Intro: digs in the outriggers and rears the cab up, arms spread, bumper-jaw open, blaring its horn.",
                    lambda t: {"Body": (0, 0, 1.0 * window(t, ts, 1.2 * ts, 2.8 * ts, 3.0 * ts) * math.sin(t * 35))}))
    keys = [(0, {"Body": (0, 0, 0), "Head": (0, 0, 0)}), (0.08 * ts, {"Body": (-3, 3, 3), "Head": (8, -10, 0)}, 'out'), (0.5 * ts, {"Body": (0, 0, 0), "Head": (0, 0, 0)}, 'io')]
    acts.append(fin(S, "Hit", keys, [(0.0, "HitReact")], None, "Chassis jolts; cab-head snaps aside."))
    L = 3.0 * ts
    keys = [(0, {"Body": (0, 0, 0), "Body@p": (0, 0, 0), "Head": (0, 0, 0), "Jaw@lift": 0.0, "Boom1@lift": 0.0, "hand_r": (0, 0, 0), "hand_l": (0, 0, 0)}),
            (0.5 * ts, {"Body": (6, 0, 0), "Head": (12, 0, 0), "Jaw@lift": -25.0}, 'out'),
            (1.6 * ts, {"Body": (-4, 0, 6), "Body@p": (0, -0.25, 0), "Head": (-15, 0, 10), "Jaw@lift": -20.0, "Boom1@lift": -45.0, "hand_r": (0.6, 0, 0.4), "hand_l": (-0.6, 0, 0.4)}, 'in2'),
            (L, {"Body": (-5, 0, 7), "Head": (-18, 0, 12), "Boom1@lift": -50.0}, 'io')]
    acts.append(fin(S, "Death", keys, [(0.0, "DeathStart"), (1.6 * ts, "DeathGround"), (1.6 * ts, "CameraShake"), (L, "DeathEnd")], None,
                    "Death: rears in a last horn-blast, then the arms splay, the chassis drops and the boom crashes down; lights die (fade _Glow)."))
    return acts


# ============================================================================================== Last Train
def build_loco(rig, spec):
    S = DirectSolver(rig, spec)
    wheels = [n for n in rig.names if n.startswith("Wheel")]

    def wheel_d(ang):
        d = {}
        for w in wheels:
            sg = -1 if rig.ydir[w].x > 0 else 1    # roll forward
            d[w + "@spin"] = sg * ang
        return d
    ts = dts(S)
    acts = []
    T = 2.0
    acts.append(loop(S, "Idle", T, lambda t: merge({"Body@p": (0, 0.03 * math.sin(2 * math.pi * t / T), 0), "Body": (0.2 * math.sin(2 * math.pi * t / T), 0, 0.15 * math.sin(math.pi * t / T)),
                                                    "Bell": (6 * math.sin(2 * math.pi * t / T), 0, 4 * math.sin(math.pi * t / T))}),
                     "Idle: idling chuff (the boiler breathes), the bell swaying.", [(0.0, "SFX_Chuff"), (T / 2, "SFX_Chuff")]))
    TM = 1.2

    def mv(t):
        p = 2 * math.pi * t / TM
        return merge(wheel_d(360.0 * t / TM), {"Body@p": (0, 0.05 * abs(math.sin(2 * p)), 0), "Body": (0.4 * math.sin(2 * p), 0.3 * math.sin(p), 0.6 * math.sin(p)),
                                               "Bell": (14 * math.sin(p), 0, 8 * math.sin(p + 1))})
    acts.append(loop(S, "Move", TM, mv, "Running: driving wheels turn one revolution per loop, the engine rocks and bounces, bell swinging.",
                     [(0.0, "SFX_Chuff"), (TM / 4, "SFX_Chuff"), (TM / 2, "SFX_Chuff"), (3 * TM / 4, "SFX_Chuff")], "Movement"))
    _, ta, st = tim(S, "boss")
    keys = [(0, {"Body": (0, 0, 0), "Bell": (0, 0, 0), "Body@p": (0, 0, 0)}),
            (ta, {"Body": (2, 0, 0), "Body@p": (0, 0.15, -0.2), "Bell": (40, 0, 0)}, 'io'),
            (ta + 0.15, {"Bell": (-45, 0, 0), "Body": (-1.5, 0, 0)}, 'out'),
            (ta + 0.45, {"Bell": (40, 0, 0)}, 'io'), (ta + 0.75, {"Bell": (-35, 0, 0)}, 'io'), (ta + 1.05, {"Bell": (25, 0, 0)}, 'io'),
            (ta + 2.0, {"Body": (0, 0, 0), "Bell": (0, 0, 0), "Body@p": (0, 0, 0)}, 'io')]

    def shake(t):
        k = window(t, ta * 0.5, ta, ta + 1.0, ta + 1.4)
        return {"Body": (0.6 * k * math.sin(t * 50), 0, 0.5 * k * math.sin(t * 43))}
    acts.append(fin(S, "Attack1", keys, [(0.0, "TelegraphStart"), (0.0, "VFX_SteamBuild"), (ta + 0.15, "Release"), (ta + 0.15, "HitStart"), (ta + 1.05, "HitEnd"), (ta + 0.15, "SFX_Whistle")],
                    (0.0, ta), f"Ghost Whistle: steam builds and the engine rears slightly ({ta:.2f}s telegraph), then the bell clangs and a whistle shockwave rolls out of the front (cone).", shake))
    _, ta2, st2 = tim(S, "boss2")
    keys = [(0, merge({"Root@p": (0, 0, 0), "Body": (0, 0, 0)}, wheel_d(0))),
            (ta2, merge({"Root@p": (0, 0, -0.4), "Body": (1.5, 0, 0)}, wheel_d(-90)), 'io'),
            (ta2 + 0.35 * ts, merge({"Root@p": (0, 0, 2.4), "Body": (-1.0, 0, 0)}, wheel_d(500)), 'out'),
            (ta2 + 1.6 * ts, merge({"Root@p": (0, 0, 0), "Body": (0, 0, 0)}, wheel_d(360)), 'io')]
    acts.append(fin(S, "Attack2", keys, [(0.0, "TelegraphStart"), (ta2 + 0.1 * ts, "HitStart"), (ta2 + 0.4 * ts, "HitEnd"), (ta2 + 0.35 * ts, "CameraShake")],
                    (0.0, ta2), f"Buffer Ram: rolls back a length ({ta2:.2f}s telegraph), then slams forward ~2.4 rig-scaled studs with the wheels spinning and eases back."))
    _, ta3, _ = tim(S, "special")
    spin_t = 2.2 * ts

    def sp(t):
        k = smooth(t / (ta3 + 0.3))
        ang = 720.0 * (t ** 2) / max(ta3, 0.1) if t < ta3 else 720.0 * ta3 + 1440.0 * (t - ta3)
        d = wheel_d(ang)
        d["Body"] = (0.8 * k * math.sin(t * 40), 0, 1.0 * k * math.sin(t * 31))
        d["Bell"] = (35 * math.sin(t * 8) * k, 0, 0)
        return d
    keys = [(0, {"Body@p": (0, 0, 0)}), (ta3, {"Body@p": (0, 0.1, -0.15)}, 'io'), (ta3 + spin_t, {"Body@p": (0, 0.05, 0.1)}, 'io'), (ta3 + spin_t + 1.0, {"Body@p": (0, 0, 0)}, 'io')]
    a = fin(S, "Special", keys, [(0.0, "TelegraphStart"), (0.0, "VFX_Firebox"), (ta3, "ChargeStart"), (ta3, "HitStart"), (ta3 + spin_t, "ChargeEnd"), (ta3 + spin_t, "HitEnd"),
                                 (ta3, "CameraShake")], (0.0, ta3),
            f"Full Steam: the firebox roars and the wheels slip faster and faster ({ta3:.2f}s telegraph), then it charges down the line for {spin_t:.1f}s "
            "(drive the train between ChargeStart and ChargeEnd; everything on the track is hit).", sp)
    a["title"] = "Full Steam"
    acts.append(a)
    keys = [(0, {"Bell": (0, 0, 0), "Body": (0, 0, 0)})]
    t = 0.3
    for i in range(3):
        keys += [(t, {"Bell": (45, 0, 0)}, 'io'), (t + 0.3, {"Bell": (-45, 0, 0)}, 'io')]
        t += 0.6
    keys += [(t + 0.8, {"Bell": (0, 0, 0)}, 'io')]
    acts.append(fin(S, "Roar", keys, [(0.0, "IntroStart"), (0.3, "SFX_Bell"), (0.9, "SFX_Bell"), (1.5, "SFX_Bell"), (2.1, "SFX_Whistle"), (t + 0.8, "IntroEnd")], None,
                    "Intro: the bell tolls three times and the ghost whistle screams; headlamp flares (VFX).",
                    lambda tt: {"Body": (0.3 * math.sin(tt * 30), 0, 0.3 * math.sin(tt * 27))}))
    acts.append(fin(S, "Hit", [(0, {"Body": (0, 0, 0)}), (0.08, {"Body": (-0.8, 0.5, 1.2)}, 'out'), (0.6, {"Body": (0, 0, 0)}, 'io')], [(0.0, "HitReact")], None, "Hull shudders."))
    L = 3.5
    keys = [(0, merge({"Body": (0, 0, 0), "Root@p": (0, 0, 0)}, wheel_d(0))), (0.6, {"Body": (1.5, 0, -2)}, 'out'),
            (2.2, merge({"Body": (-2.5, 4, 22), "Root@p": (0.4, -0.2, 0.6)}, wheel_d(220)), 'in2'), (L, {"Body": (-3, 5, 25)}, 'out')]
    acts.append(fin(S, "Death", keys, [(0.0, "DeathStart"), (2.2, "DeathGround"), (2.2, "CameraShake"), (L, "DeathEnd")], None,
                    "Death: derails - lurches, then rolls onto its side off the rails; the ghost-light gutters out."))
    return acts


def build_carriage(rig, spec):
    S = DirectSolver(rig, spec)
    acts = []
    T = 3.0
    acts.append(loop(S, "Idle", T, lambda t: {"Body": (0.2 * math.sin(2 * math.pi * t / T), 0, 0.5 * math.sin(2 * math.pi * t / T + 1))},
                     "Idle: a slow ghostly sway on the bogies."))
    TM = 1.2
    acts.append(loop(S, "Move", TM, lambda t: {"Body": (0.4 * math.sin(4 * math.pi * t / TM), 0.3 * math.sin(2 * math.pi * t / TM), 1.2 * math.sin(2 * math.pi * t / TM)),
                                               "Body@p": (0, 0.04 * abs(math.sin(4 * math.pi * t / TM)), 0),
                                               "BogieFront": (0, 2 * math.sin(2 * math.pi * t / TM), 0), "BogieRear": (0, -2 * math.sin(2 * math.pi * t / TM), 0)},
                     "Running: rocking and rattling over the joints, bogies hunting side to side.", [(0.0, "SFX_RailJoint"), (TM / 2, "SFX_RailJoint")], "Movement"))
    _, ta, st = tim(S, "boss")
    keys = [(0, {"Body": (0, 0, 0)}), (ta, {"Body": (0, 0, 6)}, 'io'), (ta + 0.3, {"Body": (0, 0, -16)}, 'out'), (ta + 1.0, {"Body": (0, 0, -14)}, 'io'), (ta + 2.0, {"Body": (0, 0, 0)}, 'io')]
    acts.append(fin(S, "Attack1", keys, [(0.0, "TelegraphStart"), (ta + 0.15, "HitStart"), (ta + 1.0, "HitEnd"), (ta + 0.3, "CameraShake")], (0.0, ta),
                    f"Lurch: leans one way, groaning ({ta:.2f}s telegraph), then throws itself hard to the other side; anyone on the roof slides off, anyone inside is thrown."))
    _, ta2, _ = tim(S, "boss2")
    keys = [(0, {"Body": (0, 0, 0), "Body@p": (0, 0, 0)}), (ta2, {"Body": (-4, 0, 0)}, 'io'), (ta2 + 0.3, {"Body": (6, 0, 0), "Body@p": (0, 0.4, 0)}, 'out'),
            (ta2 + 0.7, {"Body": (-2, 0, 0), "Body@p": (0, 0, 0)}, 'in2'), (ta2 + 1.6, {"Body": (0, 0, 0)}, 'io')]
    acts.append(fin(S, "Attack2", keys, [(0.0, "TelegraphStart"), (ta2 + 0.3, "HitStart"), (ta2 + 0.75, "HitEnd"), (ta2 + 0.7, "CameraShake")], (0.0, ta2),
                    f"Buck: dips its tail ({ta2:.2f}s telegraph), then bucks the front up and slams down (launches roof riders)."))
    _, ta3, _ = tim(S, "special")

    def sh(t):
        k = window(t, 0.0, ta3, ta3 + 1.6, ta3 + 2.0)
        return {"Body": (1.2 * k * math.sin(t * 37), 0.8 * k * math.sin(t * 23), 3 * k * math.sin(t * 19)), "BogieFront": (0, 6 * k * math.sin(t * 17), 0),
                "BogieRear": (0, -6 * k * math.sin(t * 15), 0)}
    keys = [(0, {"Body": (0, 0, 0)}), (ta3 + 2.0, {"Body": (0, 0, 0)}, 'io'), (ta3 + 2.3, {"Body": (0, 0, 18)}, 'out'), (ta3 + 3.6, {"Body": (0, 0, 0)}, 'io')]
    a = fin(S, "Special", keys, [(0.0, "TelegraphStart"), (ta3, "HitStart"), (ta3 + 2.3, "HitEnd"), (ta3 + 2.3, "CameraShake")], (0.0, ta3),
            f"Derail Shake: rattles harder and harder ({ta3:.2f}s telegraph), shakes violently for 2s, then heaves over to one side.", sh)
    a["title"] = "Derail Shake"
    acts.append(a)
    acts.append(fin(S, "Roar", [(0, {"Body": (0, 0, 0)}), (0.4, {"Body": (2, 0, 4)}, 'out'), (1.2, {"Body": (-1, 0, -3)}, 'io'), (2.4, {"Body": (0, 0, 0)}, 'io')],
                    [(0.0, "IntroStart"), (0.4, "SFX_Groan"), (2.4, "IntroEnd")], None, "Intro: shudders awake, windows flaring (VFX).",
                    lambda t: {"Body": (0.4 * math.sin(t * 40), 0, 0)}))
    acts.append(fin(S, "Hit", [(0, {"Body": (0, 0, 0)}), (0.08, {"Body": (0.6, 0.4, 1.5)}, 'out'), (0.6, {"Body": (0, 0, 0)}, 'io')], [(0.0, "HitReact")], None, "Carriage shudders."))
    acts.append(fin(S, "Death", [(0, {"Body": (0, 0, 0), "Root@p": (0, 0, 0)}), (0.8, {"Body": (1, 0, -4)}, 'out'), (2.4, {"Body": (-2, 3, 24), "Root@p": (0.3, -0.2, 0)}, 'in2'),
                                 (3.2, {"Body": (-2, 3, 26)}, 'out')], [(0.0, "DeathStart"), (2.4, "DeathGround"), (2.4, "CameraShake"), (3.2, "DeathEnd")], None,
                    "Death: groans and topples off the rails onto its side."))
    return acts


# ============================================================================================== Crater Heart
def build_heart(rig, spec):
    S = DirectSolver(rig, spec)
    arts = sorted(n for n in rig.names if n.startswith("Artery"))
    axes = [Vector((math.cos(i * math.pi / 2), 0, math.sin(i * math.pi / 2))) for i in range(len(arts))]

    def beat(t, period, amp=1.0):
        ph = (t % period) / period
        lub = math.exp(-((ph - 0.08) / 0.04) ** 2)
        dub = 0.6 * math.exp(-((ph - 0.24) / 0.04) ** 2)
        return amp * (lub + dub)

    def heart_pose(t, period, amp, orbit_rev_per_s, art_amp=6.0, extra_art=0.0):
        b = beat(t, period, amp)
        d = {"Core@p": (0, 0.25 * b, 0), "Core": (2.5 * b, 0, 1.5 * b), "Orbit@yaw": 360.0 * orbit_rev_per_s * t, "Base": (0, 0, 0)}
        for i, a in enumerate(arts):
            d[a + "@ax"] = (axes[i], art_amp * math.sin(2 * math.pi * (t / 3.0 + i * 0.25)) + 8 * b + extra_art)
        return d
    old = S.pose

    def pose(c, t=0.0):
        P = old({k: v for k, v in c.items() if not k.endswith("@ax")}, t)
        for k, v in c.items():
            if k.endswith("@ax"):
                ax, ang = v
                P[k[:-3]] = (rot_axis(ax, ang), ZERO)
        return P
    S.pose = pose
    acts = []
    T = 3.6
    acts.append(A("Idle", T, lambda t: S.pose(heart_pose(t, 1.2, 1.0, 1.0 / T), t), loop=True, priority="Idle",
                  markers=[(0.1, "SFX_Beat"), (1.3, "SFX_Beat"), (2.5, "SFX_Beat")],
                  notes="Heartbeat: a lub-dub every 1.2 s (core jolts up and twists), arteries breathe, the orbit ring turns once per loop. "
                        "Roblox bones cannot scale, so add a Size/Transparency pulse on the core's _Glow in script at each SFX_Beat."))
    TM = 2.4
    acts.append(A("Move", TM, lambda t: S.pose(heart_pose(t, 0.6, 1.3, 2.0 / TM, 10.0), t), loop=True, priority="Movement",
                  markers=[(0.05, "SFX_Beat"), (0.65, "SFX_Beat"), (1.25, "SFX_Beat"), (1.85, "SFX_Beat")],
                  notes="Agitated loop (the Heart is anchored and never travels; use this as its 'combat idle'): racing heartbeat, ring spinning fast."))
    _, ta, st = tim(S, "boss")

    def a1(t):
        k_up = smooth(t / ta) if t < ta else max(0.0, 1 - (t - ta) / (0.15))
        k_lash = window(t, ta, ta + 0.12, ta + 0.4, ta + 1.2)
        d = heart_pose(t, 1.2, 1.0, 0.25)
        for i, a in enumerate(arts):
            d[a + "@ax"] = (axes[i], -35 * k_up * (1 if t < ta else 0) + 55 * k_lash)
        return S.pose(d, t)
    acts.append(A("Attack1", ta + 1.6, a1, markers=[(0.0, "TelegraphStart"), (ta + 0.05, "HitStart"), (ta + 0.45, "HitEnd")], telegraph=(0.0, ta),
                  notes=f"Artery Lash: the arteries curl back and tremble ({ta:.2f}s telegraph), then whip outward in all four directions (ring hitbox)."))
    _, ta2, _ = tim(S, "boss2")

    def a2(t):
        if t < ta2:
            d = heart_pose(t, 0.5 if t > ta2 * 0.5 else 0.8, 0.8 + 0.6 * t / ta2, 0.5)
        else:
            d = heart_pose(t, 1.2, 0.0, 0.3)
            k = window(t, ta2, ta2 + 0.06, ta2 + 0.15, ta2 + 0.9)
            d["Core@p"] = (0, 0.9 * k, 0)
            d["Core"] = (6 * k, 0, 0)
            for i, a in enumerate(arts):
                d[a + "@ax"] = (axes[i], 40 * k)
        return S.pose(d, t)
    acts.append(A("Attack2", ta2 + 1.4, a2, markers=[(0.0, "TelegraphStart"), (ta2, "Release"), (ta2, "VFX_Shockwave"), (ta2, "CameraShake"), (ta2, "HitStart"), (ta2 + 0.3, "HitEnd")],
                  telegraph=(0.0, ta2), notes=f"Pulse Wave: the beat quickens ({ta2:.2f}s telegraph), then one enormous beat sends an expanding shockwave ring."))
    _, ta3, _ = tim(S, "special")
    ta3 *= 1.4

    def sp(t):
        if t < ta3:
            u = t / ta3
            per = 1.2 - 0.9 * u
            d = heart_pose(t, per, 1.0 + u, 0.2 + 1.5 * u * u, 6 + 10 * u)
            d["Core@p"] = (0, 0.4 * u + d["Core@p"][1], 0)
        else:
            k = window(t, ta3, ta3 + 0.08, ta3 + 0.6, ta3 + 2.0)
            d = heart_pose(t, 1.2, 0.0, 0.2)
            d["Core@p"] = (0, 1.4 * k, 0)
            for i, a in enumerate(arts):
                d[a + "@ax"] = (axes[i], 60 * k)
        return S.pose(d, t)
    a = A("Special", ta3 + 2.4, sp, markers=[(0.0, "TelegraphStart"), (0.0, "VFX_Charge"), (ta3, "Release"), (ta3, "HitStart"), (ta3 + 0.6, "HitEnd"), (ta3, "CameraShake")],
          telegraph=(0.0, ta3), notes=f"Starburst: the heartbeat accelerates to a roar and the orbit ring spins up while the core rises "
                                      f"({ta3:.2f}s telegraph, the longest in the Wound), then it bursts: white-gold star fire across the whole crater.")
    a["title"] = "Starburst"
    acts.append(a)

    def ro(t):
        if t < 1.0:
            d = heart_pose(t, 2.0, 0.2, 0.0, 1.0)
        else:
            d = heart_pose(t - 1.0, 0.9, 1.4, 0.4, 10.0)
        return S.pose(d, t)
    acts.append(A("Roar", 4.0, ro, markers=[(0.0, "IntroStart"), (1.1, "SFX_Beat"), (1.1, "CameraShake"), (4.0, "IntroEnd")],
                  notes="Intro: still, then the first great beat; the ring starts to turn and the arteries rise."))
    acts.append(A("Hit", 0.6, lambda t: S.pose({"Core": (8 * window(t, 0, 0.05, 0.08, 0.5), 0, 5 * window(t, 0, 0.05, 0.08, 0.5)),
                                                **{a + "@ax": (axes[i], 15 * window(t, 0, 0.05, 0.08, 0.5)) for i, a in enumerate(arts)}}, t),
                  markers=[(0.0, "HitReact")], notes="Core flinches; arteries jerk."))

    def de(t):
        u = clamp(t / 4.0, 0, 1)
        per = 1.2 + 2.0 * u
        d = heart_pose(t, per, 1.0 - u, 0.25 * (1 - u), 6 * (1 - u))
        d["Core@p"] = (0, d["Core@p"][1] - 1.2 * smooth(u), 0)
        for i, a in enumerate(arts):
            d[a + "@ax"] = (axes[i], -50 * smooth(u))
        return S.pose(d, t)
    acts.append(A("Death", 4.5, de, markers=[(0.0, "DeathStart"), (3.5, "DeathGround"), (4.5, "DeathEnd")],
                  notes="Death: the beat slows and stops, the arteries droop, the ring grinds to a halt and the core sinks into its cradle."))
    return acts


# ============================================================================================== Hollow Choir
def build_choir(rig, spec):
    S = DirectSolver(rig, spec)
    # the arm tubes are skinned to the body while the hand coils are rigid to ArmL/ArmR: keep arm rotations small
    S.damp = {"ArmLUpper": 0.25, "ArmRUpper": 0.25, "ArmL": 0.3, "ArmR": 0.3}
    heads = sorted([n for n in rig.names if n.startswith("Head")], key=lambda n: int(n[4:]))
    ts = dts(S)

    def heads_d(t, amp=1.0, open_=None, lift=0.0):
        d = {}
        for i, h in enumerate(heads):
            ph = t * 0.6 + i * 0.37
            o = 0.0 if open_ is None else open_[i]
            d[h] = (amp * 6 * math.sin(2 * math.pi * ph) + o + lift, amp * 10 * math.sin(2 * math.pi * (ph * 0.7 + 0.2)), amp * 5 * math.sin(2 * math.pi * ph * 1.3))
        return d
    acts = []
    T = 5.0 * ts
    acts.append(loop(S, "Idle", T, lambda t: merge(heads_d(t), {"Body": (1.5 * math.sin(2 * math.pi * t / T), 0, 2 * math.sin(2 * math.pi * t / T)),
                                                               "Root@p": (0, 0.1 * math.sin(2 * math.pi * t / T), 0),
                                                               "ArmLUpper": (4 * math.sin(2 * math.pi * t / T), 0, -3), "ArmRUpper": (4 * math.sin(2 * math.pi * t / T + 1), 0, 3),
                                                               "ArmL": (5 * math.sin(2 * math.pi * t / T + 0.5), 0, 0), "ArmR": (5 * math.sin(2 * math.pi * t / T + 1.5), 0, 0)}),
                     "Idle: eight singers sway on their own phases; the great body breathes and drifts; long arms hang and stir."))
    TM = 4.0 * ts
    acts.append(loop(S, "Move", TM, lambda t: merge(heads_d(t, 0.7), {"Body": (-8 + 2 * math.sin(2 * math.pi * t / TM), 0, 3 * math.sin(2 * math.pi * t / TM)),
                                                                    "Root@p": (0, 0.15 * math.sin(4 * math.pi * t / TM), 0),
                                                                    "ArmLUpper": (-8, 0, -4), "ArmRUpper": (-8, 0, 4), "ArmL": (-15, 0, 0), "ArmR": (-15, 0, 0)}),
                     "Glide: leans into the move and drifts, arms trailing behind, heads still murmuring.", [(0.0, "SFX_Choir")], "Movement"))
    _, ta, st = tim(S, "boss")
    th = ta + st * 1.4
    # NB: the upper-arm tubes are skinned to the body, so swings happen at the elbow (ArmL/ArmR); shoulders move <= 15 deg
    keys = [(0, {"ArmRUpper": (0, 0, 0), "ArmR": (0, 0, 0), "ArmLUpper": (0, 0, 0), "ArmL": (0, 0, 0), "Body": (0, 0, 0), "Chest": (0, 0, 0)}),
            (ta, {"ArmRUpper": (12, 0, 6), "ArmR": (75, 0, 10), "ArmLUpper": (12, 0, -6), "ArmL": (75, 0, -10), "Body": (8, 0, 0), "Chest": (10, 0, 0)}, 'hold'),
            (ta + 0.15 * ts, {"ArmR": (80, 0, 10), "ArmL": (80, 0, -10)}, 'snap'),
            (th + 0.15 * ts, {"ArmRUpper": (-6, 0, 0), "ArmR": (-25, 0, 0), "ArmLUpper": (-6, 0, 0), "ArmL": (-25, 0, 0), "Body": (-12, 0, 0), "Chest": (-10, 0, 0)}, 'out'),
            (th + 0.15 * ts + 1.2 * ts, {"ArmRUpper": (0, 0, 0), "ArmR": (0, 0, 0), "ArmLUpper": (0, 0, 0), "ArmL": (0, 0, 0), "Body": (0, 0, 0), "Chest": (0, 0, 0)}, 'io')]
    thh = th + 0.15 * ts
    acts.append(fin(S, "Attack1", keys, [(0.0, "TelegraphStart"), (thh - 0.08, "HitStart"), (thh + 0.12, "HitEnd"), (thh, "VFX_Shockwave"), (thh, "CameraShake")],
                    (0.0, ta + 0.15 * ts), "Double hammer: lifts both long forearms high, holds, then brings them crashing down in front.",
                    lambda t: heads_d(t, 0.6)))
    _, ta2, st2 = tim(S, "boss2")
    keys = [(0, {"Chest": (0, 0, 0), "Body": (0, 0, 0)}), (ta2, {"Chest": (-12, 0, 0), "Body": (-6, 0, 0)}, 'io'),
            (ta2 + 0.15, {"Chest": (10, 0, 0), "Body": (6, 0, 0)}, 'snap'), (ta2 + 1.2 * ts, {"Chest": (8, 0, 0)}, 'io'),
            (ta2 + 2.0 * ts, {"Chest": (0, 0, 0), "Body": (0, 0, 0)}, 'io')]

    def a2x(t):
        k = window(t, 0.0, ta2, ta2, ta2 + 0.1)
        k2 = window(t, ta2, ta2 + 0.1, ta2 + 1.2 * ts, ta2 + 1.6 * ts)
        return heads_d(t, 0.5, open_=[-20 * k + 28 * k2] * len(heads))
    acts.append(fin(S, "Attack2", keys, [(0.0, "TelegraphStart"), (ta2 + 0.15, "Release"), (ta2 + 0.15, "HitStart"), (ta2 + 1.2 * ts, "HitEnd")], (0.0, ta2),
                    f"Chord: every head bows and inhales ({ta2:.2f}s telegraph), then all eight throw back and sing one note: a sustained cone of sound.", a2x))
    _, ta3, _ = tim(S, "special")
    seq = 0.3 * ts
    t_all = len(heads) * seq + 0.3

    def sp(t):
        opens = []
        for i in range(len(heads)):
            t0 = i * seq
            opens.append(30 * smooth((t - t0) / 0.25) if t >= t0 else 0.0)
        k = window(t, t_all, t_all + 0.15, t_all + 1.2 * ts, t_all + 2.0 * ts)
        d = heads_d(t, 0.4, open_=[o * (1 - k) + 40 * k for o in opens])
        d["Body"] = (6 * k - 4 * smooth(t / t_all) * (1 - k), 0, 0)
        d["ArmLUpper"] = (0, 0, -12 * k)
        d["ArmRUpper"] = (0, 0, 12 * k)
        d["ArmL"] = (30 * k, 0, -35 * k)
        d["ArmR"] = (30 * k, 0, 35 * k)
        d["Root@p"] = (0, 0.4 * k, 0)
        return S.pose(d, t)
    mk = [(0.0, "TelegraphStart")] + [(i * seq, f"SFX_Voice{i + 1}") for i in range(len(heads))] + [(t_all, "Release"), (t_all, "HitStart"), (t_all + 1.2 * ts, "HitEnd"), (t_all, "CameraShake")]
    a = A("Special", t_all + 2.4 * ts, sp, markers=mk, telegraph=(0.0, t_all),
          notes=f"Discord: the heads rise and open one by one, each adding a voice (eight SFX_Voice markers, {t_all:.1f}s telegraph that players can count), "
                "then the full choir screams with arms flung wide: arena-wide blast; break line of sight before Release.")
    a["title"] = "Discord"
    acts.append(a)
    acts.append(fin(S, "Roar", [(0, {"Body": (0, 0, 0)}), (1.0 * ts, {"Body": (8, 0, 0)}, 'io'), (3.0 * ts, {"Body": (6, 0, 0)}, 'io'), (3.8 * ts, {"Body": (0, 0, 0)}, 'io')],
                    [(0.0, "IntroStart"), (1.0 * ts, "SFX_Choir"), (1.0 * ts, "CameraShake"), (3.8 * ts, "IntroEnd")], None,
                    "Intro: the choir lifts its heads together and sings the opening chord.",
                    lambda t: heads_d(t, 0.5, open_=[35 * window(t, 0.8 * ts, 1.0 * ts, 3.0 * ts, 3.6 * ts)] * len(heads))))
    acts.append(fin(S, "Hit", [(0, {"Body": (0, 0, 0), "Chest": (0, 0, 0)}), (0.08 * ts, {"Body": (6, 4, 4), "Chest": (8, 0, 0)}, 'out'), (0.6 * ts, {"Body": (0, 0, 0), "Chest": (0, 0, 0)}, 'io')],
                    [(0.0, "HitReact")], None, "Recoils; heads flinch.", lambda t: heads_d(t, 1.6 * window(t, 0, 0.05, 0.1, 0.5))))

    def de(t):
        d = {}
        for i, h in enumerate(heads):
            t0 = 0.3 + i * 0.18 * ts
            d[h] = (-45 * smooth((t - t0) / 0.5) if t > t0 else 0.0, 0, 0)
        u = smooth((t - 1.4 * ts) / (2.0 * ts))
        d["Root@p"] = (0, -1.6 * u, 0)
        d["Body"] = (-10 * u, 0, 6 * u)
        d["ArmLUpper"] = (-10 * u, 0, 0)
        d["ArmRUpper"] = (-10 * u, 0, 0)
        return S.pose(d, t)
    acts.append(A("Death", 3.8 * ts, de, markers=[(0.0, "DeathStart"), (3.4 * ts, "DeathGround"), (3.8 * ts, "DeathEnd")],
                  notes="Death: the voices fall silent one at a time (heads drop in sequence), then the body sinks and folds."))
    return acts


# ============================================================================================== wisp / drone
def build_wisp(rig, spec):
    S = DirectSolver(rig, spec)
    orbs = sorted(n for n in rig.names if n.startswith("Orbit"))
    tilts = [Vector((1, 0, 0)), Vector((0, 0, 1)), Vector((0.7, 0, 0.7))]

    def od(t, speeds, k=1.0, contract=0.0):
        d = {}
        for i, o in enumerate(orbs):
            d[o + "@ax"] = (tilts[i % 3].cross(UP).normalized() if False else UP.lerp(tilts[i % 3], 0.6).normalized(), speeds[i] * t * 360.0)
        return d
    old = S.pose

    def pose(c, t=0.0):
        P = old({k: v for k, v in c.items() if not k.endswith("@ax")}, t)
        for k, v in c.items():
            if k.endswith("@ax"):
                P[k[:-3]] = (rot_axis(v[0], v[1]), ZERO)
        return P
    S.pose = pose
    T = 4.0
    sp = [1.0 / T * 2, -1.0 / T * 3, 1.0 / T]
    acts = [A("Idle", T, lambda t: S.pose(merge(od(t, sp), {"Core@p": (0, 0.15 * math.sin(2 * math.pi * t / T), 0), "Core": (0, 360.0 * t / T, 0)}), t), loop=True,
              priority="Idle", notes="Floating: the three orbit rings turn on tilted axes at different speeds around a bobbing core.")]
    acts.append(A("Move", T, lambda t: S.pose(merge(od(t, [2 * x for x in sp]), {"Core@p": (0, 0.1 * math.sin(4 * math.pi * t / T), 0), "Root": (-10, 0, 0),
                                                                              "Core": (0, 720.0 * t / T, 0)}), t), loop=True, priority="Movement",
                  notes="Drift: tilts into the move, rings spinning twice as fast."))
    _, ta, st = tim(S, "medium")

    def a1(t):
        k = smooth(t / ta) if t < ta else max(0.0, 1 - (t - ta) / 0.8)
        d = od(t, [x * (1 + 3 * k) for x in sp])
        d["Core@p"] = (0, -0.3 * k if t < ta else 0.4 * window(t, ta, ta + 0.05, ta + 0.1, ta + 0.6), 0)
        return S.pose(d, t)
    acts.append(A("Attack1", ta + 1.2, a1, markers=[(0.0, "TelegraphStart"), (ta, "Release"), (ta, "HitStart"), (ta + 0.3, "HitEnd")], telegraph=(0.0, ta),
                  notes=f"Gravity Pulse: the rings spin up and the core sinks ({ta:.2f}s telegraph), then it pops up and releases a gravity pulse (pull/launch)."))
    acts.append(A("Hit", 0.5, lambda t: S.pose(merge(od(t, sp), {"Core@p": (0.2 * window(t, 0, 0.05, 0.08, 0.5), 0, 0)}), t), markers=[(0.0, "HitReact")], notes="Core knocked aside."))
    acts.append(A("Death", 2.0, lambda t: S.pose(merge(od(t, [x * (1 - clamp(t / 1.5, 0, 1)) for x in sp]), {"Core@p": (0, -1.5 * smooth(t / 2.0), 0)}), t),
                  markers=[(0.0, "DeathStart"), (1.8, "DeathGround"), (2.0, "DeathEnd")], notes="Death: the rings wind down and the core drops."))
    return acts


def build_drone(rig, spec):
    S = DirectSolver(rig, spec)
    T = 2.0

    def base(t, tilt=0.0):
        return {"FanL@spin": 1440.0 * t, "FanR@spin": -1440.0 * t, "Body@p": (0, 0.08 * math.sin(2 * math.pi * t / T), 0),
                "Body": (tilt + 2 * math.sin(2 * math.pi * t / T), 0, 3 * math.sin(math.pi * t / T)), "Gun": (4 * math.sin(math.pi * t / T), 8 * math.sin(math.pi * t / T * 0.5), 0)}
    acts = [loop(S, "Idle", T, lambda t: base(t), "Hover: fans spinning (24 rev/s), body bobbing and trimming, gun turret scanning.")]
    acts.append(loop(S, "Move", T, lambda t: base(t, -14.0), "Fly: pitched nose-down into the move, fans spinning.", prio="Movement"))
    _, ta, st = tim(S, "medium")
    keys = [(0, {"Gun": (0, 0, 0), "Body": (0, 0, 0)}), (ta, {"Gun": (-20, 0, 0), "Body": (6, 0, 0)}, 'io')]
    mk = [(0.0, "TelegraphStart"), (0.0, "VFX_AimLight")]
    t = ta
    for i in range(3):
        keys += [(t + 0.05, {"Gun": (-12, 0, 0), "Body": (8, 0, 0)}, 'out'), (t + 0.2, {"Gun": (-20, 0, 0), "Body": (6, 0, 0)}, 'io')]
        mk.append((t + 0.05, f"Release{i + 1}"))
        t += 0.2
    keys.append((t + 0.7, {"Gun": (0, 0, 0), "Body": (0, 0, 0)}, 'io'))
    acts.append(fin(S, "Attack1", keys, mk, (0.0, ta), f"Burst fire: tips the gun down at the target with the amber eye flaring ({ta:.2f}s telegraph), then three recoiling shots.",
                    lambda t: {"FanL@spin": 1440.0 * t, "FanR@spin": -1440.0 * t}))
    acts.append(fin(S, "Hit", [(0, {"Body": (0, 0, 0)}), (0.07, {"Body": (10, 10, 15)}, 'out'), (0.5, {"Body": (0, 0, 0)}, 'io')], [(0.0, "HitReact")], None, "Knocked off-trim.",
                    lambda t: {"FanL@spin": 1440.0 * t, "FanR@spin": -1440.0 * t}))
    acts.append(fin(S, "Death", [(0, {"Root": (0, 0, 0), "Root@p": (0, 0, 0)}), (1.6, {"Root": (-40, 540, 60), "Root@p": (0, -2.0, 0)}, 'in2'), (1.9, {"Root": (-45, 560, 70)}, 'out')],
                    [(0.0, "DeathStart"), (1.6, "DeathGround"), (1.9, "DeathEnd")], None, "Death: sparks, spins out of control and crashes.",
                    lambda t: {"FanL@spin": 1440.0 * t * max(0.0, 1 - t / 1.6), "FanR@spin": -1440.0 * t * max(0.0, 1 - t / 1.6)}))
    return acts


# ============================================================================================== hut / frog
def build_hut(rig, spec):
    S = DirectSolver(rig, spec)
    legs = {}
    for side, Sd in (("R", "Right"), ("L", "Left")):
        legs[side] = (Sd + "UpperLeg", Sd + "LowerLeg", Sd + "Foot", rig.h[Sd + "Foot"].copy())
    s = rig.h["LeftUpperLeg"].y / 2.8

    def solve(P, c, t):
        G, Pp = rig.fk(P)
        for side, (up, lo, ft, end) in legs.items():
            tgt = end + fwd(c.get("leg" + side, (0, 0, 0))) * s
            fe = c.get("foot" + side, (0, 0, 0))
            rig.ik2(P, G, Pp, up, lo, end, tgt, end_bone=ft, end_G=eul(fe if isinstance(fe, tuple) else (fe, 0, 0)))
    S.extra_fn = solve
    ts = dts(S)
    T = 4.0 * ts
    acts = [loop(S, "Idle", T, lambda t: {"Body@p": (0.05 * math.sin(2 * math.pi * t / T), 0.04 * math.sin(4 * math.pi * t / T), 0),
                                         "Body": (1.5 * math.sin(4 * math.pi * t / T), 4 * math.sin(2 * math.pi * t / T), 2 * math.sin(2 * math.pi * t / T)),
                                         "legR": (0, 0.25 * max(0, math.sin(2 * math.pi * t / T * 2)) ** 8, 0)},
                 "Idle: the hut shifts its weight from leg to leg, settling and creaking; now and then a foot scratches.")]
    TM = 1.6 * ts

    def mv(t):
        d = H.gait_feet(t, TM, 1.3, 0.55, 0.6)
        p = 2 * math.pi * t / TM
        d["Body@p"] = (0.12 * math.sin(p), -0.18 * math.cos(4 * math.pi * t / TM) - 0.15, 0)
        d["Body"] = (-3 + 2 * math.cos(4 * math.pi * t / TM), 6 * math.cos(p), 5 * math.sin(p))
        return d
    acts.append(loop(S, "Move", TM, mv, "Chicken walk: high-stepping clawed strides, the whole hut bobbing and rolling.", [(0.0, "Footstep"), (TM / 2, "Footstep"), (0.0, "CameraShake")], "Movement"))
    keys = [(0, {"Body@p": (0, 0, 0), "Body": (0, 0, 0), "legR": (0, 0, 0), "legL": (0, 0, 0)}),
            (1.5 * ts, {"Body@p": (0, -1.45, 0.0), "Body": (-4, 0, 0), "legR": (0, 0, -0.2), "legL": (0, 0, -0.2)}, 'io'),
            (2.0 * ts, {"Body@p": (0, -1.55, 0)}, 'io'),
            (4.0 * ts, {"Body@p": (0, -1.55, 0)}, 'io'),
            (5.4 * ts, {"Body@p": (0, 0, 0), "Body": (0, 0, 0), "legR": (0, 0, 0), "legL": (0, 0, 0)}, 'io')]
    acts.append(fin(S, "Act", keys, [(0.0, "TurnStart"), (2.0 * ts, "Kneeled"), (4.0 * ts, "Rising")], None,
                    "'Turn your front to me': (rotate the model to face the player in script during TurnStart..Kneeled) the hut folds its legs and "
                    "kneels so the door is reachable, holds, then rises."))
    return acts


def build_frog(rig, spec):
    S = DirectSolver(rig, spec)
    acts = []
    T = 2.0
    acts.append(loop(S, "Idle", T, lambda t: {"Head": (3 * math.sin(2 * math.pi * t / T * 3) ** 2, 0, 0), "Body@p": (0, 0.01 * math.sin(2 * math.pi * t / T * 3), 0),
                                              "Body": (1.5 * math.sin(2 * math.pi * t / T), 0, 0)}, "Idle: throat pulsing, occasional blink-bob."))
    TM = 0.8
    keys = [(0, {"Root@p": (0, 0, 0), "Body": (0, 0, 0), "LegBL": (0, 0, 0), "LegBR": (0, 0, 0), "LegFL": (0, 0, 0), "LegFR": (0, 0, 0)}),
            (0.12, {"Body": (8, 0, 0), "LegBL": (10, 0, 0), "LegBR": (10, 0, 0)}, 'io'),
            (0.4, {"Root@p": (0, 0.6, 0.4), "Body": (-10, 0, 0), "LegBL": (-60, 0, 0), "LegBR": (-60, 0, 0), "LegFL": (40, 0, 0), "LegFR": (40, 0, 0)}, 'out'),
            (0.65, {"Root@p": (0, 0, 0), "Body": (4, 0, 0), "LegBL": (0, 0, 0), "LegBR": (0, 0, 0), "LegFL": (0, 0, 0), "LegFR": (0, 0, 0)}, 'in2'),
            (TM, {"Body": (0, 0, 0)}, 'io')]
    a = fin(S, "Move", keys, [(0.0, "HopStart"), (0.65, "Land")], None, "Hop loop: crouch, spring with the hind legs, land.")
    a["loop"] = True
    a["priority"] = "Movement"
    acts.append(a)
    acts.append(loop(S, "Act", 1.0, lambda t: {"LegBL": (50 * math.sin(2 * math.pi * t / 0.25), 0, 0), "LegBR": (50 * math.sin(2 * math.pi * t / 0.25 + 2), 0, 0),
                                               "LegFL": (30 * math.sin(2 * math.pi * t / 0.3 + 1), 0, 0), "LegFR": (30 * math.sin(2 * math.pi * t / 0.3 + 3), 0, 0),
                                               "Body": (0, 15 * math.sin(2 * math.pi * t / 0.5), 10 * math.sin(2 * math.pi * t / 0.4)), "Head": (10 * math.sin(2 * math.pi * t / 0.35), 0, 0)},
                     "Struggle while carried: all four legs kicking, body twisting.", prio="Action"))
    return acts


# ============================================================================================== props
def build_rings(rig, spec):
    S = DirectSolver(rig, spec)
    rings = ["Ring_Outer", "Ring_Middle", "Ring_Inner"]
    axes = {r: rig.W[r].col[0].normalized() for r in rings}
    old = S.pose

    def pose(c, t=0.0):
        P = old({}, t)
        for r in rings:
            P[r] = (rot_axis(axes[r], c.get(r, 0.0)), ZERO)
        return P
    S.pose = pose
    T = 6.0
    acts = [loop(S, "Idle", T, lambda t: {"Ring_Outer": 4 * math.sin(2 * math.pi * t / T), "Ring_Middle": 4 * math.sin(2 * math.pi * t / T + 1), "Ring_Inner": 4 * math.sin(2 * math.pi * t / T + 2)},
                 "Idle: the rings rock gently on their pins.")]
    # the bronze yoke/base is auto-weighted 1/3 to each ring bone (they share one pivot), so ring turns are kept small and
    # balanced (world turns of the three rings sum to ~0) so the base stays put; see the spec's known issues
    def turn(wo, wm, wi):
        return {"Ring_Outer": wo, "Ring_Middle": wm - wo, "Ring_Inner": wi - wm}
    keys = [(0, turn(0, 0, 0)), (1.0, turn(12, -18, 6), 'io'), (2.0, turn(-10, 4, 6), 'io'), (3.0, turn(0, 14, -14), 'io'), (4.5, turn(0, 0, 0), 'io')]
    acts.append(fin(S, "Act", keys, [(1.0, "SFX_Click"), (2.0, "SFX_Click"), (3.0, "SFX_Click"), (3.0, "Aligned")], None,
                    "Solve demo: the rings rock against each other on their pins until the shadows align (Aligned), then reset. Kept to small, balanced turns "
                    "because the base is skinned to all three ring bones (rig issue: re-weight the base to Root for full turns)."))
    return acts


def build_harborclaw(rig, spec):
    S = DirectSolver(rig, spec)
    T = 5.0
    acts = [loop(S, "Idle", T, lambda t: {"Boom@yaw": 3 * math.sin(2 * math.pi * t / T), "Chain": (4 * math.sin(2 * math.pi * t / T + 0.5), 0, 3 * math.sin(2 * math.pi * t / T)),
                                         "Claw": (0, 10 * math.sin(2 * math.pi * t / T), 0)}, "Idle: the boom creaks and the claw sways on its chain.")]
    keys = [(0, {"Boom@yaw": 0.0, "Boom@lift": 0.0, "Chain@p": (0, 0, 0), "Claw": (0, 0, 0), "Chain": (0, 0, 0)}),
            (1.6, {"Boom@yaw": 35.0, "Boom@lift": -8.0}, 'io'),
            (2.6, {"Chain@p": (0, -1.3, 0)}, 'io'),
            (2.9, {"Claw": (25, 0, 0)}, 'snap'),
            (4.0, {"Chain@p": (0, -0.2, 0), "Boom@lift": 6.0}, 'io'),
            (5.6, {"Boom@yaw": 0.0, "Boom@lift": 0.0, "Chain@p": (0, 0, 0), "Claw": (0, 0, 0)}, 'io')]
    acts.append(fin(S, "Act", keys, [(2.6, "ClawDown"), (2.9, "Grab"), (4.0, "Lifted")], None,
                    "Grab cycle: swings the boom out over the water, pays out the chain, the claw bites (Grab), hauls up and swings back. "
                    "In game, drive Boom (yaw/pitch) and Chain (translate along its axis) from player input."))
    return acts


def build_trebuchet(rig, spec):
    S = DirectSolver(rig, spec)

    def arm_pose(theta, sling):
        # counterweight hangs plumb: undo the arm rotation
        return {"Arm": (theta, 0, 0), "Counterweight": (-theta, 0, 0), "Sling": (sling, 0, 0)}
    T = 4.0
    acts = [loop(S, "Idle", T, lambda t: arm_pose(1.5 * math.sin(2 * math.pi * t / T), 6 * math.sin(2 * math.pi * t / T + 1)), "Idle: cocked and creaking, the sling swaying.")]
    # the A-frame is largely skinned to the Arm bone (rig issue), so the arm only kicks ~10 deg and the sling does the whipping
    keys = [(0, arm_pose(0, 0)), (0.6, arm_pose(3, 10), 'io'), (0.75, arm_pose(-5, -50), 'in2'), (1.0, arm_pose(-10, -130), 'out'), (1.3, arm_pose(-11, -170), 'io'),
            (2.0, arm_pose(-8, -110), 'io'), (5.0, arm_pose(0, 0), 'io')]
    acts.append(fin(S, "Act", keys, [(0.0, "TelegraphStart"), (0.6, "SFX_Creak"), (1.0, "Release"), (2.0, "ReloadStart"), (5.0, "Loaded")], (0.0, 0.6),
                    "Fire: the arm shudders, kicks up as the counterweight drops and the sling whips over to release the paper-wrapped shot "
                    "(Release ~1.0 s), then it is cranked back. The arm swing is limited because the frame is skinned to the Arm bone (rig issue)."))
    acts.append(fin(S, "Hit", [(0, {"Frame": (0, 0, 0)}), (0.08, {"Frame": (2, 0, 2)}, 'out'), (0.6, {"Frame": (0, 0, 0)}, 'io')], [(0.0, "HitReact")], None, "Frame shudders."))
    acts.append(fin(S, "Death", [(0, merge({"Frame": (0, 0, 0)}, arm_pose(0, 0))), (0.5, {"Frame": (3, 0, -4)}, 'out'), (2.0, merge({"Frame": (-6, 8, 32), "Frame@p": (0, -0.4, 0)}, arm_pose(25, 40)), 'in2'),
                                 (2.5, {"Frame": (-7, 8, 34)}, 'out')], [(0.0, "DeathStart"), (2.0, "DeathGround"), (2.5, "DeathEnd")], None,
                    "Destroyed: the frame cracks and topples sideways, the arm flopping."))
    return acts


def build_scales(rig, spec):
    S = DirectSolver(rig, spec)

    def tilt(a):
        return {"Beam": (0, 0, a), "PanL": (0, 0, -a), "PanR": (0, 0, -a)}
    T = 6.0
    acts = [loop(S, "Idle", T, lambda t: tilt(2.0 * math.sin(2 * math.pi * t / T)), "Idle: the beam sways a few degrees; the pans hang level.")]
    keys = [(0, tilt(0)), (1.4, tilt(16), 'io'), (1.7, tilt(13), 'io'), (2.0, tilt(15), 'io'), (3.4, tilt(15), 'io'), (4.6, tilt(-16), 'io'), (4.9, tilt(-13), 'io'),
            (5.2, tilt(-15), 'io'), (6.6, tilt(-15), 'io'), (8.0, tilt(0), 'io')]
    acts.append(fin(S, "Act", keys, [(1.4, "TippedLeft"), (4.6, "TippedRight"), (8.0, "Level")], None,
                    "Tip cycle: tips 15 degrees toward the feather pan with a settling wobble, holds, swings over to the heart pan, holds, levels. "
                    "In game, drive the Beam roll from the players' weight and counter-roll both pans."))
    return acts


def build_orrery(rig, spec):
    S = DirectSolver(rig, spec)
    orbs = sorted(n for n in rig.names if n.startswith("Orbit"))
    T = 30.0
    revs = [5, 4, 3, 2, 2, 1]

    def d(t, mul=1.0):
        return {o + "@yaw": 360.0 * revs[i % len(revs)] * t / T * mul for i, o in enumerate(orbs)}
    acts = [loop(S, "Idle", T, lambda t: d(t), "Orbit loop: six worlds turn round the sun at 5:4:3:2:2:1 revolutions per 30 s (seamless).")]
    keys = [(0, {})]

    def act_fn(t):
        u = clamp(t / 6.0, 0, 1)
        ang = 6.0 * (u ** 2) * 0.5 if u < 1 else 3.0 + (t - 6.0)
        return S.pose({o + "@yaw": 360.0 * revs[i % len(revs)] / T * (t + 6.0 * (u ** 3) * 2) for i, o in enumerate(orbs)}, t)
    acts.append(A("Act", 6.0, act_fn, markers=[(0.0, "PhaseShift"), (6.0, "PhaseEnd")], notes="Phase shift: the orbits accelerate sharply for 6 s (arena hazard), then return to the idle rate."))
    return acts


def build(rig, spec):
    return {"crab": build_crab, "swarm": build_swarm, "horseman": build_horseman, "towking": build_towking, "loco": build_loco,
            "carriage": build_carriage, "heart": build_heart, "choir": build_choir, "wisp": build_wisp, "drone": build_drone,
            "hut": build_hut, "frog": build_frog, "rings": build_rings, "harborclaw": build_harborclaw, "trebuchet": build_trebuchet,
            "scales": build_scales, "orrery": build_orrery}[spec["cls"]](rig, spec)
