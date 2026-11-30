"""Quadrupeds (Spine/Chest/Neck/Head/Jaw/Tail*/Leg{FL,FR,BL,BR}_{Upper,Lower,Foot}) incl. multi-head, trunk, wings,
chest doors.  Offsets are authored in units of the rig's hip height L.

Channels: body/bodyR (Root; carries the legs when plant<1), hips (Spine translation r,u,f), spineR, chestR, neckR, headR,
jaw (deg open), tailR (+ procedural 'tail' sway amp, 'tailLift'), fl/fr/bl/br (IK paw offsets r,u,f),
cfl/cfr/cbl/cbr (paw curl deg), plant, wing (spread deg), flap, trunk (curl deg), doors (open deg), heads (per-head spread).
fl/fr/bl/br are by actual position (r = character's right side), not by bone-name letters.
"""
import math
from mathutils import Vector
from acore import Keys, merge, eul, fwd, I3, ZERO, clamp, smooth, window, vadd, vscale, rot_axis
from gen_humanoid import A


class QuadSolver:
    def __init__(self, rig, prof, prefix=""):
        self.rig = r = rig
        self.prof = prof
        self.px = px = prefix
        self.spine = px + "Spine"
        self.chest = px + "Chest" if (px + "Chest") in r.h else None
        self.necks = [n for n in (px + "Neck", px + "Neck1", px + "Neck2") if n in r.h]
        self.heads = [n for n in (px + "Head", px + "Head1", px + "Head2", px + "Head3") if n in r.h]
        self.jaw = px + "Jaw" if (px + "Jaw") in r.h else None
        self.trunk = [n for n in ("Trunk1", "Trunk2", "Trunk3") if n in r.h] if not px else []
        self.wings = [n for n in ("WingL", "WingR") if n in r.h] if not px else []
        self.doors = [n for n in ("ChestDoorL", "ChestDoorR") if n in r.h] if not px else []
        self.antlers = [n for n in ("AntlerL", "AntlerR") if n in r.h]
        tails = [n for n in r.names if n.startswith(px + "Tail")]
        roots = [n for n in tails if not (r.parent[n] or "").startswith(px + "Tail")]
        self.tail_chains = []
        for t0 in sorted(roots):
            ch = [t0]
            while True:
                kids = [k for k in r.children[ch[-1]] if k in tails]
                if not kids:
                    break
                ch.append(kids[0])
            self.tail_chains.append(ch)
        cx = r.h[self.spine].x
        self.legs = {}
        for key in ("FL", "FR", "BL", "BR"):
            up, lo, ft = f"{px}Leg{key}_Upper", f"{px}Leg{key}_Lower", f"{px}Leg{key}_Foot"
            if not r.has(up, lo):
                continue
            side = "r" if r.h[up].x > cx else "l"
            pos = ("f" if key[0] == "F" else "b") + side
            end = r.h[ft].copy() if ft in r.h else r.end_point(lo)
            # fallback bend plane for (nearly) straight legs: 3-bone front legs fold like an elbow (joint back),
            # 2-bone pillar legs (elephant, mech lion) and all hind legs fold with the joint forward
            bend = (1, 0, 0) if (key[0] == "F" and ft in r.h) else (-1, 0, 0)
            self.legs[pos] = (up, lo, ft if ft in r.h else None, end, bend)
        if self.legs:
            ups = [r.h[v[0]] for v in self.legs.values()]
            self.pivot = Vector((sum(u.x for u in ups) / len(ups), 0.0, sum(u.z for u in ups) / len(ups)))
        else:
            self.pivot = Vector((r.h[self.spine].x, 0.0, r.h[self.spine].z))
        if "Root" in r.h:
            self.pivot -= r.h["Root"]
        hs = [r.h[v[0]].y for v in self.legs.values()]
        self.L = max(0.4, sum(hs) / len(hs)) if hs else max(0.5, r.height * 0.5)
        if prof.get("scale_mul"):
            self.L *= prof["scale_mul"]
        self.length = r.length

    def pose(self, c, t=0.0):
        r, L, g = self.rig, self.L, c.get
        P = {}
        if not self.px and "Root" in r.h:
            Rb = eul(g("bodyR"))
            P["Root"] = (Rb, fwd(g("body", (0, 0, 0))) * L + (self.pivot - Rb @ self.pivot))
        P[self.spine] = (eul(g("spineR")), fwd(g("hips", (0, 0, 0))) * L)
        if self.chest:
            P[self.chest] = (eul(g("chestR")), ZERO)
        nr = g("neckR", (0, 0, 0))
        if self.necks:
            k = 1.0 / len(self.necks)
            for n in self.necks:
                P[n] = (eul((nr[0] * k, nr[1] * k, nr[2] * k)), ZERO)
        hr = g("headR", (0, 0, 0))
        if len(self.heads) > 1:
            sp = g("heads", 0.0)
            for i, n in enumerate(self.heads):
                o = i - (len(self.heads) - 1) / 2.0
                ph = t * 2.1 + i * 2.3
                P[n] = (eul((hr[0] + 6 * math.sin(ph) + (8 * math.sin(ph * 1.7) if sp else 0), hr[1] - o * sp + 8 * math.sin(ph * 0.7), hr[2] - o * 6)), ZERO)
        elif self.heads:
            P[self.heads[0]] = (eul(hr), ZERO)
        if self.jaw:
            P[self.jaw] = (eul((-g("jaw", 0.0), 0, 0)), ZERO)
        # tails
        amp = 8.0 + g("tail", 0.0)
        tr = g("tailR", (0, 0, 0))
        nch = len(self.tail_chains)
        for ci, ch in enumerate(self.tail_chains):
            fan = 0.0
            if nch > 2:
                o = ci - (nch - 1) / 2.0
                fan = g("fan", 0.0) * o / max(1.0, (nch - 1) / 2.0)
            for i, n in enumerate(ch):
                ph = t * 1.2 - i * 0.15 - ci * 0.11
                k = 1.0 if i == 0 else 0.8
                P[n] = (eul((tr[0] * k + g("tailLift", 0.0) * k + 3 * math.sin(2 * math.pi * ph * 0.8), tr[1] * k + fan + amp * math.sin(2 * math.pi * ph), tr[2])), ZERO)
        for i, n in enumerate(self.trunk):
            ph = t * 0.9 - i * 0.2
            P[n] = (eul((g("trunk", 0.0) * (0.6 + 0.4 * i) + 5 * math.sin(2 * math.pi * ph), 6 * math.sin(2 * math.pi * ph * 0.7), 0)), ZERO)
        for n in self.wings:
            sg = 1 if n.endswith("R") else -1
            P[n] = (eul((g("flap", 0.0) * 0.3, 0, sg * (g("wing", 0.0) + g("flap", 0.0)))), ZERO)
        for n in self.doors:
            sg = 1 if n.endswith("R") else -1
            P[n] = (eul((0, sg * g("doors", 0.0), 0)), ZERO)
        G, Pp = r.fk(P)
        plant = g("plant", 1.0)
        for pos, (up, lo, ft, end, bend) in self.legs.items():
            off = fwd(g(pos, (0, 0, 0))) * L
            tw = end + off
            if plant < 0.999 and "Root" in r.h:
                tc = r.carry(G, Pp, "Root", end + off)
                tgt = tc.lerp(tw, plant)
            else:
                tgt = tw
            curl = eul((g("c" + pos, 0.0), 0, 0))
            endG = curl if plant > 0.5 or "Root" not in G else G["Root"] @ curl
            r.ik2(P, G, Pp, up, lo, end, tgt, bend=bend, end_bone=ft, end_G=endG)
        return P


