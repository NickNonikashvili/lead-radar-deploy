"""Serpents / worms / leviathans: Spine1..N (+Neck*) -> Head/Jaw, or Body-rooted (Body -> Neck* -> Head, Body -> Tail*).

Per bone we rotate about axes derived from its own rest direction d (head->tail), so coiled rest poses work:
  yaw  : about world-up (lateral slither)        lift : about (d x up) = raise the bone's tip (rear up);
                                                        vertical bones (necks) lean back for +lift
Channels: wave (deg), wfreq (Hz), wl (wavelengths along the body), liftF/liftM/liftT (deg, front/mid/tail third),
          curl (deg yaw on every segment, tightens a coil), headR, jaw, mand (mandible open deg), body (Root r,u,f in
          rig-scaled studs), bodyR, hover (vertical bob, studs*s)
"""
import math
from mathutils import Vector
from acore import Keys, merge, eul, fwd, I3, ZERO, clamp, smooth, window, rot_axis, vadd, vscale
from gen_humanoid import A

UP = Vector((0, 1, 0))


class SerpentSolver:
    def __init__(self, rig, prof):
        self.rig = r = rig
        self.prof = prof
        spines = sorted([n for n in r.names if n.startswith("Spine") and n[5:].isdigit()], key=lambda n: int(n[5:]))
        necks = sorted([n for n in r.names if n.startswith("Neck")], key=lambda n: n)
        tails = sorted([n for n in r.names if n.startswith("Tail")], key=lambda n: n)
        self.head = "Head" if "Head" in r.h else None
        self.jaw = "Jaw" if "Jaw" in r.h else None
        self.mands = [n for n in r.names if n.startswith("Mandible")]
        self.items = []     # (bone, u 0=tail..1=head, axis_lift, sign)
        if spines:
            front = spines + necks
            n = len(front)
            for i, b in enumerate(front):
                self.items.append((b, (i + 0.5) / n, 1.0))
        else:
            body = "Body" if "Body" in r.h else None
            front = ([body] if body else []) + necks
            for i, b in enumerate(front):
                self.items.append((b, 0.5 + 0.5 * (i + 0.5) / max(1, len(front)), 1.0))
            for i, b in enumerate(tails):
                self.items.append((b, 0.45 - 0.45 * (i + 0.5) / max(1, len(tails)), -1.0))
        self.axes = {}
        for b, u, sg in self.items:
            d = r.ydir[b]
            if abs(d.dot(UP)) > 0.8:
                ax = Vector((1, 0, 0)) * (1 if d.y > 0 else -1)
            else:
                ax = d.cross(UP).normalized()
            self.axes[b] = ax
        self.s = max(0.5, r.height / 5.0)
        self.flying = prof.get("flying", False)
        # ring-posed serpents (coiled round an arena / biting their own tail): only the neck end may rear,
        # and coil 'curl' is damped, otherwise the closed ring folds over itself
        self.ring = prof.get("ring", False)

    def pose(self, c, t=0.0):
        r, g = self.rig, c.get
        P = {}
        P["Root"] = (eul(g("bodyR")), (fwd(g("body", (0, 0, 0))) + Vector((0, g("hover", 0.0), 0))) * self.s)
        A_w, f, wl = g("wave", 0.0), g("wfreq", 0.5), g("wl", 1.0)
        lf, lm, lt, curl = g("liftF", 0.0), g("liftM", 0.0), g("liftT", 0.0), g("curl", 0.0)
        acc_yaw = 0.0
        for b, u, sg in self.items:
            ph = 2 * math.pi * (f * t - wl * u)
            yaw = sg * (A_w * (0.55 + 0.45 * u) * math.sin(ph)) * (0.4 if self.ring else 1.0) + curl * (0.3 if self.ring else 1.0)
            if self.ring:
                wf = smooth((u - 0.74) / 0.2)
                wm = wt = 0.0
            else:
                wf = smooth((u - 0.62) / 0.3)
                wm = max(0.0, 1 - abs(u - 0.5) / 0.25)
                wt = smooth((0.38 - u) / 0.3)
            lift = sg * (lf * wf + lm * wm + lt * wt)
            R = rot_axis(UP, yaw) @ rot_axis(self.axes[b], lift)
            P[b] = (R, ZERO)
            if sg > 0:
                acc_yaw += yaw
        if self.head:
            hr = g("headR", (0, 0, 0))
            P[self.head] = (eul((hr[0], hr[1] - 0.6 * (acc_yaw - curl * len(self.items)) * g("stab", 1.0) * 0.0, hr[2])), ZERO)
        if self.jaw:
            P[self.jaw] = (eul((-g("jaw", 0.0), 0, 0)), ZERO)
        for i, m in enumerate(self.mands):
            ang = g("mand", 0.0)
            P[m] = (eul((-ang * math.cos(i * 2.094), 0, ang * math.sin(i * 2.094))), ZERO)
        return P


