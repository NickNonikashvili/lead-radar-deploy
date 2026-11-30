"""Flyers: simple birds (Body/Neck/Head/WingL/R/LegL/R/Tail), 3-segment wings (Glass Crow, Echo Bat, Spire Gargoyle),
the wading heron (Crane Stalker), Lantern Moth (fore/hind wings), Sky Ray (wing pairs) and the sky-whale (Star Eater).

Wing rotations use axes per side (s = +1 right wing, -1 left):
  root segment  R = rot(back, s*flap) @ rot(up, s*spread)    flap + = wingtip up, spread + = wing swings outward/forward
  outer segments R = rot(back, s*flap2) @ rot(up, -s*fold)  fold + = outer wing folds back
Channels: body (Root r,u,f in s units), bodyR, torsoR, chestR, neckR, headR, jaw, flap, flap2, spread, fold,
          legs (pitch deg, + = forward), knee, legR/legL (extra per-side pitch), armR/armL/elbR/elbL (gargoyle arms), tailR, tail
"""
import math
from mathutils import Vector
from acore import Keys, merge, eul, fwd, I3, ZERO, clamp, smooth, window, rot_axis, vadd, vscale
from gen_humanoid import A

UP = Vector((0, 1, 0))
BACK = Vector((0, 0, 1))
RIGHT = Vector((1, 0, 0))


class FlyerSolver:
    def __init__(self, rig, prof):
        self.rig = r = rig
        self.prof = prof
        nm = r.names
        self.torso = next((n for n in ("Body", "Spine", "Thorax") if n in r.h), None)
        self.chest = "Chest" if "Chest" in r.h else None
        self.necks = [n for n in ("Neck", "Neck1", "Neck2") if n in r.h]
        self.head = "Head" if "Head" in r.h else None
        self.jaw = "Jaw" if "Jaw" in r.h else None
        cx = r.h[self.torso].x if self.torso else 0.0
        self.wings = {"r": [], "l": []}      # list of chains
        self.legs = {"r": [], "l": []}
        self.arms = {"r": [], "l": []}
        wing_roots = [n for n in nm if (n.startswith("Wing") or n.startswith("Fin")) and not (r.parent[n] or "").startswith(("Wing", "Fin"))]
        for w in sorted(wing_roots):
            ch = [w]
            while True:
                kids = [k for k in r.children[ch[-1]] if k.startswith(("Wing", "Fin"))]
                if not kids:
                    break
                ch.append(kids[0])
            side = "r" if r.h[w].x > cx else "l"
            self.wings[side].append(ch)
        for n in nm:
            if n.startswith("Leg") and not (r.parent[n] or "").startswith(("Leg", "Foot")):
                ch = [n]
                while True:
                    kids = [k for k in r.children[ch[-1]] if k.startswith(("Leg", "Foot"))]
                    if not kids:
                        break
                    ch.append(kids[0])
                self.legs["r" if r.h[n].x > cx else "l"].append(ch)
            if n.startswith("Arm") and not (r.parent[n] or "").startswith("Arm"):
                ch = [n]
                while True:
                    kids = [k for k in r.children[ch[-1]] if k.startswith(("Arm", "Hand"))]
                    if not kids:
                        break
                    ch.append(kids[0])
                self.arms["r" if r.h[n].x > cx else "l"].append(ch)
        tails = [n for n in nm if n.startswith("Tail") or n.startswith("Abdomen")]
        roots = [n for n in tails if not (r.parent[n] or "").startswith(("Tail", "Abdomen"))]
        self.tails = []
        for t0 in roots:
            ch = [t0]
            while True:
                kids = [k for k in r.children[ch[-1]] if k in tails]
                if not kids:
                    break
                ch.append(kids[0])
            self.tails.append(ch)
        # folded-wing birds: wing points backwards at rest
        self.folded = False
        for ch in self.wings["r"][:1]:
            d = r.ydir[ch[0]]
            self.folded = abs(d.z) > abs(d.x) * 1.3
        self.s = max(0.4, r.height / 4.0)

    def pose(self, c, t=0.0):
        r, g = self.rig, c.get
        P = {"Root": (eul(g("bodyR")), fwd(g("body", (0, 0, 0))) * self.s)}
        if self.torso:
            P[self.torso] = (eul(g("torsoR")), ZERO)
        if self.chest:
            P[self.chest] = (eul(g("chestR")), ZERO)
        nr = g("neckR", (0, 0, 0))
        for n in self.necks:
            k = 1.0 / len(self.necks)
            P[n] = (eul(vscale(nr, k)), ZERO)
        if self.head:
            P[self.head] = (eul(g("headR")), ZERO)
        if self.jaw:
            P[self.jaw] = (eul((-g("jaw", 0.0), 0, 0)), ZERO)
        flap, flap2, spread, fold = g("flap", 0.0), g("flap2", 0.0), g("spread", 0.0), g("fold", 0.0)
        for side, s in (("r", 1), ("l", -1)):
            for ci, ch in enumerate(self.wings[side]):
                k = 1.0 if ci == 0 else 0.8
                for i, n in enumerate(ch):
                    if i == 0:
                        R = rot_axis(BACK, s * flap * k) @ rot_axis(UP, s * spread)
                    else:
                        R = rot_axis(BACK, s * flap2 * k) @ rot_axis(UP, -s * fold)
                    P[n] = (R, ZERO)
            lp = g("legs", 0.0) + g("leg" + side.upper(), 0.0)
            for ch in self.legs[side]:
                for i, n in enumerate(ch):
                    if i == 0:
                        P[n] = (eul((lp, 0, 0)), ZERO)
                    elif i == 1:
                        P[n] = (eul((-g("knee", 0.0) - g("knee" + side.upper(), 0.0), 0, 0)), ZERO)
                    elif i == 2:
                        P[n] = (eul((g("knee", 0.0) * 0.8 + g("knee" + side.upper(), 0.0) * 0.8, 0, 0)), ZERO)
                    else:
                        P[n] = (eul((g("toe", 0.0), 0, 0)), ZERO)
            for ch in self.arms[side]:
                for i, n in enumerate(ch):
                    if i == 0:
                        e = g("arm" + side.upper(), (0, 0, 0))
                        P[n] = (eul(e if s > 0 else (e[0], -e[1], -e[2])), ZERO)
                    elif i == 1:
                        P[n] = (eul((g("elb" + side.upper(), 0.0), 0, 0)), ZERO)
        amp = g("tail", 5.0)
        tr = g("tailR", (0, 0, 0))
        for ci, ch in enumerate(self.tails):
            for i, n in enumerate(ch):
                ph = 2 * math.pi * (t * 0.8 - i * 0.12)
                P[n] = (eul((tr[0] + 3 * math.sin(ph * 0.7), tr[1] + amp * math.sin(ph), tr[2])), ZERO)
        return P


