"""AFTERSKY v3 constellation power animations: shared library.

The v3 abilities rework gave every constellation new moves, so their animations are rebuilt here from a small set of
BASE ANIMATIONS (one per animation type, see powers_v3_bases.py). Every ability uses exactly one base; the build
(powers_v3_build.py) derives each ability's own clips from that base with a Variant (side, weapon, grade style,
power, airborne, small seeded accents), so 57 kits share 25 readable bases but no two abilities look identical.

Style target: snappy anime-fighter (the "Blox Fruits feel" the designer asked for):
  * fast anticipation snaps (Cubic Out), a held, trembling windup, a near-instant release "smear" with a small
    overshoot, a long held release pose so the VFX reads, and a quick recovery to idle;
  * wide, low, asymmetric stances, fully extended limbs at the release, big torso twist;
  * aerial moves hover (root up to +1.8 studs) with tucked legs; charge loops tremble.
Grade flavour on top (FORMAT.md style rules): Historical grounded and quick, Fable floaty arcs, God Tier slow windup
+ hit-stop, Outer God (the ???) "wrong": he floats, his head tilts, some transitions snap with Constant easing.

Each ability gets up to three clips:  <Kit>_<Key> (tap), <Kit>_<Key>_Charge (hold loop), <Kit>_<Key>_Release.
"""
import hashlib
import json
import math
import os
import random

import numpy as np

from core_lib import Anim, pose, mirror_pose, add, strip, ground_pose, TWO_HAND, report, lowest, fk, FLOOR, PIV  # noqa: F401

GROUP_ROOT = "Constellations"
BASE_GROUP = GROUP_ROOT + "/_Base"


def norm(v):
    v = np.asarray(v, float)
    n = np.linalg.norm(v)
    return v / n if n > 1e-9 else v


# ------------------------------------------------------------------------------------------- variants
STYLE = {
    #            windup  hold   recover amp   hover  float_bob stutter
    "Historical": dict(windup=1.00, hold=1.00, recover=1.00, amp=1.00, hover=0.0, bob=0.00, stutter=False, hitstop=0.0),
    "Fable": dict(windup=1.05, hold=1.10, recover=1.10, amp=1.05, hover=0.0, bob=0.22, stutter=False, hitstop=0.0),
    "God Tier": dict(windup=1.35, hold=1.20, recover=1.15, amp=1.12, hover=0.0, bob=0.00, stutter=False, hitstop=0.09),
    "Outer God": dict(windup=1.20, hold=1.25, recover=1.00, amp=1.08, hover=0.45, bob=0.00, stutter=True, hitstop=0.06),
}
STYLE_TAG = {"Historical": "Historical", "Fable": "Fable", "God Tier": "God Tier", "Outer God": "???"}


class Variant:
    """How one ability bends its base. All fields are deterministic from the ability data."""

    def __init__(self, grade="Historical", weapon="none", mirror=False, tier=3, aerial=False, seed="base",
                 accent=1.0, hold_long=1.0, kneel=False, one_hand=False):
        self.grade, self.weapon, self.mirror = grade, weapon, mirror
        self.one_hand = one_hand            # a two-handed weapon type held in one hand (the ???'s scepter)
        self.tier, self.aerial, self.kneel = tier, aerial, kneel
        self.st = STYLE[grade]
        self.hold_long = hold_long
        h = int(hashlib.md5(seed.encode()).hexdigest()[:8], 16)
        self.rng = random.Random(h)
        r = self.rng
        a = accent
        # small personal accents so two abilities on the same base never match exactly
        self.j_yaw = r.uniform(-8, 8) * a
        self.j_lean = r.uniform(-5, 5) * a
        self.j_head = (r.uniform(-6, 6) * a, r.uniform(-8, 8) * a, r.uniform(-6, 6) * a)
        self.j_crouch = r.uniform(-0.1, 0.12) * a
        self.j_width = r.uniform(-0.12, 0.15) * a
        self.j_off = norm((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1))) * 0.18 * a
        # power: higher tiers wind up longer and hold the release longer
        p = max(1, min(6, tier))
        self.windup = self.st["windup"] * (0.85 + 0.09 * (p - 2))
        self.hold = self.st["hold"] * (0.9 + 0.1 * (p - 2)) * hold_long
        self.recover = self.st["recover"]
        self.amp = self.st["amp"] * (1.0 + 0.03 * (p - 3))

    @property
    def armed(self):
        return self.weapon not in ("none", None)

    @property
    def two_handed(self):
        return self.weapon in TWO_HAND


