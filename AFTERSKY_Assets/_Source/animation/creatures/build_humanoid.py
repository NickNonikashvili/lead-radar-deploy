"""Assemble the action set for biped / floating humanoid rigs."""
import math
from acore import Keys, merge, vadd, vscale, window, wave, smooth, mirror
import gen_humanoid as H
from gen_humanoid import A, ts_of, timing, _finish, make_fn


class Mirrored:
    """Solver proxy that mirrors every channel (right <-> left) so right-handed moves can be done left-handed."""

    def __init__(self, S):
        self.S = S

    def __getattr__(self, k):
        return getattr(self.S, k)

    def AR(self, x, y=0.0, z=0.0):
        a = self.S.arm.get("L")
        return (x - (a["pitch"] if a else 0.0), y, z)

    def AL(self, x, y=0.0, z=0.0):
        a = self.S.arm.get("R")
        return (x - (a["pitch"] if a else 0.0), -y, -z)

    def ER(self, e):
        a = self.S.arm.get("L")
        return max(e, 0.0) - (a["elb"] if a else 0.0)

    def EL(self, e):
        a = self.S.arm.get("R")
        return max(e, 0.0) - (a["elb"] if a else 0.0)

    def pose(self, c, t=0.0):
        m = {}
        for k, v in c.items():
            k2 = k
            if k.endswith("R") and k[:-1] in ("arm", "elb", "hand", "leg", "foot", "arm2", "elb2"):
                k2 = k[:-1] + "L"
            elif k.endswith("L") and k[:-1] in ("arm", "elb", "hand", "leg", "foot", "arm2", "elb2"):
                k2 = k[:-1] + "R"
            if k.startswith("dw") or k.startswith("dir"):
                k2 = k[:-1] + ("L" if k.endswith("R") else "R")
            if isinstance(v, tuple):
                if k2[:-1] in ("leg", "dir") or k2 in ("root", "body"):
                    v = (-v[0], v[1], v[2])
                elif k2[:-1] in ("arm", "hand", "foot", "arm2") or k2 in ("spine", "head", "rootR", "bodyR"):
                    v = mirror(v)
            m[k2] = v
        return self.S.pose(m, t)


def rename(a, name):
    a = dict(a)
    a["name"] = name
    return a


def atk(S, kind, name, power):
    if kind == "slash_l":
        return H.atk_slash(Mirrored(S), name, power)
    if kind == "punch_l":
        return H.atk_punch(Mirrored(S), name, power)
    if kind == "rifle":
        return rifle(S, name, power, shots=1)
    if kind in H.ATTACKS:
        return H.ATTACKS[kind](S, name, power)
    if kind in H.SPECIALS:
        return H.SPECIALS[kind](S, name, power)
    raise ValueError(f"unknown humanoid attack {kind}")


def rifle(S, name, power, shots=1):
    ts, ta, st = timing(S, power)
    keys = [(0, {"armR": (0, 0, 0), "elbR": 0, "armL": (0, 0, 0), "elbL": 0, "spine": (0, 0, 0), "head": (0, 0, 0), "root": (0, 0, 0),
                 "legL": (0, 0, 0), "rootR": (0, 0, 0)}),
            (ta, {"armR": S.AR(88, 8, 0), "elbR": S.ER(6), "armL": S.AL(70, 30, 0), "elbL": S.EL(70), "spine": (-4, 14, 0), "head": (-4, -8, 0),
                  "root": (0, -0.3, 0.1), "legL": (0, 0, 0.5), "rootR": (0, 10, 0)}, 'io')]
    mk = [(0.0, "TelegraphStart"), (ta * 0.5, "VFX_AimLaser")]
    t = ta
    for i in range(shots):
        t += 0.06 * ts if i == 0 else 0.0
        keys.append((t, {"armR": S.AR(88, 8, 0), "spine": (-4, 14, 0)}, 'snap'))
        mk.append((t, "Release" if shots == 1 else f"Release{i + 1}"))
        keys.append((t + 0.1 * ts, {"armR": S.AR(118, 8, 0), "spine": (10, 14, 0), "root": (0, -0.24, 0.3)}, 'io'))
        keys.append((t + 0.55 * ts, {"armR": S.AR(88, 8, 0), "spine": (-4, 14, 0), "root": (0, -0.3, 0.1)}, 'io'))
        t += 0.55 * ts
    keys.append((t + 0.8 * ts, {"armR": (0, 0, 0), "elbR": 0, "armL": (0, 0, 0), "elbL": 0, "spine": (0, 0, 0), "head": (0, 0, 0), "root": (0, 0, 0),
                                "legL": (0, 0, 0), "rootR": (0, 0, 0)}, 'io'))
    if S.rig.height > 12:
        mk += [(m[0], "CameraShake") for m in list(mk) if m[1].startswith("Release")]
    note = (f"Raises the rifle arm and aims ({ta:.2f}s telegraph, aim laser), then fires" +
            (" once with heavy recoil." if shots == 1 else f" {shots} times, recoiling each shot.") + " Spawn projectiles on Release markers.")
    return _finish(S, name, keys, mk, (0.0, ta), note)


