"""
Update 3 - the animation generators (gen(M, t) -> Pose) and the per-body animation list.

Every generator works for any body: it branches on M.style (legs, hop, glide, serpent, tentacle, float, swim, roll),
M.type (Flyer, Swimmer ...) and M.attack. Distances are scaled by the body (M.hip, M.Lz, M.size).
"""
import math

from mathutils import Vector

import walks as W
from manim_core import (GALLOP, INSECT_FLIP, KEYS_FAST, KEYS_PER_SEC, Pose, Spec, TAU, bump, decay, finalize, kf,
                        lowest, seg, wave, IKLeg, leg_pose)

V = Vector


# ================================================================================================ shared bases
def idle_T(M):
    if M.heavy:
        return 3.0
    if M.fam in ("insect6", "arach8", "insect4"):
        return 2.0
    return 2.4


def hover_T(M):
    if M.style == "legs":
        return 0.8
    if M.body in ("Hornet", "Angel"):
        return 0.8
    return 2.0


def hover_pitch(M):
    return {"bird": -8.0, "flapwalk": -12.0, "insect4": -3.0}.get(M.fam, 0.0)


def air(M):
    """legged flyers fight in the air; everything else fights where it stands"""
    return M.flyer and M.style == "legs"


def ouro(M, s, wheel):
    if M.fam == "roll" and wheel:
        s.rot("Hub", yaw=90.0)


def ring(M, s, roll):
    """Ouroboros: roll the ring by `roll` degrees and keep it on the ground"""
    s.rot("Ring", roll=roll)
    s.move("Ring", y=W._ring_lift(M.plan, -roll / 360.0))


def hover_base(M, s, t, flap=True, amp=1.0):
    """a legged flyer hovering (phase from t): body up, legs tucked, wings beating"""
    T = hover_T(M)
    p = (t % T) / T
    hh = M.hover_h
    a = {"bird": 42.0, "flapwalk": 48.0, "insect4": 34.0}.get(M.fam, 30.0) * amp
    s.move(M.main, y=hh + 0.04 * M.size * wave(p, 2, 0.3))
    s.rot(M.main, pitch=hover_pitch(M) + 2.0 * wave(p, 2, 0.05))
    M.legs_carry(s, 1.0, tuck=(0, 0.32, 0.06), fk=(-12.0, 0, 0))
    M.fk_limbs(s, pitch=-10.0)
    if flap:
        M.wings_flap(s, 8 + a * wave(p, 2), sweep=8 * wave(p, 2, 0.25))
    M.heads_rot(s, pitch=-0.6 * hover_pitch(M) - 2.0 * wave(p, 2, 0.15))
    M.tails_rot(s, pitch=-4.0 + 3.0 * wave(p, 2, 0.4))
    return p


def float_base(M, s, t, T, bob=1.0, flaps=1.0):
    """floaters and swimmers at rest in the air (Idle / Hover)"""
    k = M.plan.k
    p = (t % T) / T
    m = M.main
    if M.style == "float":
        s.move(m, y=k.get("bob", 0.1) * 0.7 * bob * wave(p) + (k["bob"] if k.get("bob_up") else 0.0))
        s.rot(m, pitch=1.5 * wave(p, 1, 0.5), roll=1.2 * wave(p, 1, 0.1))
        M.heads_rot(s, pitch=-2.0 * wave(p, 1, 0.9), yaw=5.0 * wave(p, 1, 0.3))
        for n in M.arms:
            if M.parent.get(n) in M.arms:
                s.rot(n, pitch=4.0 * wave(p, 1, 0.7))
                continue
            s.rot(n, pitch=5.0 * wave(p, 1, 0.3 if M.side(n) == "L" else 0.55))
        M.fk_limbs(s, pitch=4.0 * wave(p, 1, -0.1))
        M.tents_wave(s, p, k.get("tent", 9.0) * 0.8)
        f = 3 if M.body == "Hornet" else 2
        M.wings_flap(s, flaps * k.get("wing", 10) * 0.8 * wave(p, f))
        M.tails_rot(s, yaw=6.0 * wave(p, 1, 0.2), pitch=3.0 * wave(p, 1, 0.6))
    elif M.style == "swim":
        s.move(m, y=k.get("bob", 0.08) * 0.8 * bob * wave(p, 1, -0.2))
        s.rot(m, pitch=1.8 * wave(p))
        for n in M.arms:
            s.rot(n, roll=M.sgn(n) * 10.0 * flaps * wave(p, 1, 0.6))
        axis_yaw = k.get("tail_axis") == "yaw"
        for n in M.tails:
            c = M._chain(n)
            v = 9.0 * (1 + 0.4 * c) * wave(p, 1, -0.2 - 0.12 * c)
            s.rot(n, yaw=v) if axis_yaw else s.rot(n, pitch=v)
        M.heads_rot(s, yaw=3.0 * wave(p, 1, 0.3))
        M.wings_flap(s, 6.0 * wave(p))
    elif M.style == "tentacle":
        s.move(m, y=M.hover_h * bob + 0.04 * M.size * wave(p))
        s.rot(m, roll=2.0 * wave(p), yaw=2.0 * wave(p, 1, 0.3))
        M.tents_wave(s, p, 10.0, curl=8.0 * bob)
        M.heads_rot(s, pitch=2.0 * wave(p, 1, 0.2))
    return p


# ================================================================================================ Idle
def g_idle(M, t):
    T = idle_T(M)
    p = (t % T) / T
    s = Pose(M)
    m = M.main
    st = M.style
    if st == "legs":
        h = M.hip
        s.move(m, y=0.012 * h * wave(p, 1, 0.1))
        s.rot(m, pitch=0.8 * wave(p, 1, 0.25), roll=0.6 * wave(p, 1, 0.5))
        for i, n in enumerate(M.heads):
            s.rot(n, pitch=2.0 * wave(p, 2, 0.1 + 0.2 * i), yaw=7.0 * wave(p, 1, 0.3 + 0.27 * i),
                  roll=2.0 * wave(p, 1, 0.55))
        M.tails_rot(s, yaw=9.0 * wave(p), pitch=-2.0 + 2.0 * wave(p, 2, 0.3))
        M.wings_flap(s, 3.0 * wave(p, 1, 0.2))
        M.arms_rot(s, pitch=3.0 * wave(p, 1, 0.6), out=2.0 * wave(p, 1, 0.1))
        s.rot("Abdomen", pitch=2.5 * wave(p, 1, 0.3))
        s.rot("Chest", pitch=1.2 * wave(p, 1, 0.2), yaw=1.5 * wave(p, 1, 0.7))
    elif st == "hop":
        if M.body == "Blob":
            s.move(m, y=0.022 * M.H * wave(p, 2, 0.25))
            s.rot(m, roll=2.2 * wave(p), pitch=1.4 * wave(p, 2))
            M.arms_rot(s, out=9.0 * wave(p, 1, 0.5), pitch=4.0 * wave(p, 1, 0.2))
        else:
            s.move(m, y=0.01 * M.H * wave(p, 2))
            s.rot(m, pitch=1.0 * wave(p))
            M.arms_rot(s, pitch=2.0 * wave(p, 1, 0.3))
        M.heads_rot(s, pitch=2.0 * wave(p, 1, 0.6), yaw=6.0 * wave(p, 1, 0.3))
        M.tails_rot(s, yaw=6.0 * wave(p))
    elif st == "glide":
        s.move(m, y=0.01 * M.H * wave(p, 2), z=0.02 * wave(p))
        for n in M.stalks:
            ph = 0.0 if M.side(n) == "L" else 0.27
            s.rot(n, pitch=8.0 * wave(p, 1, ph), roll=5.0 * wave(p, 1, ph + 0.16))
        M.heads_rot(s, yaw=4.0 * wave(p, 1, 0.4))
        M.tails_rot(s, yaw=5.0 * wave(p, 1, 0.2))
    elif st == "serpent":
        s.rot(m, yaw=4.0 * wave(p), roll=2.5 * wave(p, 1, 0.1))
        M.heads_rot(s, yaw=9.0 * wave(p, 1, 0.4), pitch=3.0 * wave(p, 2, 0.1))
        M.tails_rot(s, yaw=8.0 * wave(p, 1, 0.7))
        M.wings_flap(s, 3.0 * wave(p))
    elif st in ("float", "swim", "tentacle"):
        float_base(M, s, t, T, bob=0.0 if st == "tentacle" else 1.0)
    elif st == "roll":
        ring(M, s, 5.0 * wave(p))
        s.rot("Hub", yaw=3.0 * wave(p, 1, 0.3))
        M.wings_flap(s, 4.0 * wave(p, 2))
    return s


# ================================================================================================ Fidget
FIDGET_L = 2.2


def g_fidget(M, t):
    s = Pose(M)
    m = M.main
    look = kf(t, [(0, 0), (0.35, 26), (0.75, 26), (1.05, -24), (1.45, -24), (1.8, 0)])
    tilt = kf(t, [(0, 0), (0.35, 8), (0.75, 8), (1.05, -8), (1.45, -8), (1.8, 0)])
    sniff = 6.0 * bump(t, 0.45, 0.75) - 5.0 * bump(t, 1.15, 1.4)
    flick = bump(t, 1.75, 2.1)
    st = M.style
    if st == "legs" or st == "hop" and M.body == "Frog":
        M.heads_rot(s, yaw=0.75 * look, roll=tilt, pitch=sniff)
        s.rot(m, yaw=0.25 * look, roll=-0.1 * tilt)
        s.move(m, y=-0.02 * M.hip * bump(t, 0.2, 1.6))
        M.tails_rot(s, yaw=-0.2 * look + 24.0 * flick * math.sin(TAU * 3 * t), pitch=-10.0 * flick)
        M.wings_flap(s, 22.0 * bump(t, 1.8, 2.15) * (0.5 + 0.5 * math.sin(TAU * 6 * t)))
        M.arms_rot(s, pitch=8.0 * bump(t, 0.9, 1.6), out=4.0 * bump(t, 0.3, 0.9))
        s.rot("Abdomen", pitch=-6.0 * flick)
    elif st == "hop":                          # Blob: the whole body turns to look, with a little bounce
        s.rot(m, yaw=0.8 * look, roll=0.4 * tilt)
        s.move(m, y=0.05 * M.H * (bump(t, 0.2, 0.45) + bump(t, 0.85, 1.1)))
        M.arms_rot(s, out=14.0 * bump(t, 0.2, 0.5) + 14.0 * bump(t, 0.85, 1.15))
    elif st in ("serpent", "glide"):
        s.rot(m, yaw=0.4 * look)
        M.heads_rot(s, yaw=0.7 * look, roll=tilt, pitch=8.0 * bump(t, 0.4, 0.8) + 6.0 * flick)
        M.tails_rot(s, yaw=-0.3 * look + 20.0 * flick * math.sin(TAU * 3 * t))
        for n in M.stalks:
            s.rot(n, pitch=14.0 * bump(t, 0.3, 0.8) - 10.0 * bump(t, 1.0, 1.5))
    elif st in ("float", "swim", "tentacle"):
        float_base(M, s, t, idle_T(M), bob=0.0 if st == "tentacle" else 1.0)
        s.rot(m, yaw=0.8 * look, roll=-0.3 * tilt)
        M.heads_rot(s, yaw=0.3 * look)
        M.tents_out(s, 10.0 * flick)
    elif st == "roll":
        s.rot("Hub", yaw=0.7 * look)
        ring(M, s, 12.0 * math.sin(TAU * 1.5 * t) * bump(t, 0.2, 1.9))
    return s


