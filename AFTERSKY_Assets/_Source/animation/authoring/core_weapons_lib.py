"""Parametric weapon-moveset helpers shared by core_weapons_melee.py and core_weapons_ranged.py.

A WeaponSet holds the stance (feet, hips, guard grip) and timing for one weapon type. Attacks are built from a
CUT library: each cut is three arm targets (windup / contact / follow-through) given as a direction from the
shoulder + extension + blade aim, plus hip and torso yaw. The builder adds the guard at both ends, the lunge
step, anticipation crouch, the GDD markers and per-weapon timing, so every move obeys
anticipation -> action -> follow-through -> recovery and the telegraph scales with power.
"""
import copy
from core_lib import *

# ---------------------------------------------------------------------------------------- cut library
# vectors are in the character frame (X right, Y up, -Z forward); dirs are from the swinging shoulder.
CUTS = {
    "diag_down": dict(  # high right -> low left (kesa-giri)
        wind=dict(dir=(0.35, 1.0, 0.45), ext=0.72, aim=(0.35, 0.25, 1.0), lt=(2, -14, 0), ut=(6, -26, 0)),
        hit=dict(dir=(-0.3, -0.1, -1.0), ext=0.97, aim=(-0.55, -0.05, -1.0), lt=(-6, 16, 0), ut=(-12, 28, 0)),
        fol=dict(dir=(-0.55, -0.75, -0.55), ext=0.85, aim=(-0.75, -0.65, -0.15), lt=(-8, 20, 0), ut=(-14, 36, 0))),
    "diag_up_back": dict(  # backhand rising: low left -> high right
        wind=dict(dir=(-0.7, -0.6, -0.55), ext=0.8, aim=(-0.8, -0.45, 0.3), lt=(-6, 18, 0), ut=(-10, 30, 0)),
        hit=dict(dir=(0.1, 0.25, -1.0), ext=0.97, aim=(0.55, 0.5, -0.8), lt=(-4, 0, 0), ut=(-4, -10, 0)),
        fol=dict(dir=(0.6, 0.9, -0.3), ext=0.85, aim=(0.5, 0.9, 0.3), lt=(0, -12, 0), ut=(4, -24, 0))),
    "horiz_fore": dict(  # flat right -> left
        wind=dict(dir=(0.85, 0.1, 0.55), ext=0.85, aim=(0.6, 0.05, 0.8), lt=(0, -18, 0), ut=(0, -30, 0)),
        hit=dict(dir=(-0.15, 0.0, -1.0), ext=1.0, aim=(-0.45, 0.0, -1.0), lt=(-4, 12, 0), ut=(-6, 24, 0)),
        fol=dict(dir=(-0.85, -0.05, -0.55), ext=0.9, aim=(-1.0, 0.0, 0.25), lt=(-4, 22, 0), ut=(-6, 40, 0))),
    "horiz_back": dict(  # flat left -> right (backhand)
        wind=dict(dir=(-0.9, 0.15, -0.4), ext=0.75, aim=(-0.8, 0.05, 0.6), lt=(-2, 20, 0), ut=(-4, 34, 0)),
        hit=dict(dir=(0.15, 0.0, -1.0), ext=1.0, aim=(0.5, 0.0, -1.0), lt=(-4, -6, 0), ut=(-4, -16, 0)),
        fol=dict(dir=(0.9, 0.0, -0.3), ext=0.95, aim=(1.0, 0.0, 0.3), lt=(-2, -16, 0), ut=(-2, -30, 0))),
    "overhead": dict(
        wind=dict(dir=(0.05, 1.0, 0.25), ext=0.8, aim=(0.0, 0.3, 1.0), lt=(4, 0, 0), ut=(8, -6, 0)),
        hit=dict(dir=(-0.15, 0.05, -1.0), ext=1.0, aim=(-0.1, -0.15, -1.0), lt=(-10, 4, 0), ut=(-16, 8, 0)),
        fol=dict(dir=(-0.15, -0.6, -0.8), ext=0.9, aim=(-0.1, -0.85, -0.5), lt=(-14, 6, 0), ut=(-22, 10, 0))),
    "thrust": dict(
        wind=dict(dir=(0.1, -0.55, 0.85), ext=0.6, aim=(-0.1, 0.05, -1.0), lt=(0, -16, 0), ut=(0, -22, 0)),
        hit=dict(dir=(-0.3, -0.05, -1.0), ext=1.0, aim=(-0.05, 0.0, -1.0), lt=(-8, 16, 0), ut=(-8, 24, 0)),
        fol=dict(dir=(-0.3, -0.12, -1.0), ext=1.0, aim=(-0.05, -0.08, -1.0), lt=(-10, 18, 0), ut=(-10, 26, 0))),
    "rising": dict(  # forehand rising: low right -> high left
        wind=dict(dir=(0.5, -0.8, 0.35), ext=0.85, aim=(0.4, -0.6, 0.6), lt=(-6, -14, 0), ut=(-8, -24, 0)),
        hit=dict(dir=(-0.15, 0.2, -1.0), ext=1.0, aim=(-0.4, 0.6, -0.8), lt=(-2, 10, 0), ut=(0, 18, 0)),
        fol=dict(dir=(-0.6, 0.9, -0.3), ext=0.85, aim=(-0.4, 1.0, 0.3), lt=(2, 16, 0), ut=(6, 30, 0))),
}