def sts(S):
    return clamp((S.rig.height / 6.0) ** 0.3, 0.8, 2.2) * S.prof.get("tmul", 1.0)


def mk(S, K, extra=None):
    def fn(t):
        c = K(t)
        if extra:
            c = merge(c, extra(t))
        return S.pose(c, t)
    return fn


def fin(S, name, keys, mkr, tele, notes, extra=None):
    K = Keys(keys)
    return A(name, K.end, mk(S, K, extra), markers=mkr, telegraph=tele, notes=notes)


TELE = {"light": 0.35, "medium": 0.45, "heavy": 0.62, "boss": 0.85, "boss2": 1.05, "special": 1.5}


def tim(S, power):
    ts = sts(S)
    return ts, TELE[power] * (0.75 + 0.25 * ts), 0.14 * (0.7 + 0.3 * ts)


def idle(S):
    ts = sts(S)
    T = 4.0 * ts

    def extra(t):
        p = 2 * math.pi * t / T
        d = {"wave": 4.0, "wfreq": 1.0 / T, "wl": 1.0, "liftF": 3 * math.sin(p), "headR": (3 * math.sin(2 * p), 8 * math.sin(p + 0.5), 0),
             "jaw": 4 * max(0, math.sin(p * 3)) ** 8 * 3, "mand": 6 + 6 * math.sin(p * 2)}
        if S.flying:
            d["hover"] = 0.25 * math.sin(p)
            d["bodyR"] = (2 * math.sin(p + 1), 0, 3 * math.sin(p))
        return d
    return A("Idle", T, mk(S, Keys([(0, {})]), extra), loop=True, priority="Idle",
             notes="Idle: slow breathing undulation along the body, head sways, tongue/jaw flicks" + (", hovering bob." if S.flying else "."))


def move(S):
    ts = sts(S)
    T = 1.6 * ts

    def extra(t):
        p = 2 * math.pi * t / T
        d = {"wave": 14.0, "wfreq": 1.0 / T, "wl": 1.0, "liftF": 4.0, "headR": (0, 0, 0), "mand": 8}
        if S.flying:
            d["hover"] = 0.35 * math.sin(p)
            d["liftM"] = 6 * math.sin(p + 1.0)
            d["bodyR"] = (-4, 0, 4 * math.sin(p))
        return d
    return A("Move", T, mk(S, Keys([(0, {})]), extra), loop=True, markers=[(0.0, "SFX_Slither")], priority="Movement",
             notes=("Swim through the air: " if S.flying else "Slither: ") + "lateral S-wave travelling head-to-tail, head held steady.")


def atk_strike(S, name, power):
    ts, ta, st = tim(S, power)
    th = ta + st
    keys = [(0, {"liftF": 0.0, "headR": (0, 0, 0), "jaw": 0.0, "curl": 0.0, "mand": 0.0, "body": (0, 0, 0)}),
            (ta, {"liftF": 22.0, "headR": (14, 0, 0), "jaw": 18.0, "curl": 3.0, "mand": 20.0, "body": (0, 0, -0.2)}, 'snap'),
            (th, {"liftF": -14.0, "headR": (-14, 0, 0), "jaw": 45.0, "curl": -2.0, "mand": 40.0, "body": (0, 0, 0.5)}, 'out'),
            (th + 0.07 * ts, {"jaw": 0.0, "mand": 0.0}, 'snap'),
            (th + 0.9 * ts, {"liftF": 0.0, "headR": (0, 0, 0), "jaw": 0.0, "curl": 0.0, "mand": 0.0, "body": (0, 0, 0)}, 'io')]

    def extra(t):
        return {"wave": 3.0, "wfreq": 0.6, "wl": 1.0}
    mkr = [(0.0, "TelegraphStart"), (th - 0.05, "HitStart"), (th + 0.08 * ts, "HitEnd")]
    return fin(S, name, keys, mkr, (0.0, ta),
               f"Strike: rears the front third into an S-coil and opens the jaws ({ta:.2f}s telegraph), then lunges forward and snaps.", extra)