def sp_globe(S, name):
    ts, ta, st = timing(S, "special")
    hold = 0.4 * ts
    th = ta + hold + 0.35 * ts
    keys = [(0, {"spine": (0, 0, 0), "root": (0, 0, 0), "head": (0, 0, 0), "legL": (0, 0, 0), "legR": (0, 0, 0)}),
            (ta, {"spine": (16, 0, 0), "root": (0, -0.35, 0.25), "head": (12, 0, 0), "legL": (0.1, 0, 0.35), "legR": (-0.1, 0, -0.1)}, 'hold'),
            (ta + hold, {"spine": (18, 0, 0), "root": (0, -0.38, 0.28)}, 'in2'),
            (th, {"spine": (-62, 0, 0), "root": (0, -0.9, -0.2), "head": (-25, 0, 0)}, 'out'),
            (th + 0.6 * ts, {"spine": (-64, 0, 0), "root": (0, -0.92, -0.2)}, 'io'),
            (th + 2.0 * ts, {"spine": (0, 0, 0), "root": (0, 0, 0), "head": (0, 0, 0), "legL": (0, 0, 0), "legR": (0, 0, 0)}, 'io')]
    mk = [(0.0, "TelegraphStart"), (th - 0.1 * ts, "HitStart"), (th, "VFX_Shockwave"), (th, "CameraShake"), (th + 0.3 * ts, "HitEnd")]
    return _finish(S, name, keys, mk, (0.0, ta + hold),
                   f"Globe Crash: leans back under the globe and braces, holding ({ta + hold:.2f}s telegraph), then bows forward so the "
                   "shoulder-borne globe swings over its head and crashes down in front (huge frontal impact + shockwave).")


def sp_toll(S, name):
    ts, ta, st = timing(S, "special")
    keys = [(0, {"spine": (0, 0, 0), "root": (0, 0, 0), "armR": (0, 0, 0), "elbR": 0, "head": (0, 0, 0)})]
    mk = [(0.0, "TelegraphStart")]
    t = 0.2 * ts
    for i in range(3):
        sg = 1 if i % 2 == 0 else -1
        keys.append((t + 0.35 * ts, {"spine": (4, 0, 18 * sg), "root": (0.25 * sg, -0.15, 0), "armR": S.AR(40, 0, 30 + 10 * sg), "head": (6, 0, 10 * sg)}, 'io'))
        mk.append((t + 0.35 * ts, f"SFX_Bell{i + 1}"))
        t += 0.55 * ts
    keys.append((t + 0.2 * ts, {"spine": (12, 0, 0), "root": (0, 0.05, 0), "armR": S.AR(170, 0, 10), "elbR": S.ER(10), "head": (15, 0, 0)}, 'snap'))
    keys.append((t + 0.45 * ts, {"spine": (-25, 0, 0), "root": (0, -0.4, 0), "armR": S.AR(40, 0, 20), "head": (-10, 0, 0)}, 'out'))
    keys.append((t + 1.4 * ts, {"spine": (0, 0, 0), "root": (0, 0, 0), "armR": (0, 0, 0), "elbR": 0, "head": (0, 0, 0)}, 'io'))
    mk += [(t + 0.45 * ts, "Summon"), (t + 0.45 * ts, "Release"), (t + 0.45 * ts, "CameraShake")]
    return _finish(S, name, keys, mk, (0.0, t + 0.2 * ts),
                   "Herd Bell: rocks its whole body side to side three times so the herd bell tolls (each toll is a pulse), then raises "
                   "the crook and drives it down: the flock (adds) arrives on Summon.")