# two-handed cuts: hands centre (hl) and weapon axis (al) in the chest frame - both hands stay on the haft
CUTS2 = {
    "diag_down": dict(
        wind=dict(hl=(0.55, 0.95, 0.15), al=(0.25, 0.45, 1.0), lt=(2, -16, 0), ut=(6, -30, 0)),
        hit=dict(hl=(0.0, -0.2, -0.85), al=(-0.45, -0.1, -1.0), lt=(-6, 18, 0), ut=(-12, 28, 0)),
        fol=dict(hl=(-0.25, -0.75, -0.6), al=(-0.7, -0.7, -0.1), lt=(-8, 22, 0), ut=(-14, 38, 0))),
    "horiz_back": dict(
        wind=dict(hl=(-0.35, 0.15, -0.55), al=(-0.85, 0.1, 0.5), lt=(-2, 22, 0), ut=(-4, 36, 0)),
        hit=dict(hl=(0.05, 0.0, -0.9), al=(0.5, 0.0, -1.0), lt=(-4, -8, 0), ut=(-4, -18, 0)),
        fol=dict(hl=(0.35, 0.05, -0.65), al=(1.0, 0.0, 0.3), lt=(-2, -18, 0), ut=(-2, -34, 0))),
    "horiz_fore": dict(
        wind=dict(hl=(0.4, 0.15, -0.5), al=(0.8, 0.1, 0.6), lt=(0, -20, 0), ut=(0, -34, 0)),
        hit=dict(hl=(-0.05, 0.0, -0.9), al=(-0.5, 0.0, -1.0), lt=(-4, 12, 0), ut=(-6, 26, 0)),
        fol=dict(hl=(-0.35, 0.05, -0.65), al=(-1.0, 0.0, 0.3), lt=(-4, 24, 0), ut=(-6, 42, 0))),
    "rising": dict(
        wind=dict(hl=(0.35, -0.75, -0.55), al=(0.5, -0.65, 0.55), lt=(-6, -16, 0), ut=(-8, -26, 0)),
        hit=dict(hl=(0.0, 0.05, -0.9), al=(-0.3, 0.65, -0.8), lt=(-2, 10, 0), ut=(0, 18, 0)),
        fol=dict(hl=(-0.2, 0.9, -0.5), al=(-0.3, 1.0, 0.35), lt=(2, 16, 0), ut=(6, 30, 0))),
    "overhead": dict(
        wind=dict(hl=(0.1, 1.2, 0.05), al=(0.0, 0.35, 1.0), lt=(4, 0, 0), ut=(10, -6, 0)),
        hit=dict(hl=(0.0, 0.0, -0.9), al=(0.0, -0.15, -1.0), lt=(-10, 4, 0), ut=(-16, 8, 0)),
        fol=dict(hl=(0.0, -0.7, -0.7), al=(0.0, -0.9, -0.4), lt=(-14, 6, 0), ut=(-22, 10, 0))),
    "thrust": dict(
        wind=dict(hl=(0.3, -0.55, 0.0), al=(0.0, 0.12, -1.0), lt=(0, -10, 0), ut=(0, -8, 0)),
        hit=dict(hl=(0.05, -0.15, -1.0), al=(0.0, 0.06, -1.0), lt=(-8, 22, 0), ut=(-6, 18, 0)),
        fol=dict(hl=(0.05, -0.2, -1.05), al=(0.0, 0.0, -1.0), lt=(-9, 24, 0), ut=(-7, 20, 0))),
    "thrust_high": dict(
        wind=dict(hl=(0.3, -0.45, 0.0), al=(0.0, 0.2, -1.0), lt=(0, -10, 0), ut=(0, -8, 0)),
        hit=dict(hl=(0.05, 0.2, -1.0), al=(0.0, 0.25, -1.0), lt=(-8, 22, 0), ut=(-6, 18, 0)),
        fol=dict(hl=(0.05, 0.15, -1.05), al=(0.0, 0.2, -1.0), lt=(-9, 24, 0), ut=(-7, 20, 0))),
    "sweep_low": dict(
        wind=dict(hl=(0.45, -0.35, -0.45), al=(0.7, -0.45, -0.6), lt=(0, -20, 0), ut=(0, -22, 0)),
        hit=dict(hl=(-0.05, -0.55, -0.85), al=(-0.5, -0.55, -0.7), lt=(-6, 24, 0), ut=(-6, 30, 0)),
        fol=dict(hl=(-0.35, -0.55, -0.6), al=(-1.0, -0.4, 0.0), lt=(-6, 34, 0), ut=(-6, 40, 0))),
}