def fts(F):
    return clamp((F.rig.height / 4.0) ** 0.3, 0.75, 2.4) * F.prof.get("tmul", 1.0)


def mkfn(F, K, extra=None):
    def fn(t):
        c = K(t)
        if extra:
            c = merge(c, extra(t))
        return F.pose(c, t)
    return fn


def fin(F, name, keys, mk, tele, notes, extra=None):
    K = Keys(keys)
    return A(name, K.end, mkfn(F, K, extra), markers=mk, telegraph=tele, notes=notes)


TELE = {"light": 0.35, "medium": 0.45, "heavy": 0.62, "boss": 0.85, "boss2": 1.05, "special": 1.5}


def tim(F, power):
    ts = fts(F)
    return ts, TELE[power] * (0.75 + 0.25 * ts), 0.13 * (0.7 + 0.3 * ts)


def flap_cycle(F, t, T, amp=45.0, base=10.0, spread=None, lag=0.12):
    p = 2 * math.pi * t / T
    d = {"flap": base + amp * math.sin(p), "flap2": 0.6 * amp * math.sin(p - 2 * math.pi * lag) - 6,
         "fold": 18 * max(0.0, math.cos(p)), "body": (0, 0.06 * math.sin(p + 2.0), 0)}
    if spread is None:
        spread = 85.0 if F.folded else 0.0
    d["spread"] = spread
    return d


# ------------------------------------------------------------------ birds / bats / gargoyle / wader
def idle(F, kind):
    ts = fts(F)
    T = 3.2 * ts
    if kind in ("moth",):
        T = 0.5 * ts

        def extra(t):
            p = 2 * math.pi * t / T
            q = 2 * math.pi * t / (T * 7)
            return {"flap": 10 + 40 * math.sin(p), "flap2": 10 + 34 * math.sin(p - 0.6), "body": (0.05 * math.sin(q), 0.12 * math.sin(q * 2), 0),
                    "bodyR": (3 * math.sin(q), 0, 4 * math.sin(q * 0.5)), "headR": (0, 6 * math.sin(q), 0), "tail": 3}
        return A("Idle", T * 7, mkfn(F, Keys([(0, {})]), extra), loop=True, priority="Idle",
                 notes="Hover: rapid wing beats (fore/hind slightly out of phase), lazy drift, lantern abdomen swaying.")
    if kind == "ray":
        T = 3.0 * ts

        def extra(t):
            p = 2 * math.pi * t / T
            return {"flap": 14 * math.sin(p), "flap2": 18 * math.sin(p - 1.0), "body": (0, 0.15 * math.sin(p + 1.5), 0), "bodyR": (2 * math.sin(p + 2), 0, 3 * math.sin(p * 0.5)), "tail": 8}
        return A("Idle", T, mkfn(F, Keys([(0, {})]), extra), loop=True, priority="Idle", notes="Glide hover: slow rippling wingbeats, tail streaming.")
    if kind == "whale":
        T = 6.0 * ts

        def extra(t):
            p = 2 * math.pi * t / T
            return {"torsoR": (2 * math.sin(p), 0, 2 * math.sin(p * 0.5)), "headR": (2 * math.sin(p + 1), 0, 0), "jaw": 3 + 3 * math.sin(p),
                    "flap": 10 * math.sin(p), "flap2": 8 * math.sin(p - 0.8), "body": (0, 0.2 * math.sin(p + 0.5), 0), "tail": 3,
                    "tailR": (6 * math.sin(p - 1.0), 0, 0)}
        return A("Idle", T, mkfn(F, Keys([(0, {})]), extra), loop=True, priority="Idle", notes="Drifting idle: slow breathing roll, fins paddling, tail flukes rising and falling.")
    if kind == "perched_flyer":
        T = 0.9 * ts

        def extra(t):
            d = flap_cycle(F, t, T, amp=30, base=5)
            d["body"] = (0, 0.1 * math.sin(2 * math.pi * t / T + 2), 0)
            d["legs"] = -25.0
            d["knee"] = 20.0
            return d
        return A("Idle", T, mkfn(F, Keys([(0, {})]), extra), loop=True, priority="Idle", notes="Hovering idle: steady wingbeats, legs hanging, holding position.")

    def extra(t):
        p = 2 * math.pi * t / T
        twitch = math.sin(p * 2.5) ** 21
        return {"neckR": (3 * math.sin(p), 10 * math.sin(p * 0.5) + 18 * twitch, 0), "headR": (4 * math.sin(2 * p), 14 * math.sin(p * 0.5 + 1) + 20 * twitch, 6 * math.sin(p)),
                "torsoR": (1.5 * math.sin(p), 0, 0), "flap": 3 * math.sin(p) + 6 * math.sin(p * 3) ** 31, "tail": 6, "jaw": 4 * twitch,
                "armR": (3 * math.sin(p), 0, 0), "armL": (3 * math.sin(p + 1), 0, 0)}
    return A("Idle", T, mkfn(F, Keys([(0, {})]), extra), loop=True, priority="Idle",
             notes="Perched idle: breathing, quick bird-like head turns, an occasional wing ruffle.")


