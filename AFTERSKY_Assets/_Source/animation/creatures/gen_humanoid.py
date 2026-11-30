"""Biped humanoids (R15 bone names) and floating spirits (R15 upper body, no legs).

Channels (see acore for frames):
  body/bodyR   Root bone (whole rig; carries the feet when plant < 1)     body is (right, up, fwd) in 'human studs'
  root/rootR   LowerTorso (hips); legs are IK so planted feet stay put
  spine, head  UpperTorso / Head Euler
  armR/armL    UpperArm Euler (relative to the rig's rest pose; use S.AR/S.AL for absolute pitch)
  elbR/elbL    elbow flex in degrees about the rest hinge (use S.ER/S.EL for absolute flex)
  handR/handL  wrist Euler
  legR/legL    IK ankle target offset (right, up, fwd) from the rest ankle; footR/footL foot Euler
  plant        1 = feet pinned in the world, 0 = feet carried by the Root bone (jumps, falls)
  tail         extra sway amplitude for tail bones; arm2*/elb2* for extra arm pairs (Anansi)
Lengths/positions are authored for a 5.6-stud human (hip height 2.8) and scaled per rig.
"""
import math
from mathutils import Vector, Matrix
from acore import (Keys, merge, eul, rx, ry, rz, rot_axis, fwd, mirror, I3, ZERO, clamp, smooth, wave, swing,
                   noise1, window, vadd, vscale)


def A(name, length, fn, loop=False, markers=(), telegraph=None, notes="", priority="Action"):
    return {"name": name, "length": round(length, 3), "fn": fn, "loop": loop,
            "markers": sorted([(round(t, 3), n) for t, n in markers]), "telegraph": telegraph,
            "notes": notes, "priority": priority}


class HumanoidSolver:
    def __init__(self, rig, prof):
        self.rig = r = rig
        self.prof = prof
        self.legs = {}
        for side, S in (("R", "Right"), ("L", "Left")):
            up, lo, ft = S + "UpperLeg", S + "LowerLeg", S + "Foot"
            if r.has(up, lo):
                end = r.h[ft].copy() if ft in r.h else r.end_point(lo)
                self.legs[side] = (up, lo, ft if ft in r.h else None, end)
        self.floating = not self.legs
        hip_h = None
        if self.legs:
            hip_h = sum(r.h[v[0]].y for v in self.legs.values()) / len(self.legs)
        self.hip_h = hip_h
        self.s = (hip_h / 2.8) if hip_h and hip_h > 0.3 else r.height / 5.6
        self.s = max(0.35, self.s)
        if prof.get("scale_mul"):
            self.s *= prof["scale_mul"]
        # arms: rest pitch / rest elbow / hinge
        self.arm = {}
        for side, S in (("R", "Right"), ("L", "Left")):
            ua, la, hd = S + "UpperArm", S + "LowerArm", S + "Hand"
            if not r.has(ua, la):
                continue
            u = (r.h[la] - r.h[ua]).normalized()
            l = ((r.h[hd] if hd in r.h else r.end_point(la)) - r.h[la]).normalized()
            pitch = math.degrees(math.atan2(-u.z, -u.y))        # 0 = hanging, +90 = pointing forward
            elb = math.degrees(u.angle(l))
            c = u.cross(l)
            hinge = c.normalized() if c.length > 0.25 else Vector((1, 0, 0))
            self.arm[side] = dict(ua=ua, la=la, hd=hd if hd in r.h else None, pitch=pitch, elb=elb, hinge=hinge)
        # extra arm pairs (Anansi)
        self.arm2 = {}
        for side, S in (("R", "Right"), ("L", "Left")):
            ua, la, hd = S + "UpperArm2", S + "LowerArm2", S + "Hand2"
            if r.has(ua, la):
                u = (r.h[la] - r.h[ua]).normalized()
                l = ((r.h[hd] if hd in r.h else r.end_point(la)) - r.h[la]).normalized()
                c = u.cross(l)
                self.arm2[side] = dict(ua=ua, la=la, hd=hd if hd in r.h else None,
                                       hinge=c.normalized() if c.length > 0.25 else Vector((1, 0, 0)))
        self.tails = [n for n in r.names if n.startswith("Tail") or n == "RootTail"]
        self.tails.sort(key=lambda n: (len(n), n))
        self.wings = [n for n in r.names if n.startswith("Wing")]
        self.extra_fixed = [n for n in r.names if n == "Globe"]
        # whole-body rotations (falls, spins) pivot on the ground under the hips, not on the Root bone head
        hl = r.h["LowerTorso"] if "LowerTorso" in r.h else Vector((0, 0, 0))
        self.pivot = Vector((hl.x, 0.0, hl.z)) - (r.h["Root"] if "Root" in r.h else Vector((0, 0, 0)))

    # absolute helpers -------------------------------------------------------------------------
    def AR(self, x, y=0.0, z=0.0):
        a = self.arm.get("R")
        return (x - (a["pitch"] if a else 0.0), y, z)

    def AL(self, x, y=0.0, z=0.0):
        a = self.arm.get("L")
        return (x - (a["pitch"] if a else 0.0), -y, -z)

    def ER(self, e):
        a = self.arm.get("R")
        return max(e, 0.0) - (a["elb"] if a else 0.0)

    def EL(self, e):
        a = self.arm.get("L")
        return max(e, 0.0) - (a["elb"] if a else 0.0)

    # solve -------------------------------------------------------------------------------------
    def pose(self, c, t=0.0):
        r = self.rig
        s = self.s
        P = {}
        g = c.get
        if "Root" in r.h:
            Rb = eul(g("bodyR"))
            P["Root"] = (Rb, fwd(g("body", (0, 0, 0))) * s + (self.pivot - Rb @ self.pivot))
        if "LowerTorso" in r.h:
            P["LowerTorso"] = (eul(g("rootR")), fwd(g("root", (0, 0, 0))) * s)
        if "UpperTorso" in r.h:
            P["UpperTorso"] = (eul(g("spine")), ZERO)
        if "Head" in r.h:
            P["Head"] = (eul(g("head")), ZERO)
        for side in ("R", "L"):
            a = self.arm.get(side)
            if not a:
                continue
            w = g("dw" + side, 0.0)
            if w > 1e-4 and ("dir" + side) in c:
                rd = (r.h[a["la"]] - r.h[a["ua"]]).normalized()
                td = Vector(c["dir" + side]).normalized()
                tg = rd * (1 - w) + td * w
                if tg.length < 1e-4:
                    tg = td
                P[a["ua"]] = (swing(rd, tg) @ eul(g("arm" + side)), ZERO)
            else:
                P[a["ua"]] = (eul(g("arm" + side)), ZERO)
            P[a["la"]] = (rot_axis(a["hinge"], g("elb" + side, 0.0)), ZERO)
            if a["hd"]:
                P[a["hd"]] = (eul(g("hand" + side)), ZERO)
            a2 = self.arm2.get(side)
            if a2:
                P[a2["ua"]] = (eul(g("arm2" + side)), ZERO)
                P[a2["la"]] = (rot_axis(a2["hinge"], g("elb2" + side, 0.0)), ZERO)
        # tails / wings (procedural sway + channel amplitude)
        amp = 6.0 + g("tail", 0.0)
        for i, n in enumerate(self.tails):
            ph = t * 1.3 - i * 0.18
            P[n] = (eul((3.0 * math.sin(2 * math.pi * (ph * 0.7)) + g("tailLift", 0.0),
                         amp * math.sin(2 * math.pi * ph), 0)), ZERO)
        for n in self.wings:
            sgn = 1 if ("R" in n.replace("Wing", "")[:1]) else -1
            fl = g("wing", 0.0) + 4.0 * math.sin(2 * math.pi * t * 0.5)
            P[n] = (eul((0, 0, sgn * fl)), ZERO)
        G, Pp = r.fk(P)
        plant = g("plant", 1.0)
        for side, (up, lo, ft, end) in self.legs.items():
            off = fwd(g("leg" + side, (0, 0, 0))) * s
            tw = end + off
            if plant < 0.999:
                tc = r.carry(G, Pp, "Root", end + off) if "Root" in r.h else tw
                tgt = tc.lerp(tw, plant)
            else:
                tgt = tw
            fe = eul(g("foot" + side))
            endG = fe if plant > 0.5 else (G["Root"] @ fe if "Root" in G else fe)
            r.ik2(P, G, Pp, up, lo, end, tgt, bend=(-1, 0, 0), end_bone=ft, end_G=endG)
        return P


# ============================================================================================ actions
def ts_of(S):
    """Time scale: big things move slower."""
    h = S.rig.height
    k = (h / 5.6) ** 0.33
    return clamp(k, 0.8, 2.3) * S.prof.get("tmul", 1.0)


WEIGHT = {"light": 0.8, "medium": 1.0, "heavy": 1.3, "colossal": 1.6}


def breathe(t, T, amp=1.0):
    w = wave(t, T)
    return {"spine": (1.6 * amp * w, 0, 0), "root": (0, 0.012 * amp * w, 0), "head": (-0.8 * amp * w, 0, 0),
            "armR": (0, 0, 1.2 * amp * w), "armL": (0, 0, -1.2 * amp * w)}


def make_fn(S, K, extra=None):
    def fn(t):
        c = K(t)
        if extra:
            c = merge(c, extra(t))
        return S.pose(c, t)
    return fn


