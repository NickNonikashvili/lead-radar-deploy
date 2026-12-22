"""AFTERSKY v4 constellation power animations: one hand-authored choreography per ability. No base animations.

v3 sorted every ability into 25 shared base motions and nudged them, so abilities looked alike. v4 throws that out:
every M1 hit, every Z X C V F (tap, hold loop, release) and every Awakening is its own sequence of key poses,
written by hand in kits/<Slug>.py from that ability's text and story. This library only supplies the tools to
write them -- an IK pose solver and a beat compiler -- never a motion.

    S(...)          a pose spec in CHARACTER space (X right, Y up, -Z forward), solved with IK: planted feet, hands
                    by direction and reach, weapon aim, two-handed grips, floor safety. See S.__doc__.
    K(dt, S, ...)   one beat: arrive at the pose over dt seconds (with its own easing), then snap / hold / tremble /
                    spin / flip, fire markers, hit windows and effect cues. See K.__doc__.
    FX(type, ...)   an effect cue (a PowerVFX layer) fired at the beat it sits on. Types: V4_AUTHORING.md.
    Clip([...])     a clip. Move(tap=, charge=, release=, strike=, motion=, hold_fx=) one ability.
    Kit(name, M1=[...], Z=..., X=..., C=..., V=..., F=..., Awaken=Clip)

    compile_kit(kit) -> writes the JSON clips and returns the manifest + effect recipe entries.

Feel targets (v4: "a lot stronger, longer, more interesting"): every ability is a small scene of 3-6 phases
(gather, build, strike, follow-up strikes, aftermath) with huge poses, real airtime (root up to +4 studs), full spins
and flips, trembling holds, hit-stops on every impact and long held finishes so the effects read.
"""
import json
import math
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from core_lib import (Anim, pose as core_pose, strip, lowest, fk, FLOOR, PIV, TWO_HAND, euler,  # noqa: E402
                      UPPER_JOINTS, LAST_SEED, DATA, dump, closest_euler, rot_angle, _ease as _core_ease, tracks as _core_tracks,
                      pose_at as _core_pose_at)

GROUP_ROOT = "Constellations"
GRADE_DIR = {"Historical": "Historical", "Fable": "Fable", "God Tier": "God_Tier", "Outer God": "Outer_God"}
STYLE_TAG = {"Historical": "Historical", "Fable": "Fable", "God Tier": "God Tier", "Outer God": "???"}

# What each kit holds in its right hand (from its M1 text). Everyone else fights bare-handed.
WEAPON = {
    "Musashi": "katana", "Leonidas": "spear", "Joan of Arc": "spear", "Archimedes": "staff", "Boudica": "spear",
    "Hannibal": "sword_shield", "Spartacus": "sword", "Nzinga": "axe", "Alexander": "sword", "Rasputin": "staff",
    "Galileo": "staff", "Mansa Musa": "staff", "Ching Shih": "sword", "Tomoe Gozen": "spear",
    "The Monkey King": "staff", "The Boy Who Cried Wolf": "staff", "Baba Yaga": "staff",
    "The Headless Horseman": "sword", "The Pied Piper": "staff", "Rip Van Winkle": "musket", "King Arthur": "sword",
    "Jack and the Beanstalk": "axe", "Cinderella": "staff", "Momotaro": "katana", "John Henry": "hammer",
    "The One-Eyed Wanderer": "spear", "The Lord Below": "spear", "The Grey-Eyed Strategist": "spear",
    "The Smith of the Burning Mountain": "hammer", "The Shapeshifting Trickster": "dagger", "???": "staff",
}
ONE_HAND_KITS = {"???"}          # the ???'s scepter is a short rod: never two-handed
LONG = ("spear", "staff", "scythe", "musket")
MAX_SPLAY = 58.0

# Lengths v4 aims for (seconds). Outside these the compiler warns.
TARGET = {
    "M1": (0.5, 1.4), "tap": (1.4, 4.5), "F": (4.0, 9.0), "Awaken": (6.0, 10.5), "charge": (0.8, 2.6),
    "release": (1.3, 5.0), "F_release": (3.0, 9.0),
    # v5: stage clips, ring/form variants and the extra clips a kit's design needs
    "stage": (0.35, 5.0), "variant": (1.2, 4.5),
    "m1_hold": (0.6, 1.9), "passive": (0.4, 3.5), "overlay": (0.3, 3.5), "form": (0.35, 3.5),
    "outcome": (0.4, 2.8), "loop": (0.3, 3.0),
}
EXTRA_ROLES = ("m1_hold", "passive", "overlay", "form", "outcome", "loop")

# v5 stage-1 lock (seconds from the press until the player may act again) per key. F keeps its cinematic under
# armour; the Awakening's lock ends at ModelSwap.
LOCK = {"Z": 1.3, "X": 1.3, "C": 1.5, "V": 1.5}

# v5 hitstop: no freeze is baked into the clip any more. A contact beat (hit=, or an Impact / GrabStart / Throw
# marker) gets a Hitstop_<Tier> marker instead and game code freezes attacker and target together, on contact only.
# The tier comes from the beat's hitstop= (the authored strength) unless tier= names it.
HITSTOP_TIERS = (("Light", 0.08), ("Medium", 0.15), ("Heavy", 0.24), ("Ultimate", 99.0))
HITSTOP_SECONDS = {"Light": 0.04, "Medium": 0.07, "Heavy": 0.10, "Ultimate": 0.16, "Payoff": 0.04}
CONTACT_MARKS = ("Impact", "GrabStart", "Throw")


def hitstop_tier(hs, kind):
    for name, lim in HITSTOP_TIERS:
        if hs <= lim + 1e-9:
            tier = name
            break
    if tier == "Ultimate" and kind not in ("F", "F_release", "Awaken"):
        tier = "Heavy"          # Ultimate belongs to F and Awakening finishers
    return tier


def norm(v):
    v = np.asarray(v, float)
    n = np.linalg.norm(v)
    return v / n if n > 1e-9 else v


def slug(s):
    s = s.replace("???", "Outer God")
    out = "".join(ch if ch.isalnum() else " " for ch in s)
    return "_".join(w[:1].upper() + w[1:] for w in out.split())


def kit_slug(name, grade):
    if grade == "God Tier" and name.startswith("The "):
        name = name[4:]
    if name == "???":
        return "Outer_God"
    return slug(name)


def m1_hits(kit):
    """Hits in the kit's basic string, read from its M1 text ("three cuts and a crossing X-cut" = 4)."""
    s = kit["m1"].lower()
    nums = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6}
    mm = re.search(r"(\d)-hit", s) or re.search(r"\b(two|three|four|five|six)[- ]hit", s)
    if mm:
        g = mm.group(1)
        return max(3, min(5, int(g) if g.isdigit() else nums[g]))
    first = re.split(r";|\.\s", s)[0]
    first = re.sub(r"\([^)]*\)", "", first)
    if ":" in first[:40]:
        first = first.split(":", 1)[1]
    n = 0
    for part in re.split(r",\s*(?:then\s+|and\s+)?|\s+and\s+|\s+then\s+", first):
        w = part.strip().split(" ", 1)[0]
        if w in nums:
            n += nums[w]
        elif w in ("a", "an"):
            n += 1
    return max(3, min(5, n or 4))


# ================================================================================================ pose specs
def S(**kw):
    """A pose spec (everything optional; character space X right, Y up, -Z forward; degrees and studs).

    lt=(x,y,z)      LowerTorso (whole body) rotation. -x leans the whole body forward, +y turns left.
    lt_p=(x,y,z)    root offset. y<0 crouches: -0.3 bent knees, -0.5 low stance, -0.8 deepest lunge/squat/kneel
                    (the rig's knees reach the floor there; anything deeper is lifted until nothing goes through the
                    floor, so -1.5 just means "as low as it goes"). y>0 is airborne (up to +4 studs).
                    x/z: small weight shifts only (|x|,|z| <= 0.8); real travel is the move's `motion`.
    ut=(x,y,z)      UpperTorso (chest) rotation on top of lt. -x hunches forward, +x arches back, +y twists left.
    head=(x,y,z)    extra head rotation on top of auto-stabilised gaze (-x looks down, +y turns left).
    R=(dx,dy,dz,ext) / L=...   arm: the hand goes from the shoulder along direction (dx,dy,dz) to ext (0..1) of
                    full reach. (0,0,-1,1) punches straight ahead, (0,1,0,1) straight up, (1,0,0,1) out right,
                    (0.3,-1,0.1,0.95) hangs at the side. Set R=None/L=None to leave an arm at rest.
    rw / lw=(x,y,z) wrist rotation (bare hands only: -60 x flicks the palm forward).
    aim=(x,y,z)     where the held weapon points (armed kits). Default: forward along the arm.
    one_hand=True   don't put the left hand on a two-handed weapon in this pose.
    feet={"R": (x, z, lift, pitch, yaw), "L": ...}  ankle targets on the floor (x right, z back, lift above the
                    floor, toe pitch, foot yaw). Use the stance helpers: stand(), wide(), lunge(), kneel(), air()...
    legs={"RightUpperLeg": (x,y,z), ...}  explicit leg joint rotations (riding, tucks, splits in the air).
    air=True        airborne: the feet leave the floor (lifted with the root).
    ground=True     (the ??? only) touch the floor in this pose instead of his usual hover.
    """
    return kw


# ---- stance helpers: feet layouts, not motions -----------------------------------------------------
def stand(w=0.62):
    return {"R": (w, 0.12, 0), "L": (-w, -0.12, 0)}


def wide(w=1.1, z=0.0):
    """A wide horse stance (pair with lt_p y -0.5 .. -0.9)."""
    return {"R": (w, z, 0), "L": (-w, -z, 0)}


def lunge(front="L", reach=1.3, w=0.72, heel=True):
    """Front foot `reach` studs forward, back foot behind (back heel up). Pair with lt_p y -0.4 .. -0.75."""
    f = (-w if front == "L" else w, -reach, 0)
    b = (w if front == "L" else -w, reach * 0.85, 0.05 if heel else 0, 28 if heel else 0)
    return {front: f, ("R" if front == "L" else "L"): b}