def move(F, kind):
    ts = fts(F)
    if kind == "wade":
        T = 1.6 * ts

        def extra(t):
            p = 2 * math.pi * t / T
            return {"legR": 28 * math.sin(p), "legL": -28 * math.sin(p), "kneeR": 40 * max(0, math.sin(p + 1.2)), "kneeL": 40 * max(0, -math.sin(p + 1.2)),
                    "body": (0.02 * math.sin(p), 0.04 * math.cos(2 * p), 0), "torsoR": (0, 4 * math.sin(p), 2 * math.sin(p)),
                    "neckR": (8 * math.sin(2 * p), -4 * math.sin(p), 0), "headR": (-8 * math.sin(2 * p), 4 * math.sin(p), 0), "tail": 4}
        return A("Move", T, mkfn(F, Keys([(0, {})]), extra), loop=True, markers=[(0.0, "Footstep"), (T / 2, "Footstep")], priority="Movement",
                 notes="Wading stalk: long high-stepping strides, head pumping forward and back with each step.")
    if kind == "waddle":
        T = 0.8 * ts

        def extra(t):
            p = 2 * math.pi * t / T
            return {"legR": 25 * math.sin(p), "legL": -25 * math.sin(p), "body": (0.04 * math.sin(p), 0.05 * abs(math.cos(p)), 0),
                    "bodyR": (0, 6 * math.sin(p), 10 * math.sin(p)), "neckR": (8 * math.sin(2 * p), 0, 0), "headR": (-6 * math.sin(2 * p), 0, -6 * math.sin(p)),
                    "flap": 4 * math.sin(2 * p), "tail": 12}
        return A("Move", T, mkfn(F, Keys([(0, {})]), extra), loop=True, markers=[(0.0, "Footstep"), (T / 2, "Footstep")], priority="Movement",
                 notes="Waddle: side-to-side rocking walk, neck pumping.")
    if kind == "moth":
        T = 0.45 * ts

        def extra(t):
            p = 2 * math.pi * t / T
            return {"flap": 12 + 45 * math.sin(p), "flap2": 12 + 38 * math.sin(p - 0.6), "bodyR": (-12, 0, 0), "body": (0, 0.1 * math.sin(p + 2), 0), "tail": 4}
        return A("Move", T * 6, mkfn(F, Keys([(0, {})]), extra), loop=True, priority="Movement", notes="Forward flight: body tipped forward, full-amplitude beats.")
    if kind == "ray":
        T = 2.0 * ts

        def extra(t):
            p = 2 * math.pi * t / T
            return {"flap": 26 * math.sin(p), "flap2": 34 * math.sin(p - 1.1), "bodyR": (-4, 0, 5 * math.sin(p * 0.5)), "body": (0, 0.25 * math.sin(p + 1.4), 0), "tail": 12}
        return A("Move", T, mkfn(F, Keys([(0, {})]), extra), loop=True, priority="Movement", notes="Glide-flap: big rippling manta wingbeats that travel from root to tip.")
    if kind == "whale":
        T = 5.0 * ts

        def extra(t):
            p = 2 * math.pi * t / T
            return {"torsoR": (5 * math.sin(p), 0, 0), "headR": (-3 * math.sin(p), 0, 0), "tailR": (16 * math.sin(p - 1.2), 0, 0), "tail": 2,
                    "flap": 20 * math.sin(p + 0.5), "flap2": 16 * math.sin(p - 0.3), "body": (0, 0.6 * math.sin(p - 0.4), 0), "jaw": 4}
        return A("Move", T, mkfn(F, Keys([(0, {})]), extra), loop=True, priority="Movement", markers=[(0.0, "SFX_WhaleSong")],
                 notes="Sky-swim: vertical undulation through the body to the flukes, fins sculling.")
    T = (0.5 if F.rig.height < 3 else 0.75) * ts

    def extra(t):
        d = flap_cycle(F, t, T, amp=50, base=8)
        d.update({"torsoR": (-14, 0, 0), "legs": -55.0, "knee": 35.0, "neckR": (4, 0, 0), "headR": (8, 0, 0), "tail": 3, "tailR": (8, 0, 0),
                  "armR": (-30, 0, 10), "armL": (-30, 0, 10), "elbR": 40.0, "elbL": 40.0})
        return d
    return A("Move", T, mkfn(F, Keys([(0, {})]), extra), loop=True, markers=[(0.0, "SFX_Flap")], priority="Movement",
             notes="Flight loop in place: full wingbeats" + (" (wings unfold from the folded rest)" if F.folded else "") + ", body pitched forward, legs tucked.")