# ------------------------------------------------------------------------------- idle
def idle(S, style="calm"):
    ts = ts_of(S)
    T = 3.2 * ts
    if style in ("heavy",):
        T = 4.0 * ts
    if style == "float":
        T = 3.6 * ts

    def extra(t):
        p = 2 * math.pi * t / T
        d = breathe(t, T, 1.6 if style == "heavy" else 1.0)
        shift = 0.05 * math.sin(p)
        d = merge(d, {"root": (shift, 0, 0), "rootR": (0, 0, -2.0 * math.sin(p)), "spine": (0, 0, 1.5 * math.sin(p)),
                      "head": (0, 7 * math.sin(p + 0.9), 2 * math.sin(2 * p))})
        if style == "twitchy":
            jerk = math.sin(p * 3) ** 15
            d = merge(d, {"head": (8 * jerk, 0, 16 * jerk), "armR": (6 * jerk, 0, 0), "spine": (0, 0, -4 * jerk),
                          "elbR": 10 * jerk})
        if style == "menace":
            d = merge(d, {"spine": (-4, 3 * math.sin(p), 0), "armR": (6 + 3 * math.sin(p), 0, 4), "armL": (6 + 3 * math.sin(p + 1), 0, -4),
                          "elbR": 14, "elbL": 14, "root": (0, -0.08, 0)})
        if style == "proud":
            d = merge(d, {"spine": (4, 0, 0), "head": (3, 0, 0)})
        if style == "hunched":
            d = merge(d, {"spine": (-3 + 1.5 * math.sin(2 * p), 0, 0), "head": (4 * math.sin(p * 2 + 1), 0, 0)})
        if style == "float":
            d = merge(d, {"body": (0, 0.18 * math.sin(p), 0), "spine": (2 * math.sin(p + 1), 0, 0),
                          "armR": (5 * math.sin(p + 0.5), 0, 4 * math.sin(p)), "armL": (5 * math.sin(p + 0.8), 0, -4 * math.sin(p)),
                          "elbR": 8 + 6 * math.sin(p + 1.2), "elbL": 8 + 6 * math.sin(p + 1.5), "tail": 6})
        if style == "heavy":
            d = merge(d, {"root": (0, -0.04 + 0.02 * math.sin(p), 0), "spine": (-2, 0, 0)})
        if S.arm2:
            d = merge(d, {"arm2R": (6 * math.sin(p * 2), 4 * math.sin(p * 2 + 1), 0), "arm2L": (6 * math.sin(p * 2 + 2), -4 * math.sin(p * 2 + 3), 0),
                          "elb2R": 8 * math.sin(p * 2 + 0.5), "elb2L": 8 * math.sin(p * 2 + 2.5)})
        return d
    K = Keys([(0, {})])
    notes = {"calm": "Breathing loop with a slow weight shift and look-around.",
             "twitchy": "Breathing loop with sudden Hollowed head/shoulder twitches.",
             "menace": "Combat-ready crouch, arms loose, slow breathing.",
             "proud": "Upright, chest out, slow breathing.",
             "hunched": "Hunched breathing loop.",
             "float": "Hovering bob with drifting arms and trailing robe/tail.",
             "heavy": "Deep, slow breathing; shoulders roll."}.get(style, "Idle loop.")
    return A("Idle", T, make_fn(S, K, extra), loop=True, notes=notes, priority="Idle")


# ------------------------------------------------------------------------------- locomotion
def gait_feet(t, T, stride, lift, duty, phase_l=0.5):
    out = {}
    for side, ph in (("R", 0.0), ("L", phase_l)):
        f = ((t / T) + ph) % 1.0
        if f < duty:
            u = f / duty
            z = stride / 2 - stride * u
            y = 0.0
            pitch = -18 * smooth((u - 0.75) / 0.25) if u > 0.75 else (10 * (1 - u / 0.15) if u < 0.15 else 0.0)
        else:
            u = (f - duty) / (1 - duty)
            z = -stride / 2 + stride * smooth(u)
            y = lift * math.sin(math.pi * u)
            pitch = -18 * (1 - smooth(u / 0.4)) + 12 * smooth((u - 0.6) / 0.4) if u > 0 else -18
        out["leg" + side] = (0, y, z)
        out["foot" + side] = (pitch, 0, 0)
    return out


def move(S, gait="walk"):
    ts = ts_of(S)
    prof = S.prof
    W = WEIGHT.get(prof.get("weight", "medium"), 1.0)
    if S.floating or gait == "glide":
        T = 2.4 * ts

        def extra(t):
            p = 2 * math.pi * t / T
            return {"body": (0, 0.15 * math.sin(2 * p), 0), "bodyR": (-8, 0, 3 * math.sin(p)),
                    "spine": (-6 + 2 * math.sin(2 * p + 0.5), 4 * math.sin(p), 0), "head": (6, -3 * math.sin(p), 0),
                    "armR": (-18 + 6 * math.sin(p), 0, 14), "armL": (-18 + 6 * math.sin(p + 0.6), 0, -14),
                    "elbR": 10, "elbL": 10, "tail": 14, "tailLift": 8, "wing": 6 * math.sin(2 * p)}
        return A("Move", T, make_fn(S, Keys([(0, {})]), extra), loop=True,
                 notes="Glide: hover drifting forward, body pitched into the move, robe/tail trailing.", priority="Movement")
    cfg = {
        "walk": dict(T=1.1, stride=1.25, lift=0.32, duty=0.6, bob=0.07, lean=-4, arm=22, yaw=6),
        "stalk": dict(T=1.4, stride=1.1, lift=0.3, duty=0.65, bob=0.05, lean=-12, arm=8, yaw=4),
        "shamble": dict(T=1.5, stride=0.9, lift=0.18, duty=0.66, bob=0.06, lean=-10, arm=6, yaw=8),
        "march": dict(T=1.0, stride=1.3, lift=0.36, duty=0.58, bob=0.05, lean=-2, arm=10, yaw=4),
        "heavy": dict(T=1.6, stride=1.15, lift=0.36, duty=0.62, bob=0.14, lean=-6, arm=14, yaw=8),
        "run": dict(T=0.66, stride=2.1, lift=0.55, duty=0.4, bob=0.12, lean=-14, arm=40, yaw=9),
        "hop": dict(T=0.8, stride=0.9, lift=0.45, duty=0.5, bob=0.2, lean=-6, arm=30, yaw=10),
        "knuckle": dict(T=1.3, stride=1.2, lift=0.3, duty=0.62, bob=0.1, lean=-30, arm=0, yaw=6),
        "limp": dict(T=1.5, stride=0.95, lift=0.22, duty=0.62, bob=0.08, lean=-8, arm=10, yaw=6),
    }[gait]
    T = cfg["T"] * ts * (1.0 if gait != "heavy" else max(1.0, W * 0.85))
    st, lift, duty = cfg["stride"], cfg["lift"], cfg["duty"]

    def extra(t):
        p = 2 * math.pi * t / T
        d = gait_feet(t, T, st, lift, duty)
        if gait == "limp":
            d["legL"] = (0, d["legL"][1] * 0.4, d["legL"][2] * 0.8)
        bob = cfg["bob"]
        if gait == "run":
            y = -bob * math.cos(4 * math.pi * (t / T - 0.2))
        else:
            y = -bob * math.cos(4 * math.pi * t / T) - bob * 0.6
        d["root"] = (0.06 * math.sin(p) * (2 if gait in ("heavy", "shamble") else 1), y, 0)
        d["rootR"] = (0, cfg["yaw"] * math.cos(p), 3 * math.sin(p) * (2 if gait == "heavy" else 1))
        d["spine"] = (cfg["lean"] + 2 * math.cos(4 * math.pi * t / T), -1.3 * cfg["yaw"] * math.cos(p), -2 * math.sin(p))
        d["head"] = (-cfg["lean"] * 0.6, 0.3 * cfg["yaw"] * math.cos(p), 0)
        a = cfg["arm"]
        d["armR"] = (-a * math.cos(p), 0, 4)
        d["armL"] = (a * math.cos(p), 0, -4)
        d["elbR"] = 12 + 0.45 * a * max(0, -math.cos(p + math.pi))
        d["elbL"] = 12 + 0.45 * a * max(0, math.cos(p + math.pi))
        if gait == "shamble":
            d["head"] = (6, 8 * math.sin(p * 0.5), 14)
            d["armR"] = (-4 * math.cos(p) + 4, 0, 6)
            d["armL"] = (10 + 8 * math.sin(p), 0, -2)
            d["elbL"] = 25
        if gait == "knuckle":
            d["armR"] = (6 - 18 * math.cos(p + math.pi), 0, 6)
            d["armL"] = (6 + 18 * math.cos(p + math.pi), 0, -6)
            d["elbR"] = 4 + 22 * max(0, math.sin(p))
            d["elbL"] = 4 + 22 * max(0, -math.sin(p))
            d["head"] = (22, 0, 0)
        if gait == "hop":
            d["root"] = (0.1 * math.sin(p), 0.15 * abs(math.sin(p)) - 0.12, 0)
            d["head"] = (0, 0, 10 * math.sin(p))
        if gait == "stalk":
            d["armR"] = (14 - 8 * math.cos(p), 0, 10)
            d["armL"] = (14 + 8 * math.cos(p), 0, -10)
            d["elbR"] = 30
            d["elbL"] = 30
        d["tail"] = 10
        if S.arm2:
            d["arm2R"] = (16 * math.cos(p), 0, 0)
            d["arm2L"] = (-16 * math.cos(p), 0, 0)
        return d
    marks = [(0.0, "Footstep"), (T * 0.5, "Footstep")]
    note = {"walk": "Walk cycle, planted IK feet, counter-rotating shoulders.",
            "stalk": "Predatory low stalk, arms forward and ready.",
            "shamble": "Hollowed shamble: dragging steps, head lolling, one arm dead.",
            "march": "Upright military march.",
            "heavy": "Heavy stomping walk: big hip drop and sway on every footfall (camera shake on Footstep for big rigs).",
            "run": "Run cycle with flight phase, leaning hard into the move.",
            "hop": "Bouncy skipping hop.",
            "knuckle": "Knuckle-walk: torso pitched forward, long arms swinging to the ground.",
            "limp": "Limping walk favouring the left leg."}[gait]
    return A("Move", T, make_fn(S, Keys([(0, {})]), extra), loop=True, markers=marks, notes=note, priority="Movement")


# ------------------------------------------------------------------------------- attacks
TELE = {"light": 0.32, "medium": 0.45, "heavy": 0.65, "boss": 0.85, "boss2": 1.05, "special": 1.5, "ultimate": 1.9}


def timing(S, power):
    ts = ts_of(S)
    tele = TELE[power] * (0.75 + 0.25 * ts) * S.prof.get("tele_mul", 1.0)
    strike = 0.14 * (0.7 + 0.3 * ts)
    return ts, tele, strike


def _finish(S, name, keys, markers, tele, notes, extra=None):
    K = Keys(keys)
    L = K.end
    return A(name, L, make_fn(S, K, extra), markers=markers, telegraph=tele, notes=notes)