def kneel(knee="R", w=0.7):
    """Drop to one knee: the `knee` leg kneels behind, the other foot is planted in front. lt_p y about -0.85."""
    other = "L" if knee == "R" else "R"
    sx = 1 if knee == "R" else -1
    return {knee: (sx * w, 1.45, 0, 30), other: (-sx * w, -0.75, 0)}


def squat(w=1.0):
    """Deep two-foot squat (lt_p y about -0.85)."""
    return {"R": (w, 0.25, 0), "L": (-w, -0.05, 0)}


def tiptoe(w=0.55):
    """On the toes, heels up (rising, about to launch)."""
    return {"R": (w, 0.1, 0.25, -30), "L": (-w, -0.1, 0.25, -30)}


def one_leg(stand_on="L", knee_up=1.0):
    """Stand on one leg, the other knee raised (pair with legs=knee_lift(...) or lift)."""
    up = "R" if stand_on == "L" else "L"
    sx = 1 if up == "R" else -1
    return {stand_on: (-sx * 0.55, 0.0, 0), up: (sx * 0.6, -0.55 * knee_up, 1.1 * knee_up, -25)}


def air(spread=0.6, tuck=0.6):
    """Feet in the air under a jumping body (use with air=True and lt_p y > 0.5)."""
    return {"R": (spread, 0.2 + 0.3 * tuck, 0.6 + tuck, -35), "L": (-spread, -0.2, 0.4 + tuck * 0.8, -30)}


# explicit leg sets for poses IK can't express
TUCK = {"RightUpperLeg": (95, 0, 8), "RightLowerLeg": (-125, 0, 0), "RightFoot": (-20, 0, 0),
        "LeftUpperLeg": (100, 0, -8), "LeftLowerLeg": (-130, 0, 0), "LeftFoot": (-20, 0, 0)}
SPLIT_AIR = {"RightUpperLeg": (-70, 0, 20), "RightLowerLeg": (-10, 0, 0), "LeftUpperLeg": (85, 0, -15),
             "LeftLowerLeg": (-5, 0, 0)}
STAR_AIR = {"RightUpperLeg": (5, 0, 32), "RightLowerLeg": (-15, 0, 0), "LeftUpperLeg": (5, 0, -32),
            "LeftLowerLeg": (-15, 0, 0)}
DIVE_AIR = {"RightUpperLeg": (-25, 0, 6), "RightLowerLeg": (-20, 0, 0), "LeftUpperLeg": (-15, 0, -6),
            "LeftLowerLeg": (-35, 0, 0)}
SEATED = {"RightUpperLeg": (80, 0, 18), "RightLowerLeg": (-85, 0, 0), "LeftUpperLeg": (80, 0, -18),
          "LeftLowerLeg": (-85, 0, 0)}
SEIZA = {"RightUpperLeg": (90, 0, 6), "RightLowerLeg": (-165, 0, 0), "RightFoot": (-10, 0, 0),
         "LeftUpperLeg": (90, 0, -6), "LeftLowerLeg": (-165, 0, 0), "LeftFoot": (-10, 0, 0)}   # kneel sitting on heels
CROSS_LEGGED = {"RightUpperLeg": (75, -30, 40), "RightLowerLeg": (-120, 0, 0), "LeftUpperLeg": (75, 30, -40),
                "LeftLowerLeg": (-120, 0, 0)}


def knee_lift(side="R", hip=95, knee=-100):
    return {("RightUpperLeg" if side == "R" else "LeftUpperLeg"): (hip, 0, 0),
            ("RightLowerLeg" if side == "R" else "LeftLowerLeg"): (knee, 0, 0)}


REST = S(lt_p=(0, -0.12, 0), R=(0.22, -1, 0.06, 0.96), L=(-0.22, -1, 0.06, 0.96), feet=stand(), ground=True)


# ---- spec arithmetic (beats interpolate specs, then solve, so spins and flips keep the IK honest) ---------------
_NUM_TUPLE = ("lt", "lt_p", "ut", "head", "R", "L", "rw", "lw", "aim")


def _lerp(a, b, f):
    return tuple(x + (y - x) * f for x, y in zip(a, b))


def _foot5(v):
    v = tuple(v)
    return v + (0.0, 0.0, None)[len(v) - 2:] if len(v) < 5 else v


def lerp_spec(A, B, f):
    """Spec halfway along a travel. Missing keys take the other side's value (rest defaults)."""
    if f >= 1.0:
        return dict(B)
    if f <= 0.0:
        return dict(A)
    out = dict(B)
    dflt = {"lt": (0, 0, 0), "lt_p": (0, 0, 0), "ut": (0, 0, 0), "head": (0, 0, 0)}
    for k in _NUM_TUPLE:
        a, b = A.get(k, dflt.get(k)), B.get(k, dflt.get(k))
        if a is None or b is None:
            out[k] = b if f >= 0.5 else a
            continue
        if len(a) != len(b):
            out[k] = b if f >= 0.5 else a
            continue
        out[k] = _lerp(a, b, f)
    fa, fb = A.get("feet") or stand(), B.get("feet") or stand()
    feet = {}
    for side in ("R", "L"):
        a, b = _foot5(fa[side]), _foot5(fb[side])
        v = list(_lerp(a[:4], b[:4], f))
        v.append(a[4] + (b[4] - a[4]) * f if a[4] is not None and b[4] is not None else b[4])
        feet[side] = tuple(v)
    out["feet"] = feet
    la, lb = A.get("legs"), B.get("legs")
    if la or lb:
        la, lb = la or {}, lb or {}
        if la and lb:
            out["legs"] = {j: _lerp(la.get(j, (0, 0, 0)), lb.get(j, (0, 0, 0)), f) for j in set(la) | set(lb)}
        else:
            out["legs"] = lb if f >= 0.5 else la
            if not out["legs"]:
                out.pop("legs", None)
    out["air"] = bool(A.get("air")) or bool(B.get("air")) if 0 < f < 1 else bool(B.get("air"))
    return out


def scale_spec(A, B, k):
    """Overshoot: go k times as far from A toward B (k > 1 overshoots)."""
    out = dict(B)
    for key in ("lt", "ut", "head"):
        if key in B or key in A:
            a, b = A.get(key, (0, 0, 0)), B.get(key, (0, 0, 0))
            out[key] = tuple(x + (y - x) * k for x, y in zip(a, b))
    if "lt_p" in B:
        a, b = A.get("lt_p", (0, 0, 0)), B["lt_p"]
        out["lt_p"] = (b[0], b[1] + (b[1] - a[1]) * (k - 1) * 0.5, b[2])
    for key in ("R", "L"):
        a, b = A.get(key), B.get(key)
        if a and b and len(a) == len(b) == 4:
            d = norm(np.array(b[:3]) + (np.array(b[:3]) - np.array(a[:3])) * (k - 1))
            out[key] = (float(d[0]), float(d[1]), float(d[2]), min(1.0, b[3] * (1 + (k - 1) * 0.3)))
    return out


def tweak(spec, **kw):
    """A copy of a spec with fields replaced, or offset with `<field>_add=(..)`."""
    out = dict(spec)
    for k, v in kw.items():
        if k.endswith("_add"):
            f = k[:-4]
            base = out.get(f, (0, 0, 0) if f != "R" and f != "L" else None)
            out[f] = tuple(x + y for x, y in zip(base, v)) if base is not None else v
        else:
            out[k] = v
    return out


# ================================================================================================ solver
class Ctx:
    def __init__(self, grade="Historical", weapon="none", one_hand=False):
        self.grade, self.weapon, self.one_hand = grade, weapon, one_hand
        self.outer = grade == "Outer God"

    @property
    def armed(self):
        return self.weapon not in ("none", None)


def _two_hand_spec(R, lt, lt_p, ut, weapon):
    W = fk({"LowerTorso": {"r": list(lt), "p": list(lt_p)}, "UpperTorso": {"r": list(ut)}, "Head": {"r": [0, 0, 0]}})
    Ru, tu = W["UpperTorso"]
    sh = Ru @ PIV["RightUpperArm"] + tu
    g = sh + norm(R["dir"]) * R.get("ext", 0.9) * 1.93
    aim = norm(R["aim"])
    av = Ru.T @ aim
    gr = Ru.T @ (g - tu)
    shL = PIV["LeftUpperArm"]
    best = None
    for off in (TWO_HAND[weapon], -TWO_HAND[weapon]):
        gl = gr - av * off
        cost = max(0.0, np.linalg.norm(gl - shL) - 1.75) + 0.25 * (off != TWO_HAND[weapon])
        if best is None or cost < best[0]:
            best = (cost, off)
    if best[0] > 0.45:
        return R, False
    off = best[1]
    c = gr - av * off / 2
    return dict(hl=tuple(c - np.array((0.0, 0.4, 0.0))), al=tuple(aim)), off


def _splay(P):
    """How far past a comfortable range the hips are: sideways splits (z), thigh swung back (x < -75) or folded up
    past the chest (x > 140). Deep forward flexion (kneel, squat, lunge) is fine."""
    m = 0.0
    for j in ("RightUpperLeg", "LeftUpperLeg"):
        if j in P:
            r = P[j]["r"]
            m = max(m, abs(r[2]), -r[0] - 17.0, r[0] - 82.0)
    return m


def _wrap180(a):
    a = math.fmod(a, 360.0)
    if a > 180.0:
        a -= 360.0
    elif a <= -180.0:
        a += 360.0
    return 0.0 if abs(a) < 1e-6 else a