def sp_charge(S, name):
    ts, ta, st = timing(S, "special")
    keys = [(0, {"spine": (0, 0, 0), "head": (0, 0, 0), "root": (0, 0, 0), "legR": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0)})]
    t = 0.0
    mk = [(0.0, "TelegraphStart")]
    for i in range(2):
        keys.append((t + 0.25 * ts, {"legR": (0, 0.25, 0.25), "spine": (-20, 0, 0), "head": (-25, 0, 0), "root": (0, -0.2, 0.1)}, 'io'))
        keys.append((t + 0.5 * ts, {"legR": (0, 0.0, -0.45)}, 'out'))
        mk.append((t + 0.5 * ts, "SFX_Scrape"))
        t += 0.55 * ts
    ta2 = t + 0.15 * ts
    keys.append((ta2, {"spine": (-35, 0, 0), "head": (-30, 0, 0), "root": (0, -0.3, 0.15), "legR": (0, 0, 0), "armR": S.AR(-35, 0, 15), "armL": S.AL(-35, 0, 15)}, 'io'))
    run_T = 0.5 * ts
    run_len = 1.4 * ts
    keys.append((ta2 + run_len, {"spine": (-32, 0, 0)}, 'lin'))
    keys.append((ta2 + run_len + 0.8 * ts, {"spine": (0, 0, 0), "head": (0, 0, 0), "root": (0, 0, 0), "armR": (0, 0, 0), "armL": (0, 0, 0)}, 'io'))

    def extra(t):
        k = window(t, ta2, ta2 + 0.1, ta2 + run_len - 0.1, ta2 + run_len + 0.2)
        if k <= 0:
            return {}
        d = H.gait_feet(t - ta2, run_T, 1.8, 0.5, 0.42)
        out = {key: vscale(v, k) for key, v in d.items()}
        out["root"] = (0, -0.1 * k * math.cos(4 * math.pi * (t - ta2) / run_T), 0)
        return out
    mk += [(ta2, "HitStart"), (ta2 + run_len, "HitEnd"), (ta2, "ChargeStart"), (ta2 + run_len, "ChargeEnd")]
    return _finish(S, name, keys, mk, (0.0, ta2),
                   f"Paws the ground twice with the head lowered ({ta2:.2f}s telegraph), then rushes horns-first (run cycle in place for "
                   f"{run_len:.2f}s: game code drives the root forward between ChargeStart and ChargeEnd).", extra)