# ------------------------------------------------------------------------------------------ pose specs
def S(**kw):
    """A pose spec. Keys:
    lt, lt_p, ut: LowerTorso rot / pos, UpperTorso rot (degrees / studs).  head: extra head rotation.
    R, L: arm (dx, dy, dz, ext) in CHARACTER space (X right, Y up, -Z forward); ext 0..1 of full reach.
    rw, lw: wrist rotation. aim: weapon direction for the right hand (armed variants only).
    feet: {"R": (x, z, lift[, pitch, yaw]), "L": ...}.  air: True if the pose is airborne.
    legs: explicit leg joint rotations (for seated/riding poses)."""
    return kw


REST = S(lt_p=(0, -0.12, 0), R=(0.22, -1, 0.06, 0.96), L=(-0.22, -1, 0.06, 0.96),
         feet={"R": (0.62, 0.12, 0), "L": (-0.62, -0.12, 0)})


def _scale_rot(r, k):
    return tuple(x * k for x in r)


def build_pose(spec, var, extra_hover=0.0, spin=0.0):
    """Spec + variant -> a full pose dict (core_lib format)."""
    k = var.amp
    lt = list(_scale_rot(spec.get("lt", (0, 0, 0)), k))
    ut = list(_scale_rot(spec.get("ut", (0, 0, 0)), k))
    lt_p = list(spec.get("lt_p", (0, 0, 0)))
    if spec is not REST:
        ut[1] += var.j_yaw
        ut[0] += var.j_lean * 0.6
        if lt_p[1] < -0.2:
            lt_p[1] = min(-0.05, lt_p[1] * k + var.j_crouch - (0.25 if var.kneel and lt_p[1] < -0.5 else 0))
    hover = extra_hover + var.st["hover"]
    if var.aerial and spec.get("air_ok", True) and spec is not REST and spec.get("act"):
        hover += 1.1
    air = spec.get("air", False) or hover > 0.25 or lt_p[1] > 0.3
    lt_p[1] += hover
    lt[1] += spin
    head = list(spec.get("head", (0, 0, 0)))
    if spec is not REST:
        head = [h + j for h, j in zip(head, var.j_head)]
    if var.grade == "Outer God":
        head[2] += 14          # the wrong tilt
    feet = {}
    for s, v in (spec.get("feet") or REST["feet"]).items():
        v = list(v)
        x, z, lift = v[0], v[1], v[2]
        if spec is not REST:
            x += math.copysign(var.j_width, x)
            x = math.copysign(min(abs(x), max(abs(v[0]), 1.15)), x)
        if air:
            lift = max(lift, 0.0) + max(0.0, lt_p[1] + 0.15) + (0.35 if not spec.get("air") else 0.0)
        if spin:
            c, s_ = math.cos(math.radians(spin)), math.sin(math.radians(spin))
            x, z = x * c + z * s_, -x * s_ + z * c
        yaw = v[4] if len(v) > 4 and v[4] is not None else None
        if spin:
            yaw = lt[1]
        feet[s] = (x, z, lift, v[3] if len(v) > 3 else 0.0, yaw)

    def turn(d):
        """Rotate a character-space direction about Y with the spin (arms spin with the body)."""
        if not spin:
            return d
        c, s_ = math.cos(math.radians(spin)), math.sin(math.radians(spin))
        return np.array((d[0] * c + d[2] * s_, d[1], -d[0] * s_ + d[2] * c))

    def arm(a, side):
        if a is None:
            return None
        d = np.array(a[:3], float)
        if side == "L" and spec is not REST:
            d = d + var.j_off
        out = dict(dir=tuple(norm(turn(d))), ext=a[3] if len(a) > 3 else 0.9)
        return out

    R = arm(spec.get("R"), "R")
    L = arm(spec.get("L"), "L")
    weapon = var.weapon if var.armed else None
    if weapon and R is not None:
        aim = spec.get("aim")
        if spec is REST and weapon in LONG:
            aim = (0.08, 1.0, -0.3)             # at rest a long weapon stands upright in the right hand
        if aim is None:
            aim = norm(np.array(R["dir"]) + turn(np.array((0, 0, -0.75))))
        else:
            aim = turn(np.array(aim, float))
        R["aim"] = tuple(norm(aim))
    rw, lw = spec.get("rw"), spec.get("lw")
    if R is not None and rw is not None and not weapon:
        R["wr"] = rw
    if L is not None and lw is not None:
        L["wr"] = lw
    two = None
    both = bool(weapon and weapon in TWO_HAND and R is not None)
    if both and (spec.get("one_hand") or var.one_hand or (spec is REST and weapon in LONG)):
        two, both = False, False
    for _ in range(8):
        Rx, two_x = _two_hand_spec(R, lt, lt_p, ut, weapon) if both else (R, two)
        P = pose(lt=tuple(lt), lt_p=tuple(lt_p), ut=tuple(ut), head=None, head_add=tuple(head), R=Rx, L=L,
                 feet=feet, legs=spec.get("legs"), weapon=weapon, two_hand=two_x)
        lo, _ = lowest(fk(strip(P)))
        if lo < FLOOR - 0.06:
            lt_p[1] += (FLOOR - 0.02) - lo  # a knee or toe would sink: lift the root a little and re-solve
            continue
        if not spec.get("legs") and not air and _splay(P) > MAX_SPLAY:
            lt_p[1] += 0.1                  # a squat so deep and wide the thighs go flat: rise until it reads
            continue
        break
    if var.mirror and not var.armed:
        ik = P.get("_ik")
        P = mirror_pose(P)
        if ik:
            P["_ik"] = ik
    return P, air