def spin_feet(yaw, R=(0.65, 0.3), L=(-0.65, -0.3)):
    """Feet that pivot with a spinning body (in place)."""
    th = math.radians(yaw)
    out = {}
    for s, (x, z) in (("R", R), ("L", L)):
        out[s] = (x * math.cos(th) + z * math.sin(th), -x * math.sin(th) + z * math.cos(th), 0.0, 0.0, yaw)
    return out


def mirror_vec(v):
    return (-v[0], v[1], v[2])


def cut_side(cut, side):
    if side == "R":
        return cut
    out = {}
    for ph, d in cut.items():
        e = dict(d)
        for k in ("dir", "aim", "hl", "al"):
            if k in e:
                e[k] = mirror_vec(e[k])
        for k in ("lt", "ut"):
            if k in e:
                e[k] = (e[k][0], -e[k][1], -e[k][2])
        out[ph] = e
    return out


def scale_cut(cut, yaw=1.0, ext=None):
    out = copy.deepcopy(cut)
    for ph, d in out.items():
        for k in ("lt", "ut"):
            if k in d:
                d[k] = (d[k][0] * (1 + (yaw - 1) * 0.5), d[k][1] * yaw, d[k][2])
        if ext is not None and ph == "wind":
            d["ext"] = min(1.0, d.get("ext", 1.0) * ext)
    return out


TIMING = {  # (wind, hit, follow, end)
    "fast": dict(light=(0.1, 0.17, 0.26, 0.42), heavy=(0.36, 0.47, 0.62, 0.9)),
    "medium": dict(light=(0.14, 0.24, 0.34, 0.56), heavy=(0.45, 0.58, 0.75, 1.05)),
    "slow": dict(light=(0.16, 0.27, 0.42, 0.74), heavy=(0.54, 0.69, 0.9, 1.3)),
}