# ================================================================================================ Walk / Run
def walk_gen(M):
    T = M.plan.k["T"]

    def g(M_, t):
        return {n: [R, tt] for n, (R, tt) in W.pose(M.plan, (t / T) % 1.0).items()}
    return g


def gait(M, P, p, lean=0.0, bob=0.0, rock=0.0, head=None, arm=None, tail=None, wing=None, roll=None):
    """a stepping gait like walks.pose, with a lean, a run bounce and (gallop) a rocking body"""
    k = P.k
    s = Pose(M)
    beta = k["beta"]
    for lg in P.legs:
        q = p + lg.phase
        if isinstance(lg, IKLeg):
            s.ik[lg.name] = lg.target(q, k)
        else:
            R, tt = leg_pose(lg, q, k)
            s.world[lg.name] = (R, tt)
    m = M.main
    ph0 = P.legs[0].phase if P.legs else 0.0
    y = -P.crouch - bob * math.cos(2 * TAU * (p - ph0 - beta / 2))
    s.move(m, y=y)
    s.rot(m, pitch=lean + rock * math.cos(TAU * (p - 0.42)) + k.get("pitch", 0) * math.sin(2 * TAU * p),
          roll=(k.get("roll", 0) if roll is None else roll) * math.cos(TAU * (p - beta / 2)),
          yaw=k.get("body_yaw", 0) * math.sin(TAU * (p - beta / 2)))
    hd = k.get("head", 0) if head is None else head
    for n in M.heads:
        sd = M.side(n)
        s.rot(n, pitch=-hd * math.cos(2 * TAU * p) - 0.6 * lean - 0.5 * rock * math.cos(TAU * (p - 0.42)),
              yaw=k.get("head_yaw", 0) * math.sin(TAU * (p - beta / 2)))
        if k.get("heads_yaw") and sd:
            s.rot(n, yaw=k["heads_yaw"] * math.sin(TAU * p + (0 if sd == "L" else math.pi)))
    am = k.get("arm") if arm is None else arm
    legphase = {(lg.side, lg.idx): lg.phase for lg in P.legs}
    if am and M.fam != "ape":
        for n in M.arms:
            if M.parent.get(n) in M.arms:
                continue
            sd = M.side(n)
            if M.fam in ("biped", "march", "bird", "flapwalk"):
                ph = legphase.get((sd, 1), 0.0)
                s.rot(n, pitch=-am * math.cos(TAU * (p + ph)) + (25.0 if M.fam == "biped" else 0.0))
            else:
                s.rot(n, pitch=am * math.sin(TAU * p + (0 if sd == "L" else math.pi)))
    ta = k.get("tail", 0) if tail is None else tail
    for n in M.tails:
        c = M._chain(n)
        extra = {"TailL": 0.0, "TailM": 0.33, "TailR": 0.66}.get(n, 0.0)
        if M.body == "Scorpion" or k.get("tail_curl"):
            s.rot(n, pitch=(3 + 3 * c) * math.sin(TAU * (p - 0.12 * c)))
        else:
            s.rot(n, yaw=ta * (1 + 0.4 * c) * math.sin(TAU * (p - 0.12 * c - extra)),
                  pitch=-6.0 - 0.3 * lean + 0.25 * ta * math.sin(2 * TAU * (p - 0.12 * c - extra)))
    wa = k.get("wing", 0) if wing is None else wing
    f = k.get("wingf", 1)
    for n in M.wings:
        g = M.sgn(n) or (1.0 if n.endswith("R") else -1.0)
        up = 0.5 - 0.5 * math.cos(TAU * f * p)
        s.rot(n, roll=g * wa * (up - 0.3))
    s.rot("Chest", yaw=3.0 * math.sin(TAU * (p - beta / 2)), pitch=1.0 * math.sin(2 * TAU * p))
    s.rot("Abdomen", pitch=3.0 * math.sin(2 * TAU * p), yaw=2.0 * math.sin(TAU * p))
    return s


RUN_LEAN = {"quad": -2.0, "sprawl": 0.0, "insect6": 0.0, "insect4": -2.0, "arach8": 0.0, "biped": -11.0,
            "bird": -12.0, "march": -6.0, "flapwalk": -8.0, "ape": -5.0}


def run_gen(M):
    P = M.run
    T = P.k["T"]

    def g(M_, t):
        p = (t / T) % 1.0
        if M.style == "legs":
            k = P.k
            rock = 5.0 if getattr(P, "gallop", False) else 0.0
            s = gait(M, P, p, lean=RUN_LEAN[M.fam], bob=k.get("bob", 0.05) * 0.8, rock=rock,
                     head=k.get("head", 2.0) * 1.3, arm=(k.get("arm") or 0) * 1.9 if M.fam != "ape" else None,
                     tail=k.get("tail", 8) * 1.2, wing=k.get("wing", 6) * (3.0 if M.flyer else 1.6),
                     roll=k.get("roll", 1.0) * 1.3)
            if M.flyer:                        # flapping run: wings half open
                for n in M.wings:
                    gg = M.sgn(n) or (1.0 if n.endswith("R") else -1.0)
                    s.rot(n, roll=gg * (14.0 + 30.0 * math.sin(TAU * 2 * p)))
            return s
        s = Pose(M)
        for n, (R, tt) in W.pose(P, p).items():
            s.R[n] = R
            s.t[n] = V(tt)
        lean = {"float": -10.0, "swim": -3.0, "tentacle": -6.0, "serpent": -2.0, "glide": 0.0, "hop": 0.0}.get(
            M.style, 0.0)
        s.rot(M.main, pitch=lean)
        if M.style == "float" and M.flyer:
            M.wings_flap(s, 18.0 * wave(p, 4))
        return s
    return g, T, P.speed


# ================================================================================================ Jump / Fall / Land
FALL_T = 0.6
FALL_TUCK = (0.0, 0.2, -0.05)


def _fall_pose(M, s, p):
    """the airborne pose (also where Jump ends and Land starts)"""
    m = M.main
    st = M.style
    if st == "legs":
        M.legs_carry(s, 1.0, tuck=(FALL_TUCK[0], FALL_TUCK[1] + 0.04 * wave(p), FALL_TUCK[2]), fk=(10.0, 0, 0))
        s.rot(m, pitch=6.0 + 1.5 * wave(p))
        M.heads_rot(s, pitch=4.0 + 2.0 * wave(p, 1, 0.2))
        M.wings_flap(s, 12.0 + 14.0 * wave(p))
        M.arms_rot(s, pitch=30.0 + 8.0 * wave(p, 1, 0.3), out=14.0)
        M.tails_rot(s, pitch=-9.0 + 3.0 * wave(p, 1, 0.4))
    elif st == "hop":
        M.arms_rot(s, out=36.0 + 6.0 * wave(p), pitch=18.0 if M.body == "Frog" else 6.0)
        M.fk_limbs(s, pitch=-14.0 + 8.0 * wave(p))
        s.rot(m, pitch=4.0)
    elif st in ("serpent", "glide"):
        s.rot(m, pitch=7.0, yaw=5.0 * wave(p))
        M.tails_rot(s, yaw=10.0 * wave(p, 1, 0.3), pitch=-6.0)
        for n in M.stalks:
            s.rot(n, pitch=-10.0)
    elif st in ("float", "swim", "tentacle"):
        M.tents_out(s, -12.0 + 6.0 * wave(p))
        M.arms_rot(s, out=10.0 + 5.0 * wave(p))
        M.wings_flap(s, 14.0 * wave(p))
        M.tails_rot(s, pitch=-8.0)
    elif st == "roll":
        ring(M, s, 4.0 * wave(p))


def g_fall(M, t):
    s = Pose(M)
    _fall_pose(M, s, (t % FALL_T) / FALL_T)
    return s


def jump_len(M):
    return 0.55 if M.heavy else 0.45


def g_jump(M, t):
    s = Pose(M)
    m = M.main
    L = jump_len(M)
    u = t / L
    st = M.style
    h = M.hip
    if st == "legs":
        w = seg(u, 0.46, 0.72)
        if w > 0:
            _fall_pose(M, s, 0.0)
            for n in list(s.w):
                s.w[n] = w
            s.e = {n: [x * w for x in e] for n, e in s.e.items()}
        s.move(m, y=kf(u, [(0, 0), (0.32, -0.14 * h, "out"), (0.55, 0.07 * h, "in"), (1.0, 0.0)]))
        s.rot(m, pitch=kf(u, [(0, 0), (0.32, 4), (0.58, 11, "in"), (1.0, 6)]) - (6.0 * w if w else 0.0))
        M.heads_rot(s, pitch=kf(u, [(0, 0), (0.32, -7), (0.6, 8), (1.0, 4)]) - 4.0 * w)
        M.wings_flap(s, kf(u, [(0, 0), (0.32, 24), (0.62, -18, "in"), (1.0, 12)]) - 12.0 * w)
        M.arms_rot(s, pitch=kf(u, [(0, 0), (0.32, -25), (0.66, 40), (1.0, 30)]) - 30.0 * w)
        M.tails_rot(s, pitch=kf(u, [(0, 0), (0.32, 5), (0.7, -10), (1.0, -9)]) + 9.0 * w)
        s.clamp = True
    elif st == "hop":
        s.move(m, y=kf(u, [(0, 0), (0.35, -0.1 * M.H, "out"), (0.6, 0.06 * M.H, "in"), (1.0, 0)]))
        M.arms_rot(s, out=kf(u, [(0, 0), (0.35, -8), (0.7, 40), (1.0, 36)]),
                   pitch=kf(u, [(0, 0), (1.0, 18 if M.body == "Frog" else 6)]))
        M.fk_limbs(s, pitch=kf(u, [(0, 0), (0.35, 10), (0.65, -38, "in"), (1.0, -14)]))
        s.rot(m, pitch=kf(u, [(0, 0), (0.35, -4), (0.7, 6), (1.0, 4)]))
    elif st in ("serpent", "glide"):
        s.move(m, y=kf(u, [(0, 0), (0.35, -0.06 * M.H), (0.65, 0.08 * M.H, "in"), (1.0, 0)]))
        s.rot(m, pitch=kf(u, [(0, 0), (0.35, -6), (0.7, 12, "in"), (1.0, 7)]))
        M.tails_rot(s, pitch=kf(u, [(0, 0), (1.0, -6)]))
        for n in M.stalks:
            s.rot(n, pitch=kf(u, [(0, 0), (1.0, -10)]))
    elif st in ("float", "swim", "tentacle"):
        s.move(m, y=kf(u, [(0, 0), (0.3, -0.03 * M.size), (0.7, 0.12 * M.size, "in"), (1.0, 0.04 * M.size)]))
        M.tents_out(s, kf(u, [(0, 0), (0.35, 14), (0.7, -14, "in"), (1.0, -12)]))
        M.arms_rot(s, out=kf(u, [(0, 0), (0.35, -6), (1.0, 10)]))
        M.tails_rot(s, pitch=kf(u, [(0, 0), (1.0, -8)]))
    elif st == "roll":
        s.move("Hub", y=kf(u, [(0, 0), (0.35, -0.06 * M.H), (0.7, 0.06 * M.H, "in"), (1.0, 0)]))
    return s