def atk_overhead(S, name, power, twohand=None):
    """Overhead chop / smash with a forward step."""
    ts, ta, st = timing(S, power)
    two = S.prof.get("twohand", False) if twohand is None else twohand
    hold = 0.18 * ts if power in ("boss", "boss2", "special") else 0.0
    tb = ta + hold
    th = tb + st
    rec = 0.55 * ts + (0.25 * ts if power != "light" else 0)
    armL_up = S.AL(150, 0, 18) if two else S.AL(35, 0, 25)
    elbL_up = S.EL(75) if two else S.EL(40)
    armL_dn = S.AL(30, 0, 8) if two else S.AL(-15, 0, 15)
    keys = [
        (0, {"root": (0, 0, 0), "spine": (0, 0, 0), "armR": (0, 0, 0), "elbR": 0, "armL": (0, 0, 0), "elbL": 0, "head": (0, 0, 0),
             "legL": (0, 0, 0), "rootR": (0, 0, 0)}),
        (ta * 0.35, {"root": (0, -0.12, 0.05), "spine": (4, -4, 0), "armR": S.AR(60, 0, 15), "elbR": S.ER(60)}, 'io'),
        (ta, {"root": (0, 0.03, 0.18), "spine": (16, -12, 0), "head": (8, 6, 0), "armR": S.AR(168, 0, 12), "elbR": S.ER(80),
              "armL": armL_up, "elbL": elbL_up, "rootR": (0, -8, 0), "legL": (0, 0.22, 0.18)}, 'hold' if hold else 'snap'),
    ]
    if hold:
        keys.append((tb, {"root": (0, 0.05, 0.2), "spine": (18, -13, 0), "head": (9, 6, 0), "armR": S.AR(172, 0, 12), "elbR": S.ER(84),
                          "armL": vadd(armL_up, (4, 0, 0)), "elbL": elbL_up, "rootR": (0, -9, 0), "legL": (0, 0.24, 0.2)}, 'snap'))
    keys += [
        (th, {"root": (0, -0.38, -0.3), "spine": (-30, 8, 0), "head": (-14, 0, 0), "armR": S.AR(22, 0, 6), "elbR": S.ER(6),
              "armL": armL_dn, "elbL": S.EL(10), "rootR": (-4, 6, 0), "legL": (0, 0, 0.55)}, 'out'),
        (th + 0.22 * ts, {"root": (0, -0.42, -0.32), "spine": (-36, 10, 0), "armR": S.AR(-4, 0, 6), "elbR": S.ER(10),
                          "armL": vadd(armL_dn, (-10, 0, 0))}, 'io'),
        (th + 0.22 * ts + rec, {"root": (0, 0, 0), "spine": (0, 0, 0), "head": (0, 0, 0), "armR": (0, 0, 0), "elbR": 0,
                                "armL": (0, 0, 0), "elbL": 0, "rootR": (0, 0, 0), "legL": (0, 0, 0)}, 'io'),
    ]
    mk = [(0.0, "TelegraphStart"), (tb + st * 0.45, "HitStart"), (th + 0.06 * ts, "HitEnd"), (th, "VFX_Impact")]
    if S.rig.height > 12:
        mk.append((th, "CameraShake"))
    return _finish(S, name, keys, mk, (0.0, tb),
                   f"Overhead {'two-handed ' if two else ''}smash: rises up and back with a step ({tb:.2f}s telegraph"
                   f"{', held at the top' if hold else ''}), chops down through the target and digs in, then recovers.")


def atk_slash(S, name, power):
    """Horizontal right-to-left sweep (arm driven by direction targets so held blades stay level)."""
    ts, ta, st = timing(S, power)
    th = ta + st * 1.2
    rec = 0.5 * ts
    D_W = (0.72, 0.3, 0.62)     # wind-up: right, a little up, behind
    D_S = (-0.15, 0.02, -1.0)   # strike: straight ahead
    D_F = (-0.9, -0.05, -0.42)  # follow-through: across to the left
    keys = [
        (0, {"spine": (0, 0, 0), "dwR": 0.0, "dirR": D_W, "elbR": 0, "rootR": (0, 0, 0), "root": (0, 0, 0), "head": (0, 0, 0),
             "armL": (0, 0, 0), "elbL": 0, "legR": (0, 0, 0)}),
        (ta * 0.4, {"spine": (2, -14, 0), "rootR": (0, -8, 0), "root": (0.05, -0.1, 0.05), "dwR": 0.6, "elbR": S.ER(50)}, 'io'),
        (ta, {"spine": (4, -40, -4), "rootR": (0, -18, 0), "root": (0.12, -0.18, 0.12), "head": (0, 22, 0),
              "dwR": 1.0, "dirR": D_W, "elbR": S.ER(45), "armL": S.AL(40, 0, 30), "elbL": S.EL(50), "legR": (0.1, 0.15, -0.1)}, 'snap'),
        (ta + st * 0.6, {"dirR": D_S, "elbR": S.ER(15), "spine": (-4, 0, 0), "rootR": (0, 2, 0)}, 'lin'),
        (th, {"spine": (-8, 38, 4), "rootR": (0, 20, 0), "root": (-0.08, -0.28, -0.2), "head": (-4, -10, 0),
              "dirR": D_F, "elbR": S.ER(8), "armL": S.AL(10, 0, 15), "elbL": S.EL(30), "legR": (0, 0, 0.45)}, 'out'),
        (th + 0.2 * ts, {"spine": (-10, 48, 4), "rootR": (0, 24, 0), "dirR": (-0.85, -0.3, -0.1), "elbR": S.ER(20)}, 'io'),
        (th + 0.2 * ts + rec, {"spine": (0, 0, 0), "rootR": (0, 0, 0), "root": (0, 0, 0), "head": (0, 0, 0), "dwR": 0.0,
                               "elbR": 0, "armL": (0, 0, 0), "elbL": 0, "legR": (0, 0, 0)}, 'io'),
    ]
    mk = [(0.0, "TelegraphStart"), (ta + st * 0.3, "HitStart"), (th + 0.05 * ts, "HitEnd")]
    return _finish(S, name, keys, mk, (0.0, ta),
                   f"Wide horizontal sweep right-to-left: coils the torso to the right with the weapon arm back ({ta:.2f}s telegraph), "
                   "steps in and unwinds through ~150 degrees in front. Hitbox is a frontal arc.")


def atk_thrust(S, name, power):
    """Stab / spear thrust / lunge."""
    ts, ta, st = timing(S, power)
    th = ta + st
    pole = -float(S.prof.get("polearm", 0))      # upright-held polearms tip forward with the wrist for the thrust
    keys = [
        (0, {"spine": (0, 0, 0), "armR": (0, 0, 0), "elbR": 0, "armL": (0, 0, 0), "elbL": 0, "root": (0, 0, 0), "rootR": (0, 0, 0),
             "legL": (0, 0, 0), "head": (0, 0, 0), "handR": (0, 0, 0)}),
        (ta, {"spine": (4, -26, 0), "rootR": (0, -14, 0), "root": (0, -0.22, 0.28), "armR": S.AR(15, 0, 20), "elbR": S.ER(105),
              "armL": S.AL(60, 0, 15), "elbL": S.EL(30), "legL": (0, 0.15, 0.1), "head": (0, 14, 0), "handR": (pole * 0.8, 0, 0)}, 'snap'),
        (th, {"spine": (-14, 14, 0), "rootR": (0, 10, 0), "root": (0, -0.32, -0.42), "armR": S.AR(92, 0, 4), "elbR": S.ER(3),
              "armL": S.AL(-20, 0, 15), "elbL": S.EL(20), "legL": (0, 0, 0.7), "head": (-6, -8, 0), "handR": (pole, 0, 0)}, 'out'),
        (th + 0.18 * ts, {"spine": (-16, 16, 0), "root": (0, -0.34, -0.45), "armR": S.AR(88, 0, 4), "elbR": S.ER(6)}, 'io'),
        (th + 0.7 * ts, {"spine": (0, 0, 0), "armR": (0, 0, 0), "elbR": 0, "armL": (0, 0, 0), "elbL": 0, "root": (0, 0, 0),
                         "rootR": (0, 0, 0), "legL": (0, 0, 0), "head": (0, 0, 0), "handR": (0, 0, 0)}, 'io'),
    ]
    mk = [(0.0, "TelegraphStart"), (ta + st * 0.3, "HitStart"), (th + 0.08 * ts, "HitEnd")]
    return _finish(S, name, keys, mk, (0.0, ta),
                   f"Lunging thrust: draws the weapon/arm back and sinks the hips ({ta:.2f}s telegraph), then drives "
                   "straight forward with a long step. Narrow, long hitbox in front.")


def atk_claw(S, name, power):
    """Two-handed raking claw / lunge (Hollowed, beasts)."""
    ts, ta, st = timing(S, power)
    th = ta + st
    keys = [
        (0, {"spine": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "root": (0, 0, 0), "head": (0, 0, 0),
             "legR": (0, 0, 0)}),
        (ta, {"spine": (14, 0, 0), "armR": S.AR(140, 0, 40), "armL": S.AL(140, 0, 40), "elbR": S.ER(70), "elbL": S.EL(70),
              "root": (0, -0.15, 0.2), "head": (12, 0, 0), "legR": (0, 0.2, 0.1)}, 'snap'),
        (th, {"spine": (-30, 0, 0), "armR": S.AR(20, 0, -12), "armL": S.AL(20, 0, -12), "elbR": S.ER(25), "elbL": S.EL(25),
              "root": (0, -0.36, -0.45), "head": (-8, 0, 0), "legR": (0, 0, 0.6)}, 'out'),
        (th + 0.15 * ts, {"spine": (-34, 0, 0), "armR": S.AR(-5, 0, -8), "armL": S.AL(-5, 0, -8)}, 'io'),
        (th + 0.75 * ts, {"spine": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "root": (0, 0, 0),
                          "head": (0, 0, 0), "legR": (0, 0, 0)}, 'io'),
    ]
    mk = [(0.0, "TelegraphStart"), (ta + st * 0.35, "HitStart"), (th + 0.08 * ts, "HitEnd")]
    return _finish(S, name, keys, mk, (0.0, ta),
                   f"Rears back with both arms raised ({ta:.2f}s telegraph), then lunges and rakes both hands down. Short frontal hitbox.")


def atk_punch(S, name, power, side="R"):
    ts, ta, st = timing(S, power)
    th = ta + st
    sg = 1 if side == "R" else -1
    arm, elb, oarm, oelb = ("armR", "elbR", "armL", "elbL") if side == "R" else ("armL", "elbL", "armR", "elbR")
    Af = S.AR if side == "R" else S.AL
    Ef = S.ER if side == "R" else S.EL
    Ao = S.AL if side == "R" else S.AR
    Eo = S.EL if side == "R" else S.ER
    keys = [
        (0, {"spine": (0, 0, 0), arm: (0, 0, 0), elb: 0, oarm: (0, 0, 0), oelb: 0, "root": (0, 0, 0), "rootR": (0, 0, 0), "legL": (0, 0, 0)}),
        (ta, {"spine": (6, -30 * sg, 0), "rootR": (0, -12 * sg, 0), arm: Af(-30, 0, 25), elb: Ef(110), oarm: Ao(50, 0, 10), oelb: Eo(60),
              "root": (0, -0.25, 0.2), "legL": (0, 0.12, 0.05)}, 'snap'),
        (th, {"spine": (-16, 26 * sg, 0), "rootR": (0, 12 * sg, 0), arm: Af(88, 0, 8), elb: Ef(4), oarm: Ao(-10, 0, 10), oelb: Eo(70),
              "root": (0, -0.34, -0.35), "legL": (0, 0, 0.5)}, 'out'),
        (th + 0.2 * ts, {"spine": (-18, 28 * sg, 0), arm: Af(84, 0, 8)}, 'io'),
        (th + 0.75 * ts, {"spine": (0, 0, 0), arm: (0, 0, 0), elb: 0, oarm: (0, 0, 0), oelb: 0, "root": (0, 0, 0), "rootR": (0, 0, 0),
                          "legL": (0, 0, 0)}, 'io'),
    ]
    mk = [(0.0, "TelegraphStart"), (ta + st * 0.4, "HitStart"), (th + 0.08 * ts, "HitEnd"), (th, "VFX_Impact")]
    return _finish(S, name, keys, mk, (0.0, ta),
                   f"Wound-up straight punch: shoulder and hip coil back ({ta:.2f}s telegraph), then the whole body drives the fist forward.")