def solve(spec, ctx, spin=0.0, flip=0.0):
    """Spec -> full pose dict (core_lib format) and whether it is airborne.
    spin / flip: extra whole-body yaw / pitch in degrees (the travel of a spinning or flipping beat)."""
    lt = list(spec.get("lt", (0, 0, 0)))
    ut = list(spec.get("ut", (0, 0, 0)))
    lt_p = list(spec.get("lt_p", (0, 0, 0)))
    lt_p[0] = max(-0.8, min(0.8, lt_p[0]))
    lt_p[2] = max(-0.8, min(0.8, lt_p[2]))
    lt_p[1] = max(-2.6, min(4.0, lt_p[1]))
    hover = 0.0
    if ctx.outer and not spec.get("ground"):
        hover = 0.45
    fm = _wrap180(flip)         # mid-flip only while the body is actually turned over: a finished +-360 flip leaves
    air = bool(spec.get("air")) or lt_p[1] + hover > 0.3 or abs(fm) > 20     # later poses grounded and floor-checked
    lt_p[1] += hover
    lt0 = tuple(lt)
    lt[1] += spin
    lt[0] += flip
    D = euler(lt) @ euler(lt0).T if (spin or flip) else None     # the extra whole-body turn
    head = list(spec.get("head", (0, 0, 0)))
    if ctx.outer:
        head[2] += 14                       # the ???: always the wrong tilt
    feet = {}
    cs, sn = math.cos(math.radians(spin)), math.sin(math.radians(spin))
    for s, v in (spec.get("feet") or stand()).items():
        x, z, lift, pitch, yaw = _foot5(v)
        if air:
            lift = max(lift, 0.0) + max(0.0, lt_p[1] + 0.15)
        if spin:
            x, z = x * cs + z * sn, -x * sn + z * cs
            yaw = (yaw if yaw is not None else lt0[1] * 0.6) + spin
        feet[s] = (x, z, lift, pitch, yaw)

    def turn(d):
        d = np.asarray(d, float)
        return d if D is None else D @ d

    def arm(a):
        if a is None:
            return None
        return dict(dir=tuple(norm(turn(np.array(a[:3], float)))), ext=a[3] if len(a) > 3 else 0.9)

    Rv = arm(spec.get("R", REST["R"]))
    Lv = arm(spec.get("L", REST["L"]))
    weapon = ctx.weapon if ctx.armed else None
    if weapon and Rv is not None:
        aim = spec.get("aim")
        if aim is None:
            aim = norm(np.array(Rv["dir"]) + turn(np.array((0, 0, -0.75))))
        else:
            aim = turn(np.array(aim, float))
        Rv["aim"] = tuple(norm(aim))
    if Rv is not None and spec.get("rw") is not None and not weapon:
        Rv["wr"] = spec["rw"]
    if Lv is not None and spec.get("lw") is not None:
        Lv["wr"] = spec["lw"]
    two = None
    both = bool(weapon and weapon in TWO_HAND and Rv is not None)
    if both and (spec.get("one_hand") or ctx.one_hand):
        two, both = False, False
    legs = spec.get("legs")
    if abs(fm) > 30 and not legs:
        legs = TUCK
    P = None
    point_toes = air and not legs and lt_p[1] > 0.55
    for _ in range(10):
        Rx, two_x = _two_hand_spec(Rv, lt, lt_p, ut, weapon) if both else (Rv, two)
        P = core_pose(lt=tuple(lt), lt_p=tuple(lt_p), ut=tuple(ut), head=None, head_add=tuple(head), R=Rx, L=Lv,
                      feet=feet, legs=legs, weapon=weapon, two_hand=two_x)
        if point_toes:                      # high in the air the toes point along the shin instead of staying level
            for S_ in ("Right", "Left"):
                P[S_ + "Foot"] = {"r": [-22.0, 0.0, 0.0]}
        if abs(fm) > 30:
            break
        lo, _ = lowest(fk(strip(P)))
        if lo < FLOOR - 0.06:
            lt_p[1] += (FLOOR - 0.02) - lo
            continue
        if not legs and not air and _splay(P) > MAX_SPLAY:
            lt_p[1] += 0.1
            continue
        break
    return P, air


# ================================================================================================ beats
class FX(dict):
    """An effect cue: FX("ring", radius=40, dur=1.2, color="main", ...). Fired when its beat arrives (+ delay=).
    at="VFX_Name" names its marker (several cues may share one); otherwise the compiler names it."""

    def __init__(self, fx, **kw):
        super().__init__(fx=fx, **kw)


class K:
    """One beat of a clip.

    K(dt, spec, ease="out", hold=0, tremble=0, snap=0, hitstop=0, spin=0, flip=0, mark=None, hit=None, fx=None,
      label=None)

    dt        seconds to travel from the previous beat to this pose (the first beat of a clip may use 0).
    ease      how it ARRIVES: "out" (fast then settle, default), "in" (slow then fast: a drop or a fall),
              "inout" (smooth), "linear", "const" (snap with no in-between: the ???'s skipped frames),
              "elastic", "bounce".
    snap      0..0.3: overshoot this much past the pose, then settle back (0.07 s). The whip of a strike.
    hitstop   seconds frozen (with a micro-shake) right after arriving: the hit-stop of an impact.
    hold      seconds to stay in the pose after arriving (after the hitstop).
    tremble   degrees of shaking during the hold: power gathering, straining, a beam pouring out.
    spin      degrees the whole body turns (yaw, + = to its left) during the travel. Use multiples of 360 for full
              turns (720 = two turns); the body keeps facing forward afterwards.
    flip      degrees the whole body pitches during the travel (-360 = a forward somersault, +360 a back flip).
              Needs airtime: give this pose (and the one before) lt_p y >= 1.5 and air=True.
    mark      marker name or list ("Release", "Teleport", "ModelSwap", "IFrameStart", "SFX_Boom", "VFX_Name"...),
              placed at arrival; "Name@+0.2" offsets it.
    hit       True: a damage window (HitStart at arrival, HitEnd after the hitstop/hold, at least 0.1 s later);
              or (start_offset, end_offset) in seconds from arrival.
    fx        list of FX cues fired at arrival (each may carry delay=).
    label     name this beat ("gather" marks where the hold loop lives; "release" where the hold version resumes).
    sfx       v5: list of SFX cues (or sound ids) played at arrival: the kit's signature sounds. Generic whooshes,
              impacts by tier, landings and so on are added automatically from the markers and effect cues.
    tier      v5: hitstop tier of this contact ("Light" "Medium" "Heavy" "Ultimate"); default from hitstop=.
    payoff    v5: True when this hit cashes in a setup (a Payoff marker: extra freeze, the kit's payoff sting).
    """

    EASE = {"out": ("Cubic", "Out"), "in": ("Cubic", "In"), "inout": ("Cubic", "InOut"), "linear": ("Linear", "In"),
            "const": ("Constant", "In"), "elastic": ("Elastic", "Out"), "bounce": ("Bounce", "Out")}

    def __init__(self, dt, spec, ease="out", hold=0.0, tremble=0.0, snap=0.0, hitstop=0.0, spin=0.0, flip=0.0,
                 mark=None, hit=None, fx=None, label=None, sfx=None, tier=None, payoff=False):
        assert ease in K.EASE, f"unknown ease {ease}"
        assert tier in (None, "Light", "Medium", "Heavy", "Ultimate"), f"unknown hitstop tier {tier}"
        self.dt, self.spec, self.ease = float(dt), spec, ease
        self.hold, self.tremble, self.snap, self.hitstop = float(hold), float(tremble), float(snap), float(hitstop)
        self.spin, self.flip = float(spin), float(flip)
        self.mark = [mark] if isinstance(mark, str) else list(mark or [])
        self.hit = hit
        self.fx = list(fx or [])
        self.label = label
        self.sfx = [SFX(x) if isinstance(x, str) else x for x in (sfx or [])]
        self.tier, self.payoff = tier, bool(payoff)

    def copy(self, **kw):
        k = K(self.dt, self.spec, self.ease, self.hold, self.tremble, self.snap, self.hitstop, self.spin, self.flip,
              list(self.mark), self.hit, [dict(f) for f in self.fx], self.label, [dict(x) for x in self.sfx],
              self.tier, self.payoff)
        for a, v in kw.items():
            setattr(k, a, v)
        return k


class SFX(dict):
    """v5 sound cue: SFX("musashi/bell", delay=0.0, vol=1.0). The id is "<kit>/<sound>" from the kit's sound palette
    (v4/plans/<Slug>.json "sounds") or "shared/<sound>" from the shared library (SHARED_SOUNDS). It fires at the beat
    it sits on (+ delay); its marker is named for you unless at= names one."""

    def __init__(self, sound, **kw):
        super().__init__(sound=sound, **kw)


class Cut:
    """v5 stage boundary inside a tap's beats: Clip([K..., K..., Cut("Chasing Spark", window=0.6, on_hit=True), K...]).

    The beats before it are a stage the player commits to; the beats after it play only if the key is pressed again
    inside `window` seconds (the recast). on_hit=True: the recast only opens if the stage before it connected.
    refund: share of the cooldown returned when the player stops before this stage (default 0.2 for the first cut).
    strike / motion: what this stage's hits do and how the caster travels, when they differ from the move's.
    reoffer: seconds (over the window, up to 30) the recast stays available after the caster leaves the ready pose:
    they can walk and use other moves meanwhile, and PowerStages keeps the prompt up (a sword stuck in the ground
    waiting 4 s to be pulled, a blueprint waiting 20 s). The window stays the time the clip holds the ready pose.
    notes: one line saying what the recast does (it goes into the manifest and Ability_Upgrades.md)."""
    label, hold, tremble, dt, spec = None, 0.0, 0.0, 0.0, None
    marks_here = ("StageEnd",)

    def __init__(self, name, window=0.7, on_hit=False, refund=None, strike=None, motion=None, notes="",
                 reoffer=None):
        assert 0.3 <= window <= 1.5, f"recast window {window} outside 0.3-1.5 s"
        assert reoffer is None or window < reoffer <= 30, f"recast reoffer {reoffer}: more than the window, up to 30 s"
        self.reoffer = None if reoffer is None else float(reoffer)
        self.name, self.window, self.on_hit, self.refund = name, float(window), bool(on_hit), refund
        self.strike, self.motion, self.notes = strike, motion, notes