def atk_dive(F, name, power, talons=True):
    ts, ta, st = tim(F, power)
    th = ta + st * 1.3
    sp = 85.0 if F.folded else 0.0
    keys = [(0, {"flap": 0.0, "flap2": 0.0, "spread": 0.0, "fold": 0.0, "torsoR": (0, 0, 0), "body": (0, 0, 0), "legs": 0.0, "knee": 0.0, "neckR": (0, 0, 0), "headR": (0, 0, 0), "jaw": 0.0}),
            (ta * 0.4, {"spread": sp, "flap": -20.0, "flap2": -10.0}, 'io'),
            (ta, {"spread": sp, "flap": 70.0 if F.folded else 40.0, "flap2": 40.0 if F.folded else 15.0, "torsoR": (22, 0, 0), "body": (0, 0.6, -0.2), "legs": -20.0, "neckR": (12, 0, 0), "headR": (10, 0, 0), "jaw": 15.0}, 'snap'),
            (th, {"spread": sp * 0.6, "flap": 20.0 if F.folded else -15.0, "flap2": 10.0 if F.folded else -10.0, "fold": 40.0 if F.folded else 20.0, "torsoR": (-38, 0, 0), "body": (0, -0.1, 0.8),
                  "legs": 60.0 if talons else -40.0, "knee": -20.0 if talons else 20.0, "neckR": (-18, 0, 0), "headR": (-12, 0, 0), "jaw": 40.0}, 'out'),
            (th + 0.08 * ts, {"jaw": 0.0}, 'snap'),
            (th + 0.3 * ts, {"flap": 50.0, "torsoR": (5, 0, 0), "body": (0, 0.2, 0.5)}, 'io'),
            (th + 1.0 * ts, {"flap": 0.0, "flap2": 0.0, "spread": 0.0, "fold": 0.0, "torsoR": (0, 0, 0), "body": (0, 0, 0), "legs": 0.0, "knee": 0.0,
                             "neckR": (0, 0, 0), "headR": (0, 0, 0), "jaw": 0.0}, 'io')]
    mk = [(0.0, "TelegraphStart"), (th - 0.05, "HitStart"), (th + 0.1 * ts, "HitEnd")]
    return fin(F, name, keys, mk, (0.0, ta),
               f"Dive: rears up with wings high ({ta:.2f}s telegraph), then stoops forward {'talons first' if talons else 'beak first'} and strikes.")


def atk_peck(F, name, power):
    ts, ta, st = tim(F, power)
    th = ta + st
    keys = [(0, {"neckR": (0, 0, 0), "headR": (0, 0, 0), "torsoR": (0, 0, 0), "flap": 0.0, "spread": 0.0, "jaw": 0.0}),
            (ta, {"neckR": (30, 0, 0), "headR": (15, 0, 0), "torsoR": (10, 0, 0), "flap": 25.0, "spread": 40.0 if F.folded else 0.0, "jaw": 20.0}, 'snap'),
            (th, {"neckR": (-40, 0, 0), "headR": (-20, 0, 0), "torsoR": (-14, 0, 0), "flap": 10.0, "jaw": 30.0}, 'out'),
            (th + 0.06, {"jaw": 0.0}, 'snap'),
            (th + 0.7 * ts, {"neckR": (0, 0, 0), "headR": (0, 0, 0), "torsoR": (0, 0, 0), "flap": 0.0, "spread": 0.0}, 'io')]
    mk = [(0.0, "TelegraphStart"), (th - 0.04, "HitStart"), (th + 0.06, "HitEnd")]
    return fin(F, name, keys, mk, (0.0, ta), f"Peck: draws the neck back with wings half-raised ({ta:.2f}s telegraph), then jabs.")