def atk_slam(S, name, power):
    """Two-handed ground slam (giants, golems, bosses). Shockwave."""
    ts, ta, st = timing(S, power)
    hold = 0.25 * ts if power in ("boss", "boss2", "special", "ultimate") else 0.08 * ts
    tb = ta + hold
    th = tb + st * 1.3
    keys = [
        (0, {"spine": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "root": (0, 0, 0), "head": (0, 0, 0),
             "legR": (0, 0, 0), "legL": (0, 0, 0)}),
        (ta * 0.4, {"root": (0, -0.25, 0), "spine": (-10, 0, 0), "armR": S.AR(20, 0, 20), "armL": S.AL(20, 0, 20), "elbR": S.ER(40), "elbL": S.EL(40)}, 'io'),
        (ta, {"root": (0, 0.12, 0.1), "spine": (18, 0, 0), "head": (14, 0, 0), "armR": S.AR(175, 0, 22), "armL": S.AL(175, 0, 22),
              "elbR": S.ER(35), "elbL": S.EL(35), "legR": (-0.12, 0, 0), "legL": (0.12, 0, 0)}, 'hold'),
        (tb, {"root": (0, 0.16, 0.12), "spine": (20, 0, 0), "head": (16, 0, 0), "armR": S.AR(178, 0, 20), "armL": S.AL(178, 0, 20),
              "elbR": S.ER(38), "elbL": S.EL(38)}, 'in2'),
        (th, {"root": (0, -0.75, -0.25), "spine": (-48, 0, 0), "head": (-10, 0, 0), "armR": S.AR(45, 0, 10), "armL": S.AL(45, 0, 10),
              "elbR": S.ER(10), "elbL": S.EL(10)}, 'out'),
        (th + 0.35 * ts, {"root": (0, -0.78, -0.25), "spine": (-50, 0, 0), "armR": S.AR(40, 0, 12), "armL": S.AL(40, 0, 12)}, 'io'),
        (th + 1.1 * ts, {"spine": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "root": (0, 0, 0),
                         "head": (0, 0, 0), "legR": (0, 0, 0), "legL": (0, 0, 0)}, 'io'),
    ]
    mk = [(0.0, "TelegraphStart"), (th - st * 0.3, "HitStart"), (th, "VFX_Shockwave"), (th, "CameraShake"), (th + 0.15 * ts, "HitEnd")]
    return _finish(S, name, keys, mk, (0.0, tb),
                   f"Double-fist/weapon ground slam: crouches, rises to full height with both arms overhead and HOLDS "
                   f"({tb:.2f}s telegraph), then crashes down. Circular shockwave at impact (VFX_Shockwave).")


def atk_cast(S, name, power, both=True):
    """Spell / projectile: gather at the chest, thrust palms forward (Release)."""
    ts, ta, st = timing(S, power)
    th = ta + st
    keys = [
        (0, {"spine": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "root": (0, 0, 0), "head": (0, 0, 0)}),
        (ta * 0.6, {"spine": (10, 0, 0), "head": (-10, 0, 0), "armR": S.AR(55, 20, 10), "armL": S.AL(55, 20, 10) if both else S.AL(10, 0, 10),
                    "elbR": S.ER(120), "elbL": S.EL(120) if both else S.EL(20), "root": (0, -0.1, 0.12)}, 'io'),
        (ta, {"spine": (14, 0, 0), "head": (-14, 0, 0), "armR": S.AR(60, 25, 8), "armL": S.AL(60, 25, 8) if both else S.AL(10, 0, 10),
              "elbR": S.ER(128), "elbL": S.EL(128) if both else S.EL(20), "root": (0, -0.14, 0.16)}, 'snap'),
        (th, {"spine": (-14, 0, 0), "head": (-4, 0, 0), "armR": S.AR(92, -8, 6), "armL": S.AL(92, -8, 6) if both else S.AL(-10, 0, 12),
              "elbR": S.ER(4), "elbL": S.EL(4) if both else S.EL(15), "root": (0, -0.2, -0.25)}, 'out'),
        (th + 0.3 * ts, {"spine": (-12, 0, 0), "armR": S.AR(86, -6, 6), "armL": S.AL(86, -6, 6) if both else S.AL(-5, 0, 10)}, 'io'),
        (th + 0.9 * ts, {"spine": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "root": (0, 0, 0), "head": (0, 0, 0)}, 'io'),
    ]

    def extra(t):
        k = window(t, ta * 0.5, ta * 0.7, ta, ta + 0.02)
        return {"armR": (3 * k * math.sin(t * 70), 0, 0), "armL": (3 * k * math.sin(t * 73), 0, 0)}
    mk = [(0.0, "TelegraphStart"), (ta * 0.5, "VFX_Charge"), (th, "Release")]
    return _finish(S, name, keys, mk, (0.0, ta),
                   f"Cast: draws {'both hands' if both else 'the hand'} in to the chest, trembling with gathered light "
                   f"({ta:.2f}s telegraph), then thrusts forward. Spawn the projectile/beam on Release.", extra)


def atk_kick(S, name, power):
    ts, ta, st = timing(S, power)
    th = ta + st
    keys = [
        (0, {"legR": (0, 0, 0), "root": (0, 0, 0), "spine": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "rootR": (0, 0, 0)}),
        (ta, {"legR": (0.1, 1.1, 0.4), "root": (0.15, -0.1, 0.15), "spine": (10, -10, 0), "armR": S.AR(40, 0, 40), "armL": S.AL(50, 0, 30),
              "rootR": (0, -10, 0), "footR": (-10, 0, 0)}, 'snap'),
        (th, {"legR": (0, 1.5, 1.9), "root": (0.1, -0.05, 0.3), "spine": (14, 6, 0), "armR": S.AR(-20, 0, 45), "armL": S.AL(30, 0, 30),
              "rootR": (0, 6, 0), "footR": (-30, 0, 0)}, 'out'),
        (th + 0.16 * ts, {"legR": (0, 1.2, 1.3)}, 'io'),
        (th + 0.7 * ts, {"legR": (0, 0, 0), "root": (0, 0, 0), "spine": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0),
                         "rootR": (0, 0, 0), "footR": (0, 0, 0)}, 'io'),
    ]
    mk = [(0.0, "TelegraphStart"), (ta + st * 0.4, "HitStart"), (th + 0.06 * ts, "HitEnd")]
    return _finish(S, name, keys, mk, (0.0, ta), f"Chambers the right knee ({ta:.2f}s telegraph) and snaps a front kick.")


def atk_stomp(S, name, power):
    ts, ta, st = timing(S, power)
    hold = 0.2 * ts if power in ("boss", "boss2", "special", "ultimate") else 0.05 * ts
    tb = ta + hold
    th = tb + st * 1.3
    keys = [
        (0, {"legR": (0, 0, 0), "root": (0, 0, 0), "spine": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "head": (0, 0, 0)}),
        (ta, {"legR": (0, 1.4, 0.5), "root": (0.3, 0.05, 0.05), "spine": (10, 0, 8), "armR": S.AR(30, 0, 50), "armL": S.AL(30, 0, 45),
              "head": (-10, 0, 0), "footR": (10, 0, 0)}, 'hold'),
        (tb, {"legR": (0, 1.5, 0.55), "root": (0.32, 0.08, 0.06), "spine": (12, 0, 9)}, 'in2'),
        (th, {"legR": (0, 0, 0.45), "root": (0.05, -0.5, -0.1), "spine": (-20, 0, 0), "armR": S.AR(10, 0, 30), "armL": S.AL(10, 0, 30),
              "head": (-12, 0, 0), "footR": (0, 0, 0)}, 'out'),
        (th + 0.3 * ts, {"root": (0.05, -0.52, -0.1)}, 'io'),
        (th + 0.9 * ts, {"legR": (0, 0, 0), "root": (0, 0, 0), "spine": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "head": (0, 0, 0)}, 'io'),
    ]
    mk = [(0.0, "TelegraphStart"), (th - st * 0.2, "HitStart"), (th, "VFX_Shockwave"), (th, "CameraShake"), (th + 0.12 * ts, "HitEnd")]
    return _finish(S, name, keys, mk, (0.0, tb),
                   f"Lifts the right leg high and hangs there ({tb:.2f}s telegraph), then stamps. Ground shockwave ring.")


def atk_whip(S, name, power):
    ts, ta, st = timing(S, power)
    th = ta + st
    keys = [
        (0, {"armR": (0, 0, 0), "elbR": 0, "spine": (0, 0, 0), "root": (0, 0, 0), "handR": (0, 0, 0)}),
        (ta * 0.5, {"armR": S.AR(120, -30, 40), "elbR": S.ER(60), "spine": (8, -15, 0)}, 'io'),
        (ta, {"armR": S.AR(170, -10, 20), "elbR": S.ER(110), "spine": (14, -20, 0), "root": (0, -0.1, 0.15), "handR": (40, 0, 0)}, 'snap'),
        (th, {"armR": S.AR(60, 10, 10), "elbR": S.ER(5), "spine": (-14, 12, 0), "root": (0, -0.22, -0.2), "handR": (-50, 0, 0)}, 'out'),
        (th + 0.2 * ts, {"armR": S.AR(20, 15, 10), "handR": (-20, 0, 0)}, 'io'),
        (th + 0.7 * ts, {"armR": (0, 0, 0), "elbR": 0, "spine": (0, 0, 0), "root": (0, 0, 0), "handR": (0, 0, 0)}, 'io'),
    ]
    mk = [(0.0, "TelegraphStart"), (th, "HitStart"), (th + 0.12 * ts, "HitEnd"), (th, "SFX_Crack")]
    return _finish(S, name, keys, mk, (0.0, ta), f"Whips the lash overhead in a circle ({ta:.2f}s telegraph) and cracks it forward. Long, thin reach.")