class Tail:
    """v5: everything after it is the tail, the flourish any input cancels (resheathe, dusting off, the held finish).
    The stage before it ends here (StageEnd + TailStart markers)."""
    label, hold, tremble, dt, spec = None, 0.0, 0.0, 0.0, None
    marks_here = ("StageEnd", "TailStart")

    def __init__(self, notes=""):
        self.notes = notes


class _At:
    """Internal: markers at the current time of the beat list."""
    label, hold, tremble, dt, spec = None, 0.0, 0.0, 0.0, None

    def __init__(self, *names):
        self.marks_here = tuple(names)


def _is_beat(b):
    return isinstance(b, K)


class Clip:
    """A clip. mask="upper" (v5) keys only the upper body: an overlay that plays over walking (Ripen, a swollen
    chest), compiled from full poses with the legs dropped."""

    def __init__(self, beats, loop=False, notes="", end_rest=True, priority="Action", mask="full"):
        assert mask in ("full", "upper"), mask
        self.beats, self.loop, self.notes, self.end_rest, self.priority = list(beats), loop, notes, end_rest, priority
        self.mask = mask


class Move:
    """One ability. charge/release: Clip, "auto" (built from the tap's "gather" / "release" beats) or None.

    v5: the tap may contain Cut(...) (recast stages) and Tail() (the cancellable ending). variants={"Water": Clip or
    Move(tap=Clip, strike=, motion=)}
    are alternative taps chosen by kit state (selector names it, e.g. "ring"; tap_variant names the state the plain
    tap stands for, e.g. "Earth"): written as <Kit>_<Key>_<Variant>.
    long_lock="reason" allows a stage 1 over the LOCK limit (a warning instead of an error).
    release_strike / release_motion: the hold version's own hits and travel, when they differ from the tap's (their
    markers must be in the release clip). release_motion=False: the hold version stays put."""

    def __init__(self, tap, charge="auto", release="auto", strike=None, motion=None, hold_fx=None, notes="",
                 variants=None, selector=None, tap_variant=None, long_lock=None, release_strike=None,
                 release_motion=None):
        self.release_strike, self.release_motion = release_strike, release_motion
        self.tap, self.charge, self.release = tap, charge, release
        self.strike, self.motion, self.hold_fx, self.notes = strike, motion, hold_fx, notes
        self.variants, self.selector, self.long_lock = dict(variants or {}), selector, long_lock
        self.tap_variant = tap_variant


class Extra:
    """v5: a clip the design needs beyond the moves. role: "m1_hold" (the hold-M1 attack), "passive" (a passive's
    action: a parry catch, a disguise idle), "overlay" (upper body over locomotion, Clip(mask="upper")), "form" (a
    transformed form's M1 or movement), "outcome" (what happens when a move is interrupted or lands specially),
    "loop" (an open-ended held state: aiming, conducting). key="X" ties it to that move. Written as
    <Kit>_<key>_<name> (or <Kit>_<name> without a key)."""

    def __init__(self, name, clip, role, key=None, strike=None, motion=None, notes=""):
        assert role in EXTRA_ROLES, f"unknown extra role {role}"
        assert re.match(r"^[A-Za-z][A-Za-z0-9]*$", name), f"extra name {name!r}: letters and digits only"
        self.name, self.clip, self.role, self.key = name, clip, role, key
        self.strike, self.motion, self.notes = strike, motion, notes or clip.notes


class Kit:
    def __init__(self, name, M1, Z, X, C, V, F, Awaken, notes="", extras=None):
        self.name, self.M1, self.notes = name, list(M1), notes
        self.moves = {"Z": Z, "X": X, "C": C, "V": V, "F": F}
        self.Awaken = Awaken
        self.extras = list(extras or [])


# ---- what the ability does to the world (read by game code; PowerVFX never moves anyone) -------------------------
def dash(frm, to, dist):
    """The root travels `dist` studs forward between two markers."""
    return {"type": "dash", "from": frm, "to": to, "dist": float(dist)}


def leap(frm, to, dist, height):
    """A jump arc: `dist` forward, `height` up, between two markers."""
    return {"type": "leap", "from": frm, "to": to, "dist": float(dist), "height": float(height)}


def hop(frm, height, dur):
    return {"type": "hop", "from": frm, "height": float(height), "dur": float(dur)}


def rise(frm, to, height, hold=0.8):
    """Float straight up `height` studs between two markers and hang there `hold` seconds."""
    return {"type": "rise", "from": frm, "to": to, "height": float(height), "hold": float(hold)}


def teleport(frm, dist):
    return {"type": "teleport", "from": frm, "dist": float(dist)}


def strike(shape, knock="back", power=10.0, at=None, **kw):
    """What the hits do: shape "cone" (reach, angle) | "line" (reach, width) | "circle" (radius, centre=studs ahead)
    | "point"; knock "back" | "up" | "down" | "pull" | "none". `at` defaults to the first HitStart; the compiler fills
    `times` from every HitStart marker of the clip (one damage tick per hit window).
    damage=False: a harmless hit window (a nudge, a blessing, a trap arming): game code applies the effect at that
    moment but deals no damage and no hitstop. It holds for every hit window of that stage or clip."""
    d = {"shape": shape, "knock": knock, "power": float(power)}
    if at:
        d["at"] = at
    d.update(kw)
    return d


# ================================================================================================ v5 sound
# The shared library every kit draws on. Kit sounds ("<kit>/<name>") come from v4/plans/<Slug>.json "sounds".
# group: telegraph (the warning, 3D, 40-60 studs), swing, impact, payoff, state, loop, voice.
SHARED_SOUNDS = {
    "shared/impact_light": ("impact", "Short dry hit: M1s and flurry ticks."),
    "shared/impact_medium": ("impact", "Solid hit with a low thump: most move hits."),
    "shared/impact_heavy": ("impact", "Big hit with a bass drop and debris tail: launches, pins, grabs."),
    "shared/impact_ultimate": ("impact", "Huge hit with a sub-bass boom and a ringing tail: F and Awakening finishers."),
    "shared/whoosh_light": ("swing", "Quick air cut."),
    "shared/whoosh_heavy": ("swing", "Long, heavy swing through the air."),
    "shared/dash": ("swing", "Rushing dash with a cloth flap."),
    "shared/launch": ("swing", "Spring-up whoosh: a jump or a rise."),
    "shared/hop": ("swing", "Small bound."),
    "shared/land": ("swing", "Feet hitting the ground hard, dust."),
    "shared/teleport": ("swing", "Air snapping shut where the body was."),
    "shared/grab": ("impact", "Cloth bunching in a fist."),
    "shared/throw": ("swing", "Heave and a long whoosh."),
    "shared/release": ("swing", "A shot or a throw leaving the hand."),
    "shared/charge": ("telegraph", "Rising hum while power gathers: the generic warning."),
    "shared/ult_build": ("telegraph", "Wide, rising drone under an ultimate's gather: heard across the arena."),
    "shared/shockwave": ("impact", "Expanding thoom."),
    "shared/pillar": ("impact", "Column roar, up or down."),
    "shared/beam": ("loop", "Beam pour: a sustained roar."),
    "shared/thunder": ("impact", "Sharp lightning crack."),
    "shared/blast": ("impact", "Cone blast: a short roar."),
    "shared/wind": ("swing", "Spinning gust."),
    "shared/meteor": ("impact", "Falling whistle and impacts."),
    "shared/rumble": ("impact", "Ground cracking and rocks."),
    "shared/summon": ("state", "Portal opening, something arriving."),
    "shared/guard": ("state", "Shield up: a glassy ring."),
    "shared/tether": ("swing", "A line snapping taut."),
    "shared/zone": ("loop", "Low hum while a zone stays on the ground."),
    "shared/aura": ("state", "A power-up swell."),
    "shared/wave": ("impact", "A wave breaking."),
    "shared/model_swap": ("state", "The change: a bright swell and a pop."),
    "shared/payoff": ("payoff", "Generic payoff sting (kits replace it with their own)."),
    "shared/recast_tick": ("state", "UI: soft tick while a recast window is open (local player only)."),
    "shared/stage_cancel": ("state", "UI: tiny cut-off whoosh when a tail is cancelled."),
}
_FX_SOUND = {"slash": "shared/whoosh_heavy", "ring": "shared/shockwave", "pillar": "shared/pillar",
             "beam": "shared/beam", "lightning": "shared/thunder", "cone": "shared/blast", "cyclone": "shared/wind",
             "meteor": "shared/meteor", "cracks": "shared/rumble", "debris": "shared/rumble",
             "spikes": "shared/rumble", "summon": "shared/summon", "shield": "shared/guard",
             "tether": "shared/tether", "zone": "shared/zone", "aura": "shared/aura", "charge": "shared/charge",
             "field": "shared/ult_build", "lift": "shared/ult_build", "rays": "shared/ult_build"}
_MARK_SOUND = {"Land": "shared/land", "Teleport": "shared/teleport", "GrabStart": "shared/grab",
               "Throw": "shared/throw", "Release": "shared/release", "ModelSwap": "shared/model_swap",
               "VFX_Dash": "shared/dash", "VFX_Lunge": "shared/dash", "VFX_Jump": "shared/launch",
               "VFX_Rise": "shared/launch", "VFX_Bound": "shared/hop"}


def sound_group(sound, palette=None):
    if sound in SHARED_SOUNDS:
        return SHARED_SOUNDS[sound][0]
    if palette and sound in palette:
        return palette[sound].get("group", "swing")
    return "swing"