def g_land(M, t):
    s = Pose(M)
    m = M.main
    L = jump_len(M)
    u = t / L
    st = M.style
    h = M.hip
    if st == "legs":
        w = 1.0 - seg(u, 0.0, 0.14)
        if w > 0:
            _fall_pose(M, s, 0.0)
            for n in list(s.w):
                s.w[n] = w
            s.e = {n: [x * w for x in e] for n, e in s.e.items()}
        s.move(m, y=kf(u, [(0, 0), (0.13, -0.03 * h), (0.3, -0.18 * h, "out"), (0.66, 0.03 * h), (1.0, 0)]))
        s.rot(m, pitch=kf(u, [(0, 0), (0.15, -6), (0.32, -10), (0.7, 1), (1.0, 0)]) - 6.0 * (1 - w) + 0.0)
        M.heads_rot(s, pitch=kf(u, [(0, 0), (0.3, -12), (0.66, 4), (1.0, 0)]))
        M.wings_flap(s, kf(u, [(0, 0), (0.28, -22), (0.66, 8), (1.0, 0)]))
        M.arms_rot(s, pitch=kf(u, [(0, 0), (0.3, -12), (1.0, 0)]))
        M.tails_rot(s, pitch=kf(u, [(0, 0), (0.3, 12), (0.6, -5), (1.0, 0)]))
        s.clamp = True
    elif st == "hop":
        sq = 0.16 if M.body == "Blob" else 0.1
        s.move(m, y=kf(u, [(0, 0), (0.25, -sq * M.H, "out"), (0.6, 0.03 * M.H), (1.0, 0)]))
        M.arms_rot(s, out=kf(u, [(0, 36), (0.25, -12), (0.6, 6), (1.0, 0)]),
                   pitch=kf(u, [(0, 18 if M.body == "Frog" else 6), (0.4, 0)]))
        M.fk_limbs(s, pitch=kf(u, [(0, -14), (0.25, 8), (1.0, 0)]))
        s.rot(m, pitch=kf(u, [(0, 4), (0.25, -6), (0.6, 2), (1.0, 0)]))
    elif st in ("serpent", "glide"):
        s.move(m, y=kf(u, [(0, 0), (0.25, -0.05 * M.H), (0.6, 0.01), (1.0, 0)]))
        s.rot(m, pitch=kf(u, [(0, 7), (0.25, -6), (0.6, 2), (1.0, 0)]))
        M.tails_rot(s, pitch=kf(u, [(0, -6), (0.3, 8), (1.0, 0)]))
        s.clamp = True
    elif st in ("float", "swim", "tentacle"):
        s.move(m, y=kf(u, [(0, 0.04 * M.size), (0.3, -0.04 * M.size), (0.65, 0.01 * M.size), (1.0, 0)]))
        M.tents_out(s, kf(u, [(0, -12), (0.3, 16), (0.65, -4), (1.0, 0)]))
        M.arms_rot(s, out=kf(u, [(0, 10), (0.3, -8), (1.0, 0)]))
        M.tails_rot(s, pitch=kf(u, [(0, -8), (0.3, 6), (1.0, 0)]))
    elif st == "roll":
        s.move("Hub", y=kf(u, [(0, 0), (0.3, -0.07 * M.H), (0.65, 0.02 * M.H), (1.0, 0)]))
        ring(M, s, kf(u, [(0, 0), (0.3, -6), (0.65, 3), (1.0, 0)]))
        s.clamp = True
    return s


# ================================================================================================ Happy
HAPPY_L = 1.3


def g_happy(M, t):
    s = Pose(M)
    m = M.main
    st = M.style
    h = M.hip
    wag = 26.0 * (1 - seg(t, 1.0, 1.3))
    spin = kf(t, [(0.3, 0), (0.78, 360)])
    if st == "legs" and not M.heavy:
        y = kf(t, [(0, 0), (0.22, -0.1 * h, "out"), (0.32, 0.14 * h, "out"), (0.52, 0.42 * h, "out"),
                   (0.72, 0.14 * h, "in"), (0.8, -0.08 * h, "in"), (1.0, 0.02 * h), (1.3, 0)])
        w = seg(t, 0.26, 0.34) * (1 - seg(t, 0.72, 0.8))
        M.legs_carry(s, w, tuck=(0, 0.22 * w, 0), fk=(14.0 * w, 0, 0))
        s.move(m, y=y)
        s.rot(m, yaw=spin, pitch=6.0 * bump(t, 0.25, 0.8))
        M.heads_rot(s, pitch=10.0 * bump(t, 0.25, 0.85) - 6.0 * bump(t, 0.8, 1.0))
        M.wings_flap(s, 30.0 * bump(t, 0.25, 0.85) * (0.5 + 0.5 * math.sin(TAU * 5 * t)))
        if M.fam in ("biped", "march"):
            M.arms_rot(s, pitch=kf(t, [(0, 0), (0.3, 120), (0.85, 120), (1.15, 0)]),
                       out=kf(t, [(0, 0), (0.3, 25), (0.85, 25), (1.15, 0)]))
        else:
            M.arms_rot(s, pitch=25.0 * bump(t, 0.25, 0.9), out=10.0 * bump(t, 0.25, 0.9))
        M.tails_rot(s, wag=wag, freq=4.0, pitch=-8.0)
        s.clamp = True
    elif st == "legs":                     # heavy bodies: a happy shimmy and a stomp
        s.rot(m, roll=7.0 * math.sin(TAU * 2.2 * t) * bump(t, 0.1, 1.2), pitch=3.0 * bump(t, 0.1, 0.5))
        s.move(m, y=-0.05 * h * bump(t, 0.1, 0.45) + 0.04 * h * bump(t, 0.5, 0.75) - 0.04 * h * bump(t, 0.8, 1.1))
        M.heads_rot(s, pitch=10.0 * math.sin(TAU * 2.2 * t + 1) * bump(t, 0.1, 1.2), yaw=8.0 * bump(t, 0.3, 1.0))
        if M.fam == "march":
            M.arms_rot(s, pitch=kf(t, [(0, 0), (0.35, 110), (0.9, 110), (1.2, 0)]), out=20.0 * bump(t, 0.2, 1.2))
        M.tails_rot(s, wag=wag, freq=3.0)
        M.wings_flap(s, 16.0 * bump(t, 0.2, 1.1))
        s.clamp = True
    elif st == "hop":
        s.move(m, y=kf(t, [(0, 0), (0.22, -0.1 * M.H, "out"), (0.52, 0.38 * M.H, "out"), (0.8, -0.08 * M.H, "in"),
                           (1.0, 0.02 * M.H), (1.3, 0)]))
        s.rot(m, yaw=spin)
        M.arms_rot(s, out=40.0 * bump(t, 0.25, 0.9), pitch=20.0 * bump(t, 0.25, 0.9))
        M.fk_limbs(s, pitch=-30.0 * bump(t, 0.25, 0.85))
        M.tails_rot(s, wag=wag, freq=4.0)
    elif st in ("serpent", "glide"):
        s.rot(m, yaw=10.0 * math.sin(TAU * 2.5 * t) * bump(t, 0.05, 1.25))
        s.move(m, y=0.05 * M.H * bump(t, 0.1, 1.2))
        M.heads_rot(s, pitch=10.0 * math.sin(TAU * 3 * t) * bump(t, 0.1, 1.2), roll=8.0 * bump(t, 0.3, 1.0))
        M.tails_rot(s, wag=wag, freq=3.0)
        for n in M.stalks:
            s.rot(n, pitch=15.0 * math.sin(TAU * 3 * t) * bump(t, 0.1, 1.2))
    elif st in ("float", "swim"):
        float_base(M, s, t, idle_T(M))
        s.move(m, y=0.16 * M.size * bump(t, 0.15, 1.1))
        s.rot(m, yaw=kf(t, [(0.2, 0), (0.9, 360)]))
        M.tents_out(s, 22.0 * bump(t, 0.2, 1.0))
        M.arms_rot(s, out=25.0 * bump(t, 0.2, 1.0), pitch=20.0 * bump(t, 0.2, 1.0))
        M.tails_rot(s, wag=wag, freq=3.0)
    elif st == "tentacle":
        s.move(m, y=0.08 * M.size * (bump(t, 0.1, 0.45) + bump(t, 0.55, 0.9)))
        s.rot(m, roll=8.0 * math.sin(TAU * 2 * t) * bump(t, 0.05, 1.2))
        M.tents_wave(s, t / 0.5, 22.0 * bump(t, 0.05, 1.25))
        M.heads_rot(s, pitch=8.0 * bump(t, 0.2, 1.0))
    elif st == "roll":
        s.move("Hub", y=0.12 * M.H * bump(t, 0.25, 0.8))
        ring(M, s, kf(t, [(0, 0), (0.4, 35), (0.85, -25), (1.2, 0)]))
        s.clamp = True
    return s


# ================================================================================================ Hit
HIT_L = 0.3


def g_hit(M, t):
    s = Pose(M)
    m = M.main
    st = M.style
    if air(M):
        hover_base(M, s, t)
    elif st in ("float", "swim", "tentacle"):
        float_base(M, s, t, hover_T(M), bob=1.0 if st != "tentacle" else 0.0)
    pitch = kf(t, [(0, 0), (0.05, 9, "snap"), (0.16, -2), (0.3, 0)])
    z = kf(t, [(0, 0), (0.05, 0.05 * M.Lz, "snap"), (0.3, 0)])
    y = kf(t, [(0, 0), (0.05, -0.04 * M.hip, "snap"), (0.18, 0.01 * M.hip), (0.3, 0)])
    roll = kf(t, [(0, 0), (0.05, 4.5, "snap"), (0.16, -1.5), (0.3, 0)])
    if st == "roll":
        s.move("Hub", z=z, y=0.5 * y)
        ring(M, s, -12.0 * bump(t, 0, 0.3))
        return s
    s.move(m, z=z, y=y)
    s.rot(m, pitch=pitch, roll=roll)
    hp = kf(t, [(0, 0), (0.06, 14, "snap"), (0.18, -4), (0.3, 0)])
    M.heads_rot(s, pitch=hp, yaw=6.0 * bump(t, 0.02, 0.25))
    M.wings_flap(s, 18.0 * bump(t, 0.0, 0.25))
    M.arms_rot(s, out=12.0 * bump(t, 0.0, 0.26), pitch=-10.0 * bump(t, 0.0, 0.26))
    M.tents_out(s, 12.0 * bump(t, 0.0, 0.28))
    for n in M.stalks:
        s.rot(n, pitch=-18.0 * bump(t, 0.0, 0.3))
    s.clamp = not (air(M) or st in ("float", "swim"))
    return s