def qts(Q):
    return clamp((Q.L / 2.6) ** 0.45, 0.65, 2.4) * Q.prof.get("tmul", 1.0)


def mkfn(Q, K, extra=None):
    def fn(t):
        c = K(t)
        if extra:
            c = merge(c, extra(t))
        return Q.pose(c, t)
    return fn


def fin(Q, name, keys, mk, tele, notes, extra=None, loop=False, prio="Action"):
    K = Keys(keys)
    return A(name, K.end, mkfn(Q, K, extra), loop=loop, markers=mk, telegraph=tele, notes=notes, priority=prio)


GAITS = {
    "walk": dict(T=1.25, stride=0.55, lift=0.22, duty=0.68, ph={"bl": 0.0, "fl": 0.25, "br": 0.5, "fr": 0.75}, bob=0.025),
    "trot": dict(T=0.62, stride=0.75, lift=0.28, duty=0.5, ph={"fl": 0.0, "br": 0.0, "fr": 0.5, "bl": 0.5}, bob=0.035),
    "gallop": dict(T=0.5, stride=1.1, lift=0.35, duty=0.36, ph={"bl": 0.0, "br": 0.08, "fr": 0.42, "fl": 0.5}, bob=0.07),
    "bound": dict(T=0.42, stride=1.0, lift=0.4, duty=0.35, ph={"bl": 0.0, "br": 0.0, "fl": 0.45, "fr": 0.5}, bob=0.08),
    "heavy": dict(T=1.6, stride=0.42, lift=0.16, duty=0.72, ph={"bl": 0.0, "fl": 0.25, "br": 0.5, "fr": 0.75}, bob=0.03),
}


def feet(t, T, gcfg, scale=1.0):
    out = {}
    st, lift, duty = gcfg["stride"] * scale, gcfg["lift"] * scale, gcfg["duty"]
    for leg, ph in gcfg["ph"].items():
        f = ((t / T) + ph) % 1.0
        if f < duty:
            u = f / duty
            out[leg] = (0, 0, st / 2 - st * u)
            out["c" + leg] = 0.0
        else:
            u = (f - duty) / (1 - duty)
            out[leg] = (0, lift * math.sin(math.pi * u), -st / 2 + st * smooth(u))
            out["c" + leg] = -50 * math.sin(math.pi * u)
    return out


def idle(Q):
    ts = qts(Q)
    T = 3.4 * ts

    def extra(t):
        p = 2 * math.pi * t / T
        return {"chestR": (1.5 * math.sin(p), 0, 0), "hips": (0.015 * math.sin(p), 0.006 * math.sin(p), 0),
                "neckR": (3 * math.sin(p + 1), 8 * math.sin(p * 0.5 + 0.3), 0), "headR": (2 * math.sin(2 * p), 10 * math.sin(p * 0.5 + 0.8), 3 * math.sin(p)),
                "jaw": 3 + 3 * math.sin(p * 2), "tail": 4, "wing": 3 * math.sin(p), "trunk": 8 * math.sin(p), "heads": 12}
    return A("Idle", T, mkfn(Q, Keys([(0, {})]), extra), loop=True, priority="Idle",
             notes="Breathing loop: ribcage swell, head scanning, tail sway (each head looks on its own for multi-head rigs).")


def move(Q, gait=None):
    ts = qts(Q)
    w = Q.prof.get("weight", "medium")
    if gait is None:
        gait = Q.prof.get("gait") or {"light": "trot", "medium": "trot", "heavy": "walk", "colossal": "heavy"}.get(w, "trot")
    g = GAITS[gait]
    T = g["T"] * ts
    sc = 1.0

    def extra(t):
        p = 2 * math.pi * t / T
        d = feet(t, T, g, sc)
        if gait in ("gallop", "bound"):
            d["spineR"] = (6 * math.sin(p), 0, 0)
            d["chestR"] = (-6 * math.sin(p + 0.6), 0, 0)
            d["hips"] = (0, g["bob"] * math.sin(p + 1.2) + 0.02, 0)
            d["neckR"] = (-10 + 8 * math.sin(p + 2.2), 0, 0)
            d["headR"] = (6 * math.sin(p + 2.6), 0, 0)
        else:
            d["hips"] = (0.02 * math.sin(p), -g["bob"] * math.cos(4 * math.pi * t / T), 0)
            d["spineR"] = (0, 3 * math.sin(p), 2 * math.sin(p))
            d["chestR"] = (1.5 * math.sin(2 * p), -2 * math.sin(p), -2 * math.sin(p))
            d["neckR"] = (-6 + 3 * math.sin(2 * p + 1.0), 2 * math.sin(p), 0)
            d["headR"] = (-2 * math.sin(2 * p + 1.0), 0, 0)
        d["tail"] = 10
        d["tailLift"] = 6
        d["trunk"] = 10 * math.sin(p)
        d["jaw"] = 6 if gait in ("gallop", "bound") else 2
        return d
    names = {"walk": "Walk", "trot": "Trot", "gallop": "Gallop (rotary)", "bound": "Bounding run", "heavy": "Heavy walk"}
    mk = [(0.0, "Footstep"), (T * 0.5, "Footstep")]
    if Q.rig.height > 12:
        mk += [(0.0, "CameraShake"), (T * 0.5, "CameraShake")]
    return A("Move", T, mkfn(Q, Keys([(0, {})]), extra), loop=True, markers=mk, priority="Movement",
             notes=f"{names[gait]} cycle in place with IK-planted paws, spine flex and head/tail counter-motion.")