def atk_slam(S, name, power):
    ts, ta, st = tim(S, power)
    hold = 0.3 * ts
    tb = ta + hold
    th = tb + st * 1.4
    keys = [(0, {"liftF": 0.0, "liftM": 0.0, "headR": (0, 0, 0), "jaw": 0.0, "hover": 0.0}),
            (ta, {"liftF": 30.0, "liftM": 16.0, "headR": (10, 0, 0), "jaw": 30.0}, 'hold'),
            (tb, {"liftF": 33.0, "liftM": 18.0}, 'in2'),
            (th, {"liftF": -16.0, "liftM": -8.0, "headR": (-12, 0, 0), "jaw": 10.0}, 'out'),
            (th + 0.3 * ts, {"liftF": -14.0}, 'io'),
            (th + 1.2 * ts, {"liftF": 0.0, "liftM": 0.0, "headR": (0, 0, 0), "jaw": 0.0}, 'io')]
    mkr = [(0.0, "TelegraphStart"), (th - 0.06, "HitStart"), (th, "VFX_Shockwave"), (th, "CameraShake"), (th + 0.15 * ts, "HitEnd")]
    return fin(S, name, keys, mkr, (0.0, tb),
               f"Body slam: rears the front half high and hangs there ({tb:.2f}s telegraph), then crashes it down across the arena (line + shockwave).")


def atk_tailwhip(S, name, power):
    ts, ta, st = tim(S, power)
    th = ta + st * 1.6
    keys = [(0, {"liftT": 0.0, "curl": 0.0, "headR": (0, 0, 0)}),
            (ta, {"liftT": 25.0, "curl": 6.0, "headR": (0, 20, 0)}, 'snap'),
            (th, {"liftT": -8.0, "curl": -8.0, "headR": (0, -10, 0)}, 'out'),
            (th + 1.0 * ts, {"liftT": 0.0, "curl": 0.0, "headR": (0, 0, 0)}, 'io')]

    def extra(t):
        k = window(t, ta * 0.5, ta, th, th + 0.4)
        return {"wave": 18.0 * k, "wfreq": 1.2, "wl": 0.6}
    mkr = [(0.0, "TelegraphStart"), (ta + st * 0.5, "HitStart"), (th + 0.05, "HitEnd")]
    return fin(S, name, keys, mkr, (0.0, ta), f"Tail whip: lifts and cocks the tail ({ta:.2f}s telegraph), then lashes it across in a travelling wave.", extra)


def atk_spit(S, name, power):
    ts, ta, st = tim(S, power)
    keys = [(0, {"liftF": 0.0, "headR": (0, 0, 0), "jaw": 0.0}),
            (ta, {"liftF": 18.0, "headR": (18, 0, 0), "jaw": 10.0}, 'snap'),
            (ta + st, {"liftF": 6.0, "headR": (-10, 0, 0), "jaw": 40.0}, 'out'),
            (ta + st + 0.3 * ts, {"jaw": 30.0}, 'io'),
            (ta + st + 1.0 * ts, {"liftF": 0.0, "headR": (0, 0, 0), "jaw": 0.0}, 'io')]
    mkr = [(0.0, "TelegraphStart"), (ta + st, "Release")]
    return fin(S, name, keys, mkr, (0.0, ta), f"Spit: rears and draws the head back ({ta:.2f}s telegraph), then jerks forward with the jaws wide: projectile on Release.")


def sp_swallow(S, name, title):
    ts, ta, st = tim(S, "special")
    hold = 0.9 * ts
    keys = [(0, {"liftF": 0.0, "liftM": 0.0, "headR": (0, 0, 0), "jaw": 0.0, "hover": 0.0}),
            (ta, {"liftF": 38.0, "liftM": 22.0, "headR": (20, 0, 0), "jaw": 55.0, "hover": 0.4}, 'io'),
            (ta + hold, {"liftF": 40.0, "liftM": 24.0, "jaw": 60.0}, 'in2'),
            (ta + hold + st * 1.5, {"liftF": -20.0, "liftM": -6.0, "headR": (-25, 0, 0), "jaw": 60.0, "hover": 0.0}, 'out'),
            (ta + hold + st * 1.5 + 0.12, {"jaw": 0.0}, 'snap'),
            (ta + hold + st * 1.5 + 1.4 * ts, {"liftF": 0.0, "liftM": 0.0, "headR": (0, 0, 0), "jaw": 0.0}, 'io')]
    th = ta + hold + st * 1.5
    mkr = [(0.0, "TelegraphStart"), (ta, "VFX_Shadow"), (th - 0.08, "HitStart"), (th + 0.12, "HitEnd"), (th, "CameraShake")]
    return fin(S, name, keys, mkr, (0.0, ta + hold),
               f"{title}: rises tall over the target, jaws gaping, casting its shadow ({ta + hold:.2f}s telegraph), then plunges down mouth-first and snaps shut.")