# ================================================================================================ Death
DEATH_L = 1.3


def _death_core(M, s, t):
    """the fall, without the drop to the ground (worked out afterwards)"""
    m = M.main
    st = M.style
    flip = st == "legs" and M.fam in INSECT_FLIP or M.body == "Frog" or st == "swim" and M.body != "Skyserpent"
    if st == "roll":
        s.rot("Hub", pitch=kf(t, [(0.1, 0), (0.62, -88, "in"), (0.72, -80), (0.84, -88)]))
        return
    if st in ("float", "tentacle") and M.tents:
        # jellies and krakens sink: the bell tips a little and the tentacles splay out on the ground
        s.rot(m, pitch=kf(t, [(0, 0), (0.08, 8, "snap"), (0.3, 2), (0.72, -12, "in"), (0.86, -9), (1.0, -12)]),
              roll=kf(t, [(0.15, 0), (0.72, 16, "in"), (0.86, 12), (1.0, 16)]))
        w = seg(t, 0.15, 0.8)
        M.tents_out(s, 70.0 * w)
        M.heads_rot(s, pitch=kf(t, [(0, 0), (0.08, 10, "snap"), (0.3, 0), (0.8, -15)]))
        M.wings_flap(s, -12.0 * w)
        M.arms_rot(s, out=30.0 * w, pitch=10.0 * w)
        M.tails_rot(s, pitch=-10.0 * w)
        return
    if st in ("serpent", "glide"):
        # one rigid body holds the coil and the raised neck: slump over a little, the head flops down
        lean = 46.0 if st == "serpent" else 8.0
        dip = -14.0 if st == "serpent" else 0.0
        s.rot(m, pitch=kf(t, [(0, 0), (0.08, 5, "snap"), (0.3, 0), (0.62, dip, "in"), (0.72, dip * 0.7),
                              (0.84, dip)]),
              roll=kf(t, [(0.15, 0), (0.62, lean, "in"), (0.72, lean - 7), (0.84, lean)]))
        w = seg(t, 0.12, 0.6)
        M.heads_rot(s, pitch=kf(t, [(0, 0), (0.08, 16, "snap"), (0.3, 6), (0.66, -42, "in"), (0.76, -34),
                                    (0.9, -42)]), roll=18.0 * w)
        M.tails_rot(s, pitch=kf(t, [(0, 0), (0.2, 6), (0.8, -4)]), yaw=kf(t, [(0, 0), (0.25, -14), (0.8, 22)]))
        M.wings_flap(s, kf(t, [(0, 0), (0.2, 20), (0.8, -10)]))
        M.arms_rot(s, out=15.0 * w, pitch=10.0 * w)
        for n in M.stalks:
            s.rot(n, pitch=-50.0 * w)
        return
    # recoil
    s.rot(m, pitch=kf(t, [(0, 0), (0.08, 8, "snap"), (0.3, 2)]))
    s.move(m, z=kf(t, [(0, 0), (0.08, 0.04 * M.Lz, "snap"), (0.5, 0.0)]))
    if flip:
        s.rot(m, roll=kf(t, [(0.15, 0), (0.62, 176, "in"), (0.72, 166), (0.84, 176)]))
    else:
        s.rot(m, roll=kf(t, [(0.15, 0), (0.6, 84, "in"), (0.7, 76), (0.82, 84)]))
    w = seg(t, 0.12, 0.45)
    if M.legs:
        curl = 0.4 if flip else 0.12
        twitch = 0.06 * math.sin(TAU * 4 * t) * bump(t, 0.85, 1.12) if flip else 0.0
        M.legs_carry(s, w, tuck=(0, (curl + twitch) * w, 0.05 * w), fk=(12.0 * w, 0, (25.0 if flip else 0.0) * w))
    M.fk_limbs(s, pitch=15.0 * w, out=10.0 * w)
    M.heads_rot(s, pitch=kf(t, [(0, 0), (0.08, 12, "snap"), (0.25, 0), (0.7, -18)]), roll=12.0 * w)
    M.tails_rot(s, pitch=kf(t, [(0, 0), (0.2, -8), (0.8, 10)]), yaw=10.0 * w)
    M.wings_flap(s, kf(t, [(0, 0), (0.2, 25), (0.7, -15), (1.0, -5)]))
    M.arms_rot(s, out=22.0 * w, pitch=kf(t, [(0, 0), (0.2, -20), (0.8, 10)]))
    M.tents_out(s, 35.0 * w)
    for n in M.stalks:
        s.rot(n, pitch=40.0 * w)
    s.rot("Abdomen", pitch=10.0 * w)


def _death_drop(M):
    """how far the body must drop (or rise) at the end so its lowest point rests on the ground"""
    if getattr(M, "_ddrop", None) is None:
        s = Pose(M)
        _death_core(M, s, DEATH_L)
        res = finalize(M, s)
        M._ddrop = M.ground - lowest(M, res)
    return M._ddrop


def g_death(M, t):
    s = Pose(M)
    st = M.style
    fall = kf(t, [(0.12, 0), (0.6, 1, "in"), (0.7, 0.93), (0.82, 1.0)])
    start = 0.0
    if air(M):
        start = M.hover_h
        hb = Pose(M)
        hover_base(M, hb, 0.0)
        k = 1 - seg(t, 0.0, 0.35)
        for n in M.names:
            s.e[n] = [x * k for x in hb.e[n]]
        for n in hb.w:
            s.w[n] = hb.w[n] * k
            if n in hb.tuck:
                s.tuck[n] = hb.tuck[n] * k
    _death_core(M, s, t)
    if air(M):
        for n in M.legs:
            s.w[n] = 1.0
    drop = _death_drop(M)
    tgt = start + (drop - start) * fall
    if st == "roll":
        s.move("Hub", y=drop * fall)
    else:
        s.move(M.main, y=tgt)
    s.clamp = True
    return s


# ================================================================================================ Dodge
DODGE_L = 0.4


def g_dodge(M, t):
    s = Pose(M)
    m = M.main
    st = M.style
    side = kf(t, [(0, 0), (0.07, -0.03), (0.2, 1.0, "out"), (0.4, 0)])
    if air(M):
        hover_base(M, s, t)
        s.rot(m, roll=kf(t, [(0.02, 0), (0.32, -360)]))
        s.move(m, x=0.35 * M.size * side)
        return s
    if st in ("float", "swim", "tentacle"):
        float_base(M, s, t, hover_T(M), bob=1.0 if st != "tentacle" else 0.0)
        s.move(m, x=0.3 * M.size * side, z=0.08 * M.Lz * side)
        s.rot(m, roll=-22.0 * side, yaw=-10.0 * side)
        M.tents_out(s, -10.0 * side)
        return s
    if st == "roll":
        ring(M, s, -20.0 * side)
        s.move("Hub", x=0.25 * M.Wx * side + 0.0, y=0.05 * M.H * bump(t, 0.05, 0.3))
        s.rot("Hub", roll=-12.0 * side)
        return s
    h = M.hip
    s.move(m, x=0.22 * max(M.Wx, 0.6) * side, z=0.08 * M.Lz * side,
           y=kf(t, [(0, 0), (0.06, -0.07 * h), (0.17, 0.08 * h, "out"), (0.28, -0.05 * h), (0.4, 0)]))
    s.rot(m, roll=-10.0 * side, yaw=-8.0 * side, pitch=4.0 * side)
    M.heads_rot(s, yaw=12.0 * side)
    if M.legs:
        w = 0.7 * bump(t, 0.07, 0.3)
        M.legs_carry(s, w, tuck=(0, 0.16, 0), fk=(10.0 * w, 0, 0))
    M.wings_flap(s, 18.0 * bump(t, 0.05, 0.35))
    M.arms_rot(s, out=14.0 * side)
    s.clamp = True
    return s


# ================================================================================================ Hover / Fly
def g_hover(M, t):
    s = Pose(M)
    if air(M):
        hover_base(M, s, t)
    else:
        float_base(M, s, t, hover_T(M))
        if M.body in ("Hornet", "Angel"):
            p = (t % hover_T(M)) / hover_T(M)
            M.wings_flap(s, (16.0 if M.body == "Hornet" else 22.0) * wave(p, 3 if M.body == "Hornet" else 2))
    return s


def fly_T(M):
    if air(M) or M.body in ("Hornet", "Angel"):
        return 0.7
    return 1.0 if M.style != "swim" else 0.9


def g_fly(M, t):
    s = Pose(M)
    m = M.main
    T = fly_T(M)
    p = (t % T) / T
    if air(M):
        pitch = {"bird": -34.0, "flapwalk": -38.0, "insect4": -8.0}.get(M.fam, -15.0)
        s.move(m, y=M.hover_h + 0.06 * M.size * wave(p, 1, 0.3), z=0.0)
        s.rot(m, pitch=pitch + 3.0 * wave(p, 1, 0.1))
        M.legs_carry(s, 1.0, tuck=(0, 0.32, 0.32), fk=(-35.0, 0, 0))
        M.fk_limbs(s, pitch=-30.0)
        a = {"bird": 58.0, "flapwalk": 62.0, "insect4": 40.0}.get(M.fam, 40.0)
        M.wings_flap(s, 10.0 + a * wave(p), sweep=14.0 * wave(p, 1, 0.25))
        M.heads_rot(s, pitch=-0.75 * pitch - 3.0 * wave(p, 1, 0.2))
        M.tails_rot(s, pitch=-0.3 * pitch - 6.0, yaw=4.0 * wave(p, 1, 0.5))
        M.arms_rot(s, pitch=-20.0)
        return s
    st = M.style
    k = M.plan.k
    if st == "float":
        s.move(m, y=k.get("bob", 0.1) * 1.2 * wave(p, 1), z=0.0)
        s.rot(m, pitch=-14.0 + 3.0 * wave(p, 1, 0.5), roll=1.5 * wave(p))
        M.heads_rot(s, pitch=8.0)
        for n in M.arms:
            if M.parent.get(n) in M.arms:
                continue
            s.rot(n, pitch=-25.0 + 10.0 * wave(p, 1, 0.3))
        M.fk_limbs(s, pitch=-22.0 + 5.0 * wave(p, 1, 0.2))
        M.tents_wave(s, p, 12.0, curl=-16.0, f=1)
        if M.body == "Jellyfish":                   # pulse swim: the bell beats, tentacles trail
            M.tents_out(s, 16.0 * wave(p, 1, 0.1))
        f = 4 if M.body == "Hornet" else 2
        M.wings_flap(s, (18.0 if M.body == "Hornet" else 30.0) * wave(p, f))
        M.tails_rot(s, pitch=-12.0, yaw=8.0 * wave(p, 1, 0.3))
    elif st == "swim":
        s.move(m, y=k.get("bob", 0.08) * wave(p, 1, -0.2))
        s.rot(m, pitch=-4.0 + 2.0 * wave(p), yaw=4.0 * wave(p, 1, 0.1))
        for n in M.arms:
            s.rot(n, roll=M.sgn(n) * 22.0 * wave(p, 1, 0.6))
        axis_yaw = k.get("tail_axis") == "yaw"
        for n in M.tails:
            c = M._chain(n)
            v = 22.0 * (1 + 0.4 * c) * wave(p, 1, -0.2 - 0.12 * c)
            s.rot(n, yaw=v) if axis_yaw else s.rot(n, pitch=v)
        M.heads_rot(s, yaw=-4.0 * wave(p, 1, 0.1))
        M.wings_flap(s, 10.0 * wave(p))
    elif st == "tentacle":
        s.move(m, y=M.hover_h + 0.06 * M.size * wave(p))
        s.rot(m, pitch=-12.0)
        M.tents_wave(s, p, 14.0, curl=-20.0, f=1)
        M.tents_out(s, 14.0 * wave(p, 1, 0.1))
    return s