def atk_screech(F, name, power):
    ts, ta, st = tim(F, power)
    hold = 0.8 * ts
    keys = [(0, {"flap": 0.0, "fold": 0.0, "headR": (0, 0, 0), "jaw": 0.0, "torsoR": (0, 0, 0)}),
            (ta, {"flap": 30.0, "fold": -10.0, "headR": (20, 0, 0), "jaw": 10.0, "torsoR": (10, 0, 0)}, 'snap'),
            (ta + 0.1, {"flap": -10.0, "headR": (-10, 0, 0), "jaw": 45.0, "torsoR": (-8, 0, 0)}, 'out'),
            (ta + hold, {"jaw": 42.0}, 'io'),
            (ta + hold + 0.7 * ts, {"flap": 0.0, "fold": 0.0, "headR": (0, 0, 0), "jaw": 0.0, "torsoR": (0, 0, 0)}, 'io')]

    def extra(t):
        k = window(t, ta + 0.1, ta + 0.2, ta + hold, ta + hold + 0.1)
        return {"headR": (2 * k * math.sin(t * 60), 0, 0)}
    mk = [(0.0, "TelegraphStart"), (ta + 0.1, "Release"), (ta + 0.1, "HitStart"), (ta + hold, "HitEnd")]
    return fin(F, name, keys, mk, (0.0, ta), f"Screech: flares the wings and rears the head ({ta:.2f}s telegraph), then a sonic cone ({hold:.1f}s).", extra)


def atk_stab(F, name, power):
    ts, ta, st = tim(F, power)
    th = ta + st * 0.8
    keys = [(0, {"neckR": (0, 0, 0), "headR": (0, 0, 0), "torsoR": (0, 0, 0), "jaw": 0.0, "body": (0, 0, 0)}),
            (ta, {"neckR": (35, 0, 0), "headR": (-20, 0, 0), "torsoR": (8, 0, 0), "body": (0, 0, -0.1)}, 'snap'),
            (th, {"neckR": (-50, 0, 0), "headR": (5, 0, 0), "torsoR": (-14, 0, 0), "body": (0, -0.05, 0.25), "jaw": 12.0}, 'out'),
            (th + 0.12 * ts, {"jaw": 0.0}, 'io'),
            (th + 0.8 * ts, {"neckR": (0, 0, 0), "headR": (0, 0, 0), "torsoR": (0, 0, 0), "body": (0, 0, 0)}, 'io')]
    mk = [(0.0, "TelegraphStart"), (th - 0.03, "HitStart"), (th + 0.07, "HitEnd")]
    return fin(F, name, keys, mk, (0.0, ta), f"Spear-beak stab: coils the long neck back into an S ({ta:.2f}s telegraph), then spears forward and down.")


def atk_gargoyle(F, name, power):
    ts, ta, st = tim(F, power)
    th = ta + st
    keys = [(0, {"armR": (0, 0, 0), "elbR": 0.0, "armL": (0, 0, 0), "flap": 0.0, "fold": 0.0, "torsoR": (0, 0, 0), "body": (0, 0, 0), "neckR": (0, 0, 0), "headR": (0, 0, 0), "jaw": 0.0, "knee": 0.0}),
            (ta, {"armR": (140, 0, 30), "elbR": 60.0, "armL": (40, 0, 20), "flap": 40.0, "fold": -15.0, "torsoR": (18, 0, 0), "body": (0, 0.25, -0.1),
                  "neckR": (10, 0, 0), "headR": (10, 0, 0), "jaw": 25.0, "knee": -15.0}, 'snap'),
            (th, {"armR": (20, 0, -20), "elbR": 10.0, "armL": (10, 0, 10), "flap": -10.0, "torsoR": (-25, 0, 0), "body": (0, 0, 0.35),
                  "neckR": (-12, 0, 0), "headR": (-8, 0, 0), "jaw": 35.0, "knee": 10.0}, 'out'),
            (th + 0.2 * ts, {"armR": (0, 0, -20)}, 'io'),
            (th + 0.85 * ts, {"armR": (0, 0, 0), "elbR": 0.0, "armL": (0, 0, 0), "flap": 0.0, "fold": 0.0, "torsoR": (0, 0, 0), "body": (0, 0, 0),
                              "neckR": (0, 0, 0), "headR": (0, 0, 0), "jaw": 0.0, "knee": 0.0}, 'io')]
    mk = [(0.0, "TelegraphStart"), (ta + st * 0.4, "HitStart"), (th + 0.06 * ts, "HitEnd")]
    return fin(F, name, keys, mk, (0.0, ta), f"Rises out of its crouch, wings flared and talon raised ({ta:.2f}s telegraph), then rakes down.")


def atk_dust(F, name, power):
    ts, ta, st = tim(F, power)
    th = ta + st * 1.5
    keys = [(0, {"flap": 0.0, "flap2": 0.0, "bodyR": (0, 0, 0), "body": (0, 0, 0)}),
            (ta, {"flap": 75.0, "flap2": 60.0, "bodyR": (15, 0, 0), "body": (0, 0.4, 0)}, 'snap'),
            (th, {"flap": -45.0, "flap2": -40.0, "bodyR": (-10, 0, 0), "body": (0, 0.1, 0.2)}, 'out'),
            (th + 0.3 * ts, {"flap": 10.0}, 'io'),
            (th + 1.0 * ts, {"flap": 0.0, "flap2": 0.0, "bodyR": (0, 0, 0), "body": (0, 0, 0)}, 'io')]

    def extra(t):
        k = 1.0 - window(t, 0.0, ta * 0.5, th + 0.5, th + 1.0)
        return {"flap": 30 * k * math.sin(2 * math.pi * t / 0.45)}
    mk = [(0.0, "TelegraphStart"), (ta * 0.5, "VFX_Glow"), (th, "Release"), (th, "HitStart"), (th + 0.4, "HitEnd")]
    return fin(F, name, keys, mk, (0.0, ta),
               f"Lantern dust: rises and lifts the wings high, the abdomen brightening ({ta:.2f}s telegraph), then claps them down in a burst of dust (cone, Release).", extra)