def sp_constrict(S, name, title):
    ts, ta, st = tim(S, "special")
    hold = 1.6 * ts
    keys = [(0, {"curl": 0.0, "liftF": 0.0, "liftM": 0.0, "headR": (0, 0, 0), "jaw": 0.0}),
            (ta, {"curl": -6.0, "liftF": 20.0, "liftM": 10.0, "headR": (10, 0, 0), "jaw": 20.0}, 'io'),
            (ta + st, {"curl": 9.0, "liftF": 8.0, "liftM": 4.0, "headR": (-10, 0, 0), "jaw": 35.0}, 'out'),
            (ta + st + hold, {"curl": 10.0}, 'io'),
            (ta + st + hold + 1.2 * ts, {"curl": 0.0, "liftF": 0.0, "liftM": 0.0, "headR": (0, 0, 0), "jaw": 0.0}, 'io')]

    def extra(t):
        k = window(t, ta + st, ta + st + 0.2, ta + st + hold, ta + st + hold + 0.3)
        return {"wave": 2.0 * k, "wfreq": 3.0, "wl": 2.0}
    mkr = [(0.0, "TelegraphStart"), (ta + st, "HitStart"), (ta + st + hold, "HitEnd"), (ta + st, "CameraShake")]
    return fin(S, name, keys, mkr, (0.0, ta),
               f"{title}: loosens its coils and lifts its head ({ta:.2f}s telegraph), then cinches every coil tight and holds, crushing what is inside the ring.", extra)


def sp_triple(S, name, title):
    ts, ta, st = tim(S, "special")
    keys = [(0, {"liftF": 0.0, "headR": (0, 0, 0), "jaw": 0.0, "body": (0, 0, 0)}),
            (ta, {"liftF": 30.0, "headR": (16, 0, 0), "jaw": 25.0, "body": (0, 0, -0.2)}, 'io')]
    mkr = [(0.0, "TelegraphStart")]
    t = ta
    for i, yaw in enumerate((-18, 18, 0)):
        keys.append((t + st, {"liftF": -10.0, "headR": (-12, yaw, 0), "jaw": 45.0, "body": (0, 0, 0.4)}, 'out'))
        keys.append((t + st + 0.06, {"jaw": 0.0}, 'snap'))
        mkr += [(t + st - 0.04, f"HitStart{i + 1}"), (t + st + 0.08, f"HitEnd{i + 1}")]
        keys.append((t + st + 0.35 * ts, {"liftF": 24.0, "headR": (12, 0, 0), "jaw": 25.0, "body": (0, 0, -0.1)}, 'io'))
        t = t + st + 0.35 * ts
    keys.append((t + 0.9 * ts, {"liftF": 0.0, "headR": (0, 0, 0), "jaw": 0.0, "body": (0, 0, 0)}, 'io'))
    return fin(S, name, keys, mkr, (0.0, ta), f"{title}: rears ({ta:.2f}s telegraph) and strikes three times, left, right, centre.")


def roar(S):
    ts = sts(S)
    t1, t2, t3 = 0.7 * ts, 1.05 * ts, 2.6 * ts
    keys = [(0, {"liftF": 0.0, "liftM": 0.0, "headR": (0, 0, 0), "jaw": 0.0, "mand": 0.0}),
            (t1, {"liftF": -6.0, "headR": (-10, 0, 0)}, 'io'),
            (t2, {"liftF": 32.0, "liftM": 14.0, "headR": (18, 0, 0), "jaw": 50.0, "mand": 45.0}, 'out'),
            (t3, {"liftF": 34.0, "jaw": 46.0}, 'io'),
            (t3 + 1.0 * ts, {"liftF": 0.0, "liftM": 0.0, "headR": (0, 0, 0), "jaw": 0.0, "mand": 0.0}, 'io')]

    def extra(t):
        k = window(t, t2, t2 + 0.1, t3, t3 + 0.2)
        return {"headR": (2 * k * math.sin(t * 40), 3 * k * math.sin(t * 29), 0), "wave": 3 * k, "wfreq": 4.0, "wl": 2.0}
    return fin(S, "Roar", keys, [(0.0, "IntroStart"), (t2, "SFX_Roar"), (t2, "CameraShake"), (t3 + 1.0 * ts, "IntroEnd")], None,
               "Intro: coils low, then rears tall with jaws wide and screams, body shivering.", extra)