def atk_throw(S, name, power, under=False):
    ts, ta, st = timing(S, power)
    th = ta + st
    if under:
        wind = S.AR(-60, 0, 10); rel = S.AR(70, 0, 5)
    else:
        wind = S.AR(150, -20, 40); rel = S.AR(70, 10, 10)
    keys = [
        (0, {"armR": (0, 0, 0), "elbR": 0, "spine": (0, 0, 0), "root": (0, 0, 0), "rootR": (0, 0, 0), "legL": (0, 0, 0), "armL": (0, 0, 0)}),
        (ta, {"armR": wind, "elbR": S.ER(70 if not under else 10), "spine": (10 if not under else -10, -25, 0), "rootR": (0, -15, 0),
              "root": (0, -0.2 if under else -0.1, 0.25), "legL": (0, 0.2, 0.2), "armL": S.AL(70, 0, 20)}, 'snap'),
        (th, {"armR": rel, "elbR": S.ER(8), "spine": (-18, 18, 0), "rootR": (0, 12, 0), "root": (0, -0.35 if under else -0.25, -0.3),
              "legL": (0, 0, 0.6), "armL": S.AL(-10, 0, 20)}, 'out'),
        (th + 0.2 * ts, {"armR": vadd(rel, (-25, 0, 0))}, 'io'),
        (th + 0.75 * ts, {"armR": (0, 0, 0), "elbR": 0, "spine": (0, 0, 0), "root": (0, 0, 0), "rootR": (0, 0, 0), "legL": (0, 0, 0),
                          "armL": (0, 0, 0)}, 'io'),
    ]
    mk = [(0.0, "TelegraphStart"), (th - st * 0.2, "Release")]
    return _finish(S, name, keys, mk, (0.0, ta),
                   f"{'Underhand bowl' if under else 'Overhand throw'}: winds the arm back with a step ({ta:.2f}s telegraph); spawn the projectile on Release.")


def atk_bite(S, name, power):
    """Head lunge (ghouls, beasts on two legs)."""
    ts, ta, st = timing(S, power)
    th = ta + st
    keys = [
        (0, {"spine": (0, 0, 0), "head": (0, 0, 0), "root": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "legL": (0, 0, 0)}),
        (ta, {"spine": (14, 0, 0), "head": (24, 0, 0), "root": (0, -0.3, 0.3), "armR": S.AR(60, 0, 50), "armL": S.AL(60, 0, 50)}, 'snap'),
        (th, {"spine": (-38, 0, 0), "head": (-20, 0, 0), "root": (0, -0.45, -0.6), "armR": S.AR(70, 0, 20), "armL": S.AL(70, 0, 20),
              "legL": (0, 0, 0.6)}, 'out'),
        (th + 0.18 * ts, {"head": (-10, 0, 0)}, 'io'),
        (th + 0.7 * ts, {"spine": (0, 0, 0), "head": (0, 0, 0), "root": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "legL": (0, 0, 0)}, 'io'),
    ]
    mk = [(0.0, "TelegraphStart"), (ta + st * 0.3, "HitStart"), (th + 0.06 * ts, "HitEnd")]
    return _finish(S, name, keys, mk, (0.0, ta), f"Rears the head back, arms wide ({ta:.2f}s telegraph), then lunges jaws-first.")


def atk_combo(S, name, power):
    """Two-hit combo: slash then overhead (bosses' Attack2)."""
    ts, ta, st = timing(S, power)
    t1 = ta + st * 1.2
    gap = 0.35 * ts
    t2w = t1 + gap + 0.5 * ts
    t2 = t2w + st
    keys = [
        (0, {"spine": (0, 0, 0), "armR": (0, 0, 0), "dwR": 0.0, "dirR": (0.72, 0.3, 0.62), "elbR": 0, "rootR": (0, 0, 0), "root": (0, 0, 0),
             "armL": (0, 0, 0), "elbL": 0, "legR": (0, 0, 0), "legL": (0, 0, 0), "head": (0, 0, 0)}),
        (ta, {"spine": (4, -40, -4), "rootR": (0, -18, 0), "root": (0.12, -0.18, 0.12), "dwR": 1.0, "dirR": (0.72, 0.3, 0.62), "elbR": S.ER(45),
              "armL": S.AL(40, 0, 30), "elbL": S.EL(50), "head": (0, 20, 0)}, 'snap'),
        (ta + st * 0.6, {"dirR": (-0.15, 0.02, -1.0), "spine": (-4, 0, 0), "rootR": (0, 2, 0)}, 'lin'),
        (t1, {"spine": (-8, 38, 4), "rootR": (0, 20, 0), "root": (-0.08, -0.28, -0.2), "dirR": (-0.9, -0.05, -0.42), "elbR": S.ER(8),
              "legR": (0, 0, 0.4), "head": (0, -8, 0)}, 'io'),
        (t1 + gap, {"spine": (6, 20, 0), "rootR": (0, 10, 0), "dwR": 0.0, "armR": S.AR(140, 30, 30), "elbR": S.ER(70), "root": (0, -0.1, 0)}, 'io'),
        (t2w, {"spine": (16, -8, 0), "rootR": (0, -6, 0), "armR": S.AR(170, 0, 12), "elbR": S.ER(80), "armL": S.AL(120, 0, 20),
               "elbL": S.EL(70), "root": (0, 0.04, 0.15), "legL": (0, 0.2, 0.2), "head": (8, 0, 0)}, 'snap'),
        (t2, {"spine": (-32, 6, 0), "rootR": (0, 4, 0), "armR": S.AR(20, 0, 6), "elbR": S.ER(6), "armL": S.AL(20, 0, 10),
              "elbL": S.EL(10), "root": (0, -0.4, -0.35), "legL": (0, 0, 0.6), "head": (-12, 0, 0)}, 'out'),
        (t2 + 0.25 * ts, {"spine": (-36, 6, 0), "armR": S.AR(0, 0, 6)}, 'io'),
        (t2 + 1.0 * ts, {"spine": (0, 0, 0), "armR": (0, 0, 0), "elbR": 0, "rootR": (0, 0, 0), "root": (0, 0, 0), "armL": (0, 0, 0),
                         "elbL": 0, "legR": (0, 0, 0), "legL": (0, 0, 0), "head": (0, 0, 0)}, 'io'),
    ]
    mk = [(0.0, "TelegraphStart"), (ta + st * 0.3, "HitStart"), (t1 + 0.05, "HitEnd"), (t1 + gap, "TelegraphStart2"),
          (t2w + st * 0.45, "HitStart2"), (t2 + 0.08 * ts, "HitEnd2")]
    if S.rig.height > 12:
        mk.append((t2, "CameraShake"))
    return _finish(S, name, keys, mk, (0.0, ta),
                   f"Two-hit combo: wide sweep ({ta:.2f}s telegraph) flowing straight into a rising overhead chop "
                   f"(a {gap:.2f}s beat, then a {t2w - t1 - gap:.2f}s second wind-up from TelegraphStart2). Two separate hit windows.")