def auto_sounds(markers, cues, kit_id, key=None):
    """The baseline sound cues of a clip, from its markers and effect cues: impacts by hitstop tier, the kit's payoff
    sting, whooshes, landings, an ultimate build, the kit's hero sound on a set-piece. -> [{at, t, sound}]."""
    out = []
    for m in markers:
        nm, t = m["name"], m["t"]
        snd = None
        if nm.startswith("Hitstop_"):
            snd = "shared/impact_" + nm.split("_", 1)[1].lower()
        elif nm == "Payoff":
            snd = kit_id + "/payoff"
        elif nm in _MARK_SOUND:
            snd = _MARK_SOUND[nm]
        if snd:
            out.append({"at": nm, "t": t, "sound": snd})
    for c in cues:
        fx = c.get("fx")
        snd = _FX_SOUND.get(fx)
        if fx == "hero":
            snd = "%s/hero_%s" % (kit_id, key or "X")
        if snd:
            t = next((m["t"] for m in markers if m["name"] == c["at"]), None)
            out.append({"at": c["at"], "t": t, "sound": snd})
    seen, res = set(), []
    for o in sorted(out, key=lambda o: (o["t"] if o["t"] is not None else 0.0)):
        k = (o["at"], o["sound"])
        if k not in seen:
            seen.add(k)
            res.append(o)
    return res


# ================================================================================================ compiler
def _shake_spec(spec, amp, sign):
    """Tremble offset applied at the spec level (so feet stay planted)."""
    s = dict(spec)
    s["ut"] = tuple(a + b for a, b in zip(spec.get("ut", (0, 0, 0)), (amp * 0.6 * sign, amp * 0.35 * sign,
                                                                         -amp * 0.5 * sign)))
    s["head"] = tuple(a + b for a, b in zip(spec.get("head", (0, 0, 0)), (-amp * 0.4 * sign, amp * 0.3 * sign, 0)))
    lp = spec.get("lt_p", (0, 0, 0))
    s["lt_p"] = (lp[0] + 0.012 * amp * sign, lp[1] - 0.02 * amp * (1 + sign) / 2, lp[2])
    for side in ("R", "L"):
        a = spec.get(side)
        if a and len(a) == 4:
            j = np.array(a[:3]) + np.array((0.02, 0.03, -0.015)) * amp * sign * (1 if side == "R" else -1)
            s[side] = (float(j[0]), float(j[1]), float(j[2]), a[3])
    return s


class _Ph:
    """One key in the making: time, solved pose, the easing that ARRIVES here, overlap allowed, and (for keys the
    floor pass may split) the spec it was solved from plus the spin/flip offsets in force."""
    __slots__ = ("t", "P", "ease", "ok", "spec", "off")

    def __init__(self, t, P, ease, ok=True, spec=None, off=None):
        self.t, self.P, self.ease, self.ok, self.spec, self.off = round(t, 4), P, ease, ok, spec, off


def _lerp_pose(A, B, a):
    out = {}
    for j in set(A) | set(B):
        if j.startswith("_"):
            continue
        va, vb = A.get(j, B.get(j)), B.get(j, A.get(j))
        e = {"r": [x + (y - x) * a for x, y in zip(va["r"], vb["r"])]}
        if "p" in va or "p" in vb:
            pa, pb = va.get("p", [0, 0, 0]), vb.get("p", [0, 0, 0])
            e["p"] = [x + (y - x) * a for x, y in zip(pa, pb)]
        out[j] = e
    return out


_EASE_SPLIT = {"out": ("out", "linear"), "in": ("linear", "in"), "inout": ("in", "out"), "linear": ("linear", "linear")}


def _ease_frac(ease, u):
    style, direc = K.EASE[ease]
    return _core_ease(u, style, direc)


class _Builder:
    """Turns beats into phases (keys) + markers + fx cues."""

    def __init__(self, ctx, name, kind="tap", offs=(0.0, 0.0)):
        self.ctx, self.name, self.kind = ctx, name, kind
        self.phases = []
        self.markers = []
        self.cues = []          # (t, FX copy, the original FX: so a compiled name can be written back)
        self.sfx = []           # (t, SFX copy)
        self.labels = {}
        self.airborne = False
        self.yaw_off = float(offs[0])
        self.pitch_off = float(offs[1])
        self.cut_offs = []      # (yaw, pitch) in force at each Cut, so a stage clip can start where the last ended
        self.cut_times = []     # when each Cut falls (the stage before it ends there)
        self.resolved = []      # after compiling: (t, cue with its marker name) and (t, sound cue)
        self.resolved_sfx = []

    def _solve(self, spec, spin=0.0, flip=0.0):
        P, air = solve(spec, self.ctx, spin=spin + self.yaw_off, flip=flip + self.pitch_off)
        self.airborne |= air
        return P

    def add(self, t, spec, ease, ok=True, spin=0.0, flip=0.0, fix=True):
        P = self._solve(spec, spin, flip)
        off = (spin + self.yaw_off, flip + self.pitch_off)
        self.phases.append(_Ph(t, P, ease, ok, spec if fix else None, off))
        return P

    def add_pose(self, t, P, ease, ok=True):
        self.phases.append(_Ph(t, P, ease, ok))

    def run(self, beats, start_spec, t0=0.0):
        t = t0
        prev = start_spec
        real = [b for b in beats if _is_beat(b)]
        if not real or real[0].dt > 0:
            self.add(t, start_spec, "linear")
        for i, b in enumerate(beats):
            if not _is_beat(b):                     # v5 stage sentinels: Cut, Tail, _At
                for m in b.marks_here:
                    self.markers.append((t, m))
                if isinstance(b, Cut):
                    self.cut_offs.append((self.yaw_off % 360.0, self.pitch_off % 360.0))
                    self.cut_times.append(t)
                continue
            if b.label:
                self.labels[b.label] = (t + b.dt, i)
            turns = max(abs(b.spin), abs(b.flip))
            if turns > 1 and b.dt > 0:
                n = max(2, int(math.ceil(turns / 80.0)))
                for k in range(1, n):
                    f = k / n
                    self.add(t + b.dt * f, lerp_spec(prev, b.spec, f), "linear", ok=False, spin=b.spin * f,
                             flip=b.flip * f, fix=False)
                self.yaw_off += b.spin
                self.pitch_off += b.flip
                t += b.dt
                self.add(t, b.spec, "linear", ok=False)
            else:
                t += b.dt
                if b.snap > 0 and b.dt > 0:
                    self.add(t, scale_spec(prev, b.spec, 1.0 + b.snap), b.ease)
                    t += 0.07
                    self.add(t, b.spec, "out", ok=False)
                else:
                    self.add(t, b.spec, b.ease if b.dt > 0 else "linear")
            arrive = t
            for m in b.mark:
                off = 0.0
                if "@" in m:
                    m, o = m.split("@")
                    off = float(o)
                self.markers.append((arrive + off, m))
            for c0 in b.fx:
                c = dict(c0)
                self.cues.append((max(0.0, arrive + float(c.pop("delay", 0.0))), c, c0))
            for s0 in b.sfx:
                sx = dict(s0)
                self.sfx.append((max(0.0, arrive + float(sx.pop("delay", 0.0))), sx))
            hs = b.hitstop
            # v5: a contact beat gets a Hitstop_<Tier> marker; game code freezes both fighters on contact only
            contact = (b.hit is not None and b.hit is not False) or any(
                m.split("@")[0] in CONTACT_MARKS for m in b.mark)
            if contact:
                a0 = float(b.hit[0]) if isinstance(b.hit, (tuple, list)) else 0.0
                tier = b.tier or hitstop_tier(hs, self.kind)
                self.markers.append((max(0.0, arrive + a0), "Hitstop_" + tier))
                if b.payoff:
                    self.markers.append((max(0.0, arrive + a0), "Payoff"))
                hs = 0.0
            if hs > 0:
                n = max(2, int(round(hs / 0.04)))
                for k in range(1, n + 1):
                    sgn = 1 if k % 2 else -1
                    self.add(t + hs * k / n, _shake_spec(b.spec, 0.9 if k < n else 0.0, sgn), "linear", ok=False,
                             fix=(k == n))
                t += hs
            if b.hold > 0:
                if b.tremble > 0:
                    n = max(2, int(round(b.hold / 0.07)))
                    for k in range(1, n + 1):
                        sgn = 1 if k % 2 else -1
                        amp = b.tremble if k < n else 0.0
                        self.add(t + b.hold * k / n, _shake_spec(b.spec, amp, sgn), "linear", ok=False,
                                 fix=(k == n))
                else:
                    self.add(t + b.hold, b.spec, "linear", ok=False)
                t += b.hold
            if b.hit is not None and b.hit is not False:
                if b.hit is True:
                    a0, a1 = 0.0, max(hs + b.hold, 0.1)
                else:
                    a0, a1 = float(b.hit[0]), float(b.hit[1])
                self.markers.append((max(0.0, arrive + a0), "HitStart"))
                self.markers.append((arrive + a1, "HitEnd"))
            prev = b.spec
        return t, prev

    def floor_fix(self, depth=3):
        """Where the straight interpolation between two keys would push a foot or knee through the floor, add an
        in-between key solved with IK (feet re-planted, a moving foot lifted into a step). The easing is split so the
        timing stays close to the original curve."""
        for _ in range(depth):
            ph = sorted(self.phases, key=lambda p: p.t)
            new = []
            for A, B in zip(ph, ph[1:]):
                if A.spec is None or B.spec is None or B.ease not in _EASE_SPLIT or B.t - A.t < 0.04:
                    continue
                if A.off != B.off:
                    continue
                worst = 0.0
                for u in (0.2, 0.4, 0.6, 0.8):
                    lo, _ = lowest(fk(_lerp_pose(strip(A.P), strip(B.P), _ease_frac(B.ease, u))))
                    worst = max(worst, (FLOOR - 0.05) - lo)
                turn = max((rot_angle(euler(A.P[j]["r"]), euler(B.P[j]["r"])) for j in A.P
                            if not j.startswith("_") and j in B.P and j != "LowerTorso"), default=0.0)
                if worst <= 0 and turn <= 135:
                    continue
                a = _ease_frac(B.ease, 0.5)
                sp = lerp_spec(A.spec, B.spec, a)
                fa, fb = A.spec.get("feet") or stand(), B.spec.get("feet") or stand()
                feet = dict(sp.get("feet") or stand())
                for side in ("R", "L"):
                    pa, pb = _foot5(fa[side]), _foot5(fb[side])
                    moved = math.hypot(pa[0] - pb[0], pa[1] - pb[1])
                    if moved > 0.3:
                        v = list(_foot5(feet[side]))
                        v[2] = max(v[2], min(0.6, 0.2 + 0.2 * moved))
                        feet[side] = tuple(v)
                sp["feet"] = feet
                P, air = solve(sp, self.ctx, spin=A.off[0], flip=A.off[1])
                e1, e2 = _EASE_SPLIT[B.ease]
                new.append(_Ph((A.t + B.t) / 2, P, e1, True, sp, A.off))
                B.ease = e2
            if not new:
                return
            self.phases += new


