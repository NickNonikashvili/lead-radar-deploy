"""
Preview timelines: which animations each preview video plays, with Roblox-like fades between them.
Pure Python (used by the Blender renderer and by the caption pass).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r15_anims as AN  # noqa: E402
import r15_draw as D  # noqa: E402
import r15_rig as R  # noqa: E402

FPS = 30
FADE = 0.12


def C(name, dur=None, loops=1, cut=None, fade=FADE, cap=None):
    return dict(anim=name, dur=dur, loops=loops, cut=cut, fade=fade, cap=cap)


def ess(el):
    out = [C("P_Essence_Hold", dur=0.5)]
    for n in range(1, 6):
        aid = "%s_%d" % (el, n)
        out.append(C("P_" + aid))
        if aid == "Fire_4":
            out.append(C("P_Fire_4_Hold", loops=2, fade=0.06))
        if aid == "Water_4":
            out.append(C("P_Water_4_Hold", dur=0.9))
            out.append(C("P_Water_4_Fire", fade=0.08))
        if aid == "Acid_4":
            out.append(C("P_Acid_4_Channel", loops=2, fade=0.06))
        if aid == "Lightning_5":
            out.append(C("P_Lightning_5_Form", dur=1.4, fade=0.2))
        out.append(C("P_Essence_Hold", dur=0.35))
    return out


PLANS = {
    "Sword": [C("P_Sword_Idle", dur=0.4, cap="Sword: no weapon yet"), C("P_Sword_Equip"), C("P_Sword_Idle", dur=0.9),
              C("P_Sword_Slash1", cut=10 / 30, fade=0.08), C("P_Sword_Slash2", cut=10 / 30, fade=0.08),
              C("P_Sword_Slash3", fade=0.08), C("P_Sword_Idle", dur=0.8),
              C("P_Sword_HeavyCharge", loops=2), C("P_Sword_HeavyRelease", fade=0.06), C("P_Sword_Idle", dur=1.0)],
    "Pistol": [C("P_Pistol_Hold", dur=0.4, cap="Pistol: no weapon yet"), C("P_Pistol_Equip"), C("P_Pistol_Hold", dur=0.7),
               C("P_Pistol_Shoot", cut=10 / 30, fade=0.05), C("P_Pistol_Shoot", cut=10 / 30, fade=0.05),
               C("P_Pistol_Shoot", fade=0.05), C("P_Pistol_Hold", dur=0.4), C("P_Pistol_Reload"),
               C("P_Pistol_Hold", dur=0.9)],
    "Fire": ess("Fire"), "Lightning": ess("Lightning"), "Water": ess("Water"), "Acid": ess("Acid"),
}
ELEMENT_COLOUR = {"Fire": AN.FIRE, "Lightning": AN.LIGHT, "Water": AN.WATER, "Acid": AN.ACID}


class Timeline:
    def __init__(self, plan_name):
        self.name = plan_name
        self.items = []
        t = 0.0
        for c in PLANS[plan_name]:
            a = AN.get(c["anim"])
            dur = c["dur"] if c["dur"] is not None else a.length * c["loops"]
            self.items.append(dict(c, a=a, start=t, length=dur))
            t += c["cut"] if c["cut"] is not None else dur
        self.total = t + 0.2
        self.frames = int(math.ceil(self.total * FPS))

    def local(self, it, t):
        a = it["a"]
        lt = t - it["start"]
        if a.loop:
            return lt % a.length
        return min(max(lt, 0.0), a.length)

    def active(self, t):
        idx = 0
        for i, it in enumerate(self.items):
            if it["start"] <= t + 1e-9:
                idx = i
        return idx

    def pose(self, t):
        i = self.active(t)
        it = self.items[i]
        p = it["a"].pose_at(self.local(it, t))
        lt = t - it["start"]
        if i > 0 and lt < it["fade"]:
            pr = self.items[i - 1]
            q = pr["a"].pose_at(self.local(pr, t))
            w = lt / it["fade"]
            w = w * w * (3 - 2 * w)
            p = blend(q, p, w)
        return p

    def weapon(self, t):
        it = self.items[self.active(t)]
        a = it["a"]
        kind = {"Sword": "sword", "Pistol": "pistol"}.get(a.uses)
        if kind is None:
            return None
        if it.get("cap") and "no weapon" in it["cap"]:
            return None
        show = [m[1] for m in a.markers if m[0] == "Show"]
        if show and self.local(it, t) < show[0]:
            return None
        return kind

    def glows(self, t):
        """Active preview glows: list of (where, colour hex, size, age 0..1)."""
        out = []
        for it in self.items:
            if t < it["start"] - 1e-9 or t > it["start"] + it["length"] + 0.4:
                continue
            a = it["a"]
            lt = t - it["start"]
            reps = [0.0]
            if a.loop:
                reps = [k * a.length for k in range(int(it["length"] / a.length) + 1)]
            for gt, where, col, size in a.glow:
                for r in reps:
                    age = lt - (gt + r)
                    life = {"overhead": 0.45, "sky": 0.45, "muzzle": 0.12, "tip": 0.22}.get(where, 0.32)
                    if 0 <= age < life and gt + r < it["length"] + 1e-6:
                        out.append((where, col, size, age / life))
        return out

    def markers(self, t, window=0.22):
        out = []
        for it in self.items:
            a = it["a"]
            lt = t - it["start"]
            if lt < 0 or lt > it["length"] + window:
                continue
            reps = [0.0]
            if a.loop:
                reps = [k * a.length for k in range(int(it["length"] / a.length) + 1)]
            for n, mt in a.markers:
                for r in reps:
                    if 0 <= lt - (mt + r) < window and mt + r <= it["length"] + 1e-6:
                        out.append(n)
        return out

    def caption(self, t):
        it = self.items[self.active(t)]
        a = it["a"]
        if it.get("cap"):
            return it["cap"], ""
        if a.ability:
            n = int(a.ability.split("_")[1])
            title = "%s  %s" % (AN.ABILITY_KEYS[n], AN.ABILITY_NAMES[a.ability])
            return title, a.name
        return a.name.replace("P_", ""), "%.2f s%s" % (a.length, "  loop" if a.loop else "")


def blend(q, p, w):
    out = {}
    for j in set(q) | set(p):
        if j in q and j in p:
            out[j] = (R.slerp_R(q[j][0], p[j][0], w), q[j][1] + (p[j][1] - q[j][1]) * w)
        else:
            out[j] = p.get(j, q.get(j))
    return out


def glow_point(where, pose, weapon):
    W = R.fk(pose)
    if where == "tip" and weapon == "sword":
        return D.weapon_point(pose, "sword")
    if where == "muzzle" and weapon == "pistol":
        return D.weapon_point(pose, "pistol")
    if where in ("rhand", "lhand"):
        side = "Right" if where == "rhand" else "Left"
        Rh, ch = W[side + "Hand"]
        return ch + Rh @ np.array([0, -0.45, 0])
    if where == "hands":
        a = W["RightHand"][1]
        b = W["LeftHand"][1]
        return (a + b) / 2 + np.array([0, 0, -0.5])
    fixed = {"ground": (0, 0.4, -3.6), "front": (0, 3.0, -4.2), "far": (0, 0.4, -6.0), "sky": (1.0, 7.2, -0.6),
             "overhead": (0, 6.3, -0.4), "around": (0, 3.0, 0), "feet": (0, 0.5, 1.0), "line": (0, 0.3, -3.2),
             "rain": (0, 7.5, -3.0)}
    return np.array(fixed.get(where, (0, 3, -2)), float)