TELE = {"light": 0.35, "medium": 0.45, "heavy": 0.62, "boss": 0.85, "boss2": 1.05, "special": 1.5, "ultimate": 1.9}


def tim(Q, power):
    ts = qts(Q)
    return ts, TELE[power] * (0.75 + 0.25 * ts) * Q.prof.get("tele_mul", 1.0), 0.13 * (0.7 + 0.3 * ts)


Z = {"hips": (0, 0, 0), "spineR": (0, 0, 0), "chestR": (0, 0, 0), "neckR": (0, 0, 0), "headR": (0, 0, 0), "jaw": 0.0,
     "fl": (0, 0, 0), "fr": (0, 0, 0), "bl": (0, 0, 0), "br": (0, 0, 0), "cfl": 0.0, "cfr": 0.0, "cbl": 0.0, "cbr": 0.0}


def z(**kw):
    d = dict(Z)
    d.update(kw)
    return d


def atk_bite(Q, name, power):
    ts, ta, st = tim(Q, power)
    th = ta + st
    keys = [(0, z()),
            (ta, {"hips": (0, -0.06, -0.15), "spineR": (5, 0, 0), "chestR": (4, 0, 0), "neckR": (16, 0, 0), "headR": (18, 0, 0), "jaw": 14}, 'snap'),
            (th, {"hips": (0, -0.04, 0.3), "spineR": (-5, 0, 0), "chestR": (-6, 0, 0), "neckR": (-18, 0, 0), "headR": (-16, 0, 0), "jaw": 42,
                  "fl": (0, 0, 0.22)}, 'out'),
            (th + 0.07 * ts, {"jaw": 0, "headR": (-10, 0, 6)}, 'snap'),
            (th + 0.25 * ts, {"headR": (-6, 10, -6), "jaw": 4}, 'io'),
            (th + 0.85 * ts, z(), 'io')]
    mk = [(0.0, "TelegraphStart"), (th - 0.04, "HitStart"), (th + 0.08 * ts, "HitEnd"), (th + 0.07 * ts, "SFX_Snap")]
    return fin(Q, name, keys, mk, (0.0, ta), f"Bite: draws the head back with a snarl ({ta:.2f}s telegraph), lunges and snaps.")


def atk_pounce(Q, name, power):
    ts, ta, st = tim(Q, power)
    air = 0.32 * ts
    tl = ta + air
    keys = [(0, dict(z(), body=(0, 0, 0), plant=1.0)),
            (ta, {"hips": (0, -0.22, -0.2), "spineR": (4, 0, 0), "chestR": (-6, 0, 0), "neckR": (-6, 0, 0), "headR": (10, 0, 0), "jaw": 10,
                  "bl": (0, 0, 0.1), "br": (0, 0, 0.1), "tailLift": 0.0}, 'io'),
            (ta + 0.02, {"plant": 0.0}, 'lin'),
            (ta + air * 0.5, {"body": (0, 0.45, 0.5), "hips": (0, 0, 0), "spineR": (10, 0, 0), "fl": (0, 0.18, 0.65), "fr": (0, 0.18, 0.62),
                              "bl": (0, 0.1, -0.35), "br": (0, 0.1, -0.35), "cfl": -40.0, "cfr": -40.0, "jaw": 40, "neckR": (6, 0, 0), "headR": (0, 0, 0)}, 'out2'),
            (tl, {"body": (0, 0, 0.9), "spineR": (-8, 0, 0), "fl": (0, 0, 0.15), "fr": (0, 0, 0.15), "bl": (0, 0, -0.1), "br": (0, 0, -0.1),
                  "cfl": 0.0, "cfr": 0.0, "jaw": 45, "neckR": (-14, 0, 0), "headR": (-10, 0, 0), "plant": 0.0}, 'in2'),
            (tl + 0.06, {"jaw": 0, "plant": 0.0, "hips": (0, -0.1, 0)}, 'snap'),
            (tl + 0.3 * ts, {"headR": (-8, 14, 0), "hips": (0, -0.05, 0)}, 'io'),
            (tl + 1.0 * ts, dict(z(), body=(0, 0, 0), plant=0.0), 'io')]
    mk = [(0.0, "TelegraphStart"), (ta, "Leap"), (tl - 0.06, "HitStart"), (tl + 0.12 * ts, "HitEnd"), (tl, "Land")]
    return fin(Q, name, keys, mk, (0.0, ta),
               f"Pounce: sinks onto the haunches ({ta:.2f}s telegraph), leaps forelegs-first ~0.9 hip-heights forward and bites on landing. "
               "In place: tween the root forward during Leap..Land.")


def atk_gore(Q, name, power):
    ts, ta, st = tim(Q, power)
    th = ta + st
    keys = [(0, z()),
            (ta * 0.3, {"neckR": (-18, 0, 0), "headR": (-16, 0, 0), "hips": (0, -0.05, -0.05)}, 'io'),
            (ta * 0.55, {"fr": (0, 0.12, 0.1)}, 'io'),
            (ta * 0.75, {"fr": (0, 0.0, -0.2)}, 'out'),
            (ta, {"neckR": (-30, 0, 0), "headR": (-24, 0, 0), "hips": (0, -0.12, -0.22), "fr": (0, 0, 0), "spineR": (-4, 0, 0)}, 'snap'),
            (th, {"hips": (0, -0.02, 0.45), "neckR": (18, 0, 0), "headR": (28, 0, -12), "spineR": (6, 0, 0), "fl": (0, 0, 0.3)}, 'out'),
            (th + 0.2 * ts, {"neckR": (24, 0, 0), "headR": (32, 6, -16)}, 'io'),
            (th + 0.9 * ts, z(), 'io')]
    mk = [(0.0, "TelegraphStart"), (ta * 0.75, "SFX_Scrape"), (th - 0.05, "HitStart"), (th + 0.12 * ts, "HitEnd")]
    if Q.rig.height > 12:
        mk.append((th, "CameraShake"))
    return fin(Q, name, keys, mk, (0.0, ta),
               f"Gore: lowers the head and scrapes a forefoot ({ta:.2f}s telegraph), drives forward and tosses the head up and sideways (launch).")