def _anim_from(builder, group, name, length, loop, priority, weapon, style, notes, flags, mask="full"):
    a = Anim(group, name, length, loop=loop, priority=priority, mask=mask, weapon=weapon, style=style,
             notes=notes, overlap=True, grounded=False, airborne=True,     # floor: checked by _floor_check instead
             damaging=flags.get("damaging"), projectile=flags.get("projectile"),
             lead={"core": 0.0, "torso": 0.015, "head": -0.025})       # root + legs stay on the IK-checked times
    # Roblox: a key's easing shapes the motion from that key to the NEXT one, so shift "arrive" easings back a key
    ph = sorted(builder.phases, key=lambda p: p.t)
    for i, p in enumerate(ph):
        style_, dir_ = K.EASE[ph[i + 1].ease] if i + 1 < len(ph) else ("Linear", "In")
        P = p.P if mask == "full" else {j: v for j, v in p.P.items() if j in UPPER_JOINTS or j.startswith("_")}
        a.k(min(p.t, length), P, ease=style_, dir=dir_, hold=not p.ok)
    for t, m in builder.markers:
        a.m(min(max(t, 0.0), length), m)
    return a


def _floor_check(d, n=60):
    """Nothing may go through the floor at any moment (sampled as the previews play it)."""
    tr = _core_tracks(d)
    L = d["length"]
    worst, where = 0.0, None
    for i in range(n + 1):
        t = L * i / n
        lo, _, wj = lowest(fk(_core_pose_at(d, t, tr)), True)
        if FLOOR - lo > max(0.12, worst):
            worst, where = FLOOR - lo, f"{t:.2f} ({wj})"
    return [f"body through floor by {worst:.2f} at t={where}"] if where else []


def _style_of(ctx):
    return STYLE_TAG[ctx.grade]


class Compiled:
    def __init__(self):
        self.files = []         # (group, name, json dict, warnings)
        self.manifest = {}
        self.recipes = {}       # key -> dict(layers=[...], hold=[...], strike, motion, clip names)
        self.warnings = []
        self.sounds = {}        # v5: clip name -> [{at, t, sound, auto?}]


def _compile_clip(ctx, group, name, clip, kind, flags, start=REST, offs=(0.0, 0.0), assign=False):
    """-> (json dict, warnings, fx cues, builder, sound cues). assign=True writes each compiled VFX marker name back
    into the kit's FX cue, so the stage clips cut from this clip fire the same layers on the same marker names."""
    LAST_SEED["R"] = LAST_SEED["L"] = None      # IK continuity restarts per clip: reproducible output
    b = _Builder(ctx, name, kind, offs)
    t, last = b.run(clip.beats, start)
    if clip.loop:
        first = sorted(b.phases, key=lambda p: p.t)[0]
        if abs(b.yaw_off) > 1 or abs(b.pitch_off) > 1:
            b.add_pose(t - 0.002, sorted(b.phases, key=lambda p: p.t)[-1].P, "linear", ok=False)
        b.yaw_off = b.pitch_off = 0.0
        t = max(t, 0.2)
        b.phases.append(_Ph(t, first.P, "inout", False, first.spec, first.off))
    elif clip.end_rest:
        rest_spec = REST if not ctx.outer else tweak(REST, ground=False)
        t += 0.38
        b.add(t, rest_spec, "inout")
    b.floor_fix()
    length = round(t, 3)
    for a_, b_ in (("IFrameStart", "IFrameEnd"), ("ParryStart", "ParryEnd"), ("SuperArmorStart", "SuperArmorEnd"),
                   ("GrabStart", "GrabEnd")):
        na = sum(1 for _, m in b.markers if m == a_)
        nb = sum(1 for _, m in b.markers if m == b_)
        if nb > na:                         # a release or stage clip that starts after the window opened
            b.markers.append((0.0, a_))
        elif na > nb:
            b.markers.append((max(0.0, length - 0.02), b_))
    # resolve fx cue markers
    cues = []
    auto = 0
    named = {}                                  # cues at the same moment share one marker
    vk = re.sub(r"[^A-Za-z0-9]", "", "tap" if kind in ("stage", "variant") else kind)
    taken = {at for _, c, _ in b.cues for at in [c.get("at")] if at}
    for ct, c, orig in sorted(b.cues, key=lambda x: x[0]):
        at = c.pop("at", None)
        if not at:
            key_t = round(ct, 3)
            if key_t not in named:
                auto += 1
                while "VFX_%s_%d" % (vk, auto) in taken:
                    auto += 1
                named[key_t] = "VFX_%s_%d" % (vk, auto)
            at = named[key_t]
            if assign:
                orig["at"] = at
        if not any(abs(mt - ct) < 1e-4 and mn == at for mt, mn in b.markers):
            b.markers.append((ct, at))
        c["at"] = at
        cues.append(c)
        b.resolved.append((ct, c))
    # v5 sound cues: on a marker already at that moment, else on their own SFX_ marker
    sounds = []
    n_s = 0
    for st, sx in sorted(b.sfx, key=lambda x: x[0]):
        at = sx.pop("at", None)
        if not at:
            same = [mn for mt, mn in b.markers if abs(mt - st) < 1e-3 and (mn.startswith("VFX_") or
                                                                           mn.startswith("SFX_"))]
            if same:
                at = same[0]
            else:
                n_s += 1
                at = "SFX_%s_%d" % (vk, n_s)
                b.markers.append((st, at))
        elif not any(mn == at for _, mn in b.markers):
            b.markers.append((st, at))
        sounds.append(dict(sx, at=at, t=round(st, 3)))
    b.resolved_sfx = [(x["t"], x) for x in sounds]
    d, warns = _finish(ctx, group, name, b, length, clip.loop, clip.priority, clip.notes, kind, flags,
                       getattr(clip, "mask", "full"), cues)
    return d, warns, cues, b, sounds


def _finish(ctx, group, name, b, length, loop, priority, notes, kind, flags, mask, cues):
    if any(c.get("fx") == "projectile" for c in cues):
        flags = dict(flags, projectile=True)       # validate() then requires a Release marker
    a = _anim_from(b, group, name, length, loop, priority, ctx.weapon if ctx.armed else "none",
                   _style_of(ctx), notes, flags, mask=mask)
    d = a.to_json()
    _unwrap(d)
    warns = a.warnings + a.validate(d)
    if mask == "full":
        warns += _floor_check(d)
    lo, hi = TARGET.get(kind, (0, 99))
    if not (lo - 1e-6 <= length <= hi + 1e-6):
        warns.append(f"length {length:.2f}s outside the target {lo}-{hi}s")
    return d, warns


_STAGE_MARKS = ("StageEnd", "TailStart", "RecastOpen", "RecastClose")


def _slice_clip(ctx, group, name, fb, t0, t1, kind, flags, notes, priority, window=None, ready=None):
    """v5: a stage clip cut out of the solved full tap (same poses, same marker names, same effect cues), from t0 to
    t1. A stage that can be followed by a recast (window=) holds a ready pose through its window (RecastOpen at its
    end, RecastClose after the window) and then returns to rest."""
    LAST_SEED["R"] = LAST_SEED["L"] = None
    eps = 1e-3
    nb = _Builder(ctx, name, kind)
    ph = sorted(fb.phases, key=lambda p: p.t)
    inside = [p for p in ph if t0 - eps <= p.t <= t1 + eps]
    if not inside or abs(inside[0].t - t0) > eps:
        before = [p for p in ph if p.t < t0]
        after = [p for p in ph if p.t > t0]
        A, B = before[-1], after[0]
        u = (t0 - A.t) / max(1e-6, B.t - A.t)
        f = _ease_frac(B.ease, u) if B.ease in K.EASE else u
        inside.insert(0, _Ph(t0, _lerp_pose(A.P, B.P, f), "linear", True, None, A.off))
    for p in inside:
        nb.phases.append(_Ph(max(0.0, p.t - t0), p.P, p.ease if p is not inside[0] else "linear", p.ok, p.spec,
                             p.off))
    nb.phases[0].t = 0.0
    def mine(t):        # what happens exactly at t0 belongs to the stage before
        return (t0 + eps < t or (t0 == 0 and t >= 0)) and t <= t1 + eps

    for t, m in fb.markers:
        if mine(t):
            nb.markers.append((max(0.0, t - t0), m))
    cues = [dict(c) for t, c in fb.resolved if mine(t)]
    sounds = [dict(x, t=round(t - t0, 3)) for t, x in fb.resolved_sfx if mine(t)]
    names = {m for _, m in nb.markers}
    cues = [c for c in cues if c["at"] in names]
    sounds = [x for x in sounds if x["at"] in names]
    length = t1 - t0
    if window is not None:
        last = inside[-1]
        nb.yaw_off, nb.pitch_off = last.off if last.off else (0.0, 0.0)
        nb.markers.append((length, "RecastOpen"))
        nb.add(length + window, ready, "inout")
        nb.markers.append((length + window, "RecastClose"))
        rest_spec = REST if not ctx.outer else tweak(REST, ground=False)
        nb.add(length + window + 0.38, rest_spec, "inout")
        length = length + window + 0.38
        nb.floor_fix()
    hs = sum(1 for _, m in nb.markers if m == "HitStart") - sum(1 for _, m in nb.markers if m == "HitEnd")
    for _ in range(max(0, hs)):
        nb.markers.append((min(length, t1 - t0 + 0.1), "HitEnd"))
    for a_, b_ in (("IFrameStart", "IFrameEnd"), ("ParryStart", "ParryEnd"), ("SuperArmorStart", "SuperArmorEnd"),
                   ("GrabStart", "GrabEnd")):
        na = sum(1 for _, m in nb.markers if m == a_)
        nbb = sum(1 for _, m in nb.markers if m == b_)
        if nbb > na:
            nb.markers.append((0.0, a_))
        elif na > nbb:
            nb.markers.append((max(0.0, min(length - 0.02, t1 - t0)), b_))
    length = round(length, 3)
    d, warns = _finish(ctx, group, name, nb, length, False, priority, notes, kind, flags, "full", cues)
    return d, warns, cues, nb, sounds