LONG = ("spear", "staff", "scythe", "musket")
MAX_SPLAY = 58.0      # degrees of hip abduction / pitch beyond which a squat reads as broken


def _splay(P):
    """How far the thighs swing out sideways (UpperLeg Z) or fold up (X), whichever is worse."""
    m = 0.0
    for j in ("RightUpperLeg", "LeftUpperLeg"):
        if j in P:
            r = P[j]["r"]
            m = max(m, abs(r[2]), abs(r[0]) - 30.0)
    return m


def _two_hand_spec(R, lt, lt_p, ut, weapon):
    """Two-handed weapons: turn the right hand's (dir, ext, aim) into core_lib's two-hand form (hands centre in the
    chest frame + weapon axis), so the left hand always lands on the haft. The left hand takes whichever side of
    the right grip it can reach (a spear pointed off to the right is held with the left hand toward the butt;
    pointed forward, toward the head), and core_lib pulls both hands toward a comfortable spot if needed.
    Returns (R spec, left-hand offset along the weapon axis)."""
    W = fk({"LowerTorso": {"r": list(lt), "p": list(lt_p)}, "UpperTorso": {"r": list(ut)}, "Head": {"r": [0, 0, 0]}})
    Ru, tu = W["UpperTorso"]
    sh = Ru @ PIV["RightUpperArm"] + tu
    g = sh + norm(R["dir"]) * R.get("ext", 0.9) * 1.93
    aim = norm(R["aim"])
    av = Ru.T @ aim
    gr = Ru.T @ (g - tu)
    shR, shL = PIV["RightUpperArm"], PIV["LeftUpperArm"]
    best = None
    for off in (TWO_HAND[weapon], -TWO_HAND[weapon]):
        gl = gr - av * off                       # pose(): grip R = c + av*off/2, grip L = c - av*off/2
        cost = max(0.0, np.linalg.norm(gl - shL) - 1.75) + 0.25 * (off != TWO_HAND[weapon])
        if best is None or cost < best[0]:
            best = (cost, off)
    if best[0] > 0.45:
        return R, False                          # out of reach (arms flung wide or overhead): let go with the left
    off = best[1]
    c = gr - av * off / 2
    return dict(hl=tuple(c - np.array((0.0, 0.4, 0.0))), al=tuple(aim)), off


def shake(P, amp, sign=1.0, rng=None):
    """Tremble offset (charge loops, held releases)."""
    if amp <= 0:
        return P
    Q = add(P, "UpperTorso", r=(amp * 0.6 * sign, amp * 0.3 * sign, -amp * 0.5 * sign))
    for j, s in (("RightUpperArm", 1), ("LeftUpperArm", -1)):
        if j in Q:
            Q = add(Q, j, r=(amp * sign, 0, amp * 0.7 * s * sign))
    if "LowerTorso" in Q:
        Q = add(Q, "LowerTorso", p=(0, -0.02 * amp * sign, 0))
    return Q


# ---------------------------------------------------------------------------------------- timeline
class Beat:
    """One beat of a clip: go to pose `p` over `dt` seconds.
    role: windup | snap | hold | recover | move (scales with the variant)."""

    def __init__(self, p, dt, role="move", ease=("Cubic", "Out"), m=(), shake=0.0, hitstop=False, hover=0.0,
                 spin=0.0, overshoot=0.0):
        self.p, self.dt, self.role, self.ease = p, dt, role, ease
        self.m, self.shake, self.hitstop, self.hover, self.spin = list(m), shake, hitstop, hover, spin
        self.overshoot = overshoot


def B(p, dt, role="move", **kw):
    return Beat(p, dt, role, **kw)


def scaled(dt, role, var):
    if role == "windup":
        return dt * var.windup
    if role == "hold":
        return dt * var.hold
    if role == "recover":
        return dt * var.recover
    if role == "snap":
        return dt * (1.15 if var.grade == "God Tier" else 1.0)
    return dt * (0.5 + 0.5 * var.windup)