# ================================================================================================ attacks
def weapon_arm(M):
    if getattr(M, "_warm", None) is None:
        if M.body == "Sentinel":
            M._warm = "ArmR"
        else:
            best, arm = -1, None
            for n in M.arms:
                pts = M.pts.get(n) or []
                if pts:
                    hgt = max(p.y for p in pts) - min(p.y for p in pts)
                    if hgt > best:
                        best, arm = hgt, n
            M._warm = arm or "ArmR"
    return M._warm


def _start(M, s, t):
    """the stance an attack starts from: hovering for flyers and floaters"""
    if air(M):
        hover_base(M, s, t, flap=False)
        return True
    if M.style in ("float", "swim", "tentacle"):
        float_base(M, s, t, hover_T(M), bob=1.0 if M.style != "tentacle" else 0.0)
    return False


def _lunge(M, s, t, wind, hit, end, back=0.08, fwd=0.2, rise=0.0, pw=0.0, ph=0.0):
    m = M.main
    s.move(m, z=kf(t, [(0, 0), (wind, back * M.Lz, "out"), (hit, -fwd * M.Lz, "in"), (hit + 0.12, -0.8 * fwd * M.Lz),
                       (end, 0)]),
           y=kf(t, [(0, 0), (wind, -0.04 * M.hip), (hit, rise * M.hip, "in"), (end, 0)]))
    s.rot(m, pitch=kf(t, [(0, 0), (wind, pw, "out"), (hit, ph, "in"), (hit + 0.12, 0.5 * ph), (end, 0)]))


def _bite(M, s, t, wind, hit, end, amp=1.0, stagger=0.0):
    for i, n in enumerate(M.heads):
        dt = 0.0
        sd = M.side(n)
        if stagger and sd:
            dt = -stagger if sd == "L" else stagger
        tt = t + dt
        s.rot(n, pitch=amp * kf(tt, [(0, 0), (wind, 14), (hit - 0.03, 18), (hit, -14, "snap"), (hit + 0.12, -6),
                                     (end, 0)]))


def _carry_curve(t, a, b, c, d):
    """0 before a, up to 1 at b, held to c, back to 0 at d"""
    return seg(t, a, b) * (1 - seg(t, c, d))


def _fore_strike(M, s, t, names, up, hit, end, lift=0.55, reach=-0.45, across=-0.25):
    """lift front feet and strike down (claw swipe, stomp): IK legs through targets, rigid legs through FK"""
    w = _carry_curve(t, 0.03, 0.12, hit + 0.1, min(end, hit + 0.24))
    for n in names:
        lg = M.legs.get(n)
        if lg is None:
            continue
        g = 1.0 if M.side(n) == "R" else -1.0
        y = kf(t, [(0, 0), (up, lift), (hit, 0.12, "in"), (end, 0)])
        z = kf(t, [(0, 0), (up, -0.2), (hit, reach, "in"), (end, 0)])
        x = kf(t, [(0, 0), (up, 0.1 * g), (hit, across * g, "in"), (end, 0)])
        s.w[n] = max(s.w.get(n, 0.0), w)
        if isinstance(lg, IKLeg):
            s.tuck[n] = s.tuck.get(n, V()) + V((x, y, z)) * M.hip
        else:
            s.rot(n, pitch=w * kf(t, [(0, 0), (up, 70), (hit, 20, "in"), (end, 0)]),
                  roll=w * kf(t, [(0, 0), (up, 12 * g), (hit, -18 * g, "in"), (end, 0)]))


def _arm_swipe(M, s, t, arm, wind, hit, end, big=1.0):
    s.rot(arm, pitch=big * kf(t, [(0, 0), (wind, -35), (hit, 85, "in"), (hit + 0.12, 70), (end, 0)]))
    g = M.sgn(arm)
    s.rot(arm, roll=g * big * kf(t, [(0, 0), (wind, 35), (hit, -20, "in"), (end, 0)]))
    s.rot(M.main, yaw=-g * kf(t, [(0, 0), (wind, -14), (hit, 16, "in"), (end, 0)]))


def att_clawbite(M, s, t, i, L):
    m = M.main
    h = M.hip
    if i == 1:                                  # claw swipe
        hit = 0.3
        s.rot(m, pitch=kf(t, [(0, 0), (0.18, 10, "out"), (hit, -4, "in"), (0.42, -6), (L, 0)]),
              roll=kf(t, [(0, 0), (0.18, 5), (hit, -3), (L, 0)]),
              yaw=kf(t, [(0, 0), (0.18, -8), (hit, 10, "in"), (L, 0)]))
        s.move(m, y=kf(t, [(0, 0), (0.18, 0.06 * h), (hit, -0.03 * h, "in"), (L, 0)]),
               z=kf(t, [(0, 0), (0.18, 0.04 * M.Lz), (hit, -0.08 * M.Lz, "in"), (L, 0)]))
        if M.body == "Raptor":                  # a sickle-claw kick
            _fore_strike(M, s, t, ["LegR1"], 0.18, hit, L, lift=0.5, reach=-0.6, across=0.0)
        elif M.fam in ("biped", "march"):
            _arm_swipe(M, s, t, "ArmR", 0.18, hit, L)
        else:
            fr = [n for n in M.fore if M.side(n) == "R"] or M.fore[:1]
            _fore_strike(M, s, t, fr, 0.18, hit, L)
        M.heads_rot(s, pitch=kf(t, [(0, 0), (0.18, 6), (hit, -8), (L, 0)]))
        return [("Hit", hit)]
    hit = 0.36                                  # bite lunge
    _lunge(M, s, t, 0.2, hit, L, back=0.1, fwd=0.22, rise=0.04, pw=-6, ph=4)
    _bite(M, s, t, 0.2, hit, L, stagger=0.05 if M.body == "Cerberus" else 0.0)
    fr = M.fore
    if fr:
        w = 0.5 * bump(t, 0.2, 0.55)
        M.legs_carry(s, w, tuck=(0, 0.18, -0.2), names=fr, fk=(30.0 * w, 0, 0))
    if M.fam in ("biped", "march"):
        M.arms_rot(s, pitch=60.0 * bump(t, 0.15, 0.6), out=-10.0 * bump(t, 0.15, 0.6))
    return [("Hit", hit)]


def att_tongue(M, s, t, i, L):
    m = M.main
    if i == 1:                                  # tongue whip, straight out
        rel, hit = 0.26, 0.32
        M.heads_rot(s, pitch=kf(t, [(0, 0), (0.2, 12, "out"), (rel, -6, "snap"), (0.45, -4), (L, 0)]))
        s.move(m, z=kf(t, [(0, 0), (0.2, 0.06 * M.Lz), (rel, -0.08 * M.Lz, "snap"), (L, 0)]),
               y=kf(t, [(0, 0), (0.2, -0.04 * M.hip), (rel, 0.02 * M.hip), (L, 0)]))
        s.rot(m, pitch=kf(t, [(0, 0), (0.2, 5), (rel, -4, "snap"), (L, 0)]))
        return [("Release", rel), ("Hit", hit)]
    rel, hit = 0.24, 0.34                       # tongue lash, sideways
    yaw = kf(t, [(0, 0), (0.2, 25), (hit, -30, "in"), (0.5, -20), (L, 0)])
    M.heads_rot(s, yaw=yaw, pitch=kf(t, [(0, 0), (0.2, 8), (hit, -4), (L, 0)]))
    s.rot(m, yaw=0.4 * yaw, roll=-0.15 * yaw)
    return [("Release", rel), ("Hit", hit)]


def att_web(M, s, t, i, L):
    m = M.main
    if i == 1:                                  # web shot: rear up, flick the abdomen under
        rel = 0.4
        s.rot(m, pitch=kf(t, [(0, 0), (0.25, 16, "out"), (rel, 4, "snap"), (0.55, 6), (L, 0)]))
        s.move(m, z=kf(t, [(0, 0), (0.25, 0.06 * M.Lz), (rel, -0.04 * M.Lz, "snap"), (L, 0)]),
               y=kf(t, [(0, 0), (0.25, 0.08 * M.hip), (L, 0)]))
        ab = "Abdomen" if "Abdomen" in M.names else (M.tails[0] if M.tails else None)
        if ab:
            s.rot(ab, pitch=kf(t, [(0, 0), (0.25, -18), (rel, 28, "snap"), (0.55, 20), (L, 0)]))
        w = _carry_curve(t, 0.02, 0.15, 0.55, 0.68)
        M.legs_carry(s, w, tuck=(0, 0.55, -0.2), names=M.fore, fk=(60.0 * w, 0, 0))
        return [("Release", rel)]
    hit = 0.32                                  # bite
    w = _carry_curve(t, 0.02, 0.12, 0.42, 0.55)
    M.legs_carry(s, w, tuck=(0, 0.5, -0.3), names=M.fore, fk=(55.0 * w, 0, 0))
    s.move(m, z=kf(t, [(0, 0), (0.18, 0.08 * M.Lz), (hit, -0.16 * M.Lz, "in"), (L, 0)]))
    s.rot(m, pitch=kf(t, [(0, 0), (0.18, 10), (hit, -10, "in"), (L, 0)]))
    M.heads_rot(s, pitch=kf(t, [(0, 0), (0.18, 6), (hit, -10, "snap"), (L, 0)]))
    return [("Hit", hit)]