def _unwrap(d):
    """Write every joint's rotation in the Euler form closest to its previous key (same rotation, so Roblox plays
    it identically) - Euler-interpolating previews then don't flail between equivalent angles."""
    last = {}
    for k in d["keys"]:
        for j, v in k["pose"].items():
            if j == "LowerTorso":
                continue
            if j in last:
                v["r"] = [round(x, 1) + 0.0 for x in closest_euler(v["r"], last[j])]
            last[j] = v["r"]


def _first(d, names):
    for nm in names:
        ts = [m["t"] for m in d["markers"] if m["name"] == nm]
        if ts:
            return nm, min(ts)
    return None, None


def _auto_charge(tap, label="gather"):
    """A hold loop around the tap's `gather` beat: breathe, strain, tremble."""
    gb = None
    for b in tap.beats:
        if b.label == label:
            gb = b
    if gb is None:
        cands = [b for b in tap.beats if b.tremble > 0 or b.hold > 0.2]
        gb = cands[0] if cands else tap.beats[min(1, len(tap.beats) - 1)]
    g = gb.spec
    deeper = tweak(g, lt_p_add=(0, -0.12, 0), ut_add=(5, 0, 0), head_add=(6, 0, 0))
    lifted = tweak(g, lt_p_add=(0, 0.06, 0), ut_add=(-4, 4, 0))
    return Clip([K(0, g, mark="VFX_ChargeLoop"), K(0.42, deeper, ease="inout", hold=0.22, tremble=2.4),
                 K(0.42, lifted, ease="inout", hold=0.18, tremble=1.6)], loop=True,
                notes="Hold loop around the gather pose: breathing, straining, trembling.")


def _auto_release(tap, gather="gather", release="release"):
    """The hold version: start from the gather pose and play the tap from its `release` (or gather) beat on, bigger:
    holds x1.5, trembles x1.3, hit-stops x1.6, every effect 35% larger."""
    idx = None
    for i, b in enumerate(tap.beats):
        if b.label == release:
            idx = i
    if idx is None:
        for i, b in enumerate(tap.beats):
            if b.label == gather:
                idx = i + 1
    if idx is None:
        idx = 1
    beats = []
    for b in tap.beats[idx:]:
        if isinstance(b, Cut):              # holds have no recasts: the hold version plays straight through
            continue
        if not _is_beat(b):
            beats.append(b)
            continue
        fx = []
        for c in b.fx:
            c = dict(c)
            for k in ("radius", "size", "height", "length", "dist", "width", "range"):
                if k in c and isinstance(c[k], (int, float)) and k != "dist":
                    c[k] = round(c[k] * 1.35, 2)
            if "dur" in c:
                c["dur"] = round(c["dur"] * 1.25, 2)
            fx.append(c)
        beats.append(b.copy(hold=b.hold * 1.5, tremble=b.tremble * 1.3, hitstop=b.hitstop * 1.6, fx=fx))
    return Clip(beats, notes="Hold version: released from the gather pose, everything bigger and held longer.")


def _gather_spec(tap, label="gather"):
    for b in tap.beats:
        if b.label == label:
            return b.spec
    cands = [b for b in tap.beats if b.tremble > 0 or b.hold > 0.2]
    return (cands[0] if cands else tap.beats[min(1, len(tap.beats) - 1)]).spec


def _stages(beats):
    """Split a tap's beats at Cut / Tail. -> ([[cut_into_this_stage_or_None, beats], ...], tail_beats_or_None)"""
    stages, tail = [[None, []]], None
    for b in beats:
        if isinstance(b, Cut):
            assert tail is None, "a Cut after the Tail"
            stages.append([b, []])
        elif isinstance(b, Tail):
            assert tail is None, "two Tails in one clip"
            tail = []
        elif tail is not None:
            tail.append(b)
        else:
            stages[-1][1].append(b)
    return stages, tail


def _last_spec(beats, default):
    for b in reversed(beats):
        if _is_beat(b):
            return b.spec
    return default


def _plain(clip):
    """The clip without v5 sentinels (for the hold loop and the gather pose)."""
    return Clip([b for b in clip.beats if _is_beat(b)], clip.loop, clip.notes, clip.end_rest, clip.priority)


def _with_end(clip):
    """A clip with no Tail gets its StageEnd at the end of its beats."""
    if any(isinstance(b, Tail) for b in clip.beats):
        return clip
    return Clip(list(clip.beats) + [_At("StageEnd")], clip.loop, clip.notes, clip.end_rest, clip.priority,
                getattr(clip, "mask", "full"))


def _mtime(d, name, first=True):
    ts = [m["t"] for m in d["markers"] if m["name"] == name]
    return (round(min(ts), 3) if first else round(max(ts), 3)) if ts else None


def _part_strike(spec, d):
    """A move's strike for one stage / variant / extra clip: only when that clip has the hits it times."""
    if not spec:
        return None
    names = {m["name"] for m in d["markers"]}
    at = spec.get("at")
    if "HitStart" not in names and not (at and at in names):
        return None
    return _strike_times(spec, d)


def _part_motion(spec, d):
    if not spec:
        return None
    names = {m["name"] for m in d["markers"]}
    if spec.get("from") not in names or (spec.get("to") and spec["to"] not in names):
        return None
    return spec