class WeaponSet:
    def __init__(self, folder, prefix, prop, speed="medium", style="Weapon", stance=None, guard_R=None,
                 guard_L=None, la=None, two_hand=None, lunge=0.35, notes="", wrist=True, hand="R"):
        self.group = "Weapons/" + folder
        self.prefix, self.prop, self.speed, self.style = prefix, prop, speed, style
        self.stance = stance  # dict(lt, lt_p, ut, feet)
        self.guard_R, self.guard_L, self.la = guard_R, guard_L, la
        self.two_hand = two_hand
        self.lunge = lunge
        self.notes = notes
        self.wrist = wrist
        self.count = 0

    def cutlib(self):
        return CUTS2 if self.two_hand is not None else CUTS

    # -------------------------------------------------------------- poses
    def P(self, lt=None, lt_p=None, ut=None, feet=None, R=None, L=None, la=None, upper=False, step=0.0,
          two_hand="default", **kw):
        s = self.stance
        lt = lt if lt is not None else s["lt"]
        ut = ut if ut is not None else s["ut"]
        lt_p = lt_p if lt_p is not None else s["lt_p"]
        feet = dict(feet if feet is not None else s["feet"])
        if step:
            front = s.get("front", "R")
            v = feet[front]
            feet[front] = (v[0], v[1] - step) + tuple(v[2:])
        R = R if R is not None else self.guard_R
        if L is None and la is None:
            L, la = self.guard_L, self.la
        if R is not None and not self.wrist:
            R = dict(R, wrist=False)
        if L is not None and not self.wrist:
            L = dict(L, wrist=False)
        th = self.two_hand if two_hand == "default" else two_hand
        if upper:
            lt0 = lt
            ut = (ut[0] + lt0[0] * 0.5, ut[1] + lt0[1], ut[2] + lt0[2])
            lt, lt_p = (0, 0, 0), (0, 0, 0)
        return pose(lt=lt, lt_p=lt_p, ut=ut, feet=feet, R=R, L=L, la=la, upper=upper, weapon=self.prop,
                    two_hand=th if th is not None else False, **kw)

    def guard(self, **kw):
        return self.P(**kw)

    def anim(self, name, length, **kw):
        kw.setdefault("weapon", self.prop)
        kw.setdefault("style", self.style)
        self.count += 1
        return Anim(self.group, f"{self.prefix}_{name}", length, **kw)

    # -------------------------------------------------------------- building blocks
    def phase_pose(self, ph, side="R", crouch=0.0, step=0.0, airborne=False, extra=None, other=None):
        s = self.stance
        lt = ph.get("lt", (0, 0, 0))
        lt = (s["lt"][0] + lt[0], s["lt"][1] + lt[1], s["lt"][2] + lt[2])
        ut = ph.get("ut", (0, 0, 0))
        ut = (s["ut"][0] + ut[0], s["ut"][1] + ut[1], s["ut"][2] + ut[2])
        if "hl" in ph:
            spec = dict(hl=ph["hl"], al=ph["al"], seed=ph.get("seed"))
        else:
            spec = dict(dir=ph["dir"], ext=ph["ext"], seed=ph.get("seed"))
            if "aim" in ph and self.wrist:
                spec["aim"] = ph["aim"]
        kw = dict(lt=lt, ut=ut, lt_p=(0, s["lt_p"][1] - crouch, 0), step=step)
        if side == "R":
            kw["R"] = spec
            if other is not None:
                kw["L"] = other
        else:
            kw["L"] = spec
            kw["R"] = other if other is not None else self.guard_R
        if airborne:
            kw["feet"] = {"R": (0.5, -0.35, 0.8, -10), "L": (-0.5, 0.3, 0.5, -25)}
            kw["lt_p"] = (0, 0.1, 0)
        if extra:
            kw.update(extra)
        return self.P(**kw)

    def strike(self, name, cut, kind="light", side="R", timing=None, combo=True, airborne=False, yaw=1.0,
               notes="", hit_markers=None, other=None, extra_keys=(), priority="Action", step=None,
               fol_hold=0.0):
        """Standard melee attack: guard -> windup -> contact -> follow-through -> guard."""
        tw, th, tf, te = timing or TIMING[self.speed][kind]
        if kind == "heavy":
            yaw = max(yaw, 1.25)
        c = cut_side(scale_cut(self.cutlib()[cut] if isinstance(cut, str) else cut, yaw=yaw), side)
        crouch = {"light": (0.05, 0.18, 0.14), "heavy": (0.12, 0.3, 0.24)}[kind]
        st = self.lunge * (1.0 if kind == "light" else 1.5) if step is None else step
        a = self.anim(name, te, priority=priority, damaging=True, airborne=airborne,
                      notes=notes or f"{kind.capitalize()} attack ({cut}).")
        g = self.guard()
        a.k(0, g, "Cubic", "Out")
        if kind == "heavy":
            # telegraph: settle back into a big readable windup with a slow creep at the top
            pre = c["wind"]
            pre2 = dict(pre, ext=pre["ext"] * 0.95) if "ext" in pre else pre
            a.k(tw * 0.55, self.phase_pose(pre2, side, crouch[0] * 0.8, 0, airborne,
                                           other=other), "Cubic", "InOut")
        a.k(tw, self.phase_pose(c["wind"], side, crouch[0], 0, airborne, other=other), "Cubic", "In")
        a.k(th, self.phase_pose(c["hit"], side, crouch[1], st, airborne, other=other), "Cubic", "Out")
        if fol_hold:
            a.k(tf, self.phase_pose(c["fol"], side, crouch[2], st, airborne, other=other), "Linear")
            a.k(tf + fol_hold, self.phase_pose(c["fol"], side, crouch[2] + 0.02, st, airborne, other=other),
                "Cubic", "InOut")
        else:
            a.k(tf, self.phase_pose(c["fol"], side, crouch[2], st, airborne, other=other), "Cubic", "InOut")
        for t, P, e, d in extra_keys:
            a.k(t, P, e, d)
        a.k(te + fol_hold, g if not airborne else self.phase_pose(dict(c["fol"], ext=0.8) if "ext" in c["fol"]
                                                                  else c["fol"], side, 0, 0, True,
                                                                  other=other))
        a.length = te + fol_hold
        hs = hit_markers or (tw + 0.35 * (th - tw), th + 0.45 * (tf - th))
        a.m(hs[0] - 0.02, f"SFX_{'Heavy' if kind == 'heavy' else ''}Swing").m(hs[0], "HitStart").m(hs[1], "HitEnd")
        a.m(hs[0], "VFX_Trail")
        if kind == "heavy":
            a.m(round(0.6 * tw, 3), "FeintWindowEnd")
        if combo and kind == "light":
            a.m(tf + fol_hold * 0.5, "ComboWindow")
        a.m(round(tf + fol_hold + (te - tf) * 0.5, 3), "CancelWindow")
        return a

    def stance_idle(self, notes="", length=2.0, sway=(2.0, 0, 0), R=None, L=None, la=None):
        a = self.anim("Stance_Idle", length, loop=True, priority="Action", mask="upper",
                      notes=notes or "Weapon stance overlay (upper body). Plays over locomotion; attacks replace it.")
        kw = {}
        if R is not None:
            kw["R"] = R
        if L is not None:
            kw["L"] = L
        if la is not None:
            kw["la"] = la
        g0 = self.P(upper=True, **kw)
        s = self.stance
        g1 = self.P(upper=True, ut=(s["ut"][0] + sway[0], s["ut"][1] + sway[1], s["ut"][2] + sway[2]), **kw)
        a.k(0, g0).k(length / 2, g1).close_loop()
        return a

    def charged(self, name, cut, notes="", hold_pose_extra=None, tw=None):
        """Charged heavy: anticipation -> ChargeHold (code may freeze speed until release) -> ChargeFull ->
        release. Windup total ~1.0 s; FeintWindowEnd at 60%."""
        c = scale_cut(self.cutlib()[cut] if isinstance(cut, str) else cut, yaw=1.45)
        a = self.anim(name, 1.6, damaging=True, notes=notes or f"Charged heavy ({cut}). Hold to charge: code "
                      f"sets AdjustSpeed(0) at ChargeHold and resumes on release (or at max charge 1.5 s); "
                      f"damage scales with hold time; ChargeFull marks the full-power flash.")
        g = self.guard()
        a.k(0, g, "Cubic", "Out")
        w0 = dict(c["wind"], ext=c["wind"]["ext"] * 0.9) if "ext" in c["wind"] else c["wind"]
        a.k(0.3, self.phase_pose(w0, "R", 0.25, 0, extra=hold_pose_extra),
            "Cubic", "InOut")
        a.k(0.9, self.phase_pose(c["wind"], "R", 0.32, 0, extra=hold_pose_extra), "Cubic", "In")
        a.k(1.02, self.phase_pose(c["hit"], "R", 0.4, self.lunge * 1.8), "Cubic", "Out")
        a.k(1.2, self.phase_pose(c["fol"], "R", 0.36, self.lunge * 1.8), "Cubic", "InOut")
        a.k(1.6, g)
        a.m(0.3, "ChargeHold").m(0.6, "FeintWindowEnd").m(0.9, "ChargeFull").m(0.9, "VFX_ChargeFlash")
        a.m(0.94, "SFX_HeavySwing").m(0.95, "HitStart").m(1.1, "HitEnd").m(0.95, "VFX_Trail").m(1.4, "CancelWindow")
        return a

    def air(self, name="Air_Attack", cut="diag_down", notes=""):
        tw, th, tf, te = TIMING[self.speed]["light"]
        a = self.strike(name, cut, "light", airborne=True, combo=False, timing=(tw, th, tf, te * 0.9),
                        notes=notes or "Air attack: tucked legs, downward cut. Can be used once per jump.")
        return a

    def plunge(self, wind_R, down_R, impact_R, notes="", name="Plunge"):
        """Plunging attack: raise -> dive (ChargeHold: code holds the dive pose until ground contact) -> impact."""
        a = self.anim(name, 0.9, damaging=True, airborne=True, notes=notes or "Plunging attack from a jump or "
                      "glide: weapon raised, dive point-first; the hitbox is live from HitStart through the fall "
                      "and the landing shockwave. Code holds the track at ChargeHold until the character lands, "
                      "then resumes (Land/Impact). Sky-Diver set bonus scales this.")
        air_feet = {"R": (0.5, -0.4, 0.9, -10), "L": (-0.5, 0.35, 0.6, -25)}
        a.k(0, self.P(lt_p=(0, 0.1, 0), feet=air_feet), "Cubic", "Out")
        a.k(0.15, self.P(lt=(6, 0, 0), lt_p=(0, 0.15, 0), ut=(8, 0, 0), R=wind_R, feet=air_feet), "Cubic", "In")
        a.k(0.25, self.P(lt=(-12, 0, 0), lt_p=(0, 0.1, 0), ut=(-18, 0, 0), R=down_R,
                         feet={"R": (0.5, 0.2, 0.7, -30), "L": (-0.5, 0.5, 0.5, -30)}), "Linear")
        a.k(0.4, self.P(lt=(-14, 0, 0), lt_p=(0, 0.05, 0), ut=(-20, 0, 0), R=down_R,
                        feet={"R": (0.5, 0.15, 0.55, -20), "L": (-0.5, 0.45, 0.4, -25)}), "Linear")
        a.k(0.46, self.P(lt=(-25, 0, 0), lt_p=(0, -1.05, 0), ut=(-25, 0, 0), R=impact_R,
                         feet={"R": (0.7, -0.4), "L": (-0.65, 0.5, 0, -35)}), "Cubic", "InOut")
        a.k(0.9, self.guard())
        a.m(0.15, "SFX_Whoosh").m(0.2, "HitStart").m(0.25, "ChargeHold").m(0.46, "Land").m(0.46, "Impact")
        a.m(0.46, "VFX_PlungeShockwave").m(0.56, "HitEnd").m(0.75, "CancelWindow")
        return a

    def draw(self, sheath_R, notes="", name="Draw", length=0.5, show=0.16, other=None):
        a = self.anim(name, length, mask="upper", notes=notes or "Draw the weapon (upper body). PropAttach: "
                      "parent the weapon to the hand at this marker (hidden before it).")
        kw = {}
        if other:
            kw.update(other)
        a.k(0, pose(upper=True, ra=(0, 0, 5, 10), la=(0, 0, -5, 10)), "Cubic", "Out")
        a.k(show, self.P(upper=True, R=sheath_R, two_hand=False, **kw), "Cubic", "InOut")
        a.k(length, self.P(upper=True))
        a.m(0, "PropDetach").m(show, "PropAttach").m(show, "SFX_Draw")
        return a

    def sheathe(self, sheath_R, notes="", name="Sheathe", length=0.6, hide=0.42, other=None):
        a = self.anim(name, length, mask="upper", notes=notes or "Put the weapon away. PropDetach: unparent / "
                      "move the weapon to its holster at this marker.")
        kw = {}
        if other:
            kw.update(other)
        a.k(0, self.P(upper=True), "Cubic", "InOut")
        a.k(hide, self.P(upper=True, R=sheath_R, two_hand=False, **kw), "Cubic", "InOut")
        a.k(length, pose(upper=True, ra=(0, 0, 5, 10), la=(0, 0, -5, 10)))
        a.m(hide, "PropDetach").m(hide, "SFX_Sheathe")
        return a