def att_pincer(M, s, t, i, L):
    m = M.main
    claws = [n for n in M.arms if n.startswith(("Claw", "Scythe"))]
    if M.body == "Mantis":
        hit = 0.3 if i == 1 else 0.36
        which = ["ScytheR"] if i == 1 else ["ScytheL", "ScytheR"]
        for n in which:
            s.rot(n, pitch=kf(t, [(0, 0), (0.2, -18), (hit, 55, "snap"), (hit + 0.12, 45), (L, 0)]))
        s.rot("Chest", pitch=kf(t, [(0, 0), (0.2, 12), (hit, -12, "in"), (L, 0)]))
        s.move(m, z=kf(t, [(0, 0), (0.2, 0.04 * M.Lz), (hit, -0.1 * M.Lz, "in"), (L, 0)]))
        return [("Hit", hit)]
    if claws:
        if i == 2 and M.body == "Scorpion":     # tail sting over the back
            hit = 0.36
            M.tails_rot(s, pitch=kf(t, [(0, 0), (0.2, 10), (hit, -45, "snap"), (0.5, -35), (L, 0)]))
            s.rot(m, pitch=kf(t, [(0, 0), (0.2, 4), (hit, -6), (L, 0)]))
            s.move(m, z=kf(t, [(0, 0), (hit, -0.05 * M.Lz), (L, 0)]))
            return [("Hit", hit)]
        hit = 0.3 if i == 1 else 0.36
        which = [n for n in claws if M.side(n) == "R"] if i == 1 else claws
        for n in which:
            g = M.sgn(n)
            s.rot(n, pitch=kf(t, [(0, 0), (0.2, 28), (hit, -16, "snap"), (hit + 0.12, -10), (L, 0)]),
                  yaw=-g * kf(t, [(0, 0), (0.2, -18), (hit, 12, "snap"), (L, 0)]))
        s.rot(m, pitch=kf(t, [(0, 0), (0.2, 6), (hit, -4, "in"), (L, 0)]))
        s.move(m, z=kf(t, [(0, 0), (0.2, 0.04 * M.Lz), (hit, -0.1 * M.Lz, "in"), (L, 0)]),
               y=kf(t, [(0, 0), (hit, -0.04 * M.hip), (L, 0)]))
        return [("Hit", hit)]
    # mandibles (Ant, Sunscarab)
    if i == 1:
        hit = 0.3
        _lunge(M, s, t, 0.18, hit, L, back=0.06, fwd=0.15, pw=4, ph=-4)
        M.heads_rot(s, pitch=kf(t, [(0, 0), (0.18, 12), (hit, -10, "snap"), (L, 0)]),
                    yaw=10.0 * math.sin(TAU * 6 * t) * bump(t, hit, hit + 0.25))
        return [("Hit", hit)]
    h1, h2 = 0.34, 0.5
    w = _carry_curve(t, 0.02, 0.14, 0.55, 0.66)
    M.legs_carry(s, w, tuck=(0, 0.45, -0.2), names=M.fore, fk=(50.0 * w, 0, 0))
    s.rot(m, pitch=kf(t, [(0, 0), (0.18, 12), (h1, -6, "in"), (0.42, 4), (h2, -6, "in"), (L, 0)]))
    s.move(m, z=kf(t, [(0, 0), (h1, -0.1 * M.Lz, "in"), (0.42, 0), (h2, -0.1 * M.Lz, "in"), (L, 0)]))
    M.heads_rot(s, pitch=kf(t, [(0, 0), (0.2, 10), (h1, -10, "snap"), (0.42, 8), (h2, -10, "snap"), (L, 0)]))
    return [("Hit", h1), ("Hit", h2)]


def att_dive(M, s, t, i, L):
    m = M.main
    inair = air(M)
    hh = M.hover_h if inair else 0.0
    hp = hover_pitch(M) if inair else 0.0
    if inair:
        hover_base(M, s, t, flap=False)
        s.t[m] = V()
        s.e[m] = [0.0, 0.0, 0.0]
    elif M.style == "float":
        float_base(M, s, t, hover_T(M), flaps=0.0)
    if i == 1:                                  # dive
        hit = 0.45
        s.move(m, y=kf(t, [(0, hh), (0.22, hh + 0.3 * M.size, "out"), (hit, 0.2 * M.hip, "in"),
                           (0.6, 0.35 * M.hip + 0.3 * hh), (L, hh)]),
               z=kf(t, [(0, 0), (0.22, 0.15 * M.Lz), (hit, -0.5 * M.Lz, "in"), (0.6, -0.35 * M.Lz), (L, 0)]))
        s.rot(m, pitch=kf(t, [(0, hp), (0.22, hp + 15), (hit, hp - 40, "in"), (0.6, hp - 10), (L, hp)]))
        M.wings_flap(s, kf(t, [(0, 8), (0.22, 55), (0.32, -25), (hit, -35), (0.6, 40), (0.72, -20), (L, 8)]),
                     sweep=kf(t, [(0, 0), (0.3, 0), (hit, 38), (0.6, 0)]))
        if M.body == "Hornet":
            M.tails_rot(s, pitch=kf(t, [(0, 0), (0.22, -10), (hit, 35, "snap"), (0.6, 20), (L, 0)]))
        else:
            M.heads_rot(s, pitch=kf(t, [(0, 0), (hit, 25), (L, 0)]))
        for n, lg in M.legs.items():            # talons forward to strike
            if isinstance(lg, IKLeg):
                s.tuck[n] = s.tuck.get(n, V()) + V((0, 0, kf(t, [(0, 0), (0.3, 0.1), (hit, -0.4), (L, 0)]))) * M.hip
        M.arms_rot(s, pitch=kf(t, [(0, 0), (0.25, -30), (hit, 70, "in"), (L, 0)]))
        return [("Hit", hit)]
    hit = 0.3                                   # wing buffet and peck
    s.move(m, y=hh + kf(t, [(0, 0), (0.18, 0.12 * M.size), (hit, -0.05 * M.size, "in"), (L, 0)]),
           z=kf(t, [(0, 0), (0.18, 0.1 * M.Lz), (hit, -0.15 * M.Lz, "in"), (L, 0)]))
    s.rot(m, pitch=kf(t, [(0, hp), (0.18, hp + 14), (hit, hp - 12, "in"), (L, hp)]))
    M.wings_flap(s, kf(t, [(0, 8), (0.18, 60), (hit, -35, "snap"), (0.45, 10), (L, 8)]),
                 sweep=kf(t, [(0, 0), (0.18, 10), (hit, -28, "snap"), (L, 0)]))
    M.heads_rot(s, pitch=kf(t, [(0, 0), (0.18, 15), (hit, -20, "snap"), (L, 0)]))
    if M.body == "Hornet":
        M.tails_rot(s, pitch=kf(t, [(0, 0), (0.18, -8), (hit, 30, "snap"), (L, 0)]))
    M.arms_rot(s, pitch=kf(t, [(0, 0), (0.18, -20), (hit, 75, "snap"), (L, 0)]))
    return [("Hit", hit)]


def att_ram(M, s, t, i, L):
    m = M.main
    if M.style == "roll":
        if i == 1:
            hit = 0.42
            ouro(M, s, True)
            ring(M, s, kf(t, [(0, 0), (0.26, 25, "out"), (hit, -110, "in"), (0.55, -100), (L, 0)]))
            s.move("Hub", z=kf(t, [(0, 0), (0.26, 0.12 * M.Lz), (hit, -0.5 * M.Lz, "in"), (L, 0)]))
            return [("Hit", hit)]
        hit = 0.32
        s.move("Hub", y=kf(t, [(0, 0), (0.18, 0.25 * M.H, "out"), (hit, 0.0, "in"), (0.4, 0.03 * M.H), (L, 0)]))
        ring(M, s, kf(t, [(0, 0), (0.18, 15), (hit, -10, "in"), (L, 0)]))
        return [("Hit", hit)]
    if i == 1:                                  # charge
        hit = 0.42
        fwd = 0.2 if M.style == "legs" else 0.42
        _lunge(M, s, t, 0.26, hit, L, back=0.12, fwd=fwd, pw=6, ph=-8)
        M.heads_rot(s, pitch=kf(t, [(0, 0), (0.26, -10), (hit, -16), (L, 0)]))
        if M.style == "legs":
            w = 0.6 * bump(t, 0.24, 0.6)
            M.legs_carry(s, w, tuck=(0, 0.12, -0.25), names=[n for n in M.legs if M.side(n) == "R"],
                         fk=(25.0 * w, 0, 0))
            M.arms_rot(s, pitch=-25.0 * bump(t, 0.1, 0.4) + 40.0 * bump(t, 0.35, 0.7))
        M.tails_rot(s, wag=30.0 * bump(t, 0.2, 0.6), freq=4.0)
        return [("Hit", hit)]
    hit = 0.32                                  # bite
    _lunge(M, s, t, 0.18, hit, L, back=0.06, fwd=0.12, pw=-4, ph=3)
    _bite(M, s, t, 0.18, hit, L, amp=1.2)
    return [("Hit", hit)]


def att_electric(M, s, t, i, L):
    m = M.main
    if M.style == "legs":                       # Quasar: rear up and stomp a shock ring
        if i == 1:
            hit = 0.5
            s.rot(m, pitch=kf(t, [(0, 0), (0.38, 20, "out"), (hit, -3, "in"), (0.62, -1), (L, 0)]))
            s.move(m, y=kf(t, [(0, 0), (0.38, 0.12 * M.hip), (hit, -0.05 * M.hip, "in"), (L, 0)]))
            _fore_strike(M, s, t, M.fore, 0.38, hit, L, lift=0.42, reach=-0.15, across=0.0)
            M.heads_rot(s, pitch=kf(t, [(0, 0), (0.38, 15), (hit, -12, "in"), (L, 0)]),
                        roll=3.0 * math.sin(TAU * 5 * t) * bump(t, 0.1, 0.45))
            return [("Hit", hit)]
        rel = 0.32
        M.heads_rot(s, pitch=kf(t, [(0, 0), (0.2, 12), (rel, -14, "snap"), (L, 0)]))
        s.move(m, z=kf(t, [(0, 0), (0.2, 0.06 * M.Lz), (rel, -0.06 * M.Lz, "snap"), (L, 0)]))
        s.rot(m, pitch=kf(t, [(0, 0), (0.2, 5), (rel, -6, "snap"), (L, 0)]))
        return [("Release", rel)]
    if i == 1:                                  # pulse: gather, then burst
        hit = 0.5
        s.move(m, y=kf(t, [(0, 0), (0.42, 0.12 * M.size), (hit, -0.04 * M.size, "snap"), (L, 0)]))
        s.rot(m, roll=2.5 * math.sin(TAU * 5 * t) * bump(t, 0.1, 0.46), pitch=kf(t, [(0, 0), (0.42, 4),
                                                                                       (hit, -3), (L, 0)]))
        M.tents_out(s, kf(t, [(0, 0), (0.42, -18), (hit, 30, "snap"), (0.65, 18), (L, 0)]))
        M.arms_rot(s, out=kf(t, [(0, 0), (0.42, -12), (hit, 35, "snap"), (L, 0)]),
                   pitch=kf(t, [(0, 0), (0.42, 20), (hit, -10, "snap"), (L, 0)]))
        for n in M.arms:
            if M.parent.get(n) in M.arms:
                s.rot(n, pitch=kf(t, [(0, 0), (0.42, 25), (hit, -15, "snap"), (L, 0)]))
        M.tails_rot(s, pitch=kf(t, [(0, 0), (0.42, 10), (hit, -16, "snap"), (L, 0)]))
        M.heads_rot(s, pitch=kf(t, [(0, 0), (0.42, -8), (hit, 8, "snap"), (L, 0)]))
        return [("Hit", hit)]
    rel = 0.32                                  # zap
    s.rot(m, pitch=kf(t, [(0, 0), (0.2, 6), (rel, -12, "snap"), (L, 0)]))
    s.move(m, z=kf(t, [(0, 0), (0.2, 0.06 * M.Lz), (rel, -0.1 * M.Lz, "snap"), (L, 0)]))
    M.arms_rot(s, pitch=kf(t, [(0, 0), (0.2, -15), (rel, 55, "snap"), (L, 0)]))
    M.tents_wave(s, t, 0.0, pitch_amp=0.0, curl=kf(t, [(0, 0), (0.2, 12), (rel, -25, "snap"), (L, 0)]))
    M.tails_rot(s, pitch=kf(t, [(0, 0), (0.2, -10), (rel, 14, "snap"), (L, 0)]))
    return [("Release", rel)]