def atk_swipe(Q, name, power):
    ts, ta, st = tim(Q, power)
    th = ta + st
    keys = [(0, z()),
            (ta, {"hips": (-0.08, 0.0, -0.1), "spineR": (6, 0, -4), "chestR": (8, -8, -6), "fr": (0.15, 0.6, 0.15), "cfr": -40.0,
                  "neckR": (6, 10, 0), "headR": (6, 8, 0), "jaw": 12}, 'snap'),
            (th, {"hips": (0.0, -0.06, 0.1), "spineR": (-4, 0, 4), "chestR": (-6, 12, 6), "fr": (-0.45, 0.12, 0.55), "cfr": 10.0,
                  "neckR": (-8, -10, 0), "headR": (-4, -10, 0), "jaw": 25}, 'out'),
            (th + 0.18 * ts, {"fr": (-0.5, 0.0, 0.5), "cfr": 0.0}, 'io'),
            (th + 0.9 * ts, z(), 'io')]
    mk = [(0.0, "TelegraphStart"), (ta + st * 0.3, "HitStart"), (th + 0.06 * ts, "HitEnd")]
    if Q.rig.height > 12:
        mk.append((th, "CameraShake"))
    return fin(Q, name, keys, mk, (0.0, ta), f"Paw swipe: rocks back and raises the right forepaw ({ta:.2f}s telegraph), rakes it across to the left.")


def atk_tailsweep(Q, name, power):
    ts, ta, st = tim(Q, power)
    th = ta + st * 1.8
    keys = [(0, dict(z(), tailR=(0, 0, 0))),
            (ta, {"spineR": (0, -14, 0), "chestR": (0, 10, 0), "tailR": (8, 45, 0), "hips": (0.06, -0.05, 0), "neckR": (0, 20, 0), "headR": (5, 15, 0)}, 'snap'),
            (th, {"spineR": (0, 22, 0), "chestR": (0, -12, 0), "tailR": (2, -55, 0), "hips": (-0.08, -0.06, 0), "neckR": (0, -10, 0)}, 'out'),
            (th + 0.25 * ts, {"tailR": (0, -62, 0)}, 'io'),
            (th + 1.0 * ts, dict(z(), tailR=(0, 0, 0)), 'io')]
    mk = [(0.0, "TelegraphStart"), (ta + st * 0.4, "HitStart"), (th + 0.05, "HitEnd")]
    if Q.rig.height > 12:
        mk.append((th, "CameraShake"))
    return fin(Q, name, keys, mk, (0.0, ta),
               f"Tail sweep: coils the hindquarters and tail to one side ({ta:.2f}s telegraph), then whips the tail across behind and beside it.")


def atk_rearstomp(Q, name, power, title="Rear-up stomp"):
    ts, ta, st = tim(Q, power)
    hold = 0.3 * ts if power in ("special", "ultimate", "boss2") else 0.1 * ts
    tb = ta + hold
    th = tb + st * 1.4
    up = {"hips": (0, 0.05, -0.18), "spineR": (34, 0, 0), "chestR": (8, 0, 0), "neckR": (12, 0, 0), "headR": (10, 0, 0), "jaw": 30,
          "fl": (0, 0.85, -0.05), "fr": (0, 0.75, 0.05), "cfl": -50.0, "cfr": -60.0, "bl": (0, 0, 0.12), "br": (0, 0, 0.12)}
    keys = [(0, z()),
            (ta * 0.35, {"hips": (0, -0.12, 0.05), "spineR": (-4, 0, 0)}, 'io'),
            (ta, up, 'hold'),
            (tb, dict(up, spineR=(37, 0, 0), fl=(0, 0.9, -0.05)), 'in2'),
            (th, {"hips": (0, -0.12, 0.05), "spineR": (-6, 0, 0), "chestR": (-4, 0, 0), "neckR": (-12, 0, 0), "headR": (-8, 0, 0), "jaw": 10,
                  "fl": (0, 0, 0.25), "fr": (0, 0, 0.3), "cfl": 0.0, "cfr": 0.0, "bl": (0, 0, 0), "br": (0, 0, 0)}, 'out'),
            (th + 0.3 * ts, {"hips": (0, -0.14, 0.05)}, 'io'),
            (th + 1.1 * ts, z(), 'io')]
    mk = [(0.0, "TelegraphStart"), (th - 0.06, "HitStart"), (th, "VFX_Shockwave"), (th, "CameraShake"), (th + 0.15 * ts, "HitEnd")]
    return fin(Q, name, keys, mk, (0.0, tb),
               f"{title}: rears up on the hind legs, forelegs pawing the air, and hangs at the top ({tb:.2f}s telegraph), "
               "then slams both forefeet down. Shockwave ring at impact.")


def atk_wingbuffet(Q, name, power):
    ts, ta, st = tim(Q, power)
    keys = [(0, dict(z(), wing=0.0, flap=0.0)),
            (ta, {"wing": 45.0, "flap": 30.0, "hips": (0, 0.02, -0.12), "spineR": (10, 0, 0), "neckR": (10, 0, 0)}, 'io'),
            (ta + st * 1.5, {"flap": -35.0, "spineR": (-4, 0, 0), "hips": (0, -0.04, 0.05)}, 'out'),
            (ta + st * 1.5 + 0.3 * ts, {"flap": 25.0}, 'io'),
            (ta + st * 3 + 0.3 * ts, {"flap": -35.0}, 'out'),
            (ta + st * 3 + 1.1 * ts, dict(z(), wing=0.0, flap=0.0), 'io')]
    mk = [(0.0, "TelegraphStart"), (ta + st * 0.8, "HitStart"), (ta + st * 3 + 0.35 * ts, "HitEnd"), (ta + st * 1.5, "VFX_Gust"),
          (ta + st * 3 + 0.3 * ts, "VFX_Gust")]
    return fin(Q, name, keys, mk, (0.0, ta),
               f"Wing buffet: spreads and lifts both wings ({ta:.2f}s telegraph), then beats them forward twice: two gust cones (knockback).")