def atk_wingslap(F, name, power):
    ts, ta, st = tim(F, power)
    th = ta + st * 1.4
    keys = [(0, {"bodyR": (0, 0, 0), "flap": 0.0, "flap2": 0.0, "body": (0, 0, 0), "tailR": (0, 0, 0)}),
            (ta, {"bodyR": (8, 0, -35), "flap": 40.0, "flap2": 30.0, "body": (0.2, 0.4, 0), "tailR": (20, 0, 0)}, 'snap'),
            (th, {"bodyR": (-6, 0, 24), "flap": -25.0, "flap2": -18.0, "body": (-0.3, 0.1, 0.3), "tailR": (-20, 0, 0)}, 'out'),
            (th + 1.0 * ts, {"bodyR": (0, 0, 0), "flap": 0.0, "flap2": 0.0, "body": (0, 0, 0), "tailR": (0, 0, 0)}, 'io')]
    mk = [(0.0, "TelegraphStart"), (ta + st * 0.6, "HitStart"), (th + 0.05, "HitEnd")]
    return fin(F, name, keys, mk, (0.0, ta), f"Banking wing-slap: rolls away and lifts the wing ({ta:.2f}s telegraph), then rolls back and slaps down across the target; tail barb follows.")


# ------------------------------------------------------------------ whale (Star Eater)
def whale_bite(F, name, power):
    ts, ta, st = tim(F, power)
    th = ta + st * 1.5
    keys = [(0, {"jaw": 0.0, "headR": (0, 0, 0), "torsoR": (0, 0, 0), "body": (0, 0, 0)}),
            (ta, {"jaw": 35.0, "headR": (10, 0, 0), "torsoR": (6, 0, 0), "body": (0, 0.1, -0.1)}, 'io'),
            (th, {"jaw": 5.0, "headR": (-8, 0, 0), "torsoR": (-6, 0, 0), "body": (0, -0.05, 0.25)}, 'snap'),
            (th + 1.2 * ts, {"jaw": 0.0, "headR": (0, 0, 0), "torsoR": (0, 0, 0), "body": (0, 0, 0)}, 'io')]
    mk = [(0.0, "TelegraphStart"), (th - 0.1, "HitStart"), (th + 0.1, "HitEnd"), (th, "CameraShake")]
    return fin(F, name, keys, mk, (0.0, ta), f"Maw snap: the great jaw drops open as it noses in ({ta:.2f}s telegraph), then slams shut.")


def whale_tail(F, name, power):
    ts, ta, st = tim(F, power)
    th = ta + st * 2
    keys = [(0, {"tailR": (0, 0, 0), "torsoR": (0, 0, 0), "bodyR": (0, 0, 0)}),
            (ta, {"tailR": (40, 0, 0), "torsoR": (-8, 0, 0), "bodyR": (0, 0, 10)}, 'io'),
            (th, {"tailR": (-35, 0, 0), "torsoR": (8, 0, 0), "bodyR": (0, 0, -6)}, 'out'),
            (th + 1.4 * ts, {"tailR": (0, 0, 0), "torsoR": (0, 0, 0), "bodyR": (0, 0, 0)}, 'io')]
    mk = [(0.0, "TelegraphStart"), (th - 0.15, "HitStart"), (th + 0.1, "HitEnd"), (th, "VFX_Shockwave"), (th, "CameraShake")]
    return fin(F, name, keys, mk, (0.0, ta), f"Fluke slam: arches and raises the tail flukes high ({ta:.2f}s telegraph), then brings them crashing down.")


def whale_special(F, name):
    ts, ta, st = tim(F, "special")
    hold = 2.0 * ts
    keys = [(0, {"jaw": 0.0, "headR": (0, 0, 0), "torsoR": (0, 0, 0), "body": (0, 0, 0)}),
            (ta, {"jaw": 50.0, "headR": (14, 0, 0), "torsoR": (8, 0, 0), "body": (0, 0.3, 0)}, 'io'),
            (ta + hold, {"jaw": 52.0, "headR": (16, 0, 0)}, 'io'),
            (ta + hold + 0.25 * ts, {"jaw": 0.0, "headR": (-6, 0, 0), "torsoR": (-4, 0, 0)}, 'snap'),
            (ta + hold + 1.8 * ts, {"jaw": 0.0, "headR": (0, 0, 0), "torsoR": (0, 0, 0), "body": (0, 0, 0)}, 'io')]

    def extra(t):
        k = window(t, ta, ta + 0.3, ta + hold, ta + hold + 0.2)
        return {"torsoR": (0, 0, 1.5 * k * math.sin(t * 6)), "headR": (1.5 * k * math.sin(t * 9), 0, 0)}
    mk = [(0.0, "TelegraphStart"), (ta, "VFX_Inhale"), (ta, "HitStart"), (ta + hold, "HitEnd"), (ta + hold + 0.25 * ts, "CameraShake")]
    a = fin(F, name, keys, mk, (0.0, ta),
            f"Swallow the Sky: lifts its head and opens the maw wide ({ta:.2f}s telegraph), inhaling falling stars and players for {hold:.1f}s "
            "(pull-in between HitStart and HitEnd), then clamps shut.", extra)
    a["title"] = "Swallow the Sky"
    return a