def att_slam(M, s, t, i, L):
    m = M.main
    h = M.hip
    if i == 1:                                  # ground slam
        hit = 0.55
        if M.fam == "ape":
            s.rot(m, pitch=kf(t, [(0, 0), (0.4, 24, "out"), (hit, -8, "in"), (0.7, -2), (L, 0)]))
            s.move(m, y=kf(t, [(0, 0), (0.4, 0.18 * h), (hit, -0.06 * h, "in"), (L, 0)]))
            for n in M.fore:
                lg = M.legs[n]
                arm = (lg.L1 + lg.L2) / max(h, 0.1)
                w = _carry_curve(t, 0.05, 0.2, hit + 0.06, hit + 0.22)
                s.w[n] = w
                s.tuck[n] = V((0, kf(t, [(0, 0), (0.4, 1.7 * arm), (hit, 0.05, "in"), (L, 0)]),
                               kf(t, [(0, 0), (0.4, 0.3), (hit, -0.35 * arm, "in"), (L, 0)]))) * h
            M.heads_rot(s, pitch=kf(t, [(0, 0), (0.4, 14), (hit, -12, "in"), (L, 0)]))
        elif M.style == "tentacle":
            s.move(m, y=kf(t, [(0, M.hover_h * 0), (0.4, 0.25 * M.size, "out"), (hit, -0.05 * M.size, "in"),
                               (L, 0)]))
            M.tents_out(s, kf(t, [(0, 0), (0.4, -28), (hit, 34, "snap"), (0.7, 20), (L, 0)]))
            s.rot(m, pitch=kf(t, [(0, 0), (0.4, 8), (hit, -6), (L, 0)]))
        elif M.fam == "march":
            M.arms_rot(s, pitch=kf(t, [(0, 0), (0.4, 165, "out"), (hit, 40, "in"), (0.7, 45), (L, 0)]),
                       out=kf(t, [(0, 0), (0.4, 10), (hit, -5), (L, 0)]))
            s.rot(m, pitch=kf(t, [(0, 0), (0.4, 10), (hit, -14, "in"), (L, 0)]))
            s.move(m, y=kf(t, [(0, 0), (0.4, 0.04 * h), (hit, -0.1 * h, "in"), (L, 0)]))
        else:                                   # Mammoth: rear up and crash down
            s.rot(m, pitch=kf(t, [(0, 0), (0.4, 22, "out"), (hit, -4, "in"), (0.65, -2), (L, 0)]))
            s.move(m, y=kf(t, [(0, 0), (0.4, 0.12 * h), (hit, -0.06 * h, "in"), (0.7, 0.01 * h), (L, 0)]))
            _fore_strike(M, s, t, M.fore, 0.4, hit, L, lift=0.45, reach=-0.18, across=0.0)
            M.heads_rot(s, pitch=kf(t, [(0, 0), (0.4, 18), (hit, -14, "in"), (L, 0)]))
        s.clamp = M.style == "legs"
        return [("Hit", hit)]
    hit = 0.36
    if M.fam == "ape":                          # one big swipe
        n = [x for x in M.fore if M.side(x) == "R"][0]
        lg = M.legs[n]
        arm = (lg.L1 + lg.L2) / max(h, 0.1)
        w = _carry_curve(t, 0.03, 0.15, hit + 0.08, hit + 0.25)
        s.w[n] = w
        s.tuck[n] = V((kf(t, [(0, 0), (0.2, 0.5 * arm), (hit, -0.6 * arm, "in"), (L, 0)]),
                       kf(t, [(0, 0), (0.2, 0.9 * arm), (hit, 0.5 * arm, "in"), (L, 0)]),
                       kf(t, [(0, 0), (0.2, 0.1), (hit, -0.5 * arm, "in"), (L, 0)]))) * h
        s.rot(m, yaw=kf(t, [(0, 0), (0.2, -14), (hit, 18, "in"), (L, 0)]),
              pitch=kf(t, [(0, 0), (0.2, 10), (hit, -4), (L, 0)]))
    elif M.style == "tentacle":                 # tentacle sweep
        for n in M.tents:
            s.rot(n, yaw=kf(t, [(0, 0), (0.2, -25), (hit, 30, "in"), (L, 0)]))
        s.rot(m, yaw=kf(t, [(0, 0), (0.2, -10), (hit, 12, "in"), (L, 0)]))
    elif M.fam == "march":                      # stomp
        leg = [n for n in M.legs if M.side(n) == "R"][:1]
        _fore_strike(M, s, t, leg, 0.22, hit, L, lift=0.5, reach=-0.1, across=0.0)
        s.rot(m, roll=kf(t, [(0, 0), (0.22, 6), (hit, -2), (L, 0)]))
        s.move(m, y=kf(t, [(0, 0), (hit, -0.05 * h), (L, 0)]))
        s.clamp = True
    else:                                       # Mammoth tusk swipe
        M.heads_rot(s, yaw=kf(t, [(0, 0), (0.2, -25), (hit, 30, "in"), (L, 0)]),
                    pitch=kf(t, [(0, 0), (0.2, 8), (hit, -10), (L, 0)]))
        s.rot(m, yaw=kf(t, [(0, 0), (0.2, -6), (hit, 8, "in"), (L, 0)]))
    return [("Hit", hit)]


def att_spikes(M, s, t, i, L):
    m = M.main
    h = M.hip
    if i == 1:                                  # volley: hunker, then flick three spikes
        r1 = 0.38
        s.move(m, y=kf(t, [(0, 0), (0.28, -0.08 * h), (r1, 0.04 * h, "snap"), (0.6, 0.02 * h), (L, 0)]))
        s.rot(m, pitch=kf(t, [(0, 0), (0.28, -8), (r1, 4, "snap"), (L, 0)]),
              roll=3.0 * math.sin(TAU * 9 * t) * bump(t, r1, 0.62))
        M.heads_rot(s, pitch=kf(t, [(0, 0), (0.28, -10), (r1, 4), (L, 0)]))
        M.tails_rot(s, pitch=kf(t, [(0, 0), (0.28, 6), (r1, -30, "snap"), (L, 0)]))
        return [("Release", r1), ("Release", 0.46), ("Release", 0.54)]
    hit = 0.36
    if M.body == "Manticore":                   # tail sting
        M.tails_rot(s, pitch=kf(t, [(0, 0), (0.2, 10), (hit, -55, "snap"), (0.5, -45), (L, 0)]))
        s.rot(m, pitch=kf(t, [(0, 0), (0.2, 4), (hit, -6), (L, 0)]))
        return [("Hit", hit)]
    if M.body == "Porcupine":                   # quills first: a quick backward ram
        s.move(m, z=kf(t, [(0, 0), (0.2, -0.06 * M.Lz), (hit, 0.2 * M.Lz, "in"), (L, 0)]))
        s.rot(m, pitch=kf(t, [(0, 0), (0.2, 4), (hit, -6, "in"), (L, 0)]))
        w = 0.4 * bump(t, 0.2, 0.5)
        M.legs_carry(s, w, tuck=(0, 0.15, 0.15), fk=(-10.0 * w, 0, 0))
        M.tails_rot(s, pitch=kf(t, [(0, 0), (hit, -25, "snap"), (L, 0)]))
        return [("Hit", hit)]
    _lunge(M, s, t, 0.2, hit, L, back=0.08, fwd=0.16, pw=-4, ph=-8)     # shoulder charge
    M.heads_rot(s, pitch=kf(t, [(0, 0), (0.2, -10), (hit, -14), (L, 0)]))
    return [("Hit", hit)]


def att_strike(M, s, t, i, L):
    m = M.main
    if i == 2 and M.body == "Hydra":            # the side heads strike in turn
        h1, h2 = 0.3, 0.45
        for n, ht in (("HeadL", h1), ("HeadR", h2)):
            s.rot(n, pitch=kf(t, [(0, 0), (ht - 0.12, 14), (ht, -16, "snap"), (ht + 0.14, 0)]),
                  yaw=kf(t, [(0, 0), (ht - 0.12, 8 if n == "HeadL" else -8), (ht, 0)]))
        s.move(m, z=kf(t, [(0, 0), (h1, -0.05 * M.Lz), (h2, -0.06 * M.Lz), (L, 0)]))
        return [("Hit", h1), ("Hit", h2)]
    if i == 2 and M.body == "Basilisk":         # tail whip
        hit = 0.36
        s.rot(m, yaw=kf(t, [(0, 0), (0.2, -30), (hit, 25, "in"), (L, 0)]))
        M.tails_rot(s, yaw=kf(t, [(0, 0), (0.2, 25), (hit, -35, "in"), (0.5, -20), (L, 0)]))
        M.heads_rot(s, yaw=kf(t, [(0, 0), (0.2, 15), (hit, -12), (L, 0)]))
        return [("Hit", hit)]
    if i == 2:                                  # Cobra: hood up, spit venom
        rel = 0.34
        s.rot(m, pitch=kf(t, [(0, 0), (0.22, 8), (rel, -6, "snap"), (L, 0)]))
        M.heads_rot(s, pitch=kf(t, [(0, 0), (0.22, 14), (rel, -10, "snap"), (L, 0)]))
        s.move(m, y=kf(t, [(0, 0), (0.22, 0.05 * M.H), (L, 0)]))
        return [("Release", rel)]
    hit = 0.3                                   # strike
    s.rot(m, pitch=kf(t, [(0, 0), (0.2, 10), (hit, -14, "snap"), (0.42, -10), (L, 0)]))
    s.move(m, z=kf(t, [(0, 0), (0.2, 0.08 * M.Lz), (hit, -0.2 * M.Lz, "snap"), (L, 0)]),
           y=kf(t, [(0, 0), (0.2, 0.04 * M.H), (hit, -0.02 * M.H), (L, 0)]))
    heads = ["Head"] if M.body == "Hydra" else M.heads
    for n in heads:
        s.rot(n, pitch=kf(t, [(0, 0), (0.2, 12), (hit, -12, "snap"), (L, 0)]))
    if M.body == "Hydra":
        s.rot("HeadL", yaw=10.0 * bump(t, 0.1, 0.5))
        s.rot("HeadR", yaw=-10.0 * bump(t, 0.1, 0.5))
    return [("Hit", hit)]