def atk_kick(Q, name, power):
    ts, ta, st = tim(Q, power)
    th = ta + st
    keys = [(0, z()),
            (ta, {"hips": (0, -0.12, 0.08), "spineR": (-8, 0, 0), "bl": (0, 0.15, 0.15), "br": (0, 0.15, 0.15), "neckR": (10, 0, 0), "headR": (10, 30, 0)}, 'snap'),
            (th, {"hips": (0, 0.12, 0.05), "spineR": (-22, 0, 0), "bl": (0, 0.5, -0.9), "br": (0, 0.5, -0.9), "cbl": 30.0, "cbr": 30.0,
                  "neckR": (-10, 0, 0), "headR": (0, 20, 0)}, 'out'),
            (th + 0.15 * ts, {"bl": (0, 0.45, -0.8), "br": (0, 0.45, -0.8)}, 'io'),
            (th + 0.8 * ts, z(), 'io')]
    mk = [(0.0, "TelegraphStart"), (th - 0.04, "HitStart"), (th + 0.08 * ts, "HitEnd")]
    return fin(Q, name, keys, mk, (0.0, ta), f"Hind kick: glances back and gathers the hind legs ({ta:.2f}s telegraph), then double-barrel kicks behind.")


def atk_taillash(Q, name, power):
    ts, ta, st = tim(Q, power)
    th = ta + st * 1.5
    keys = [(0, dict(z(), tailR=(0, 0, 0), fan=0.0)),
            (ta, {"tailR": (-25, 0, 0), "fan": 25.0, "hips": (0, -0.1, 0.05), "spineR": (-4, 0, 0), "neckR": (-8, 0, 0)}, 'snap'),
            (th, {"tailR": (55, 0, 0), "fan": 10.0, "hips": (0, -0.05, -0.05), "spineR": (4, 0, 0), "neckR": (-12, 0, 0)}, 'out'),
            (th + 0.3 * ts, {"tailR": (45, 0, 0)}, 'io'),
            (th + 1.0 * ts, dict(z(), tailR=(0, 0, 0), fan=0.0), 'io')]
    mk = [(0.0, "TelegraphStart"), (ta + st * 0.6, "HitStart"), (th + 0.08, "HitEnd")]
    return fin(Q, name, keys, mk, (0.0, ta),
               f"Tail lash: crouches and fans the tails low ({ta:.2f}s telegraph), then whips them up and over its back to strike in front.")


ATK = {"bite": atk_bite, "pounce": atk_pounce, "gore": atk_gore, "swipe": atk_swipe, "tailsweep": atk_tailsweep,
       "rearstomp": atk_rearstomp, "wingbuffet": atk_wingbuffet, "kick": atk_kick, "taillash": atk_taillash}


# ------------------------------------------------------------------ specials
def sp_charge(Q, name, title):
    ts, ta, st = tim(Q, "special")
    keys = [(0, z())]
    t = 0.0
    for i in range(2):
        keys.append((t + 0.3 * ts, {"neckR": (-22, 0, 0), "headR": (-18, 0, 0), "hips": (0, -0.08, -0.12), "fr": (0, 0.18, 0.12), "cfr": -30.0}, 'io'))
        keys.append((t + 0.55 * ts, {"fr": (0, 0, -0.25), "cfr": 0.0}, 'out'))
        t += 0.6 * ts
    ta2 = t + 0.2 * ts
    keys.append((ta2, {"neckR": (-26, 0, 0), "headR": (-22, 0, 0), "hips": (0, -0.12, -0.15), "fr": (0, 0, 0)}, 'io'))
    run = 1.6 * ts
    keys.append((ta2 + run, {"neckR": (-20, 0, 0)}, 'lin'))
    keys.append((ta2 + run + 0.25 * ts, {"neckR": (20, 0, 0), "headR": (25, 0, -10), "hips": (0, 0, 0.3)}, 'out'))
    keys.append((ta2 + run + 1.1 * ts, z(), 'io'))
    g = GAITS["gallop"]
    T = g["T"] * ts

    def extra(tt):
        k = window(tt, ta2, ta2 + 0.12, ta2 + run - 0.05, ta2 + run + 0.15)
        if k <= 0:
            return {}
        d = feet(tt - ta2, T, g)
        out = {kk: (vscale(v, k) if isinstance(v, tuple) else v * k) for kk, v in d.items()}
        p = 2 * math.pi * (tt - ta2) / T
        out["spineR"] = (6 * k * math.sin(p), 0, 0)
        out["hips"] = (0, 0.06 * k * math.sin(p + 1.2), 0)
        return out
    mk = [(0.0, "TelegraphStart"), (0.55 * ts, "SFX_Scrape"), (1.15 * ts, "SFX_Scrape"), (ta2, "ChargeStart"), (ta2, "HitStart"),
          (ta2 + run, "ChargeEnd"), (ta2 + run + 0.25 * ts, "HitEnd")]
    if Q.rig.height > 12:
        mk += [(ta2 + run + 0.25 * ts, "CameraShake")]
    return fin(Q, name, keys, mk, (0.0, ta2),
               f"{title}: lowers the head and paws the ground twice ({ta2:.2f}s telegraph), then gallops in place for {run:.2f}s "
               "(game code drives the root between ChargeStart and ChargeEnd) and finishes with an upward toss.", extra)


def sp_riddle(Q, name, title):
    ts, ta, st = tim(Q, "special")
    ask = 1.6 * ts
    tb = 0.8 * ts
    keys = [(0, dict(z(), wing=0.0, flap=0.0)),
            (tb, {"hips": (0, -0.4, -0.05), "spineR": (22, 0, 0), "chestR": (6, 0, 0), "wing": 55.0, "neckR": (6, 0, 0), "headR": (0, 0, 18),
                  "bl": (0, 0, 0.05), "br": (0, 0, 0.05)}, 'io'),
            (tb + ask * 0.5, {"headR": (4, 6, -16)}, 'io'),
            (tb + ask, {"headR": (0, 0, 12)}, 'io'),
            (tb + ask + 0.25 * ts, {"headR": (-14, 0, 0), "neckR": (-8, 0, 0), "spineR": (14, 0, 0), "wing": 70.0, "flap": -10.0}, 'snap'),
            (tb + ask + 1.6 * ts, {"headR": (-14, 0, 0)}, 'io'),
            (tb + ask + 2.6 * ts, dict(z(), wing=0.0, flap=0.0), 'io')]
    rel = tb + ask + 0.25 * ts
    mk = [(0.0, "TelegraphStart"), (tb, "RiddleAsk"), (tb + ask, "RiddleAnswerWindow"), (rel, "Release"), (rel, "HitStart"),
          (tb + ask + 1.6 * ts, "HitEnd"), (rel, "CameraShake")]
    return fin(Q, name, keys, mk, (0.0, rel),
               f"{title}: settles back on its haunches, wings half-spread, tilting the mirror face side to side while it asks "
               f"(RiddleAsk..RiddleAnswerWindow, {ask:.1f}s). A wrong answer: the head snaps level and a mirror beam fires (Release).")