def whale_roar(F):
    ts = fts(F)
    keys = [(0, {"jaw": 0.0, "headR": (0, 0, 0), "torsoR": (0, 0, 0), "tailR": (0, 0, 0)}),
            (1.2 * ts, {"jaw": 30.0, "headR": (12, 0, 0), "torsoR": (10, 0, 0), "tailR": (20, 0, 0)}, 'io'),
            (3.4 * ts, {"jaw": 28.0, "headR": (14, 0, 0)}, 'io'),
            (4.6 * ts, {"jaw": 0.0, "headR": (0, 0, 0), "torsoR": (0, 0, 0), "tailR": (0, 0, 0)}, 'io')]
    return fin(F, "Roar", keys, [(0.0, "IntroStart"), (1.2 * ts, "SFX_WhaleSong"), (1.2 * ts, "CameraShake"), (4.6 * ts, "IntroEnd")], None,
               "Intro: arches its whole length and sings, jaw open, flukes raised.")


# ------------------------------------------------------------------ shared hit / death
def hit(F):
    ts = fts(F)
    keys = [(0, {"torsoR": (0, 0, 0), "headR": (0, 0, 0), "flap": 0.0, "bodyR": (0, 0, 0)}),
            (0.07 * ts, {"torsoR": (10, 0, 6), "headR": (16, -12, 0), "flap": 25.0, "bodyR": (6, 0, -8)}, 'out'),
            (0.5 * ts, {"torsoR": (0, 0, 0), "headR": (0, 0, 0), "flap": 0.0, "bodyR": (0, 0, 0)}, 'io')]
    return fin(F, "Hit", keys, [(0.0, "HitReact")], None, "Jolts back, wings jerking open.")


def death(F, airborne=False):
    ts = fts(F)
    L = 2.2 * ts
    drop = -1.2 if airborne else 0.0
    keys = [(0, {"bodyR": (0, 0, 0), "body": (0, 0, 0), "flap": 0.0, "fold": 0.0, "headR": (0, 0, 0), "neckR": (0, 0, 0), "jaw": 0.0, "legs": 0.0}),
            (0.3 * ts, {"flap": 50.0, "headR": (25, 0, 0), "jaw": 30.0, "body": (0, 0.2, 0)}, 'out'),
            (1.2 * ts, {"bodyR": (-20, 0, 70), "body": (0, drop * 0.6, 0), "flap": -20.0, "fold": 30.0, "headR": (-20, 0, 20), "neckR": (-20, 0, 0), "legs": 30.0}, 'in2'),
            (L, {"bodyR": (-25, 0, 85), "body": (0, drop, 0), "flap": -30.0, "fold": 40.0, "headR": (-25, 0, 25), "jaw": 20.0}, 'out')]
    mk = [(0.0, "DeathStart"), (1.2 * ts, "DeathGround"), (L, "DeathEnd")]
    if F.rig.height > 12:
        mk.append((1.2 * ts, "CameraShake"))
    return fin(F, "Death", keys, mk, None, "Death: a last wing-flare, then it crumples onto its side, wings folding" + (" as it falls." if airborne else "."))


def whale_death(F):
    ts = fts(F)
    L = 4.0 * ts
    keys = [(0, {"bodyR": (0, 0, 0), "body": (0, 0, 0), "jaw": 0.0, "tailR": (0, 0, 0), "torsoR": (0, 0, 0)}),
            (0.6 * ts, {"jaw": 35.0, "torsoR": (12, 0, 0), "tailR": (25, 0, 0)}, 'out'),
            (L, {"bodyR": (-12, 0, 160), "body": (0, -0.8, 0), "jaw": 20.0, "tailR": (-10, 0, 0), "torsoR": (-6, 0, 0)}, 'io')]
    return fin(F, "Death", keys, [(0.0, "DeathStart"), (0.6 * ts, "SFX_WhaleSong"), (L, "DeathEnd")], None,
               "Death: a final arching cry, then it rolls slowly belly-up and sinks; the swallowed stars spill out (VFX).")