def compile_kit(kit, data, quiet=True):
    """kit: Kit; data: that kit's entry in constellations_v3.json. Writes clips; returns Compiled."""
    grade = data["grade"]
    weapon = WEAPON.get(kit.name, "none")
    ctx = Ctx(grade, weapon, one_hand=kit.name in ONE_HAND_KITS)
    sl = kit_slug(kit.name, grade)
    kid = sl.lower()
    group = f"{GROUP_ROOT}/{GRADE_DIR[grade]}/{sl}"
    out = Compiled()
    moves_data = {m["key"]: m for m in data["moves"]}

    def write(name, clip, kind, flags, start=REST, offs=(0.0, 0.0), assign=False, key=None):
        d, warns, cues, b, sounds = _compile_clip(ctx, group, name, clip, kind, flags, start, offs, assign)
        out.files.append((group, name, d, warns))
        for w in warns:
            out.warnings.append(f"{name}: {w}")
        out.sounds[name] = [dict(x) for x in sounds] + [dict(x, auto=True) for x in
                                                         auto_sounds(d["markers"], cues, kid, key)]
        return d, cues, b

    man = {"grade": grade, "type": data.get("type"), "folder": group, "slug": sl, "weapon": weapon, "moves": {},
           "extras": {}}
    rec = {}
    # ---- M1 string
    m1_names, m1_hit_list = [], []
    for i, c in enumerate(kit.M1, 1):
        nm = f"{sl}_M1_{i}"
        d, cues, _ = write(nm, c, "M1", {"damaging": True}, key="M1")
        m1_names.append(nm)
        m1_hit_list.append(dict(clip=nm, layers=cues, length=d["length"],
                                hits=[m["t"] for m in d["markers"] if m["name"] == "HitStart"]))
    if len(kit.M1) != m1_hits(data):
        out.warnings.append(f"{sl}: M1 has {len(kit.M1)} clips but the kit's M1 text describes {m1_hits(data)} hits")
    man["moves"]["M1"] = {"name": "M1 string", "kind": "m1", "hits": len(m1_names), "clips": m1_names,
                          "choreo": [c.notes for c in kit.M1]}
    rec["M1"] = {"name": "M1 string", "clips": m1_names, "hits": m1_hit_list}
    # ---- Z X C V F
    for key, mv in kit.moves.items():
        md = moves_data[key]
        kind = "F" if key == "F" else "tap"
        nm = f"{sl}_{key}"
        dmg = {"damaging": md.get("damage_tier", 0) > 0}
        stages, tail = _stages(mv.tap.beats)
        d, cues, bfull = write(nm, _with_end(mv.tap), kind, dmg, key=key)
        entry = {"name": md["name"], "kind": md["kind"], "tap": nm, "charge": None, "release": None,
                 "length": d["length"], "choreo": mv.tap.notes or mv.notes}
        has_hold = bool((md.get("hold") or "").strip())
        r = {"name": md["name"], "clip": nm, "layers": cues, "hold": [], "length": d["length"],
             "markers": d["markers"]}
        # -- v5 stages: one clip per stage when the move has recasts (cut out of the solved tap); else the tap is
        #    its only stage
        st_list, st_rec = [], []
        if len(stages) == 1:
            st_list.append({"clip": nm, "name": md["name"], "length": d["length"], "lock": _mtime(d, "StageEnd"),
                            "tail_at": _mtime(d, "TailStart")})
        else:
            bounds = [0.0] + list(bfull.cut_times) + [d["length"]]
            for i, (cut_in, sbeats) in enumerate(stages):
                last = i == len(stages) - 1
                nxt = None if last else stages[i + 1][0]
                ready = None
                if nxt is not None:
                    ready = tweak(_last_spec(sbeats, REST), lt_p_add=(0, -0.04, 0), ut_add=(3, 0, 0))
                snm = f"{nm}_S{i + 1}"
                what = cut_in.notes if cut_in else (mv.tap.notes or mv.notes)
                ds, ws, cs, _nb, ss = _slice_clip(ctx, group, snm, bfull, bounds[i], bounds[i + 1], "stage", dmg,
                                                  "Stage %d of %d. %s" % (i + 1, len(stages), what), mv.tap.priority,
                                                  window=nxt.window if nxt else None, ready=ready)
                out.files.append((group, snm, ds, ws))
                for w in ws:
                    out.warnings.append(f"{snm}: {w}")
                out.sounds[snm] = [dict(x) for x in ss] + [dict(x, auto=True) for x in
                                                            auto_sounds(ds["markers"], cs, kid, key)]
                st = {"clip": snm, "name": cut_in.name if cut_in else md["name"], "length": ds["length"],
                      "lock": _mtime(ds, "StageEnd")}
                if cut_in:
                    st.update(on_hit=cut_in.on_hit, notes=cut_in.notes)
                    if getattr(cut_in, "reoffer", None):
                        st["reoffer"] = cut_in.reoffer
                if not last:
                    refund = nxt.refund if nxt.refund is not None else (0.2 if i == 0 else 0.1)
                    st.update(window=nxt.window, recast_open=_mtime(ds, "RecastOpen"),
                              recast_close=_mtime(ds, "RecastClose"), refund_if_stopped=refund)
                else:
                    st["tail_at"] = _mtime(ds, "TailStart")
                st_list.append(st)
                sspec = (cut_in.strike if cut_in and cut_in.strike else mv.strike)
                mspec = (cut_in.motion if cut_in and cut_in.motion else mv.motion)
                st_rec.append({"clip": snm, "layers": cs, "markers": ds["markers"],
                               "strike": _part_strike(sspec, ds), "motion": _part_motion(mspec, ds)})
        entry["stages"] = st_list
        entry["recast"] = len(stages) > 1
        entry["tail_at"] = _mtime(d, "TailStart")
        if st_rec:
            r["stages"] = st_rec
        if key in LOCK:
            lock = st_list[0]["lock"]
            if lock is not None and lock > LOCK[key] + 1e-6:
                if mv.long_lock:
                    out.warnings.append(f"{nm}: long stage 1 ({lock:.2f}s, limit {LOCK[key]}s) allowed: "
                                        f"{mv.long_lock}")
                else:
                    out.warnings.append(f"{nm}: stage 1 lock {lock:.2f}s over the {LOCK[key]}s limit "
                                        f"(re-time it, or Cut it into a recast)")
            if tail is None:
                out.warnings.append(f"{nm}: no Tail() (the cancellable ending)")
        # -- v5 variants (a different tap chosen by kit state)
        if mv.variants:
            entry["selector"] = mv.selector
            entry["variants"], r["variants"] = {}, {}
            if mv.tap_variant:
                entry["variants"][mv.tap_variant] = {"clip": nm, "length": d["length"], "lock": st_list[0]["lock"],
                                                     "tail_at": _mtime(d, "TailStart"), "notes": mv.tap.notes}
            for vname, vmove in mv.variants.items():
                vclip = vmove.tap if isinstance(vmove, Move) else vmove
                vstrike = (vmove.strike if isinstance(vmove, Move) and vmove.strike else mv.strike)
                vmotion = (vmove.motion if isinstance(vmove, Move) and vmove.motion else mv.motion)
                vs, _vt = _stages(vclip.beats)
                assert len(vs) == 1, f"{nm} variant {vname}: variants take a Tail but no Cut"
                vn = f"{nm}_{vname}"
                dv, cv, _ = write(vn, _with_end(vclip), "variant", dmg, key=key)
                entry["variants"][vname] = {"clip": vn, "length": dv["length"], "lock": _mtime(dv, "StageEnd"),
                                            "tail_at": _mtime(dv, "TailStart"), "notes": vclip.notes}
                r["variants"][vname] = {"clip": vn, "layers": cv, "markers": dv["markers"],
                                        "strike": _part_strike(vstrike, dv), "motion": _part_motion(vmotion, dv)}
                lk = _mtime(dv, "StageEnd")
                if key in LOCK and lk is not None and lk > LOCK[key] + 1e-6 and not mv.long_lock:
                    out.warnings.append(f"{vn}: stage 1 lock {lk:.2f}s over the {LOCK[key]}s limit")
        # -- hold version (unchanged by stages)
        plain = _plain(mv.tap)
        if has_hold:
            ch = mv.charge if mv.charge not in ("auto", None) else (_auto_charge(plain) if mv.charge == "auto"
                                                                    else None)
            if ch is not None:
                g = _gather_spec(plain)
                dc, _cues_c, _ = write(nm + "_Charge", ch, "charge", {}, start=g, key=key)
                entry["charge"] = nm + "_Charge"
                entry["charge_length"] = dc["length"]
                if not any(m["name"] == "VFX_ChargeLoop" for m in dc["markers"]):
                    out.warnings.append(f"{nm}_Charge: no VFX_ChargeLoop marker")
            rl = mv.release if mv.release not in ("auto", None) else (_auto_release(mv.tap) if mv.release == "auto"
                                                                      else None)
            if rl is not None:
                g = _gather_spec(plain)
                dr, cues_r, _ = write(nm + "_Release", rl, "F_release" if key == "F" else "release", dmg,
                                      start=g, key=key)
                entry["release"] = nm + "_Release"
                entry["release_length"] = dr["length"]
                r["release_layers"] = cues_r
                r["release_markers"] = dr["markers"]
            r["hold"] = [dict(h) for h in (mv.hold_fx or [])]
        nmr, tr = _first(d, ("Release", "HitStart", "Teleport", "ModelSwap", "ParryStart"))
        entry["release_at"] = tr
        r["strike"] = _strike_times(mv.strike, d)
        if has_hold and r.get("release_markers"):
            rmk = {"markers": r["release_markers"]}
            r["release_strike"] = _strike_times(mv.release_strike or mv.strike, rmk)
            r["release_motion"] = (mv.release_motion or None if mv.release_motion is not None
                                   else _part_motion(mv.motion, rmk))
            have = {m["name"] for m in r["release_markers"]}
            for what, spec in (("release_strike", mv.release_strike), ("release_motion", mv.release_motion)):
                for k in ("at", "from", "to"):
                    v = spec.get(k) if spec else None
                    if v and v not in have:
                        out.warnings.append(f"{nm}_Release: {what}.{k} names marker {v} which the release clip "
                                            f"doesn't have")
        elif mv.release_strike or mv.release_motion:
            out.warnings.append(f"{nm}: release_strike / release_motion names marker of a release clip this move "
                                f"doesn't have")
        r["motion"] = mv.motion
        man["moves"][key] = entry
        rec[key] = r
        _check_refs(out, nm, d, mv)
    # ---- Awakening (its lock ends at ModelSwap: the rest is tail unless a Tail() says otherwise)
    nm = f"{sl}_Awaken"
    d, cues, _ = write(nm, kit.Awaken, "Awaken", {}, key="Awaken")
    if not any(m["name"] == "TailStart" for m in d["markers"]):
        tsw = _mtime(d, "ModelSwap")
        if tsw is not None:
            d["markers"] += [{"t": tsw, "name": "StageEnd"}, {"t": tsw, "name": "TailStart"}]
            d["markers"].sort(key=lambda m: m["t"])
    man["moves"]["Awaken"] = {"name": data["awakening"]["name"], "kind": "awaken", "tap": nm, "length": d["length"],
                              "choreo": kit.Awaken.notes, "tail_at": _mtime(d, "TailStart")}
    rec["Awaken"] = {"name": data["awakening"]["name"], "clip": nm, "layers": cues, "length": d["length"],
                     "markers": d["markers"]}
    if not any(m["name"] == "ModelSwap" for m in d["markers"]):
        out.warnings.append(f"{nm}: no ModelSwap marker")
    # ---- v5 extras
    rec["extras"] = {}
    for ex in kit.extras:
        assert ex.name not in man["extras"], f"two extras named {ex.name}"
        en = f"{sl}_{ex.key}_{ex.name}" if ex.key else f"{sl}_{ex.name}"
        de, ce, _ = write(en, ex.clip, ex.role, {"damaging": bool(ex.strike)}, key=ex.key or ex.name)
        man["extras"][ex.name] = {"clip": en, "role": ex.role, "key": ex.key, "length": de["length"],
                                  "loop": bool(ex.clip.loop), "mask": getattr(ex.clip, "mask", "full"),
                                  "notes": ex.notes}
        rec["extras"][ex.name] = {"clip": en, "role": ex.role, "key": ex.key, "layers": ce, "markers": de["markers"],
                                  "length": de["length"], "strike": _part_strike(ex.strike, de),
                                  "motion": _part_motion(ex.motion, de)}
    out.manifest = man
    out.recipes = rec
    return out


def _strike_times(st, d):
    if not st:
        return None
    st = dict(st)
    hits = sorted(m["t"] for m in d["markers"] if m["name"] == "HitStart")
    at = st.get("at") or ("HitStart" if hits else None)
    if at is None:
        return None
    if hits and not any(m["name"] == at for m in d["markers"]):
        # e.g. a hold release that starts after the tap's strike marker: hit on the release clip's own HitStarts
        at = "HitStart"
        st.pop("times", None)
    st["at"] = at
    if "times" not in st:
        t0 = min((m["t"] for m in d["markers"] if m["name"] == at), default=None)
        if at == "HitStart" and hits:
            st["times"] = [round(h - hits[0], 3) for h in hits]
        else:
            st["times"] = [0.0]
            if t0 is not None and hits:
                st["times"] = sorted({round(max(0.0, h - t0), 3) for h in hits if h >= t0 - 1e-6}) or [0.0]
    order = ["at", "times", "shape", "reach", "radius", "angle", "width", "centre", "knock", "power"]
    return {k: st[k] for k in order if k in st} | {k: v for k, v in st.items() if k not in order}


def _check_refs(out, nm, d, mv):
    names = {m["name"] for m in d["markers"]}
    for what, spec in (("strike", mv.strike), ("motion", mv.motion)):
        if not spec:
            continue
        for k in ("at", "from", "to"):
            v = spec.get(k)
            if v and v not in names:
                out.warnings.append(f"{nm}: {what}.{k} names marker {v} which the tap clip doesn't have")


def save(compiled):
    for group, name, d, _w in compiled.files:
        path = os.path.join(DATA, group, name + ".json")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write(dump(d))