def sp_blow(Q, name, title):
    ts, ta, st = tim(Q, "special")
    blow = 1.3 * ts
    keys = [(0, z()),
            (ta, {"hips": (0, 0.05, -0.15), "chestR": (14, 0, 0), "spineR": (6, 0, 0), "neckR": (22, 0, 0), "headR": (16, 0, 0), "jaw": 8}, 'io'),
            (ta + 0.15 * ts, {"hips": (0, -0.08, 0.12), "chestR": (-8, 0, 0), "spineR": (-4, 0, 0), "neckR": (-10, 0, 0), "headR": (-4, 0, 0), "jaw": 40}, 'snap'),
            (ta + blow, {"jaw": 34, "chestR": (-10, 0, 0)}, 'io'),
            (ta + blow + 0.9 * ts, z(), 'io')]

    def extra(t):
        k = window(t, ta + 0.1, ta + 0.2, ta + blow - 0.1, ta + blow)
        return {"headR": (2 * k * math.sin(t * 50), 2 * k * math.sin(t * 37), 0)}
    mk = [(0.0, "TelegraphStart"), (0.2 * ts, "SFX_Inhale"), (ta + 0.15 * ts, "HitStart"), (ta + blow, "HitEnd"), (ta + 0.15 * ts, "VFX_Gust")]
    return fin(Q, name, keys, mk, (0.0, ta),
               f"{title}: rears the head back and swells the chest in a huge inhale ({ta:.2f}s telegraph), then blasts a cone of wind "
               f"for {blow:.1f}s (knockback; blows down straw/stick houses).", extra)


def sp_howl(Q, name, title, special=True):
    ts, ta, st = tim(Q, "special")
    t1 = (1.2 if special else 0.8) * ts
    hold = 1.6 * ts
    keys = [(0, z()),
            (t1, {"hips": (0, -0.15, -0.08), "spineR": (14, 0, 0), "neckR": (40, 0, 0), "headR": (28, 0, 0), "jaw": 30}, 'io'),
            (t1 + hold, {"neckR": (44, 0, 0), "headR": (30, 0, 0), "jaw": 26}, 'io'),
            (t1 + hold + 1.0 * ts, z(), 'io')]

    def extra(t):
        k = window(t, t1, t1 + 0.2, t1 + hold, t1 + hold + 0.2)
        return {"headR": (3 * k * math.sin(t * 9), 0, 2 * k * math.sin(t * 5)), "jaw": 4 * k * math.sin(t * 7)}
    mk = [(0.0, "TelegraphStart" if special else "IntroStart"), (t1, "SFX_Howl"), (t1, "CameraShake")]
    if special:
        mk += [(t1 + hold * 0.6, "Summon")]
    else:
        mk += [(t1 + hold + 1.0 * ts, "IntroEnd")]
    return fin(Q, name, keys, mk, (0.0, t1) if special else None,
               f"{title}: sits back, throws the head to the sky and howls ({hold:.1f}s)." + (" The pack answers on Summon." if special else ""), extra)


def sp_foxfire(Q, name, title):
    ts, ta, st = tim(Q, "special")
    keys = [(0, dict(z(), fan=0.0, tailR=(0, 0, 0))),
            (ta, {"fan": 60.0, "tailR": (30, 0, 0), "hips": (0, -0.2, -0.05), "spineR": (4, 0, 0), "neckR": (-10, 0, 0), "headR": (6, 0, 0), "jaw": 10}, 'io'),
            (ta + st, {"fan": 75.0, "tailR": (45, 0, 0), "hips": (0, 0.0, 0.05), "neckR": (8, 0, 0), "jaw": 30}, 'out'),
            (ta + st + 1.2 * ts, {"fan": 70.0}, 'io'),
            (ta + st + 2.0 * ts, dict(z(), fan=0.0, tailR=(0, 0, 0)), 'io')]

    def extra(t):
        k = window(t, ta * 0.3, ta * 0.6, ta, ta + 0.1)
        return {"tail": 18 * k}
    mk = [(0.0, "TelegraphStart"), (ta * 0.4, "VFX_Charge"), (ta + st, "Release")]
    return fin(Q, name, keys, mk, (0.0, ta),
               f"{title}: crouches and fans all nine tails into a trembling crown ({ta:.2f}s telegraph), then flares them: foxfire on Release.", extra)


def sp_swallow(Q, name, title):
    ts, ta, st = tim(Q, "special")
    keys = [(0, z()),
            (ta, {"hips": (0, 0.06, -0.15), "spineR": (12, 0, 0), "neckR": (30, 0, 0), "headR": (25, 0, 0), "jaw": 60}, 'io'),
            (ta + 1.0 * ts, {"neckR": (32, 0, 0), "jaw": 62}, 'io'),
            (ta + 1.0 * ts + st, {"hips": (0, -0.05, 0.35), "spineR": (-8, 0, 0), "neckR": (-20, 0, 0), "headR": (-15, 0, 0), "jaw": 60, "fl": (0, 0, 0.25)}, 'out'),
            (ta + 1.0 * ts + st + 0.1, {"jaw": 0}, 'snap'),
            (ta + 1.0 * ts + st + 1.2 * ts, z(), 'io')]
    th = ta + 1.0 * ts + st
    mk = [(0.0, "TelegraphStart"), (ta, "VFX_Inhale"), (th - 0.05, "HitStart"), (th + 0.1, "HitEnd"), (th + 0.1, "CameraShake")]
    return fin(Q, name, keys, mk, (0.0, ta + 1.0 * ts),
               f"{title}: raises the head and gapes the jaws impossibly wide, inhaling the light ({ta + 1.0 * ts:.2f}s telegraph, pull-in), "
               "then lunges and snaps them shut.")