def run_beats(anim, poses, beats, var, start=REST, t0=0.0):
    """Lay beats onto an Anim. Returns the end time. Adds grade flavour (bob, hit-stop, stutter)."""
    t = t0
    anim._last_spin = 0.0
    P0, air0 = build_pose(start, var)
    anim.k(t, P0, "Cubic", "Out")
    airborne = air0
    last = P0
    for i, b in enumerate(beats):
        spec = poses[b.p] if isinstance(b.p, str) else b.p
        dt = scaled(b.dt, b.role, var)
        hov = b.hover
        if var.st["bob"] and b.role in ("snap", "hold") and spec is not REST:
            hov += var.st["bob"]
        P, air = build_pose(spec, var, extra_hover=hov, spin=b.spin)
        anim._last_spin = b.spin
        airborne = airborne or air
        if b.shake:
            P = shake(P, b.shake, 1.0 if i % 2 else -1.0)
        ease = b.ease
        if var.st["stutter"] and b.role in ("snap", "windup") and i % 2 == 0:
            ease = ("Constant", "In")       # the ???: frames that skip
        t += dt
        if b.overshoot and b.role == "snap":
            O = json.loads(json.dumps(strip(P)))
            for j in ("UpperTorso", "LowerTorso"):
                if j in O:
                    O[j]["r"] = [x * (1 + b.overshoot) for x in O[j]["r"]]
            anim.k(t, O, "Cubic", "Out")
            t += 0.05
        anim.k(t, P, *ease, hold=b.hitstop)
        for name in b.m:
            anim.m(t - (dt if name.startswith(("VFX_Windup", "SFX_Windup")) else 0), name)
        if b.hitstop and var.st["hitstop"]:
            t += var.st["hitstop"]
            anim.k(t, P, "Constant", "In", hold=True)
        last = P
    return t, airborne, last


def clip_markers_fix(anim):
    """Clamp marker times into the clip and pair HitStart/HitEnd."""
    L = anim.length
    for m in anim.markers:
        m["t"] = round(min(max(m["t"], 0.0), L), 3)


def make_clip(group, name, base, var, beats, notes, loop=False, start=REST, tail_rest=True, flags=None):
    flags = flags or {}
    anim = Anim(group, name, 1.0, loop=loop, priority="Action", mask="full",
                weapon=var.weapon if var.armed else "none", style=STYLE_TAG[var.grade], notes=notes,
                damaging=flags.get("damaging"), projectile=flags.get("projectile"), dodge=flags.get("dodge"))
    end, airborne, last = run_beats(anim, base["poses"], beats, var, start=start)
    if tail_rest and not loop:
        end += 0.22 * var.recover
        P, _ = build_pose(REST, var, spin=getattr(anim, "_last_spin", 0.0))
        anim.k(end, P, "Cubic", "InOut")
    anim.length = round(end, 3)
    anim.airborne = airborne or var.st["hover"] > 0
    anim.grounded = not anim.airborne
    names = [m["name"] for m in anim.markers]
    for st, en in (("HitStart", "HitEnd"), ("IFrameStart", "IFrameEnd"), ("ParryStart", "ParryEnd")):
        if en in names and st not in names:          # a release clip that starts inside a window
            anim.m(0.0, st)
    clip_markers_fix(anim)
    return anim


def make_charge(group, name, base, var, notes):
    """Hold loop: the windup pose, trembling. Loops seamlessly."""
    spec = base["poses"][base["charge"]]
    P, air = build_pose(spec, var)
    amp = base.get("charge_shake", 2.2) * (1.25 if var.grade == "God Tier" else 1.0)
    L = 0.4 if var.grade != "God Tier" else 0.48
    anim = Anim(group, name, L, loop=True, priority="Action", mask="full",
                weapon=var.weapon if var.armed else "none", style=STYLE_TAG[var.grade], notes=notes)
    anim.k(0.0, P, "Linear")
    anim.k(L * 0.25, shake(P, amp, 1.0), "Linear")
    anim.k(L * 0.5, P, "Linear")
    anim.k(L * 0.75, shake(P, amp, -1.0), "Linear")
    anim.close_loop("Linear")
    anim.m(0.0, "VFX_ChargeLoop")
    anim.airborne = air or var.st["hover"] > 0
    anim.grounded = not anim.airborne
    return anim


def slug(s):
    s = s.replace("???", "Outer God")
    out = "".join(ch if ch.isalnum() else " " for ch in s)
    return "_".join(w[:1].upper() + w[1:] for w in out.split())