def hit(S):
    ts = sts(S)
    keys = [(0, {"liftF": 0.0, "headR": (0, 0, 0), "curl": 0.0, "jaw": 0.0}),
            (0.08 * ts, {"liftF": 8.0, "headR": (14, -16, 8), "curl": 4.0, "jaw": 25.0}, 'out'),
            (0.55 * ts, {"liftF": 0.0, "headR": (0, 0, 0), "curl": 0.0, "jaw": 0.0}, 'io')]
    return fin(S, "Hit", keys, [(0.0, "HitReact")], None, "Recoils: the body kinks away, head snaps back.")


def death(S):
    ts = sts(S)
    L = 2.6 * ts
    keys = [(0, {"liftF": 0.0, "liftM": 0.0, "liftT": 0.0, "headR": (0, 0, 0), "jaw": 0.0, "body": (0, 0, 0), "bodyR": (0, 0, 0), "hover": 0.0}),
            (0.35 * ts, {"liftF": 26.0, "headR": (20, 10, 0), "jaw": 50.0}, 'out'),
            (1.4 * ts, {"liftF": -18.0, "liftM": -6.0, "headR": (-20, 0, 25), "jaw": 30.0, "hover": -1.0 if S.flying else 0.0,
                        "bodyR": (0, 0, 25 if S.flying else 0)}, 'in2'),
            (L, {"liftF": -20.0, "liftM": -8.0, "liftT": -4.0, "headR": (-22, 0, 30), "jaw": 25.0, "hover": -1.6 if S.flying else 0.0,
                 "bodyR": (0, 0, 35 if S.flying else 0)}, 'out')]

    def extra(t):
        k = window(t, 0.3 * ts, 0.5 * ts, 1.0 * ts, 1.6 * ts)
        return {"wave": 10 * k, "wfreq": 3.0, "wl": 1.5}
    mkr = [(0.0, "DeathStart"), (1.4 * ts, "DeathGround"), (L, "DeathEnd")]
    if S.rig.height > 12:
        mkr.append((1.4 * ts, "CameraShake"))
    return fin(S, "Death", keys, mkr, None, "Death: rears in a last spasm, convulses, then the coils go slack and the head drops" + (" as it falls from the air." if S.flying else "."), extra)


SPECIAL = {
    "Serpent_of_Chaos": ("swallow", "Swallow the Barque", "Rises over the Golden Barque and plunges down to swallow it (three times a night)."),
    "World_Serpent_Echo": ("constrict", "Ring of the World", "Cinches its ring tight around the arena."),
    "Giant_Asp": ("triple", "Venom Flurry", "Three lightning strikes; the poison drain ticks faster while it is reared."),
    "The_Ink_Leviathan": ("swallow", "Ink Tide", "Rears over the floor and plunges through it in a wave of ink."),
}
ATK2 = {"Serpent_of_Chaos": atk_slam, "World_Serpent_Echo": atk_slam, "Giant_Asp": atk_spit, "The_Ink_Leviathan": atk_tailwhip}


def build(rig, spec):
    if spec["name"] in ("The_Ink_Leviathan", "Serpent_of_Chaos"):
        spec = dict(spec, flying=True)
    if spec["name"] in ("Serpent_of_Chaos", "World_Serpent_Echo"):
        spec = dict(spec, ring=True)
    S = SerpentSolver(rig, spec)
    role = spec["role"]
    boss = role in ("boss", "world_boss")
    acts = [idle(S), move(S)]
    p1 = "boss" if boss else "medium"
    acts.append(atk_strike(S, "Attack1", p1))
    if boss:
        acts.append(ATK2.get(spec["name"], atk_slam)(S, "Attack2", "boss2"))
        kind, title, note = SPECIAL.get(spec["name"], ("swallow", "Special", ""))
        a = {"swallow": sp_swallow, "constrict": sp_constrict, "triple": sp_triple}[kind](S, "Special", title)
        a["notes"] = f"{title}: {note} " + a["notes"]
        a["title"] = title
        acts.append(a)
        acts.append(roar(S))
    acts.append(hit(S))
    acts.append(death(S))
    return acts