def sp_dash(Q, name, title):
    ts, ta, st = tim(Q, "special")
    run = 1.2 * ts
    keys = [(0, z()),
            (ta, {"hips": (0, -0.3, -0.15), "spineR": (-4, 0, 0), "neckR": (-12, 0, 0), "headR": (6, 0, 0)}, 'io'),
            (ta + run, {"hips": (0, -0.05, 0)}, 'lin'),
            (ta + run + 0.8 * ts, z(), 'io')]
    g = GAITS["bound"]
    T = g["T"] * 0.75 * ts

    def extra(t):
        k = window(t, ta, ta + 0.08, ta + run - 0.05, ta + run + 0.1)
        if k <= 0:
            return {}
        d = feet(t - ta, T, g)
        out = {kk: (vscale(v, k) if isinstance(v, tuple) else v * k) for kk, v in d.items()}
        p = 2 * math.pi * (t - ta) / T
        out["spineR"] = (10 * k * math.sin(p), 0, 0)
        return out
    mk = [(0.0, "TelegraphStart"), (ta, "IFrameStart"), (ta, "DashStart"), (ta + run, "DashEnd"), (ta + 0.15, "IFrameEnd")]
    return fin(Q, name, keys, mk, (0.0, ta),
               f"{title}: flattens into a coiled crouch ({ta:.2f}s telegraph), then a blur of bounding strides for {run:.1f}s "
               "(drive the root fast between DashStart and DashEnd). Contact damage only.", extra)


def sp_chestopen(Q, name, title):
    ts, ta, st = tim(Q, "special")
    keys = [(0, dict(z(), doors=0.0)),
            (0.25 * ts, {"hips": (0, 0.02, -0.12), "spineR": (12, 0, 0), "neckR": (14, 0, 0), "headR": (10, 10, 8)}, 'out'),
            (0.9 * ts, {"spineR": (16, 0, 0), "doors": 85.0, "headR": (14, -12, -6)}, 'io'),
            (3.4 * ts, {"doors": 85.0, "spineR": (14, 0, 0), "headR": (12, 8, 6)}, 'io'),
            (4.0 * ts, {"doors": 0.0, "spineR": (0, 0, 0)}, 'io'),
            (4.8 * ts, dict(z(), doors=0.0), 'io')]

    def extra(t):
        k = window(t, 0.2 * ts, 0.4 * ts, 3.4 * ts, 3.8 * ts)
        return {"chestR": (0, 0, 3 * k * math.sin(t * 25)), "headR": (2 * k * math.sin(t * 31), 0, 0)}
    mk = [(0.0, "StunStart"), (0.9 * ts, "CoreExposed"), (3.4 * ts, "CoreHidden"), (4.0 * ts, "StunEnd")]
    return fin(Q, name, keys, mk, None,
               f"{title}: staggers back, shuddering, and the chest doors swing open on the lily core (weak point exposed between "
               "CoreExposed and CoreHidden), then clang shut.", extra)


def roar(Q, kind="roar"):
    ts = qts(Q)
    if kind == "rise":
        keys = [(0, z()), (0.6 * ts, {"hips": (0, -0.1, -0.1), "spineR": (55, 0, 0), "chestR": (10, 0, 0), "fl": (0, 0.9, -0.2), "fr": (0, 0.9, -0.2),
                                      "cfl": -60.0, "cfr": -60.0, "neckR": (-10, 0, 0), "headR": (-20, 0, 0), "bl": (0, 0, 0.1), "br": (0, 0, 0.1)}, 'io'),
                (1.6 * ts, {"headR": (-20, 30, 0)}, 'io'), (2.4 * ts, {"headR": (-20, -30, 0)}, 'io'),
                (3.2 * ts, z(), 'io')]
        return fin(Q, "Roar", keys, [(0.0, "IntroStart"), (0.6 * ts, "SFX_Thump"), (3.2 * ts, "IntroEnd")], None,
                   "Intro: sits bolt upright on the hind legs, ears up, looks one way then the other, and drops to all fours.")
    t1, t2, t3 = 0.6 * ts, 0.95 * ts, 2.4 * ts
    keys = [(0, z()),
            (t1, {"hips": (0, -0.1, -0.1), "spineR": (-4, 0, 0), "neckR": (-18, 0, 0), "headR": (-12, 0, 0), "jaw": 5}, 'io'),
            (t2, {"hips": (0, 0.04, -0.15), "spineR": (12, 0, 0), "chestR": (8, 0, 0), "neckR": (22, 0, 0), "headR": (16, 0, 0), "jaw": 48,
                  "tailLift": 15.0}, 'out'),
            (t3, {"neckR": (20, 0, 0), "jaw": 44}, 'io'),
            (t3 + 0.9 * ts, dict(z(), tailLift=0.0), 'io')]

    def extra(t):
        k = window(t, t2, t2 + 0.1, t3, t3 + 0.2)
        return {"headR": (2 * k * math.sin(t * 47), 2 * k * math.sin(t * 33), 0), "heads": 25 * k}
    mk = [(0.0, "IntroStart"), (t2, "SFX_Roar"), (t2, "CameraShake"), (t3 + 0.9 * ts, "IntroEnd")]
    return fin(Q, "Roar", keys, mk, None, "Intro/roar: drops the head low, then rears the chest and roars at the sky, jaws wide, shaking.", extra)


def hit(Q, heavy=False):
    ts = qts(Q)
    k = 0.5 if heavy else 1.0
    keys = [(0, z()),
            (0.07 * ts, {"hips": (0.06 * k, -0.04 * k, -0.1 * k), "spineR": (4 * k, 6 * k, 6 * k), "chestR": (6 * k, 0, -6 * k), "neckR": (10 * k, -12 * k, 0),
                         "headR": (12 * k, -10 * k, 8 * k), "jaw": 20 * k}, 'out'),
            (0.5 * ts, z(), 'io')]
    return fin(Q, "Hit", keys, [(0.0, "HitReact")], None, "Flinch: body jolts sideways, head snaps away from the blow.")