def atk_grab(S, name, power):
    ts, ta, st = timing(S, power)
    th = ta + st
    keys = [
        (0, {"armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "spine": (0, 0, 0), "root": (0, 0, 0), "legL": (0, 0, 0)}),
        (ta, {"armR": S.AR(70, 0, 70), "armL": S.AL(70, 0, 70), "elbR": S.ER(40), "elbL": S.EL(40), "spine": (10, 0, 0), "root": (0, -0.2, 0.2)}, 'snap'),
        (th, {"armR": S.AR(85, 0, 5), "armL": S.AL(85, 0, 5), "elbR": S.ER(30), "elbL": S.EL(30), "spine": (-18, 0, 0), "root": (0, -0.3, -0.4),
              "legL": (0, 0, 0.6)}, 'out'),
        (th + 0.35 * ts, {"armR": S.AR(70, 0, 0), "armL": S.AL(70, 0, 0), "elbR": S.ER(90), "elbL": S.EL(90), "spine": (6, 0, 0), "root": (0, -0.1, 0)}, 'io'),
        (th + 1.0 * ts, {"armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "spine": (0, 0, 0), "root": (0, 0, 0), "legL": (0, 0, 0)}, 'io'),
    ]
    mk = [(0.0, "TelegraphStart"), (ta + st * 0.4, "HitStart"), (th + 0.1 * ts, "HitEnd"), (th + 0.35 * ts, "GrabHold")]
    return _finish(S, name, keys, mk, (0.0, ta), f"Spreads both arms wide ({ta:.2f}s telegraph), lunges and clutches inward. Grab: attach the target at GrabHold.")


ATTACKS = {"overhead": atk_overhead, "slash": atk_slash, "thrust": atk_thrust, "claw": atk_claw, "punch": atk_punch,
           "slam": atk_slam, "cast": atk_cast, "cast1": lambda S, n, p: atk_cast(S, n, p, both=False), "kick": atk_kick,
           "stomp": atk_stomp, "whip": atk_whip, "throw": atk_throw, "bowl": lambda S, n, p: atk_throw(S, n, p, under=True),
           "bite": atk_bite, "combo": atk_combo, "grab": atk_grab, "smash2": lambda S, n, p: atk_overhead(S, n, p, True)}


# ------------------------------------------------------------------------------- specials
def sp_spin(S, name, power="special", turns=1):
    ts, ta, st = timing(S, power)
    dur = 0.55 * ts * turns
    keys = [
        (0, {"bodyR": (0, 0, 0), "plant": 1.0, "dwR": 0.0, "dwL": 0.0, "dirR": (0.85, 0.1, 0.5), "dirL": (-0.95, 0.1, -0.2),
             "elbR": 0, "elbL": 0, "spine": (0, 0, 0), "root": (0, 0, 0)}),
        (ta * 0.2, {"plant": 0.0}, 'lin'),
        (ta, {"bodyR": (0, -40, 0), "spine": (6, -30, 0), "dwR": 1.0, "dwL": 1.0, "elbR": S.ER(15), "elbL": S.EL(15),
              "root": (0, -0.3, 0)}, 'in2'),
        (ta + dur, {"bodyR": (0, 360 * turns, 0), "spine": (-6, 20, 0)}, 'out2'),
        (ta + dur + 0.2 * ts, {"bodyR": (0, 360 * turns + 15, 0), "root": (0, -0.35, 0)}, 'io'),
        (ta + dur + 0.95 * ts, {"bodyR": (0, 360 * turns, 0), "plant": 0.0, "dwR": 0.0, "dwL": 0.0, "elbR": 0, "elbL": 0,
                                "spine": (0, 0, 0), "root": (0, 0, 0)}, 'io'),
    ]
    mk = [(0.0, "TelegraphStart"), (ta, "HitStart"), (ta + dur, "HitEnd"), (ta, "VFX_SpinTrail")]
    return _finish(S, name, keys, mk, (0.0, ta),
                   f"Whirlwind: coils with arms/weapon out ({ta:.2f}s telegraph), then spins {360 * turns} degrees; hitbox is a ring around the body.")


def sp_leap(S, name, power="special"):
    ts, ta, st = timing(S, power)
    up = 0.45 * ts
    keys = [
        (0, {"body": (0, 0, 0), "plant": 1.0, "root": (0, 0, 0), "spine": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0,
             "elbL": 0, "legR": (0, 0, 0), "legL": (0, 0, 0), "head": (0, 0, 0)}),
        (ta * 0.8, {"root": (0, -0.7, 0.2), "spine": (-25, 0, 0), "armR": S.AR(-40, 0, 20), "armL": S.AL(-40, 0, 20), "head": (10, 0, 0)}, 'io'),
        (ta, {"root": (0, -0.75, 0.2), "spine": (-28, 0, 0), "plant": 1.0}, 'out'),
        (ta + 0.02, {"plant": 0.0}, 'lin'),
        (ta + up, {"body": (0, 3.0, 0.8), "root": (0, 0, 0), "spine": (14, 0, 0), "armR": S.AR(175, 0, 15), "armL": S.AL(175, 0, 15),
                   "elbR": S.ER(40), "elbL": S.EL(40), "legR": (0, 0.6, -0.2), "legL": (0, 0.8, 0.3)}, 'out2'),
        (ta + up + 0.12 * ts, {"body": (0, 3.05, 0.9)}, 'in2'),
        (ta + 2 * up * 0.8, {"body": (0, 0, 1.4), "root": (0, -0.7, -0.2), "spine": (-45, 0, 0), "armR": S.AR(40, 0, 10), "armL": S.AL(40, 0, 10),
                             "elbR": S.ER(5), "elbL": S.EL(5), "legR": (0, 0, 0), "legL": (0, 0, 0.5), "plant": 0.0}, 'out'),
        (ta + 2 * up * 0.8 + 0.35 * ts, {"root": (0, -0.72, -0.2)}, 'io'),
        (ta + 2 * up * 0.8 + 1.1 * ts, {"body": (0, 0, 0), "root": (0, 0, 0), "spine": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0),
                                        "elbR": 0, "elbL": 0, "legR": (0, 0, 0), "legL": (0, 0, 0), "head": (0, 0, 0), "plant": 0.0}, 'io'),
    ]
    land = ta + 2 * up * 0.8
    mk = [(0.0, "TelegraphStart"), (ta, "IFrameStart"), (land - 0.05, "IFrameEnd"), (land - 0.05, "HitStart"), (land, "VFX_Shockwave"),
          (land, "CameraShake"), (land + 0.15 * ts, "HitEnd")]
    return _finish(S, name, keys, mk, (0.0, ta),
                   f"Leap slam: deep crouch ({ta:.2f}s telegraph), leaps ~3 rig-scaled studs up and crashes down weapon-first. "
                   "Moves forward ~1.4 scaled studs in place; game code should tween the root toward the target during the air time.")


def sp_channel(S, name, power="special", release="burst"):
    """Long channel with arms raised, then burst. Floating bosses rise."""
    ts, ta, st = timing(S, power)
    th = ta + st
    keys = [
        (0, {"body": (0, 0, 0), "spine": (0, 0, 0), "head": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "root": (0, 0, 0)}),
        (ta * 0.3, {"spine": (-12, 0, 0), "head": (-15, 0, 0), "armR": S.AR(30, 0, 20), "armL": S.AL(30, 0, 20), "elbR": S.ER(90), "elbL": S.EL(90),
                    "root": (0, -0.3, 0)}, 'io'),
        (ta, {"body": (0, 0.5 if S.floating else 0.0, 0), "spine": (22, 0, 0), "head": (25, 0, 0), "armR": S.AR(150, 0, 60), "armL": S.AL(150, 0, 60),
              "elbR": S.ER(20), "elbL": S.EL(20), "root": (0, 0.1, 0)}, 'snap'),
        (th, {"body": (0, 0.2 if S.floating else 0.0, 0), "spine": (-24, 0, 0), "head": (-12, 0, 0), "armR": S.AR(60, 0, 75), "armL": S.AL(60, 0, 75),
              "elbR": S.ER(5), "elbL": S.EL(5), "root": (0, -0.4, 0)}, 'out'),
        (th + 0.4 * ts, {"spine": (-20, 0, 0)}, 'io'),
        (th + 1.2 * ts, {"body": (0, 0, 0), "spine": (0, 0, 0), "head": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0,
                         "root": (0, 0, 0)}, 'io'),
    ]

    def extra(t):
        k = window(t, ta * 0.3, ta * 0.6, ta, ta + 0.05)
        return {"spine": (0, 0, 2.5 * k * math.sin(t * 40)), "armR": (4 * k * math.sin(t * 55), 0, 0), "armL": (4 * k * math.sin(t * 61), 0, 0)}
    mk = [(0.0, "TelegraphStart"), (ta * 0.3, "VFX_Charge"), (th, "Release"), (th, "HitStart"), (th + 0.3 * ts, "HitEnd"), (th, "CameraShake")]
    return _finish(S, name, keys, mk, (0.0, ta),
                   f"Channel: gathers power at the chest, then rises with arms flung skyward, trembling for a long, unmistakable "
                   f"wind-up ({ta:.2f}s telegraph), then releases an area burst (Release).", extra)


def sp_stutter(S, name, power="special"):
    """??? / time-bending special: stutter frames, impossible holds, a skipped frame, then a double cut."""
    ts, ta, st = timing(S, power)
    keys = [
        (0, {"spine": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "head": (0, 0, 0), "root": (0, 0, 0)}),
        (ta * 0.25, {"spine": (10, -20, 0), "armR": S.AR(120, -30, 60), "armL": S.AL(120, -30, 60), "head": (0, 30, 0)}, 'step'),
        (ta * 0.5, {"spine": (-6, 25, 0), "armR": S.AR(150, 0, 40), "armL": S.AL(40, 0, 20), "head": (10, -40, 0)}, 'step'),
        (ta * 0.75, {"spine": (18, 0, 0), "armR": S.AR(170, 0, 30), "armL": S.AL(170, 0, 30), "elbR": S.ER(60), "elbL": S.EL(60), "head": (20, 0, 0)}, 'hold'),
        (ta, {"spine": (18, 0, 0)}, 'step'),
        (ta + st * 0.5, {"spine": (-30, 0, 0), "armR": S.AR(40, 40, 20), "armL": S.AL(40, 40, 20), "elbR": S.ER(5), "elbL": S.EL(5), "root": (0, -0.3, 0),
                         "head": (-10, 0, 0)}, 'step'),
        (ta + st * 0.5 + 0.25 * ts, {"spine": (-20, 0, 0), "armR": S.AR(60, -60, 70), "armL": S.AL(60, -60, 70)}, 'out'),
        (ta + st * 0.5 + 1.0 * ts, {"spine": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "head": (0, 0, 0), "root": (0, 0, 0)}, 'io'),
    ]
    mk = [(0.0, "TelegraphStart"), (ta * 0.75, "VFX_TimeStop"), (ta + st * 0.5, "HitStart"), (ta + st * 0.5 + 0.25 * ts, "HitEnd")]
    return _finish(S, name, keys, mk, (0.0, ta),
                   f"Wrong-time strike: poses snap between frozen frames with no in-betweens, holds impossibly at the top "
                   f"({ta:.2f}s telegraph, marked VFX_TimeStop), then two cuts land in the same instant.")


def sp_summon(S, name, power="special"):
    ts, ta, st = timing(S, power)
    th = ta + st
    keys = [
        (0, {"armR": (0, 0, 0), "elbR": 0, "spine": (0, 0, 0), "head": (0, 0, 0), "root": (0, 0, 0), "armL": (0, 0, 0)}),
        (ta, {"armR": S.AR(175, 0, 10), "elbR": S.ER(10), "spine": (14, 0, 0), "head": (20, 0, 0), "root": (0, 0.05, 0), "armL": S.AL(30, 0, 40)}, 'hold'),
        (ta + 0.1 * ts, {"armR": S.AR(178, 0, 8)}, 'snap'),
        (th + 0.05, {"armR": S.AR(30, 0, 20), "elbR": S.ER(10), "spine": (-30, 0, 0), "head": (-15, 0, 0), "root": (0, -0.5, 0), "armL": S.AL(10, 0, 40)}, 'out'),
        (th + 0.5 * ts, {"spine": (-26, 0, 0)}, 'io'),
        (th + 1.2 * ts, {"armR": (0, 0, 0), "elbR": 0, "spine": (0, 0, 0), "head": (0, 0, 0), "root": (0, 0, 0), "armL": (0, 0, 0)}, 'io'),
    ]
    mk = [(0.0, "TelegraphStart"), (ta, "VFX_Charge"), (th + 0.05, "Release"), (th + 0.05, "Summon"), (th + 0.05, "CameraShake")]
    return _finish(S, name, keys, mk, (0.0, ta + 0.1 * ts),
                   f"Raises one hand to the sky and holds ({ta:.2f}s telegraph), then drives it down: spawn adds / ground effect on Summon.")


def sp_gaze(S, name, power="special"):
    """Medusa-style held stare / beam: locks the head, long hold."""
    ts, ta, st = timing(S, power)
    hold = 1.4 * ts
    keys = [
        (0, {"head": (0, 0, 0), "spine": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "root": (0, 0, 0)}),
        (ta, {"head": (-20, 0, 0), "spine": (-6, 0, 0), "armR": S.AR(40, 0, 60), "armL": S.AL(40, 0, 60), "elbR": S.ER(60), "elbL": S.EL(60),
              "root": (0, -0.15, 0)}, 'snap'),
        (ta + 0.15, {"head": (12, 0, 0), "spine": (12, 0, 0), "armR": S.AR(20, 0, 80), "armL": S.AL(20, 0, 80), "elbR": S.ER(20), "elbL": S.EL(20)}, 'hold'),
        (ta + 0.15 + hold, {"head": (12, 0, 0)}, 'io'),
        (ta + hold + 1.0 * ts, {"head": (0, 0, 0), "spine": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "root": (0, 0, 0)}, 'io'),
    ]
    mk = [(0.0, "TelegraphStart"), (ta + 0.15, "HitStart"), (ta + 0.15 + hold, "HitEnd"), (ta + 0.15, "VFX_Gaze")]
    return _finish(S, name, keys, mk, (0.0, ta),
                   f"Bows the head and draws the arms in ({ta:.2f}s telegraph), then snaps upright and STARES for {hold:.1f}s "
                   "(gaze/beam active between HitStart and HitEnd; looking at her during the window petrifies).")


def sp_inhale_blow(S, name, power="special"):
    ts, ta, st = timing(S, power)
    blow = 1.0 * ts
    keys = [
        (0, {"spine": (0, 0, 0), "head": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "root": (0, 0, 0)}),
        (ta, {"spine": (20, 0, 0), "head": (22, 0, 0), "armR": S.AR(20, 0, 50), "armL": S.AL(20, 0, 50), "root": (0, 0.05, 0.1)}, 'snap'),
        (ta + 0.15 * ts, {"spine": (-18, 0, 0), "head": (-12, 0, 0), "armR": S.AR(-20, 0, 20), "armL": S.AL(-20, 0, 20), "root": (0, -0.2, -0.2)}, 'io'),
        (ta + blow, {"spine": (-20, 0, 0)}, 'io'),
        (ta + blow + 0.8 * ts, {"spine": (0, 0, 0), "head": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "root": (0, 0, 0)}, 'io'),
    ]
    mk = [(0.0, "TelegraphStart"), (ta + 0.1 * ts, "HitStart"), (ta + blow, "HitEnd"), (ta + 0.1 * ts, "VFX_Gust")]
    return _finish(S, name, keys, mk, (0.0, ta), f"Huge inhale, chest swelling ({ta:.2f}s telegraph), then a long blast of breath (cone knockback).")


SPECIALS = {"spin": sp_spin, "spin2": lambda S, n, p="special": sp_spin(S, n, p, 2), "leap": sp_leap, "channel": sp_channel,
            "stutter": sp_stutter, "summon": sp_summon, "gaze": sp_gaze, "blow": sp_inhale_blow}


def roar(S, name="Roar", kind="roar"):
    ts = ts_of(S)
    t1 = 0.7 * ts
    t2 = t1 + 0.35 * ts
    t3 = t2 + 1.4 * ts
    keys = [
        (0, {"spine": (0, 0, 0), "head": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "root": (0, 0, 0), "body": (0, 0, 0)}),
        (t1, {"spine": (-22, 0, 0), "head": (-25, 0, 0), "armR": S.AR(20, 0, 15), "armL": S.AL(20, 0, 15), "elbR": S.ER(70), "elbL": S.EL(70),
              "root": (0, -0.35, 0)}, 'io'),
        (t2, {"spine": (20, 0, 0), "head": (28, 0, 0), "armR": S.AR(35, 0, 80), "armL": S.AL(35, 0, 80), "elbR": S.ER(35), "elbL": S.EL(35),
              "root": (0, 0.06, 0.05)}, 'out'),
        (t3, {"spine": (16, 0, 0), "head": (22, 0, 0), "armR": S.AR(30, 0, 75), "armL": S.AL(30, 0, 75)}, 'io'),
        (t3 + 0.9 * ts, {"spine": (0, 0, 0), "head": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "root": (0, 0, 0)}, 'io'),
    ]

    def extra(t):
        k = window(t, t2, t2 + 0.1, t3, t3 + 0.2)
        return {"spine": (0, 0, 2.0 * k * math.sin(t * 45)), "head": (2 * k * math.sin(t * 60), 0, 0)}
    mk = [(0.0, "IntroStart"), (t2, "SFX_Roar"), (t2, "CameraShake"), (t3 + 0.9 * ts, "IntroEnd")]
    note = "Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held)."
    return _finish(S, name, keys, mk, None, note, extra)


def hit(S, heavy=False):
    ts = ts_of(S)
    k = 0.55 if heavy else 1.0
    t1 = 0.07 * ts
    keys = [
        (0, {"spine": (0, 0, 0), "head": (0, 0, 0), "root": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "rootR": (0, 0, 0)}),
        (t1, {"spine": (16 * k, 6 * k, -4 * k), "head": (20 * k, -8 * k, 6 * k), "root": (0, -0.12 * k, 0.28 * k), "rootR": (4 * k, 0, 0),
              "armR": (-15 * k, 0, 18 * k), "armL": (-12 * k, 0, -20 * k), "elbR": 25 * k, "elbL": 30 * k}, 'out'),
        (t1 + 0.12 * ts, {"spine": (12 * k, 4 * k, -3 * k), "head": (10 * k, -4 * k, 2 * k)}, 'io'),
        (0.5 * ts, {"spine": (0, 0, 0), "head": (0, 0, 0), "root": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0,
                    "rootR": (0, 0, 0)}, 'io'),
    ]
    return _finish(S, "Hit", keys, [(0.0, "HitReact")], None,
                   ("Heavy flinch: barely staggers." if heavy else "Stagger: snaps back from the blow and recovers.") + " Play at Action2 priority over the current clip.")


def death(S, style="back"):
    ts = ts_of(S)
    if S.floating or style == "dissolve":
        L = 2.2 * ts
        keys = [
            (0, {"body": (0, 0, 0), "spine": (0, 0, 0), "head": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "bodyR": (0, 0, 0)}),
            (0.25 * ts, {"spine": (18, 0, 0), "head": (25, 0, 0), "armR": S.AR(40, 0, 70), "armL": S.AL(40, 0, 70), "elbR": S.ER(20), "elbL": S.EL(20)}, 'out'),
            (0.7 * ts, {"spine": (-30, 0, 8), "head": (-25, 0, 10), "armR": S.AR(-5, 0, 10), "armL": S.AL(-5, 0, 10), "elbR": S.ER(30), "elbL": S.EL(30),
                        "body": (0, -0.2, 0)}, 'io'),
            (L, {"body": (0, -2.2, 0), "bodyR": (-20, 0, 6), "spine": (-50, 0, 10), "head": (-35, 0, 14)}, 'in2'),
        ]
        mk = [(0.0, "DeathStart"), (0.25 * ts, "SFX_Wail"), (0.7 * ts, "VFX_Dissolve"), (L, "DeathEnd")]
        return _finish(S, "Death", keys, mk, None,
                       "Convulses upright, then folds and sinks through the floor while dissolving (fade the mesh from VFX_Dissolve; despawn at DeathEnd).")
    if style == "crumble":
        L = 2.4 * ts
        keys = [
            (0, {"root": (0, 0, 0), "spine": (0, 0, 0), "head": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0), "legR": (0, 0, 0), "legL": (0, 0, 0),
                 "bodyR": (0, 0, 0), "plant": 1.0, "elbR": 0, "elbL": 0}),
            (0.3 * ts, {"spine": (10, 8, 0), "head": (15, 0, 0), "armR": S.AR(20, 0, 30), "armL": S.AL(10, 0, 25)}, 'out'),
            (0.9 * ts, {"root": (0, -1.2, 0.1), "spine": (-20, 0, 6), "head": (-15, 0, 0), "armR": S.AR(-5, 0, 25), "armL": S.AL(-5, 0, 20)}, 'in2'),
            (1.5 * ts, {"root": (0, -1.6, 0.1), "spine": (-55, 0, 8), "head": (-30, 0, 10), "armR": S.AR(30, 0, 30), "armL": S.AL(30, 0, 30),
                        "elbR": S.ER(20), "elbL": S.EL(20)}, 'out'),
            (L, {"root": (0, -1.65, 0.1), "spine": (-58, 0, 8)}, 'io'),
        ]
        mk = [(0.0, "DeathStart"), (0.9 * ts, "VFX_Crumble"), (1.5 * ts, "CameraShake"), (1.5 * ts, "DeathGround"), (L, "DeathEnd")]
        return _finish(S, "Death", keys, mk, None, "Seizes, then the knees go and it collapses forward into a kneeling heap of parts (crumble VFX).")
    sg = 1 if style == "back" else -1
    L = 2.0 * ts
    t_fall = 0.55 * ts
    t_ground = t_fall + 0.6 * ts
    keys = [
        (0, {"bodyR": (0, 0, 0), "body": (0, 0, 0), "plant": 1.0, "root": (0, 0, 0), "spine": (0, 0, 0), "head": (0, 0, 0), "armR": (0, 0, 0),
             "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "legR": (0, 0, 0), "legL": (0, 0, 0)}),
        (0.18 * ts, {"spine": (18 * sg, 10, 0), "head": (25 * sg, 0, 0), "armR": S.AR(30, 0, 40), "armL": S.AL(20, 0, 35), "root": (0, -0.1, 0.1 * sg),
                     "elbR": S.ER(30), "elbL": S.EL(30)}, 'out'),
        (t_fall, {"bodyR": (0, 0, 0), "body": (0, 0, 0), "root": (0, -0.9, 0.15 * sg), "spine": (-10 * sg, 4, 0), "head": (-10 * sg, 0, 0), "plant": 1.0, "legR": (0, 0, 0.2), "legL": (0, 0, -0.1),
                  "armR": S.AR(10, 0, 20), "armL": S.AL(5, 0, 15)}, 'io'),
        (t_fall + 0.04, {"plant": 0.0}, 'lin'),
        (t_ground, {"bodyR": (78 * sg, 6, 0), "body": (0, 0.3, 0), "root": (0, -0.6, 0), "spine": (8 * sg, 0, 0), "head": (10 * sg, 0, 8),
                    "armR": S.AR(60, 0, 70), "armL": S.AL(50, 0, 60), "legR": (0, 0.3, 0.6), "legL": (0, 0.1, 0.3), "plant": 0.0}, 'in'),
        (t_ground + 0.15 * ts, {"bodyR": (84 * sg, 6, 0), "body": (0, 0.36, 0), "head": (16 * sg, 0, 18)}, 'out'),
        (L, {"bodyR": (86 * sg, 6, 0), "body": (0, 0.34, 0), "head": (14 * sg, 0, 22), "armR": S.AR(70, 0, 80), "armL": S.AL(60, 0, 75)}, 'io'),
    ]
    mk = [(0.0, "DeathStart"), (t_ground, "DeathGround"), (L, "DeathEnd")]
    if S.rig.height > 12:
        mk.append((t_ground, "CameraShake"))
    return _finish(S, "Death", keys, mk, None,
                   f"Reels from the blow, knees buckle, then topples {'backwards' if sg > 0 else 'forwards'} and lies still "
                   "(ash/ink burst at DeathGround).")


# ------------------------------------------------------------------------------- NPC / mission acts
def talk(S):
    ts = ts_of(S)
    T = 4.0 * ts

    def extra(t):
        p = 2 * math.pi * t / T
        g1 = window(t, 0.3 * T / 4, 0.6 * T / 4, 1.4 * T / 4, 1.8 * T / 4)
        g2 = window(t, 2.0 * T / 4, 2.4 * T / 4, 3.1 * T / 4, 3.5 * T / 4)
        d = breathe(t, T / 2)
        d = merge(d, {"armR": vscale(S.AR(55, 10, 25), g1), "elbR": S.ER(70) * g1 if S.arm.get("R") else 0,
                      "armL": vscale(S.AL(45, 10, 30), g2), "elbL": S.EL(80) * g2 if S.arm.get("L") else 0,
                      "handR": (0, 25 * g1 * math.sin(t * 6), 0), "handL": (0, -25 * g2 * math.sin(t * 5), 0),
                      "head": (5 * math.sin(p * 4), 9 * math.sin(p + 0.4), 5 * math.sin(p * 2)),
                      "spine": (2 * math.sin(p * 2), 5 * math.sin(p), 0), "root": (0.04 * math.sin(p), 0, 0)})
        return d
    return A("Talk", T, make_fn(S, Keys([(0, {})]), extra), loop=True, markers=[(0.0, "TalkLoop")],
             notes="Conversation loop: alternating right/left hand gestures, nods and small weight shifts.", priority="Action")


def work_loop(S, kind):
    """NPC work loops."""
    ts = ts_of(S)
    if kind == "hammer":
        T = 1.25 * ts
        K = Keys([
            (0, {"armR": S.AR(30, 0, 10), "elbR": S.ER(70), "spine": (-12, -6, 0), "armL": S.AL(40, 10, 0), "elbL": S.EL(70), "root": (0, -0.15, 0), "head": (-15, 0, 0)}),
            (0.45 * T, {"armR": S.AR(150, 0, 18), "elbR": S.ER(85), "spine": (4, -12, 0), "root": (0, -0.08, 0.05), "head": (-12, 0, 0)}, 'in2'),
            (0.62 * T, {"armR": S.AR(30, 0, 10), "elbR": S.ER(65), "spine": (-14, -4, 0), "root": (0, -0.18, 0), "head": (-16, 0, 0)}, 'out'),
            (T, {"armR": S.AR(30, 0, 10), "elbR": S.ER(70), "spine": (-12, -6, 0), "root": (0, -0.15, 0), "head": (-15, 0, 0)}, 'io'),
        ])
        return A("Work", T, make_fn(S, K), loop=True, markers=[(0.62 * T, "SFX_Anvil"), (0.62 * T, "VFX_Sparks")],
                 notes="Forge loop: raises the hammer and strikes the anvil (anvil top ~waist height, in front of the right hand), "
                       "left hand steadies the work with tongs.", priority="Action")
    if kind == "stir":
        T = 2.4 * ts

        def extra(t):
            p = 2 * math.pi * t / T
            return {"armR": S.AR(45 + 12 * math.sin(p), 18 * math.cos(p), 18), "elbR": S.ER(75 + 12 * math.sin(p + 0.8)),
                    "armL": S.AL(35, 0, 8), "elbL": S.EL(85), "handL": (0, 0, 10), "spine": (-10 + 2 * math.sin(p), 5 * math.cos(p), 0),
                    "head": (-14, 4 * math.sin(p), 0), "root": (0.03 * math.sin(p), -0.06, 0)}
        return A("Work", T, make_fn(S, Keys([(0, {})]), extra), loop=True, markers=[(0.0, "SFX_Bubble")],
                 notes="Cooking loop: circular ladle stir over the pot (right hand), left hand holds the pot handle, leaning over the steam.", priority="Action")
    if kind == "lamp":
        T = 3.2 * ts
        K = Keys([
            (0, {"armR": (0, 0, 0), "elbR": 0, "head": (0, 0, 0), "spine": (0, 0, 0)}),
            (0.35 * T, {"armR": S.AR(160, 0, 15), "elbR": S.ER(15), "head": (30, 0, 0), "spine": (8, 0, 0)}, 'io'),
            (0.55 * T, {"armR": S.AR(165, 8, 15), "elbR": S.ER(20), "head": (32, 0, 0), "handR": (0, 30, 0)}, 'io'),
            (0.7 * T, {"armR": S.AR(160, 0, 15), "elbR": S.ER(15), "handR": (0, 0, 0)}, 'io'),
            (T, {"armR": (0, 0, 0), "elbR": 0, "head": (0, 0, 0), "spine": (0, 0, 0)}, 'io'),
        ])
        return A("Work", T, make_fn(S, K), loop=True, markers=[(0.55 * T, "VFX_LampLit")],
                 notes="Lamplighter loop: reaches the lighting pole up to a lamp, twists the wick alight, lowers it.", priority="Action")
    if kind == "appraise":
        T = 4.0 * ts

        def extra(t):
            p = 2 * math.pi * t / T
            return {"armR": S.AR(55, 15, 5), "elbR": S.ER(100), "armL": S.AL(50, 10, 5), "elbL": S.EL(95),
                    "handR": (20 * math.sin(p * 2), 40 * math.sin(p), 0), "head": (-18 + 4 * math.sin(p * 2), 10 * math.sin(p), 8 * math.sin(p * 0.5)),
                    "spine": (-6, 0, 0)}
        return A("Work", T, make_fn(S, Keys([(0, {})]), extra), loop=True,
                 notes="Shopkeeper loop: turns a trinket over in both hands, peering at it closely.", priority="Action")
    if kind == "write":
        T = 3.0 * ts

        def extra(t):
            p = 2 * math.pi * t / T
            return {"armR": S.AR(45, 10, 5), "elbR": S.ER(95), "handR": (8 * math.sin(p * 6), 10 * math.sin(p * 3), 0),
                    "armL": S.AL(40, 10, 5), "elbL": S.EL(90), "head": (-22, 3 * math.sin(p), 0), "spine": (-8, 0, 0)}
        return A("Work", T, make_fn(S, Keys([(0, {})]), extra), loop=True,
                 notes="Archivist loop: writes in the ledger held in the left arm.", priority="Action")
    raise ValueError(kind)


def act(S, kind):
    """Mission figure 'Act' clips."""
    ts = ts_of(S)
    if kind == "reach":
        T = 3.0 * ts
        K = Keys([(0, {"armR": (0, 0, 0), "elbR": 0, "spine": (0, 0, 0), "head": (0, 0, 0)}),
                  (0.4 * T, {"armR": S.AR(80, 0, 10), "elbR": S.ER(15), "spine": (-8, 0, 0), "head": (-4, 0, 0)}, 'io'),
                  (0.75 * T, {"armR": S.AR(84, 0, 10), "elbR": S.ER(12), "handR": (10, 0, 0)}, 'io'),
                  (T, {"armR": (0, 0, 0), "elbR": 0, "spine": (0, 0, 0), "head": (0, 0, 0), "handR": (0, 0, 0)}, 'io')])
        return A("Act", T, make_fn(S, K), loop=True, notes="Reaches out a hand, palm up, and holds it there gently (loop).")
    if kind == "pipe":
        T = 2.0 * ts

        def extra(t):
            p = 2 * math.pi * t / T
            return {"armR": S.AR(60, 20, 10), "elbR": S.ER(115), "armL": S.AL(55, 25, 10), "elbL": S.EL(120),
                    "handR": (0, 0, 10 * math.sin(p * 4)), "handL": (0, 0, -10 * math.sin(p * 4 + 1)),
                    "head": (-6 + 4 * math.sin(p), 6 * math.sin(p * 0.5), 6 * math.sin(p)), "spine": (2 * math.sin(p), 4 * math.sin(p * 0.5), 0)}
        return A("Act", T, make_fn(S, Keys([(0, {})]), extra), loop=True, markers=[(0.0, "SFX_Tune")],
                 notes="Plays the pipe: both hands at the mouth, fingers working, swaying to the tune.")
    if kind == "pole":
        T = 3.0 * ts
        K = Keys([(0, {"armR": S.AR(100, 0, 10), "elbR": S.ER(80), "armL": S.AL(90, 0, 10), "elbL": S.EL(90), "spine": (-5, 0, 0), "root": (0, 0, 0)}),
                  (0.5 * T, {"armR": S.AR(10, 0, 15), "elbR": S.ER(20), "armL": S.AL(30, 0, 15), "elbL": S.EL(40), "spine": (-25, 0, 0), "root": (0, -0.2, -0.2)}, 'io'),
                  (T, {"armR": S.AR(100, 0, 10), "elbR": S.ER(80), "armL": S.AL(90, 0, 10), "elbL": S.EL(90), "spine": (-5, 0, 0), "root": (0, 0, 0)}, 'io')])
        return A("Act", T, make_fn(S, K), loop=True, markers=[(0.5 * T, "SFX_PolePush")],
                 notes="Ferryman loop: plants the pole high and pushes it down and back, leaning into each stroke.")
    if kind == "wake":
        T = 3.5 * ts
        K = Keys([(0, {"head": (-25, 0, 10), "spine": (-12, 0, 0), "armR": (0, 0, 0), "elbR": 0}),
                  (1.0 * ts, {"head": (-25, 0, 10)}, 'io'),
                  (1.6 * ts, {"head": (10, 0, 0), "spine": (6, 0, 0), "armR": S.AR(60, 0, 20), "elbR": S.ER(60)}, 'out'),
                  (2.6 * ts, {"head": (5, 10, 0), "armR": S.AR(70, 10, 25), "elbR": S.ER(50)}, 'io'),
                  (T, {"head": (0, 0, 0), "spine": (0, 0, 0), "armR": S.AR(60, 0, 20), "elbR": S.ER(60)}, 'io')])
        return A("Act", T, make_fn(S, K), markers=[(1.6 * ts, "SFX_Wake")],
                 notes="Wakes on the throne: head lifts from the chest, gestures with the right hand to demand a story.")
    if kind == "kneel":
        T = 2.4 * ts
        K = Keys([(0, {"root": (0, 0, 0), "legR": (0, 0, 0), "spine": (0, 0, 0), "head": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0)}),
                  (1.2 * ts, {"root": (0, -1.1, 0.2), "legR": (0, 0, -0.9), "spine": (-15, 0, 0), "head": (-20, 0, 0), "armR": S.AR(20, 0, 5),
                              "armL": S.AL(20, 0, 5)}, 'io'),
                  (T, {"root": (0, -1.1, 0.2), "legR": (0, 0, -0.9)}, 'io')])
        return A("Act", T, make_fn(S, K), notes="Kneels and bows the head.")
    if kind == "climb":
        T = 2.6 * ts

        def extra(t):
            p = 2 * math.pi * t / T
            return {"armR": (25 * math.sin(p), 0, 0), "armL": (-25 * math.sin(p), 0, 0), "elbR": 20 + 20 * math.sin(p + 1),
                    "elbL": 20 - 20 * math.sin(p + 1), "legR": (0, 0.6 * max(0, math.sin(p)), 0.3 * math.sin(p)),
                    "legL": (0, 0.6 * max(0, -math.sin(p)), -0.3 * math.sin(p)), "root": (0, 0.15 * math.sin(2 * p), 0),
                    "spine": (3 * math.sin(2 * p), 4 * math.sin(p), 0), "head": (6, 0, 0)}
        return A("Act", T, make_fn(S, Keys([(0, {})]), extra), loop=True, markers=[(0.25 * T, "SFX_Grip"), (0.75 * T, "SFX_Grip")],
                 notes="Climbing loop in the rig's climbing pose: alternating hand-over-hand pulls and foot pushes.")
    raise ValueError(kind)