def sp_counter(S, name):
    ts, ta, st = timing(S, "special")
    guard = 1.3 * ts
    keys = [(0, {"armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "spine": (0, 0, 0), "root": (0, 0, 0), "rootR": (0, 0, 0), "legL": (0, 0, 0)}),
            (0.3 * ts, {"armR": S.AR(75, 0, -15), "armL": S.AL(75, 0, -15), "elbR": S.ER(115), "elbL": S.EL(115), "spine": (-6, 0, 0), "root": (0, -0.25, 0.1)}, 'snap'),
            (0.3 * ts + guard, {"armR": S.AR(78, 0, -15), "armL": S.AL(78, 0, -15), "spine": (-8, 0, 0)}, 'io'),
            (0.3 * ts + guard + 0.08 * ts, {"armR": S.AR(-20, 0, 20), "elbR": S.ER(110), "spine": (4, -25, 0), "rootR": (0, -10, 0)}, 'snap'),
            (0.3 * ts + guard + 0.2 * ts, {"armR": S.AR(90, 0, 5), "elbR": S.ER(4), "spine": (-16, 25, 0), "rootR": (0, 10, 0), "root": (0, -0.3, -0.35),
                                           "legL": (0, 0, 0.5)}, 'out'),
            (0.3 * ts + guard + 1.0 * ts, {"armR": (0, 0, 0), "armL": (0, 0, 0), "elbR": 0, "elbL": 0, "spine": (0, 0, 0), "root": (0, 0, 0),
                                           "rootR": (0, 0, 0), "legL": (0, 0, 0)}, 'io')]
    th = 0.3 * ts + guard + 0.2 * ts
    mk = [(0.0, "TelegraphStart"), (0.3 * ts, "ParryStart"), (0.3 * ts + guard, "ParryEnd"), (th - 0.06, "HitStart"), (th + 0.06, "HitEnd")]
    return _finish(S, name, keys, mk, (0.0, 0.3 * ts),
                   f"Snaps into a perfect forearm guard and waits ({guard:.2f}s parry window: hits on it are countered), then ripostes with a straight punch.")


def roar_variant(S, kind):
    if kind == "sniff":
        ts = ts_of(S)
        keys = [(0, {"head": (0, 0, 0), "spine": (0, 0, 0), "root": (0, 0, 0)})]
        t = 0.3 * ts
        for i in range(3):
            keys.append((t, {"head": (25, 20 * (1 if i % 2 else -1), 0), "spine": (10, 10 * (1 if i % 2 else -1), 0)}, 'io'))
            keys.append((t + 0.25 * ts, {"head": (32, 20 * (1 if i % 2 else -1), 0)}, 'io'))
            t += 0.7 * ts
        r = H.roar(S)
        keys.append((t + 0.3 * ts, {"head": (0, 0, 0), "spine": (0, 0, 0)}, 'io'))
        K = Keys(keys)
        offs = K.end
        fn_r = r["fn"]

        def fn(tt):
            if tt <= offs:
                return S.pose(K(tt), tt)
            return fn_r(tt - offs)
        mk = [(0.0, "IntroStart"), (0.55 * ts, "SFX_Sniff"), (1.25 * ts, "SFX_Sniff"), (1.95 * ts, "SFX_Sniff")] + [(m + offs, n) for m, n in r["markers"] if n != "IntroStart"]
        return A("Roar", offs + r["length"], fn, markers=mk,
                 notes="Intro: raises the head and sniffs the air three times (hunting by smell), then roars with arms wide.")
    if kind == "taunt":
        ts = ts_of(S)
        keys = [(0, {"armL": (0, 0, 0), "elbL": 0, "head": (0, 0, 0), "spine": (0, 0, 0)}),
                (0.5 * ts, {"armL": S.AL(80, 30, 10), "elbL": S.EL(20), "head": (6, 0, 8), "spine": (4, -10, 0)}, 'io'),
                (0.8 * ts, {"elbL": S.EL(90)}, 'io'), (1.1 * ts, {"elbL": S.EL(20)}, 'io'), (1.4 * ts, {"elbL": S.EL(90)}, 'io'),
                (1.7 * ts, {"elbL": S.EL(20)}, 'io'),
                (2.6 * ts, {"armL": (0, 0, 0), "elbL": 0, "head": (0, 0, 0), "spine": (0, 0, 0)}, 'io')]
        return _finish(S, "Roar", keys, [(0.0, "IntroStart"), (0.8 * ts, "SFX_Taunt"), (2.6 * ts, "IntroEnd")], None,
                       "Intro/taunt: beckons the player twice with the off hand, head cocked.")
    return H.roar(S)


def special(S, sp):
    kind, title, note = sp
    if kind == "globe":
        a = sp_globe(S, "Special")
    elif kind == "barrage":
        a = rifle(S, "Special", "special", shots=3)
    elif kind == "toll":
        a = sp_toll(S, "Special")
    elif kind == "charge":
        a = sp_charge(S, "Special")
    elif kind == "counter":
        a = sp_counter(S, "Special")
    elif kind in H.SPECIALS:
        a = H.SPECIALS[kind](S, "Special")
    else:
        power = "ultimate" if kind == "overhead" else "special"
        a = atk(S, kind, "Special", power)
    a["notes"] = f"{title}: {note} " + a["notes"]
    a["title"] = title
    return a


def harpy_move(S):
    ts = ts_of(S)
    T = 0.9 * ts

    def extra(t):
        p = 2 * math.pi * t / T
        return {"body": (0, 1.2 + 0.25 * math.sin(p + 1.2), 0), "bodyR": (-12, 0, 0), "plant": 0.0,
                "legR": (0, 0.9, -0.5), "legL": (0, 0.9, -0.5), "footR": (-40, 0, 0), "footL": (-40, 0, 0),
                "armR": (10, 0, 35 + 45 * math.sin(p)), "armL": (10, 0, -(35 + 45 * math.sin(p))),
                "elbR": 10 + 20 * max(0, -math.sin(p)), "elbL": 10 + 20 * max(0, -math.sin(p)), "spine": (6 * math.sin(p + 0.5), 0, 0),
                "head": (8, 0, 0)}
    return A("Move", T, make_fn(S, Keys([(0, {})]), extra), loop=True, markers=[(0.0, "SFX_Flap")],
             notes="Flight: wing-arms beat in big strokes, talons tucked, body pitched forward and bobbing with each beat.", priority="Movement")


def sleep_idle(S):
    ts = ts_of(S)
    T = 4.5 * ts

    def extra(t):
        p = 2 * math.pi * t / T
        return {"head": (-25 + 3 * math.sin(p), 0, 10), "spine": (-12 + 2.5 * math.sin(p), 0, 0)}
    return A("Idle", T, make_fn(S, Keys([(0, {})]), extra), loop=True, notes="Asleep on the throne: chin on chest, slow deep breaths.", priority="Idle")


def lookback(S):
    ts = ts_of(S)
    T = 4.0 * ts
    K = Keys([(0, {"head": (0, 0, 0), "spine": (0, 0, 0), "rootR": (0, 0, 0)}),
              (0.8 * ts, {"head": (0, 0, 0)}, 'io'),
              (1.4 * ts, {"head": (0, 70, 0), "spine": (0, 35, 0), "rootR": (0, 10, 0)}, 'io'),
              (2.6 * ts, {"head": (4, 72, 4)}, 'io'),
              (3.4 * ts, {"head": (0, 0, 0), "spine": (0, 0, 0), "rootR": (0, 0, 0)}, 'io'),
              (T, {"head": (0, 0, 0)}, 'io')])
    return A("Act", T, make_fn(S, K), markers=[(1.4 * ts, "LookBack")],
             notes="Procession beat: pauses, turns head and shoulders to look back over the left shoulder, holds, then faces front again.")


def build(rig, spec):
    S = H.HumanoidSolver(rig, spec)
    role = spec["role"]
    idle_style = spec.get("idle", "float" if S.floating else "calm")
    gait = spec.get("gait", "glide" if S.floating else "walk")
    boss = role in ("boss", "world_boss")
    acts = []
    if idle_style == "sleep":
        acts.append(sleep_idle(S))
    elif idle_style == "climb":
        acts.append(H.idle(S, "heavy"))
    else:
        acts.append(H.idle(S, idle_style))
    if role == "npc":
        acts.append(H.talk(S))
        acts.append(rename(H.move(S, gait), "Walk"))
        if spec.get("work"):
            acts.append(H.work_loop(S, spec["work"]))
        return acts
    if spec.get("move", True):
        if gait == "fly":
            acts.append(harpy_move(S))
        elif gait == "climb":
            acts.append(rename(H.act(S, "climb"), "Move"))
        else:
            acts.append(H.move(S, gait))
    if role == "figure":
        actk = spec.get("act", "reach")
        if actk == "talk":
            acts.append(rename(H.talk(S), "Act"))
        elif actk == "lookback":
            acts.append(lookback(S))
        else:
            acts.append(H.act(S, actk))
        return acts
    p1 = "boss" if boss else ("heavy" if spec.get("weight") in ("heavy", "colossal") else "medium" if spec.get("weight") != "light" else "light")
    acts.append(atk(S, spec.get("atk1", "claw"), "Attack1", p1))
    if boss:
        acts.append(atk(S, spec.get("atk2", "combo"), "Attack2", "boss2"))
        acts.append(special(S, spec.get("special", ("channel", "Special", ""))))
        acts.append(roar_variant(S, spec.get("roar", "roar")))
    acts.append(H.hit(S, heavy=boss or spec.get("weight") in ("heavy", "colossal")))
    acts.append(H.death(S, spec.get("death", "back")))
    return acts