def death(Q):
    ts = qts(Q)
    side = 1
    t1, t2 = 0.5 * ts, 1.25 * ts
    L = 2.2 * ts
    keys = [(0, dict(z(), body=(0, 0, 0), bodyR=(0, 0, 0), plant=1.0)),
            (0.15 * ts, {"neckR": (14, 0, 0), "headR": (16, 10, 0), "jaw": 30}, 'out'),
            (t1, {"body": (0, 0, 0), "bodyR": (0, 0, 0), "hips": (0, -0.35, 0), "spineR": (-6, 0, 0), "neckR": (-20, 0, 0), "headR": (-10, 0, 0), "jaw": 10,
                  "fl": (0, 0.1, 0.1), "fr": (0, 0.1, 0.1), "bl": (0, 0.1, -0.1), "br": (0, 0.1, -0.1)}, 'io'),
            (t1 + 0.04, {"plant": 0.0}, 'lin'),
            (t2, {"bodyR": (0, 0, 78 * side), "body": (0, 0.0, 0), "hips": (0, -0.25, 0), "neckR": (-6, 0, 0), "headR": (-14, 0, 10),
                  "fl": (-0.1, 0.25, 0.35), "fr": (0.05, 0.1, 0.2), "bl": (-0.1, 0.25, -0.3), "br": (0.05, 0.15, -0.15), "plant": 0.0, "jaw": 25}, 'in'),
            (t2 + 0.15 * ts, {"bodyR": (0, 0, 84 * side), "headR": (-20, 0, 14)}, 'out'),
            (L, {"bodyR": (0, 0, 85 * side), "jaw": 18, "tailLift": -10.0}, 'io')]
    mk = [(0.0, "DeathStart"), (t2, "DeathGround"), (L, "DeathEnd")]
    if Q.rig.height > 12:
        mk.append((t2, "CameraShake"))
    return fin(Q, "Death", keys, mk, None, "Death: a last snap of the jaws, the legs buckle and it rolls onto its side; legs go limp.")


def act(Q, kind):
    ts = qts(Q)
    if kind == "graze":
        T = 4.0 * ts

        def extra(t):
            p = 2 * math.pi * t / T
            return {"neckR": (-38, 4 * math.sin(p), 0), "headR": (-22 + 4 * math.sin(p * 4), 6 * math.sin(p), 0), "jaw": 8 * max(0, math.sin(p * 6)),
                    "hips": (0, -0.02, 0), "tail": 6}
        return A("Act", T, mkfn(Q, Keys([(0, {})]), extra), loop=True, markers=[(T * 0.25, "SFX_Chew")], notes="Grazing loop: head down, nibbling.")
    if kind in ("crouch", "kneel"):
        keys = [(0, z()),
                (1.2 * ts, {"hips": (0, -0.45, 0), "spineR": (-8 if kind == "kneel" else 0, 0, 0), "neckR": (8, 0, 0), "headR": (-6, 0, 0)}, 'io'),
                (2.4 * ts, {"hips": (0, -0.45, 0)}, 'io'),
                (3.6 * ts, z(), 'io')]
        return fin(Q, "Act", keys, [(1.2 * ts, "MountReady"), (2.4 * ts, "MountWindowEnd")], None,
                   "Lowers itself (front knees fold) so the player can mount; holds; rises. Seat is live between MountReady and MountWindowEnd.")
    if kind == "rearkick":
        a = atk_rearstomp(Q, "Act", "heavy", "Rear and kick")
        return a
    if kind == "gape":
        keys = [(0, z()), (0.6 * ts, {"neckR": (24, 0, 0), "headR": (24, 0, 0), "jaw": 55, "hips": (0, 0, -0.08)}, 'io'),
                (2.4 * ts, {"neckR": (26, 0, 0), "headR": (26, 0, 0)}, 'io'), (2.7 * ts, {"neckR": (-6, 0, 0), "headR": (-10, 0, 0), "jaw": 0}, 'snap'),
                (3.6 * ts, z(), 'io')]

        def extra(t):
            k = window(t, 0.6 * ts, 0.8 * ts, 2.4 * ts, 2.5 * ts)
            return {"headR": (2 * k * math.sin(t * 13), 3 * k * math.sin(t * 7), 0)}
        return fin(Q, "Act", keys, [(0.6 * ts, "JawsOpen"), (2.7 * ts, "JawsSnap")], None,
                   "Gape: tilts the crocodile head up and holds the jaws wide under the scales, then snaps them shut.", extra)
    raise ValueError(kind)


def special(Q, sp):
    kind, title, note = sp
    if kind == "charge":
        a = sp_charge(Q, "Special", title)
    elif kind == "riddle":
        a = sp_riddle(Q, "Special", title)
    elif kind == "blow":
        a = sp_blow(Q, "Special", title)
    elif kind == "howl":
        a = sp_howl(Q, "Special", title)
    elif kind == "foxfire":
        a = sp_foxfire(Q, "Special", title)
    elif kind == "swallow":
        a = sp_swallow(Q, "Special", title)
    elif kind == "dash":
        a = sp_dash(Q, "Special", title)
    elif kind == "chestopen":
        a = sp_chestopen(Q, "Special", title)
    elif kind == "rearstomp":
        a = atk_rearstomp(Q, "Special", "special", title)
    else:
        a = ATK[kind](Q, "Special", "special")
    a["notes"] = f"{title}: {note} " + a["notes"] if note else a["notes"]
    a["title"] = title
    return a


def build(rig, spec):
    Q = QuadSolver(rig, spec)
    role = spec["role"]
    boss = role in ("boss", "world_boss")
    acts = [idle(Q)]
    gait = spec.get("gait")
    if spec.get("act") in ("crouch", "rearkick") or rig.names and spec["name"] in ("Giants_Stallion", "Great_Grey_Wolf"):
        gait = gait or "gallop"
    if spec["name"] == "The_Hare":
        gait = "bound"
    acts.append(move(Q, gait))
    if role == "figure":
        if spec.get("atk1"):
            acts.append(ATK[spec["atk1"]](Q, "Attack1", "heavy"))
        acts.append(act(Q, spec.get("act", "graze")))
        if spec.get("fighter"):
            acts += [hit(Q), death(Q)]
        return acts
    w = spec.get("weight", "medium")
    p1 = "boss" if boss else ("heavy" if w in ("heavy", "colossal") else "light" if w == "light" else "medium")
    acts.append(ATK[spec.get("atk1", "bite")](Q, "Attack1", p1))
    if role == "mission_enemy" and spec.get("act"):
        acts.append(act(Q, spec["act"]))
    if boss:
        acts.append(ATK[spec.get("atk2", "pounce")](Q, "Attack2", "boss2"))
        acts.append(special(Q, spec.get("special", ("rearstomp", "Special", ""))))
        if spec.get("roar") == "rise":
            acts.append(roar(Q, "rise"))
        elif spec.get("special", ("",))[0] == "howl":
            acts.append(roar(Q))
        else:
            acts.append(roar(Q))
    acts.append(hit(Q, heavy=boss or w in ("heavy", "colossal")))
    acts.append(death(Q))
    return acts