def act(F, kind):
    ts = fts(F)
    if kind == "layegg":
        keys = [(0, {"body": (0, 0, 0), "legs": 0.0, "knee": 0.0, "flap": 0.0, "spread": 0.0, "neckR": (0, 0, 0), "tailR": (0, 0, 0)}),
                (0.8 * ts, {"body": (0, -0.12, 0), "knee": 30.0, "legs": 15.0, "flap": 30.0, "spread": 45.0, "neckR": (20, 0, 0), "tailR": (30, 0, 0), "torsoR": (-10, 0, 0)}, 'io'),
                (1.6 * ts, {"body": (0, -0.14, 0), "flap": 40.0}, 'io'),
                (2.2 * ts, {"body": (0, 0.02, 0), "knee": 0.0, "legs": 0.0, "flap": 0.0, "spread": 0.0, "neckR": (-10, 0, 0), "tailR": (0, 0, 0), "torsoR": (0, 0, 0)}, 'out'),
                (3.0 * ts, {"neckR": (0, 0, 0)}, 'io')]
        return fin(F, "Act", keys, [(1.6 * ts, "EggLaid")], None, "Squats, ruffles its wings and lays a golden egg (spawn it at EggLaid).")
    if kind == "flare":
        keys = [(0, {"flap": 0.0, "spread": 0.0, "torsoR": (0, 0, 0), "neckR": (0, 0, 0), "headR": (0, 0, 0)}),
                (0.8 * ts, {"flap": 55.0, "spread": 10.0, "torsoR": (12, 0, 0), "neckR": (15, 0, 0), "headR": (10, 0, 0)}, 'io'),
                (2.4 * ts, {"flap": 58.0}, 'io'), (3.4 * ts, {"flap": 0.0, "spread": 0.0, "torsoR": (0, 0, 0), "neckR": (0, 0, 0), "headR": (0, 0, 0)}, 'io')]

        def extra(t):
            k = window(t, 0.8 * ts, 1.0 * ts, 2.4 * ts, 2.8 * ts)
            return {"flap2": 8 * k * math.sin(t * 8)}
        return fin(F, "Act", keys, [(0.8 * ts, "VFX_Flare")], None, "Spreads its burning wings wide and holds them up, feathers shimmering.", extra)
    if kind == "riddle":
        keys = [(0, {"headR": (0, 0, 0), "neckR": (0, 0, 0), "flap": 0.0}),
                (0.6 * ts, {"headR": (0, 0, 25)}, 'io'), (1.4 * ts, {"headR": (0, 0, -25)}, 'io'), (2.0 * ts, {"headR": (0, 90, 0)}, 'io'),
                (2.6 * ts, {"headR": (0, 0, 0), "flap": 12.0}, 'io'), (3.0 * ts, {"flap": 0.0}, 'io')]
        return fin(F, "Act", keys, [(0.6 * ts, "SFX_Hoot"), (2.6 * ts, "RiddleAsked")], None, "Riddle: tilts its head one way, then the other, swivels it right round, ruffles.")
    if kind == "takeoff":
        T = 1.6 * ts
        keys = [(0, {"body": (0, 0, 0), "knee": 0.0, "legs": 0.0, "spread": 0.0, "torsoR": (0, 0, 0)}),
                (0.3 * ts, {"body": (0, -0.1, 0), "knee": 25.0, "spread": 85.0 if F.folded else 0.0, "torsoR": (10, 0, 0)}, 'io'),
                (T, {"body": (0, 1.5, 0.6), "knee": 30.0, "legs": -50.0, "torsoR": (-10, 0, 0)}, 'out')]

        def extra(t):
            k = window(t, 0.25 * ts, 0.4 * ts, T, T + 1)
            d = flap_cycle(F, t, 0.35 * ts, amp=55 * k, base=10 * k, spread=85.0 * k if F.folded else 0.0)
            d.pop("body")
            return d
        return fin(F, "Act", keys, [(0.3 * ts, "TakeOff")], None, "Take-off: crouches, wings unfold and beat hard as it springs up and away.", extra)
    raise ValueError(kind)


def build(rig, spec):
    F = FlyerSolver(rig, spec)
    cls, role, name = spec["cls"], spec["role"], spec["name"]
    boss = role in ("boss", "world_boss")
    if cls == "whale":
        acts = [idle(F, "whale"), move(F, "whale"), whale_bite(F, "Attack1", "boss"), whale_tail(F, "Attack2", "boss2"),
                whale_special(F, "Special"), whale_roar(F), hit(F), whale_death(F)]
        acts[4]["notes"] = acts[4]["notes"]
        return acts
    if cls == "moth":
        return [idle(F, "moth"), move(F, "moth"), atk_dust(F, "Attack1", "medium"), hit(F), death(F, True)]
    if cls == "ray":
        return [idle(F, "ray"), move(F, "ray"), atk_wingslap(F, "Attack1", "heavy"), hit(F), death(F, True)]
    if cls == "wader":
        return [idle(F, "perched"), move(F, "wade"), atk_stab(F, "Attack1", "medium"), hit(F), death(F)]
    if cls == "gargoyle":
        return [idle(F, "perched"), move(F, "fly"), atk_gargoyle(F, "Attack1", "medium"), hit(F), death(F)]
    if name == "Echo_Bat":
        return [idle(F, "perched_flyer"), move(F, "fly"), atk_screech(F, "Attack1", "medium"), hit(F), death(F, True)]
    if name == "Glass_Crow":
        return [idle(F, "perched"), move(F, "fly"), atk_dive(F, "Attack1", "medium", talons=False), hit(F), death(F)]
    # simple birds
    acts = [idle(F, "perched_flyer" if name in ("Forgotten_Eagle",) else "perched")]
    acts.append(move(F, "waddle") if name == "Golden_Goose" else move(F, "fly"))
    if role == "figure":
        acts.append(act(F, spec.get("act", "takeoff")))
        if name == "White_Pigeon":
            pass
        return acts
    talons = name in ("Forgotten_Eagle",)
    acts.append(atk_dive(F, "Attack1", "medium" if role != "boss" else "boss", talons=talons) if name != "Momotaro_Pheasant" else atk_dive(F, "Attack1", "light", talons=False))
    acts += [hit(F), death(F, name in ("Forgotten_Eagle",))]
    return acts