def att_default(M, s, t, i, L):
    m = M.main
    h = M.hip
    b = M.body
    if b == "Blob":
        if i == 1:
            hit = 0.32
            s.move(m, y=kf(t, [(0, 0), (0.12, -0.06 * M.H), (0.24, 0.3 * M.H, "out"), (hit, -0.06 * M.H, "in"),
                               (0.44, 0.02 * M.H), (L, 0)]),
                   z=kf(t, [(0, 0), (0.24, -0.15 * M.Lz), (hit, -0.25 * M.Lz), (L, 0)]))
            s.rot(m, pitch=kf(t, [(0, 0), (0.24, 8), (hit, -10, "in"), (L, 0)]))
            M.arms_rot(s, out=kf(t, [(0, 0), (0.24, 40), (hit, -10, "snap"), (L, 0)]))
            return [("Hit", hit)]
        h1, h2 = 0.3, 0.55
        s.move(m, y=kf(t, [(0, 0), (0.18, 0.2 * M.H, "out"), (h1, -0.05 * M.H, "in"), (0.42, 0.15 * M.H, "out"),
                           (h2, -0.05 * M.H, "in"), (L, 0)]))
        M.arms_rot(s, out=kf(t, [(0, 0), (0.18, 35), (h1, -5), (0.42, 35), (h2, -5), (L, 0)]))
        return [("Hit", h1), ("Hit", h2)]
    if b == "Slug":
        if i == 1:
            hit = 0.32
            _lunge(M, s, t, 0.2, hit, L, back=0.06, fwd=0.25, pw=4, ph=-6)
            for n in M.stalks:
                s.rot(n, pitch=kf(t, [(0, 0), (0.2, -10), (hit, 25, "snap"), (L, 0)]))
            return [("Hit", hit)]
        rel = 0.36
        M.heads_rot(s, pitch=kf(t, [(0, 0), (0.22, 15), (rel, -8, "snap"), (L, 0)]))
        s.rot(m, pitch=kf(t, [(0, 0), (0.22, 6), (rel, -4, "snap"), (L, 0)]))
        return [("Release", rel)]
    if i == 1:                                  # headbutt / horn thrust / horn flip
        hit = 0.32
        _lunge(M, s, t, 0.2, hit, L, back=0.08, fwd=0.14, pw=-4, ph=-6)
        if b == "Beetle":
            M.heads_rot(s, pitch=kf(t, [(0, 0), (0.2, -14), (hit, 18, "snap"), (L, 0)]))
        else:
            M.heads_rot(s, pitch=kf(t, [(0, 0), (0.2, -20), (hit, 12, "snap"), (L, 0)]))
        return [("Hit", hit)]
    hit = 0.4
    if M.fam == "quad":                         # rear up and stomp the front hooves
        s.rot(m, pitch=kf(t, [(0, 0), (0.28, 24, "out"), (hit, -3, "in"), (L, 0)]))
        s.move(m, y=kf(t, [(0, 0), (0.28, 0.12 * h), (hit, -0.05 * h, "in"), (L, 0)]))
        _fore_strike(M, s, t, M.fore, 0.28, hit, L, lift=0.5, reach=-0.25, across=0.0)
        M.heads_rot(s, pitch=kf(t, [(0, 0), (0.28, 16), (hit, -8), (L, 0)]))
        s.clamp = True
        return [("Hit", hit)]
    _lunge(M, s, t, 0.18, 0.3, L, back=0.06, fwd=0.14, pw=-2, ph=-4)    # Beetle: shove twice
    s.move(m, z=kf(t, [(0.3, 0), (0.36, 0.06 * M.Lz), (hit + 0.05, -0.14 * M.Lz, "in"), (L, 0)]))
    M.heads_rot(s, pitch=kf(t, [(0, 0), (0.2, -10), (0.3, 10, "snap"), (0.36, -8), (hit + 0.05, 12, "snap"),
                                (L, 0)]))
    return [("Hit", 0.3), ("Hit", hit + 0.05)]


def att_sword(M, s, t, i, L):
    m = M.main
    arm = weapon_arm(M)
    g = M.sgn(arm)
    if i in (1, 2):                             # horizontal slash, then backhand
        hit = 0.27
        d = 1.0 if i == 1 else -1.0
        s.rot(arm, pitch=kf(t, [(0, 0), (0.16, 45), (hit, 75, "in"), (0.4, 60), (L, 0)]),
              yaw=-g * d * kf(t, [(0, 0), (0.16, -50), (hit, 60, "in"), (0.4, 50), (L, 0)]))
        s.rot(m, yaw=-g * d * kf(t, [(0, 0), (0.16, -18), (hit, 20, "in"), (L, 0)]))
        s.move(m, z=kf(t, [(0, 0), (hit, -0.06 * M.Lz, "in"), (L, 0)]))
        return [("Hit", hit)]
    if i == 3:                                  # overhead
        hit = 0.4
        s.rot(arm, pitch=kf(t, [(0, 0), (0.25, 160, "out"), (hit, 20, "in"), (0.55, 25), (L, 0)]))
        s.rot(m, pitch=kf(t, [(0, 0), (0.25, 8), (hit, -12, "in"), (L, 0)]))
        s.move(m, z=kf(t, [(0, 0), (hit, -0.08 * M.Lz, "in"), (L, 0)]),
               y=kf(t, [(0, 0), (0.25, 0.04 * M.hip), (hit, -0.06 * M.hip, "in"), (L, 0)]))
        return [("Hit", hit)]
    # heavy: charge, then a wide arc (a full spin when floating)
    h1, h2 = 0.62, 0.74
    s.rot(arm, pitch=kf(t, [(0, 0), (0.45, 30), (h1, 80, "in"), (0.85, 70), (L, 0)]),
          yaw=-g * kf(t, [(0, 0), (0.45, -60), (h1, 50, "in"), (L, 0)]))
    s.move(m, y=kf(t, [(0, 0), (0.45, -0.06 * M.hip), (h1, 0.02 * M.hip), (L, 0)]))
    if M.style == "float":
        s.rot(m, yaw=-g * kf(t, [(0, 0), (0.45, -35, "out"), (0.9, 360, "in"), (L, 360)]))
    else:
        s.rot(m, yaw=-g * kf(t, [(0, 0), (0.45, -45, "out"), (h2, 60, "in"), (0.9, 50), (L, 0)]))
    s.clamp = M.style == "legs"
    return [("Hit", h1), ("Hit", h2)]


ATTACK_FN = dict(ClawBite=att_clawbite, Tongue=att_tongue, Web=att_web, Pincer=att_pincer, Dive=att_dive,
                 Ram=att_ram, Electric=att_electric, Slam=att_slam, Spikes=att_spikes, Strike=att_strike,
                 Default=att_default, Sword=att_sword)
ATTACK_LEN = dict(ClawBite=(0.62, 0.7), Tongue=(0.62, 0.7), Web=(0.72, 0.6), Pincer=(0.6, 0.7),
                  Dive=(0.85, 0.6), Ram=(0.8, 0.62), Electric=(0.85, 0.62), Slam=(0.95, 0.7),
                  Spikes=(0.8, 0.72), Strike=(0.6, 0.7), Default=(0.62, 0.72), Sword=(0.55, 0.55, 0.7, 1.1))


def attack_gen(i):
    def g(M, t):
        s = Pose(M)
        inair = _start(M, s, t) if M.attack != "Dive" else False
        L = ATTACK_LEN[M.attack][i - 1]
        ATTACK_FN[M.attack](M, s, t, i, L)
        if inair:
            s.clamp = False
        return s
    return g


def attack_markers(M, i):
    s = Pose(M)
    L = ATTACK_LEN[M.attack][i - 1]
    return ATTACK_FN[M.attack](M, s, 0.0, i, L)


# ================================================================================================ the list
def specs(M):
    out = []
    glitch = M.body == "Glitch"
    ks = 12 if glitch else KEYS_PER_SEC
    ease = "Constant" if glitch else "Linear"

    def add(name, gen, L, loop, prio, keys=None, markers=(), **kw):
        out.append(Spec(name, gen, L, loop, prio, keys=keys or ks, markers=markers, easing=ease, **kw))

    add("Idle", g_idle, idle_T(M), True, "Idle")
    add("Fidget", g_fidget, FIDGET_L, False, "Idle")
    # walk: the v0.4 keys, unchanged
    k = M.plan.k
    Tw = k["T"]
    tw = [p * Tw for p in W.key_times(M.plan)]
    out.append(Spec("Walk", walk_gen(M), Tw, True, "Movement", times=tw, follow=False,
                    markers=step_markers(M, M.plan),
                    easing="Constant" if k.get("step") == "constant" else "Linear"))
    rg, Tr, _ = run_gen(M)
    nr = 20 if M.style == "legs" else max(int(math.ceil(Tr * KEYS_FAST)), 12)
    out.append(Spec("Run", rg, Tr, True, "Movement", times=[Tr * i / nr for i in range(nr + 1)],
                    markers=step_markers(M, M.run), plan=M.run, easing=ease))
    add("Jump", g_jump, jump_len(M), False, "Movement")
    add("Fall", g_fall, FALL_T, True, "Movement")
    add("Land", g_land, jump_len(M), False, "Movement", markers=[("Land", round(0.13 * jump_len(M), 3))])
    add("Happy", g_happy, HAPPY_L, False, "Action")
    add("Hit", g_hit, HIT_L, False, "Action", keys=20 if not glitch else ks)
    add("Death", g_death, DEATH_L, False, "Action")
    add("Dodge", g_dodge, DODGE_L, False, "Action", keys=20 if not glitch else ks)
    n_att = 3 if M.attack == "Sword" else 2
    for i in range(1, n_att + 1):
        L = ATTACK_LEN[M.attack][i - 1]
        add("Attack%d" % i, attack_gen(i), L, False, "Action", keys=20 if not glitch else ks,
            markers=attack_markers(M, i))
    if M.attack == "Sword":
        L = ATTACK_LEN["Sword"][3]
        add("AttackHeavy", attack_gen(4), L, False, "Action", keys=20 if not glitch else ks,
            markers=attack_markers(M, 4))
    if M.type in ("Flyer", "Swimmer"):
        add("Hover", g_hover, hover_T(M), True, "Movement", keys=20 if air(M) or M.body in ("Hornet", "Angel") else ks)
        add("Fly", g_fly, fly_T(M), True, "Movement", keys=20)
    return out


def step_markers(M, P):
    """footfalls: the front pair (or both feet of a biped)"""
    if not P.legs:
        return []
    T = P.k["T"]
    legs = [lg for lg in P.legs if lg.idx == 1] or P.legs[:2]
    out = []
    for lg in legs:
        out.append(("Step", round(((-lg.phase) % 1.0) * T, 3), lg.name))
    return sorted(out, key=lambda m: m[1])
