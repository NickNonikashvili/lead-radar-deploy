"""
v0.4 roster expansion, bodies B (Rare to Mythic):
    Rare       Raptor
    Epic       Jellyfish, Panther, Mammoth
    Legendary  Basilisk, Minotaur, Manticore
    Mythic     Cerberus

Cool-creature style (see bodies_tier_a.py and the v0.3 section of mutant_base.py): small fierce eyes,
fangs, claws, horns, armour plates, sharp spikes, deep body colours with a few neon accents.
Detail and drama rise with the tier. Every body follows the BODY CONTRACT at the top of mutant_base.py;
the design data (concept, palette, walk family) is in roster_v04.NEW_BODIES.
"""
import math
from mathutils import Vector, Matrix
from .core import align, catmull, lerp, circle_poly
from .mutant_base import *  # noqa: F401,F403
from .mutant_base import (UP, FWD, SIDE, Ctx, surf, head_anchor, decal, tangent_frame, clamp_z,
                          body_slot)
from .bodies_tier_b import _ell, _wing_membrane, _tufts, _ground, _ear
from .bodies_tier_c import _sub_ctx, _slit_eye, _spirit_flame
from .bodies_tier_c import _frame as _xframe      # local X = x_dir, local Y ~ y_hint
from .bodies_tier_d import _crack, _chain, _hash, _flat, _basis
from .bodies_tier_e import _recolor


# --------------------------------------------------------------------------
# local helpers
# --------------------------------------------------------------------------
def _dleg(m, hip, knee, ankle, ball, r, color, toes=3, toe_len=0.3, claw_color="Claw", fwd=None, joint=None,
          sickle=None, hoof=None):
    """Digitigrade leg (copy of bodies_tier_b._dleg): thigh forward to the knee, shin back to the ankle, long
    foot down to the ball of the foot. sickle = colour of a big raised killing claw on the inner toe (raptor);
    hoof = colour of a cloven hoof under the ball instead of toes."""
    hip, knee, ankle, ball = Vector(hip), Vector(knee), Vector(ankle), Vector(ball)
    _ell(m, hip, knee, r * 1.25, r * 1.3, color, pad=r * 0.6, segs=12, rings=9)
    m.tube([knee, knee.lerp(ankle, 0.5), ankle], [r * 0.85, r * 0.72, r * 0.55], color, sides=10)
    m.tube([ankle, ankle.lerp(ball, 0.5), ball], [r * 0.55, r * 0.5, r * 0.5], color, sides=10)
    for p, rr in ((knee, r * 0.88), (ankle, r * 0.56), (ball, r * 0.55)):
        m.sphere(p, rr, joint or color, segs=9, rings=6)
    f = Vector(fwd).normalized() if fwd else FWD
    side = f.cross(UP).normalized()
    if hoof:
        for o in (-1, 1):                                  # cloven hoof: two toes, flat on the ground
            p = Vector((ball.x, ball.y, 0.0)) + side * o * r * 0.42 - f * r * 0.1
            m.cyl(p, r * 0.62, r * 1.15, hoof, r2=r * 0.42, segs=8, bevel=r * 0.12)
        m.tube([ball, Vector((ball.x, ball.y, r * 0.9))], [r * 0.55, r * 0.7], color, sides=10)
        return
    for k in range(toes):
        a = (k - (toes - 1) / 2) * 0.5
        d = (f + side * a).normalized()
        tip = ball + d * toe_len
        tip.z = r * 0.35
        m.tube([ball, tip], [r * 0.42, r * 0.32], color, sides=8)
        claw(m, tip, (d - UP * 0.3).normalized(), toe_len * 0.75, r * 0.3, claw_color, sides=6)
    if sickle:
        # the raised inner toe with its big curved killing claw
        inner = -side if (ball.x > 0) == (side.x > 0) else side
        kn = ball + inner * r * 0.38 - f * r * 0.15 + UP * r * 0.75
        m.tube([ball + UP * r * 0.1, kn], [r * 0.42, r * 0.36], color, sides=8)
        m.sphere(kn, r * 0.38, color, segs=10, rings=6)
        L = toe_len * 1.35
        pts = catmull([kn - UP * r * 0.2, kn + UP * L * 0.42 + f * L * 0.08, kn + UP * L * 0.6 + f * L * 0.45,
                       kn + UP * L * 0.42 + f * L * 0.85, kn + UP * L * 0.08 + f * L * 1.0], 3)
        m.tube(pts, taper(len(pts), r * 0.4, 0.0, 1.1), sickle, sides=7, sx=0.7)
    # dew claw at the back of the foot
    claw(m, ball - f * r * 0.4 + UP * r * 0.3, (-f - UP * 0.4).normalized(), toe_len * 0.4, r * 0.18, claw_color,
         sides=5)


def _leg(m, hip, knee, foot, r, color, toes=3, toe_len=0.22, claw_color="Claw", toe_dir=None, sides=8, pad=None,
         paw=False):
    """Copy of bodies_tier_c._leg (lean jointed leg ending in clawed toes on the ground). pad = colour of a broad
    round elephant foot (a sole and a row of blunt toenails) instead of the clawed toes."""
    hip, knee, foot = Vector(hip), Vector(knee), Vector(foot)
    th = catmull([hip, (hip + knee) / 2 + (knee - hip).normalized() * 0.02, knee], 2)
    m.tube(th, taper(len(th), r, r * 0.72), color, sides=sides)
    m.tube([knee, (knee + foot) / 2, foot + Vector((0, 0, r * 0.35))], taper(3, r * 0.72, r * 0.5), color,
           sides=sides)
    m.sphere(knee, r * 0.74, color, segs=8, rings=6)
    fwd = Vector(toe_dir).normalized() if toe_dir else FWD
    side = fwd.cross(UP).normalized()
    if pad:
        m.cyl(Vector((foot.x, foot.y, 0.0)), r * 0.82, r * 0.7, color, r2=r * 0.66, segs=12, bevel=r * 0.1,
              bseg=1)
        m.cyl(Vector((foot.x, foot.y, 0.0)), r * 0.86, r * 0.12, pad, segs=12)
        for k in range(toes):
            a = (k - (toes - 1) / 2) * 0.62
            d = (fwd + side * a).normalized()
            m.sphere(Vector((foot.x, foot.y, r * 0.16)) + d * r * 0.72, (r * 0.2, r * 0.13, r * 0.16), claw_color,
                     rot=align(d), segs=8, rings=5)
        return
    if paw:
        # broad cat paw: a padded foot and a row of round toes, claws out
        c = foot + Vector((0, 0, r * 0.38)) + fwd * r * 0.25
        m.sphere(c, (r * 0.95, r * 1.05, r * 0.55), color, segs=10, rings=6)
        for k in range(toes):
            a = (k - (toes - 1) / 2) * 0.42
            d = (fwd + side * a).normalized()
            t = Vector((c.x, c.y, r * 0.3)) + d * r * 0.9
            m.sphere(t, (r * 0.3, r * 0.3, r * 0.28), color, segs=6, rings=4)
            claw(m, t + d * r * 0.18 + Vector((0, 0, r * 0.08)), (d - UP * 0.3).normalized(), toe_len, r * 0.15,
                 claw_color, sides=4)
        return
    m.sphere(foot + Vector((0, 0, r * 0.3)), (r * 0.62, r * 0.62, r * 0.42), color, segs=10, rings=6)
    for k in range(toes):
        a = (k - (toes - 1) / 2) * 0.55
        d = (fwd + side * a).normalized()
        claw(m, foot + d * r * 0.4 + Vector((0, 0, r * 0.32)), (d - UP * 0.15).normalized(), toe_len, r * 0.22,
             claw_color, sides=5)


def _blade(m, base, fx, fy, L, w, color, depth=0.04, cls="paint", bevel=0.0):
    """Flat pointed feather / blade from base along fx, broad side spanning (fx, fy)."""
    fx = Vector(fx).normalized()
    fz = fx.cross(Vector(fy)).normalized()
    fy = fz.cross(fx).normalized()
    M = Matrix((fx, fy, fz)).transposed()
    poly = [(0.0, -w * 0.32), (L * 0.15, -w * 0.5), (L * 0.7, -w * 0.38), (L, 0.0), (L * 0.7, w * 0.42),
            (L * 0.15, w * 0.5), (0.0, w * 0.32)]
    return m.extrude(poly, depth, color, loc=Vector(base), rot=M, bevel=bevel, cls=cls)


def _quill(m, base, d, length, r, color, curl=(0, 0, 1), amount=0.25, tip=None, flat=0.45, band=None):
    """Long stiff feather quill: a flattened tapered shaft, an optional dark band and a (neon) tip."""
    base, d, c = Vector(base), Vector(d).normalized(), Vector(curl).normalized()
    pts = catmull([base - d * r * 0.5, base + d * length * 0.45 + c * length * amount * 0.1,
                   base + d * length * 0.85 + c * length * amount * 0.45, base + d * length + c * length * amount], 3)
    rad = taper(len(pts), r, 0.0, 1.1)
    m.tube(pts, rad, color, sides=6, sx=flat)
    if band:
        m.tube(pts[3:6], [rad[3] * 1.12, rad[4] * 1.12, rad[5] * 1.12], band, sides=6, sx=flat)
    if tip:
        m.tube(pts[-4:], [rad[-4] * 1.15, rad[-3] * 1.15, rad[-2] * 1.2, 0.0], tip, sides=6, sx=flat,
               cls="neon" if tip.startswith("Neon") else "paint")
    return pts


def _band(m, ctx, core, a0, a1, w, color, n=9, sweep=0.0, ax=(0, 1, 0), lift=0.004, cls="paint"):
    """Stripe painted across the body: rays from `core` sweep round the axis `ax` from angle a0 to a1
    (degrees, 0 = straight up, + toward +X). sweep bends the stripe ends along the axis (chevrons)."""
    ax = Vector(ax).normalized()
    up = (UP - ax * UP.dot(ax)).normalized()
    sd = ax.cross(up).normalized()                  # +X for ax = +Y
    pts = []
    for i in range(n):
        a = math.radians(lerp(a0, a1, i / (n - 1)))
        d = up * math.cos(a) + sd * math.sin(a) + ax * sweep * abs(math.sin(a))
        P, N = surf(ctx, core, d)
        pts.append(P + N * lift)
    rad = [w * (0.25 + 0.75 * math.sin(math.pi * (0.08 + 0.84 * i / (n - 1)))) for i in range(n)]
    m.tube(pts, rad, color, sides=6, cls=cls)
    return pts


# ==========================================================================
# RAPTOR (Rare, power 35): lean raptor in a hunting crouch, quill crest, sickle claws
# ==========================================================================
def body_raptor(m):
    n0 = len(m.parts)
    C, D, L = "Verdigris", "GraphiteDark", "VerdigrisLight"
    hips = m.sphere((0, 0.36, 1.74), (0.42, 0.56, 0.46), C, segs=20, rings=12)
    chest = m.sphere((0, -0.42, 1.88), (0.46, 0.6, 0.52), C, rot=(-14, 0, 0), segs=20, rings=12)
    waist = m.tube(catmull([(0, -0.22, 1.84), (0, 0.08, 1.78), (0, 0.38, 1.76)], 3),
                   [0.42, 0.4, 0.38, 0.37, 0.38, 0.39, 0.4], C, sides=14)
    npts = catmull([(0, -0.7, 2.02), (0, -0.92, 2.32), (0, -1.06, 2.56)], 3)
    neck = m.tube(npts, taper(len(npts), 0.3, 0.21), C, sides=14)
    hc = Vector((0, -1.2, 2.68))
    skull = m.sphere(hc, (0.3, 0.36, 0.28), C, segs=18, rings=12)
    snout = m.tube(catmull([(0, -1.38, 2.68), (0, -1.7, 2.63), (0, -2.02, 2.53)], 3), taper(7, 0.24, 0.11), C,
                   sides=12, sx=0.8)
    shell = [hips, chest, waist, neck, skull, snout]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc.copy(), head_r=0.4, s=0.85, foot=(0, 0.2, 0.95, 1.45), waist_z=1.78, waist_c=(0, 0.05))
    # pale throat and belly
    m.sphere((0, -0.46, 1.56), (0.3, 0.46, 0.2), L, rot=(-18, 0, 0), segs=14, rings=8)
    m.tube(catmull([(0, -0.82, 1.98), (0, -1.0, 2.3), (0, -1.16, 2.48)], 2), taper(5, 0.2, 0.14), L, sides=10)
    # open jaws: lower jaw, dark mouth, rows of teeth, fangs
    jaw = catmull([(0, -1.3, 2.5), (0, -1.62, 2.42), (0, -1.92, 2.34)], 3)
    m.tube(jaw, taper(7, 0.14, 0.06), C, sides=10, sx=0.85)
    m.sphere((0, -1.62, 2.5), (0.12, 0.3, 0.05), "Maw", rot=(-8, 0, 0), segs=12, rings=6)
    for sx in (-1, 1):
        teeth_row(m, [Vector((sx * (0.12 - 0.012 * k), -1.5 - 0.085 * k, 2.52 - 0.014 * k)) for k in range(6)],
                  (0, 0, -1), 0.075, sides=4)
        teeth_row(m, [Vector((sx * (0.09 - 0.01 * k), -1.5 - 0.09 * k, 2.41 - 0.016 * k)) for k in range(5)],
                  (0, 0, 1), 0.06, sides=4)
        fang(m, (sx * 0.075, -1.95, 2.48), (0, -0.2, -1), 0.14, 0.03, "Bone", sides=5)
        P, N = surf(ctx, (0, -1.95, 2.56), (sx * 0.5, -0.6, 0.6))
        decal(m, ctx, P, N, (0.035, 0.022), "Black", flat=0.4, lift=0.0, segs=8)
    # slit eyes under bony brow spikes
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 70, sx * 50)
        fierce_eye(m, ctx, P, N, 0.085, sx, iris="NeonMint", style="slit", lid=D, fwd=0.5)
        horn(m, P + UP * 0.09 - N * 0.03 + Vector((sx * 0.04, 0, 0)), (sx * -0.25, -1, 0.25), 0.2, 0.05, D,
             curl=(0, 0, 1), amount=0.15, sides=6, n=3)
    # crest of quill feathers on the skull, swept back, with glowing tips
    for k, (th, ph, ln) in enumerate(((10, 0, 0.62), (30, 180, 0.8), (52, 180, 0.7), (28, 150, 0.6),
                                      (28, -150, 0.6), (50, 135, 0.5), (50, -135, 0.5))):
        P, N = head_anchor(ctx, th, ph)
        d = (N * 0.45 + Vector((0, 1, 0.55))).normalized()
        _quill(m, P - N * 0.05, d, ln, 0.07, L if k % 2 else C, curl=(0, 0.4, 1), amount=0.3,
               tip="NeonMint", band=D)
    # dark tiger stripes over the back, the hips and down the flanks
    for k, y in enumerate((-0.6, -0.3, 0.0, 0.3, 0.58)):
        _band(m, ctx, (0, y, 1.8), -108, 108, 0.04 - 0.003 * k, D, n=11, sweep=0.5)
    for sx in (-1, 1):
        for k, y in enumerate((-0.48, -0.2, 0.08, 0.36)):
            P, N = surf(ctx, (0, y + 0.14, 1.8), (sx, 0.1, -0.15))
            decal(m, ctx, P, N, (0.035, 0.022), "NeonMint", flat=0.35, cls="neon", segs=8)
    # small feathered arms folded at the chest, three hooked claws
    for sx in (-1, 1):
        sh, el, wr = Vector((sx * 0.33, -0.74, 1.8)), Vector((sx * 0.46, -0.62, 1.42)), Vector((sx * 0.36, -1.0, 1.36))
        m.sphere(sh, 0.15, C, segs=10, rings=6)
        m.tube([sh, sh.lerp(el, 0.5), el], [0.12, 0.11, 0.09], C, sides=8)
        m.sphere(el, 0.085, C, segs=8, rings=6)
        m.tube([el, el.lerp(wr, 0.5), wr], [0.08, 0.075, 0.065], C, sides=8)
        for k in range(4):                                # feather fringe hanging off the forearm
            p = el.lerp(wr, 0.15 + 0.25 * k)
            _blade(m, p + Vector((sx * 0.02, 0.04, -0.02)), (sx * 0.15, 0.75, -0.7), (0, 0.3, 0.2), 0.34 - 0.04 * k,
                   0.13, D if k % 2 else L, depth=0.03)
        ad = (wr - el).normalized()
        for k in (-1, 0, 1):
            claw(m, wr + Vector((sx * 0.02 + k * 0.04, -0.03, -0.02)),
                (ad + Vector((k * 0.25, -0.2, -0.5))).normalized(),
                 0.22, 0.03, "Claw", bend=(0, 0.6, -0.6), sides=5)
    # digitigrade legs with the big raised sickle claw
    for sx in (-1, 1):
        _dleg(m, (sx * 0.36, 0.38, 1.6), (sx * 0.47, -0.08, 1.04), (sx * 0.44, 0.48, 0.46), (sx * 0.42, 0.06, 0.11),
              0.2, C, toes=2, toe_len=0.3, fwd=(sx * 0.12, -1, 0), sickle="Bone")
    # quills down the back of the neck and over the shoulders (the Mane / Spikes traits replace them)
    with body_slot(m, "spine"):
        for k in range(7):
            t = k / 6
            c0 = Vector((0, -1.06, 2.56)).lerp(Vector((0, -0.2, 2.0)), t)
            P, N = surf(ctx, c0, (0, 0.75, 0.7))
            d = (N * 0.5 + Vector((0, 1, 0.35))).normalized()
            _quill(m, P - N * 0.05, d, 0.52 - 0.04 * k, 0.06, C if k % 2 else D, curl=(0, 0.3, 1), amount=0.2,
                   tip=D)
    # long stiff tail with dark bands and a fan of tail feathers (the Tail traits replace it)
    with body_slot(m, "tail"):
        tp = catmull([(0, 0.78, 1.8), (0, 1.22, 1.88), (0, 1.7, 2.0), (0, 2.12, 2.15)], 4)
        tr = taper(len(tp), 0.34, 0.06, 0.9)
        tl = m.tube(tp, tr, C, sides=12)
        tctx = Ctx(bvh=m.bvh([tl]))
        for i in range(3, len(tp) - 2, 2):
            t = (tp[i + 1] - tp[i - 1]).normalized()
            _band(m, tctx, tp[i], -100, 100, 0.045 * (1.0 - 0.5 * i / len(tp)), D, n=7, ax=t, sweep=0.4)
        e, t = tp[-1], (tp[-1] - tp[-2]).normalized()
        for k, a in enumerate((-50, -25, 0, 25, 50)):
            fx = Matrix.Rotation(math.radians(a), 3, UP) @ t
            _quill(m, e - t * 0.12, (fx + UP * 0.08).normalized(), 0.5 - 0.06 * abs(k - 2), 0.07,
                   D if k % 2 else C, curl=(0, 0, 1), amount=0.1, tip="NeonMint" if k == 2 else L)
    ctx.spine = [((0, y, 1.8), (0, 0.1, 1)) for y in (-0.45, -0.1, 0.22, 0.52)]
    ctx.back_l = ((0, 0.1, 1.8), (-0.8, 0.25, 0.7))
    ctx.back_r = ((0, 0.1, 1.8), (0.8, 0.25, 0.7))
    ctx.wings = ((0, -0.4, 1.9), (0, 0.3, 1))
    ctx.tail = ((0, 0.7, 1.78), (0, 1, 0.1))
    ctx.glow_spots = [((0, -0.3, 1.82), (-1, 0, 0.15)), ((0, -0.3, 1.82), (1, 0, 0.15)),
                      ((0, 0.35, 1.76), (-1, 0.2, 0.4)), ((0, 0.35, 1.76), (1, 0.2, 0.4))]
    ctx.horn_ang = (40, 56)
    ctx.eyes3 = [(22, 0), (34, -42), (34, 42)]
    ctx.antenna_ang = (14, 0)
    ctx.hat_ang = (18, 180)
    ctx.unicorn_ang = (24, 0)
    _ground(m, n0)
    return ctx


# ==========================================================================
# JELLYFISH (Epic, power 50): floating glass bell, glowing core, frilly arms, stinging tentacles
# ==========================================================================
def _kraken_tentacle(m, root, out, length, r, color, tip, drift=0.35, curl=0.0, seed=0):
    """Long thin tentacle hanging from the rim, drifting back, a stinging neon tip near the ground. (Named like
    bodies_tier_c._kraken_tentacle so the rig tool gives every tentacle its own bone.)"""
    root, out = Vector(root), Vector(out).normalized()
    back = Vector((0, 1, 0))
    ctrl = [root, root + out * 0.12 - UP * 0.35]
    n = 5
    for k in range(1, n + 1):
        f = k / n
        wob = math.sin(f * 4.0 + seed * 1.7) * 0.12
        ctrl.append(root + out * (0.12 + 0.18 * f + curl * f * f) + back * (drift * f * f) + out.cross(UP) * wob
                    - UP * (0.35 + length * f))
    pts = catmull(ctrl, 2)
    rad = taper(len(pts), r, r * 0.45, 0.8)
    m.tube(pts, rad, color, sides=6)
    for i in range(3, len(pts) - 2, 3):                 # small stinging barbs
        t = (pts[i + 1] - pts[i - 1]).normalized()
        sd = t.cross(UP if abs(t.z) < 0.9 else SIDE).normalized()
        m.cone(pts[i], rad[i] * 0.8, rad[i] * 3.0, color, rot=align((sd + t * 0.6).normalized()), segs=4,
               smooth=False)
    t = (pts[-1] - pts[-2]).normalized()
    m.cone(pts[-1] - t * 0.02, rad[-1] * 1.9, 0.16, tip, rot=align(t), segs=6, cls="neon", smooth=False)
    m.sphere(pts[-1] - t * 0.03, rad[-1] * 1.7, tip, segs=6, rings=4, cls="neon")
    return pts


def body_jellyfish(m):
    n0 = len(m.parts)
    C, D, L = "Abyss", "AbyssDark", "AbyssLight"
    zr = 2.42                                           # rim height
    # see-through glass bell (the shell the traits sit on)
    prof = [(0, 2.78), (0.42, 2.74), (0.8, 2.62), (1.06, 2.48), (1.24, 2.4), (1.32, 2.52), (1.35, 2.78),
            (1.3, 3.12), (1.14, 3.46), (0.88, 3.72), (0.48, 3.9), (0, 3.95)]
    bell = m.lathe(prof, L, segs=32, cls="glass", alpha=0.42)
    shell = [bell]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=Vector((0, 0, 3.12)), head_r=0.85, s=1.0, foot=(0, 0.1, 1.3, 1.3), waist_z=2.75,
              waist_c=(0, 0))
    # glowing core inside the bell, four horseshoe lobes round it, the stomach stalk below
    m.sphere((0, 0, 3.08), 0.36, "NeonPink", segs=18, rings=12, cls="neon")
    m.sphere((0, 0, 3.08), 0.2, "NeonWhite", segs=12, rings=8, cls="neon")
    for k in range(4):
        a = math.radians(45 + 90 * k)
        d = Vector((math.cos(a), math.sin(a), 0))
        m.torus(Vector((0, 0, 3.0)) + d * 0.62, 0.22, 0.075, C, rot=align(d.cross(UP)), scale=(1, 1.3, 1),
                segs=12, rsegs=5)
    m.lathe([(0.0, 2.2), (0.18, 2.24), (0.26, 2.45), (0.3, 2.7), (0.24, 2.85), (0.0, 2.9)], C, segs=16)
    # radial canals and armoured ribs over the bell, from the crown down to the rim
    core = Vector((0, 0, 2.7))
    for k in range(8):
        a = math.radians(22.5 + 45 * k)
        dh = Vector((math.cos(a), math.sin(a), 0))
        pts = surf_line(ctx, core, (dh * 0.12 + UP).normalized(), (dh + UP * 0.05).normalized(), n=8, lift=0.03)
        m.tube(pts, [0.03, 0.05, 0.065, 0.07, 0.07, 0.065, 0.06, 0.05], D, sides=6)
        spike(m, pts[3], (pts[3] - Vector((0, 0, 2.7))).normalized(), 0.05, 0.2, D, sides=4)
    # thick rim band with pointed lappets hanging off it
    m.torus((0, 0, zr), 1.27, 0.09, D, segs=40, rsegs=8)
    for k in range(16):
        a = math.radians(11.25 + 22.5 * k)
        dh = Vector((math.cos(a), math.sin(a), 0))
        if dh.y < -0.85:
            continue
        base = Vector((0, 0, zr)) + dh * 1.24
        R = _xframe(dh.cross(UP), -UP)
        m.extrude([(-0.15, 0.0), (0.15, 0.0), (0.07, 0.16), (0.0, 0.3), (-0.07, 0.16)], 0.05, C if k % 2 else D,
                  loc=base, rot=R, bevel=0.012)
    # slit eyes on the rim: the main pair in front, small ones round the sides
    for sx in (-1, 1):
        a = math.radians(-90 + sx * 15)
        dh = Vector((math.cos(a), math.sin(a), 0))
        kn = Vector((0, 0, zr + 0.06)) + dh * 1.3
        m.sphere(kn, (0.24, 0.15, 0.18), D, rot=_xframe(dh.cross(UP), UP), segs=14, rings=8)
        fierce_eye(m, ctx, kn + dh * 0.15 + UP * 0.01, (dh + UP * 0.05).normalized(), 0.15, sx, iris="NeonPink",
                   style="slit", fwd=0.55, tilt=22, sink=0.35)
        tg = dh.cross(UP) * -sx                         # toward the face centre
        m.tube(catmull([kn + dh * 0.13 + UP * 0.12 + tg * 0.17, kn + dh * 0.17 + UP * 0.19,
                        kn + dh * 0.12 + UP * 0.27 - tg * 0.19], 2), [0.055, 0.06, 0.055, 0.04, 0.02], D, sides=6)
    for ang in (-62, 62, -118, 118, 180):
        a = math.radians(-90 + ang)
        dh = Vector((math.cos(a), math.sin(a), 0))
        kn = Vector((0, 0, zr + 0.06)) + dh * 1.3
        m.sphere(kn, 0.11, D, segs=10, rings=6)
        sxa = 1 if dh.x >= 0 else -1
        _slit_eye(m, kn + dh * 0.1, dh, 0.07, sxa, "NeonPink", D)
    # frilly oral arms twisting down from under the bell
    for k in range(4):
        a = math.radians(45 + 90 * k)
        dh = Vector((math.cos(a), math.sin(a), 0))
        top = Vector((0, 0, 2.28)) + dh * 0.12
        pts = catmull([top, top + dh * 0.28 - UP * 0.55 + Vector((0, 0.05, 0)),
                       top + dh * 0.2 - UP * 1.15 + Vector((0, 0.18, 0)),
                       top + dh * 0.38 - UP * 1.65 + Vector((0, 0.32, 0)),
                       top + dh * 0.3 - UP * 1.95 + Vector((0, 0.42, 0))], 3)
        rr = taper(len(pts), 0.32, 0.08, 1.2)
        m.tube(pts, rr, L, sides=8, sx=0.28, twist=560 + 60 * k)
        m.tube(pts, taper(len(pts), 0.09, 0.03), C, sides=6)
        for j, i in enumerate(range(3, len(pts) - 1, 3)):
            t = (pts[i + 1] - pts[i - 1]).normalized()
            sd = t.cross(UP if abs(t.z) < 0.9 else SIDE).normalized()
            m.sphere(pts[i] + sd * (1 if j % 2 else -1) * rr[i] * 0.7, 0.045, "NeonPink", segs=6, rings=4, cls="neon")
    # long stinging tentacles trailing from the rim down to the ground (their glowing tips are its base)
    for k in range(14):
        a = math.radians(-90 + 12.857 + 25.714 * k)
        dh = Vector((math.cos(a), math.sin(a), 0))
        root = Vector((0, 0, zr - 0.04)) + dh * 1.12
        ln = 1.55 + 0.45 * _hash(k, 7) + (0.15 if dh.y > 0.3 else 0.0)
        _kraken_tentacle(m, root, dh, min(ln, 1.95), 0.05, D if k % 2 else C, "NeonPink",
                        drift=0.3 + 0.25 * max(0.0, dh.y), seed=k)
    # pink glow pool on the ground under it (the ground traits replace it)
    with body_slot(m, "ground"):
        m.sphere((0, 0.15, 0.036), (1.15, 1.15, 0.035), "Pink", segs=24, rings=6, cls="glass", alpha=0.35)
        m.torus((0, 0.15, 0.04), 1.08, 0.035, "NeonPink", segs=40, rsegs=5, cls="neon")
        m.torus((0, 0.15, 0.04), 0.6, 0.025, "NeonPink", segs=32, rsegs=5, cls="neon")
    ctx.spine = [((0, 0, 2.9), (0, math.sin(math.radians(t)), math.cos(math.radians(t)))) for t in (5, 28, 50, 72)]
    ctx.back_l = ((0, 0, 2.9), (-0.75, 0.6, 0.55))
    ctx.back_r = ((0, 0, 2.9), (0.75, 0.6, 0.55))
    ctx.wings = ((0, 0, 2.95), (0, 1, 0.6))
    ctx.tail = ((0, 0, 2.62), (0, 1, -0.05))
    ctx.glow_spots = [((0, 0, 2.9), (-1, -0.3, 0.2)), ((0, 0, 2.9), (1, -0.3, 0.2)),
                      ((0, 0, 3.0), (-0.6, 0.5, 0.6)), ((0, 0, 3.0), (0.6, 0.5, 0.6))]
    ctx.horn_ang = (42, 55)
    ctx.eyes3 = [(50, 0), (58, -30), (58, 30)]
    ctx.antenna_ang = (30, 0)
    ctx.hat_ang = (6, 180)
    ctx.unicorn_ang = (36, 0)
    _ground(m, n0)
    return ctx


# ==========================================================================
# PANTHER (Epic, power 75): sleek black panther prowling low, violet rosettes, sabre fangs
# ==========================================================================
def _rosette(m, ctx, core, d, r, color="NeonPurple", spots=3, cls="neon", seed=0):
    """Leopard rosette: a broken ring of short glowing arcs round a dark centre, lying on the surface."""
    P, N = surf(ctx, core, d)
    t1, t2 = tangent_frame(N)
    a0 = 360.0 * _hash(seed, 11)
    span = 360.0 / spots * 0.68
    for k in range(spots):
        pts = []
        for i in range(4):
            a = math.radians(a0 + 360.0 * k / spots + span * i / 3)
            u = t1 * math.cos(a) + t2 * math.sin(a)
            Q, NQ = surf(ctx, core, (P + u * r - Vector(core)).normalized())
            pts.append(Q + NQ * 0.004)
        m.tube(pts, [r * 0.12, r * 0.2, r * 0.2, r * 0.12], color, sides=5, cls=cls)
    return P, N


def _cat_ear(m, base, sx, color, inner, tuft, h=0.42, w=0.2):
    """Pointed cat ear facing forward with a long dark tuft at the tip."""
    up = (UP + SIDE * (sx * 0.3) + Vector((0, 0.25, 0))).normalized()
    f = Vector((sx * 0.3, -1, 0))
    f = (f - up * f.dot(up)).normalized()
    side = up.cross(f).normalized()
    M = Matrix((side, up, f)).transposed()
    tri = [(-w, 0.0), (w, 0.0), (w * 0.55, h * 0.5), (w * 0.08, h), (-w * 0.45, h * 0.55)]
    m.extrude(tri, 0.07, color, loc=base, rot=M, bevel=0.02)
    m.extrude([(x * 0.6, y * 0.7 + h * 0.06) for x, y in tri], 0.03, inner, loc=Vector(base) + f * 0.035, rot=M)
    tip = Vector(base) + M @ Vector((w * 0.08, h, 0))
    for k, (a, ln) in enumerate(((0.0, 0.3), (0.35, 0.22), (-0.3, 0.2))):
        d = (up + side * a + Vector((0, 0.15, 0))).normalized()
        spike(m, tip - up * 0.04, d, 0.035, ln, tuft, sides=4)


def body_panther(m):
    n0 = len(m.parts)
    C, D, L = "Widow", "WidowDark", "WidowLight"
    chest = m.sphere((0, -0.5, 1.42), (0.5, 0.72, 0.56), C, rot=(12, 0, 0), segs=22, rings=12)
    hips = m.sphere((0, 0.8, 1.62), (0.44, 0.58, 0.5), C, segs=20, rings=12)
    waist = m.tube(catmull([(0, -0.25, 1.46), (0, 0.2, 1.52), (0, 0.64, 1.62)], 3),
                   [0.5, 0.44, 0.4, 0.38, 0.39, 0.42, 0.45], C, sides=14)
    neck = m.tube(catmull([(0, -0.82, 1.56), (0, -1.08, 1.53), (0, -1.32, 1.52)], 3), taper(7, 0.42, 0.34), C,
                  sides=14)
    hc = Vector((0, -1.5, 1.56))
    skull = m.sphere(hc, (0.4, 0.42, 0.35), C, segs=20, rings=12)
    muzzle = m.sphere(hc + Vector((0, -0.34, -0.12)), (0.25, 0.23, 0.19), C, segs=16, rings=10)
    shell = [chest, hips, waist, neck, skull, muzzle]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc.copy(), head_r=0.44, s=0.85, foot=(0, 0.15, 1.05, 1.95), waist_z=1.5, waist_c=(0, 0.15))
    # dusky belly under the black coat
    for ob in (chest, waist, hips, neck):
        _recolor(ob, lambda c, n: L if n.z < -0.55 else None)
    # shoulder blades rolling high over the back as it stalks
    for sx in (-1, 1):
        m.sphere((sx * 0.27, -0.46, 1.8), (0.2, 0.34, 0.24), C, rot=(0, sx * 18, 0), segs=14, rings=8)
    # lighter muzzle, chin and throat
    m.sphere(hc + Vector((0, -0.46, -0.18)), (0.18, 0.12, 0.12), L, segs=12, rings=8)
    m.sphere((0, -1.14, 1.3), (0.26, 0.3, 0.2), L, rot=(-10, 0, 0), segs=14, rings=8)
    # nose, snarl, sabre fangs, lower jaw
    m.sphere(hc + Vector((0, -0.56, -0.06)), (0.085, 0.06, 0.06), "Black", segs=10, rings=6)
    m.tube(catmull([hc + Vector((0, -0.08, -0.28)), hc + Vector((0, -0.3, -0.34)), hc + Vector((0, -0.46, -0.32))],
                   2), taper(5, 0.14, 0.07), D, sides=10)
    m.sphere(hc + Vector((0, -0.32, -0.26)), (0.13, 0.16, 0.045), "Maw", rot=(-10, 0, 0), segs=12, rings=6)
    for sx in (-1, 1):
        fang(m, hc + Vector((sx * 0.1, -0.45, -0.18)), (sx * 0.05, -0.18, -1), 0.48, 0.058, "Bone",
             bend=(0, 0.4, 0), sides=7)
        fang(m, hc + Vector((sx * 0.11, -0.38, -0.3)), (0, -0.2, 1), 0.08, 0.022, "Bone", sides=5)
        teeth_row(m, [hc + Vector((sx * 0.14, y, -0.22)) for y in (-0.2, -0.28)], (0, 0, -1), 0.05, sides=4)
        for k in range(3):                               # stiff whiskers
            b = hc + Vector((sx * 0.18, -0.42 + 0.03 * k, -0.14 - 0.03 * k))
            m.cone(b, 0.012, 0.42, L, rot=align((sx, 0.35 + 0.1 * k, 0.1 - 0.12 * k)), segs=4)
    # glowing violet eyes under a heavy brow
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 76, sx * 40)
        fierce_eye(m, ctx, P, N, 0.105, sx, iris="NeonPurple", style="slit", lid=D, fwd=0.55, tilt=22)
        horn(m, P + UP * 0.1 - N * 0.04 + Vector((sx * 0.04, 0, 0)), (sx * -0.35, -1, 0.1), 0.2, 0.05, D,
             curl=(0, 0, 1), amount=0.12, sides=6, n=3)
    # glowing rune slash on the brow (the Glow / UnicornHorn traits replace it)
    with body_slot(m, "forehead"):
        P, N = head_anchor(ctx, 40, 0)
        m.extrude([(0.0, -0.13), (0.045, 0.0), (0.0, 0.15), (-0.045, 0.0)], 0.04, "NeonPurple", loc=P + N * 0.004,
                  rot=align(N), cls="neon")
    # tufted ears
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 34, sx * 62)
        _cat_ear(m, P - N * 0.06, sx, C, L, D)
    # cheek ruff
    for sx in (-1, 1):
        for k, (th, ph) in enumerate(((100, 78), (88, 98), (112, 92))):
            P, N = head_anchor(ctx, th, sx * ph)
            spike(m, P - N * 0.04, (N + Vector((sx * 0.25, 0.8, -0.3))).normalized(), 0.07, 0.26 - 0.04 * k, C,
                  sides=4)
    # glowing violet rosettes over the shoulders, flanks and haunches
    for sx in (-1, 1):
        for core, d, r in (((0, -0.5, 1.5), (sx, -0.25, 0.35), 0.13), ((0, -0.5, 1.5), (sx, 0.25, 0.75), 0.11),
                           ((0, 0.1, 1.52), (sx, 0.0, 0.25), 0.12), ((0, 0.1, 1.52), (sx, 0.1, -0.4), 0.1),
                           ((0, 0.4, 1.55), (sx, 0.05, 0.75), 0.1), ((0, 0.78, 1.56), (sx, 0.2, 0.3), 0.13),
                           ((0, 0.78, 1.56), (sx, -0.1, -0.3), 0.1), ((0, 0.78, 1.56), (sx * 0.6, 0.4, 0.8), 0.1),
                           ((0, -0.95, 1.62), (sx, -0.1, 0.3), 0.09)):
            _rosette(m, ctx, core, d, r, seed=int(37 * d[1] + 19 * d[2] + 5 * sx + 50 * core[1]))
    for k, (y, r) in enumerate(((-0.25, 0.1), (0.2, 0.11), (0.62, 0.1))):
        _rosette(m, ctx, (0, y, 1.5), (0.15 * (-1) ** k, 0.05, 1), r, seed=k + 3)
    # lean legs: front pair reaching forward, hind pair coiled to pounce, big clawed paws
    for sx in (-1, 1):
        m.sphere((sx * 0.37, -0.62, 1.14), (0.29, 0.36, 0.48), C, segs=16, rings=10)
        _leg(m, (sx * 0.39, -0.68, 1.06), (sx * 0.43, -0.84, 0.6), (sx * 0.41, -1.08, 0.0), 0.25, C, toes=4,
             toe_len=0.22, claw_color="Bone", sides=10)
        m.sphere((sx * 0.37, 0.84, 1.34), (0.32, 0.48, 0.52), C, segs=16, rings=10)
        _leg(m, (sx * 0.38, 0.9, 1.1), (sx * 0.42, 1.2, 0.52), (sx * 0.41, 0.94, 0.0), 0.25, C, toes=4,
             toe_len=0.22, claw_color="Bone", sides=10)
    # bristling hackles along the back of the neck (the Mane / Spikes traits replace them)
    with body_slot(m, "spine"):
        for k in range(6):
            t = k / 5
            c0 = Vector((0, -1.3, 1.56)).lerp(Vector((0, -0.55, 1.62)), t)
            P, N = surf(ctx, c0, (0, 0.3, 1))
            d = (N * 0.45 + Vector((0, 1, 0.3))).normalized()
            spike(m, P - N * 0.05, d, 0.07, 0.3 - 0.025 * abs(k - 2.5), D if k % 2 else C, sides=4)
    # long tail curling up into a hook, ending in a spiky glowing tuft (the Tail traits replace it)
    with body_slot(m, "tail"):
        tp = catmull([(0, 1.24, 1.66), (0, 1.66, 1.6), (0, 2.02, 1.98), (0, 2.08, 2.58), (0, 1.86, 3.0),
                      (0, 1.5, 3.12)], 3)
        tr = taper(len(tp), 0.15, 0.07)
        tl = m.tube(tp, tr, C, sides=10)
        tctx = Ctx(bvh=m.bvh([tl]))
        for i in (4, 8, 11):
            t = (tp[i + 1] - tp[i - 1]).normalized()
            n = t.cross(SIDE).normalized()
            _rosette(m, tctx, tp[i], n, 0.07, seed=i)
        e, t = tp[-1], (tp[-1] - tp[-2]).normalized()
        m.sphere(e, 0.1, D, segs=10, rings=6)
        t1, t2 = tangent_frame(t)
        for k, (a, b) in enumerate(((0, 0), (0.6, 0), (-0.6, 0), (0, 0.6), (0, -0.6))):
            dd = (t + t1 * a + t2 * b).normalized()
            spike(m, e, dd, 0.06, 0.32 if k == 0 else 0.24, D, sides=4)
        m.cone(e + t * 0.06, 0.05, 0.3, "NeonPurple", rot=align(t), segs=5, cls="neon", smooth=False)
    ctx.spine = [((0, y, 1.5), (0, 0.15, 1)) for y in (-0.5, -0.1, 0.3, 0.7)]
    ctx.back_l = ((0, 0.25, 1.52), (-0.8, 0.2, 0.7))
    ctx.back_r = ((0, 0.25, 1.52), (0.8, 0.2, 0.7))
    ctx.wings = ((0, -0.45, 1.7), (0, 0.3, 1))
    ctx.tail = ((0, 1.1, 1.62), (0, 1, 0.15))
    ctx.glow_spots = [((0, -0.2, 1.5), (-1, 0, 0.1)), ((0, -0.2, 1.5), (1, 0, 0.1)),
                      ((0, 0.5, 1.55), (-1, 0, 0.35)), ((0, 0.5, 1.55), (1, 0, 0.35))]
    ctx.horn_ang = (36, 46)
    ctx.eyes3 = [(16, 0), (26, -46), (26, 46)]
    ctx.antenna_ang = (18, 0)
    ctx.hat_ang = (10, 180)
    ctx.unicorn_ang = (28, 0)
    _ground(m, n0)
    return ctx


# ==========================================================================
# MAMMOTH (Epic, power 120): shaggy mammoth, domed head, curling tusks, ice crystals on its back
# ==========================================================================
def _fur(m, P, d, r, h, color, sides=4):
    """One hanging lock of shaggy fur: a hard, slightly bent cone."""
    spike(m, P, d, r, h, color, sides=sides)


def body_mammoth(m):
    n0 = len(m.parts)
    C, D, L = "Dune", "DuneDark", "DuneLight"
    torso = m.sphere((0, 0.2, 2.0), (0.92, 1.2, 0.9), C, segs=24, rings=14)
    hump = m.sphere((0, -0.42, 2.48), (0.82, 0.78, 0.78), C, rot=(-10, 0, 0), segs=22, rings=12)
    hips = m.sphere((0, 0.9, 1.95), (0.82, 0.72, 0.74), C, segs=20, rings=12)
    hc = Vector((0, -1.18, 2.58))
    head = m.sphere(hc, (0.62, 0.56, 0.62), C, segs=22, rings=12)
    dome = m.sphere(hc + Vector((0, 0.1, 0.42)), (0.48, 0.46, 0.5), C, segs=18, rings=10)
    shell = [torso, hump, hips, head, dome]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc + Vector((0, 0.0, 0.2)), head_r=0.62, s=1.1, foot=(0, 0.1, 1.35, 1.95), waist_z=2.0,
              waist_c=(0, 0.15))
    # dark shaggy coat over the dome, the hump and the ridge of the back
    for ob in (dome, hump, head, torso):
        _recolor(ob, lambda c, n: D if n.z > 0.45 and c.y < 0.6 else None)
    # wrinkled trunk hanging down and curling forward at the tip
    tp = catmull([hc + Vector((0, -0.42, -0.2)), Vector((0, -1.82, 1.88)), Vector((0, -1.92, 1.28)),
                  Vector((0, -1.86, 0.78)), Vector((0, -1.98, 0.5)), Vector((0, -2.16, 0.56))], 3)
    tr = taper(len(tp), 0.3, 0.1, 0.9)
    m.tube(tp, tr, C, sides=12)
    for i in range(2, len(tp) - 2, 2):
        t = (tp[i + 1] - tp[i - 1]).normalized()
        m.torus(tp[i], tr[i] * 0.98, tr[i] * 0.14, D, rot=align(t), segs=12, rsegs=4)
    m.sphere(tp[-1], tr[-1] * 1.1, D, segs=10, rings=6)
    # long curling bone tusks with dark rings and frosted tips
    for sx in (-1, 1):
        pts = catmull([Vector((sx * 0.3, -1.6, 2.08)), Vector((sx * 0.46, -1.98, 1.58)),
                       Vector((sx * 0.74, -2.2, 1.26)), Vector((sx * 1.08, -2.18, 1.42)),
                       Vector((sx * 1.2, -1.96, 1.82)), Vector((sx * 1.06, -1.82, 2.1))], 3)
        rad = taper(len(pts), 0.15, 0.0, 1.15)
        m.tube(pts, rad, "Bone", sides=10)
        for i in (2, 4, 6):
            t = (pts[i + 1] - pts[i - 1]).normalized()
            m.torus(pts[i], rad[i] * 1.0, rad[i] * 0.2, "BoneDark", rot=align(t), segs=12, rsegs=4)
        m.tube(pts[-5:], [rad[-5] * 1.12, rad[-4] * 1.15, rad[-3] * 1.2, rad[-2] * 1.3, 0.0], "IceBlue", sides=8)
        m.cyl(Vector((sx * 0.3, -1.55, 2.12)), 0.19, 0.16, D, rot=align((sx * 0.2, -1, -0.6)), segs=12)
    # small fierce glowing eyes under a heavy fur brow
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 84, sx * 50)
        fierce_eye(m, ctx, P, N, 0.095, sx, iris="NeonCyan", style="glow", lid=D, fwd=0.55, tilt=22)
        pts = []
        for k in range(5):
            Q, NQ = head_anchor(ctx, lerp(82, 70, k / 4), sx * lerp(24, 70, k / 4))
            pts.append(Q + NQ * 0.03)
        m.tube(pts, [0.06, 0.09, 0.1, 0.09, 0.05], D, sides=8)
    # small ragged ears
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 96, sx * 92)
        R = _xframe(Vector((sx * 0.3, 0.9, -0.3)), Vector((sx, 0, 0.2)))
        m.extrude([(0.0, -0.22), (0.34, -0.26), (0.46, -0.06), (0.36, 0.14), (0.12, 0.2), (0.0, 0.12)], 0.07, D,
                  loc=P - N * 0.04, rot=R, bevel=0.02)
    # ice crust helm on the brow
    P, N = head_anchor(ctx, 34, 0)
    m.ico(P + N * 0.02, (0.28, 0.26, 0.12), "IceBlue", rot=align(N), subdiv=1)
    for k, (dx, h) in enumerate(((0.0, 0.32), (-0.16, 0.22), (0.16, 0.22))):
        m.crystal(P + Vector((dx, 0.0, 0.02)), 0.07, h, "Ice" if k else "NeonCyan",
                  rot=align((N + Vector((dx * 2, 0.3, 0.4))).normalized()),
                  sides=5, cls="neon" if k == 0 else "paint")
    # shaggy fur: a heavy dark skirt hanging from the flanks and belly, locks over the hump and head
    for sx in (-1, 1):
        for k in range(12):
            y = lerp(-1.05, 1.45, k / 11)
            P, N = surf(ctx, (0, y, 2.05), (sx, 0.0, 0.05))
            d = (N * 0.22 - UP + Vector((0, 0.12, 0))).normalized()
            _fur(m, P - N * 0.1, d, 0.24, 0.95 + 0.2 * _hash(k, sx + 3), D)
            P, N = surf(ctx, (0, y + 0.1, 1.75), (sx, 0.0, -0.55))
            d = (N * 0.2 - UP + Vector((0, 0.1, 0))).normalized()
            _fur(m, P - N * 0.08, d, 0.2, 0.62 + 0.15 * _hash(k, sx + 9), C if k % 3 == 0 else D)
        for k in range(7):
            y = lerp(-0.7, 0.95, k / 6)
            P, N = surf(ctx, (0, y, 2.35), (sx, -0.1, 0.6))
            d = (N * 0.45 - UP * 0.8 + Vector((0, 0.35, 0))).normalized()
            _fur(m, P - N * 0.08, d, 0.18, 0.5, C if k % 2 else L)
    for k in range(6):
        y = lerp(-0.7, 1.1, k / 5)
        P, N = surf(ctx, (0, y, 1.9), (0, 0.05, -1))
        _fur(m, P - N * 0.06, (0, 0.1, -1), 0.22, 0.6, D)
    for core, d in (((0, -0.42, 2.5), (0.0, -0.55, 0.85)), ((0, -0.42, 2.5), (-0.5, -0.4, 0.75)),
                    ((0, -0.42, 2.5), (0.5, -0.4, 0.75)), ((0, -0.42, 2.5), (-0.85, -0.3, 0.3)),
                    ((0, -0.42, 2.5), (0.85, -0.3, 0.3)), (hc, (0.0, 0.1, 1)), (hc, (-0.5, 0.0, 0.85)),
                    (hc, (0.5, 0.0, 0.85))):
        P, N = surf(ctx, core, d)
        _tufts(m, [(P - N * 0.06, (N + Vector((0, 0.8, -0.2))).normalized())], 0.1, 0.36, L if d[0] else C)
    # beard hanging under the jaw
    for k, x in enumerate((-0.26, -0.09, 0.09, 0.26)):
        P, N = surf(ctx, hc, (x, -0.55, -0.8))
        _fur(m, P - N * 0.05, (x * 0.4, -0.15, -1), 0.13, 0.5 - 0.08 * abs(x) * 3, D)
    # four pillar legs with broad round feet and toenails
    for sx in (-1, 1):
        for y, yk in ((-0.6, -0.66), (0.95, 1.0)):
            m.sphere((sx * 0.56, y, 1.62), (0.42, 0.48, 0.62), C, segs=14, rings=8)
            _leg(m, (sx * 0.58, y, 1.5), (sx * 0.6, yk, 0.82), (sx * 0.6, y - 0.05, 0.0), 0.33, C, toes=3,
                 toe_len=0.1, claw_color="Bone", pad=D)
            for k in range(5):                           # fur cuffs over the feet
                a = math.radians(-80 + 40 * k)
                dd = Vector((math.sin(a) * (1 if sx > 0 else -1) * 0.3 + sx * 0.0, -math.cos(a), 0))
                p0 = Vector((sx * 0.6, y - 0.05, 0.62)) + Vector((math.sin(a) * sx, -math.cos(a), 0)) * 0.3
                _fur(m, p0, (Vector((math.sin(a) * sx, -math.cos(a), 0)) * 0.3 - UP).normalized(), 0.12, 0.34,
                     D if k % 2 else C)
    # small ice crystals growing out of the back (the Spikes trait replaces them)
    with body_slot(m, "spine"):
        for k, (core, d, r, h, col) in enumerate(((( 0, -0.42, 2.5), (0.0, 0.1, 1), 0.13, 0.62, "NeonCyan"),
                                                  ((0, -0.42, 2.5), (0.3, 0.2, 1), 0.1, 0.44, "Ice"),
                                                  ((0, -0.42, 2.5), (-0.3, 0.3, 1), 0.1, 0.48, "IceBlue"),
                                                  ((0, 0.25, 2.0), (0.15, 0.0, 1), 0.11, 0.5, "IceBlue"),
                                                  ((0, 0.25, 2.0), (-0.25, 0.2, 1), 0.09, 0.38, "NeonCyan"),
                                                  ((0, 0.25, 2.0), (0.35, 0.4, 1), 0.08, 0.32, "Ice"),
                                                  ((0, 0.85, 1.95), (-0.1, 0.3, 1), 0.1, 0.42, "Ice"),
                                                  ((0, 0.85, 1.95), (0.25, 0.5, 1), 0.08, 0.3, "IceBlue"))):
            P, N = surf(ctx, core, d)
            m.ico(P - N * 0.02, (r * 1.6, r * 1.6, r * 0.7), "Ice", rot=align(N), subdiv=1)
            m.crystal(P - N * 0.06, r, h, col, rot=align((N + Vector((0, 0.25, 0.2))).normalized(), roll=25 * k),
                      sides=5, cls="neon" if col.startswith("Neon") else "paint")
    # short tail with a shaggy tuft (the Tail traits replace it)
    with body_slot(m, "tail"):
        pts = catmull([(0, 1.5, 2.2), (0, 1.75, 1.9), (0, 1.85, 1.5)], 3)
        m.tube(pts, taper(len(pts), 0.13, 0.07), C, sides=8)
        for k, a in enumerate((-30, 0, 30)):
            d = Matrix.Rotation(math.radians(a), 3, "Y") @ Vector((0, 0.25, -1))
            _fur(m, pts[-1] + UP * 0.05, d.normalized(), 0.08, 0.34, D)
    ctx.spine = [((0, y, 2.1), (0, 0.1, 1)) for y in (-0.5, -0.05, 0.4, 0.85)]
    ctx.back_l = ((0, 0.3, 2.1), (-0.8, 0.2, 0.65))
    ctx.back_r = ((0, 0.3, 2.1), (0.8, 0.2, 0.65))
    ctx.wings = ((0, -0.4, 2.5), (0, 0.3, 1))
    ctx.tail = ((0, 1.25, 2.0), (0, 1, 0.1))
    ctx.glow_spots = [((0, 0.0, 2.1), (-1, 0, 0.2)), ((0, 0.0, 2.1), (1, 0, 0.2)),
                      ((0, 0.7, 2.0), (-1, 0, 0.45)), ((0, 0.7, 2.0), (1, 0, 0.45))]
    ctx.horn_ang = (40, 58)
    ctx.eyes3 = [(30, 0), (42, -38), (42, 38)]
    ctx.antenna_ang = (22, 0)
    ctx.hat_ang = (14, 180)
    ctx.unicorn_ang = (32, 0)
    _ground(m, n0)
    return ctx


# ==========================================================================
# BASILISK (Legendary, power 200): six-legged lizard king, gold crown crest, spiky frill, green stare
# ==========================================================================
def _frill(m, c, R, angs, r_out, r_in, color, spine_color, tip, depth=0.05):
    """Fan frill in the plane of R (local X, Y): a spiked membrane with bone spines and neon tips."""
    poly = []
    for i, a in enumerate(angs):
        r = r_out if i % 2 == 0 else r_out * 0.62
        poly.append((math.cos(math.radians(a)) * r, math.sin(math.radians(a)) * r))
    for a in reversed(angs):
        poly.append((math.cos(math.radians(a)) * r_in, math.sin(math.radians(a)) * r_in))
    m.extrude(poly, depth, color, loc=c, rot=R, bevel=0.012)
    for i, a in enumerate(angs):
        if i % 2:
            continue
        dd = R @ Vector((math.cos(math.radians(a)), math.sin(math.radians(a)), 0))
        nz = R @ Vector((0, 0, 1))
        m.tube([c + dd * r_in * 0.8 + nz * 0.03, c + dd * (r_out + 0.06) + nz * 0.03], [0.045, 0.0], spine_color,
               sides=5)
        m.sphere(c + dd * r_out * 0.9 + nz * 0.035, (0.05, 0.05, 0.035), tip, rot=align(nz), segs=6, rings=4,
                 cls="neon")


def body_basilisk(m):
    n0 = len(m.parts)
    C, D, L = "Plum", "PlumDark", "PlumLight"
    G, GD = "Gold", "GoldDark"
    chest = m.sphere((0, -0.68, 1.4), (0.6, 0.68, 0.6), C, rot=(-34, 0, 0), segs=22, rings=12)
    sp = catmull([(0, -0.8, 1.45), (0, -0.25, 1.04), (0, 0.35, 0.84), (0, 0.95, 0.76)], 3)
    trunk = m.tube(sp, [0.56, 0.58, 0.58, 0.56, 0.54, 0.52, 0.5, 0.48, 0.46, 0.45], C, sides=18, sx=1.12)
    hips = m.sphere((0, 0.95, 0.76), (0.54, 0.52, 0.42), C, segs=18, rings=10)
    npts = catmull([(0, -0.92, 1.72), (0, -1.12, 2.02), (0, -1.3, 2.26)], 3)
    neck = m.tube(npts, taper(len(npts), 0.42, 0.34), C, sides=14)
    hc = Vector((0, -1.42, 2.4))
    skull = m.sphere(hc, (0.4, 0.44, 0.3), C, segs=20, rings=12)
    snout = m.tube(catmull([hc + Vector((0, -0.25, -0.02)), hc + Vector((0, -0.44, -0.08)),
                            hc + Vector((0, -0.6, -0.14))], 3), taper(7, 0.28, 0.17), C, sides=14, sy=0.7)
    shell = [chest, trunk, hips, neck, skull, snout]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc.copy(), head_r=0.46, s=0.95, foot=(0, 0.1, 1.6, 1.7), waist_z=0.98, waist_c=(0, 0.05))
    # dark armoured back, pale belly
    for ob in shell:
        _recolor(ob, lambda c, n: D if n.z > 0.42 else (L if n.z < -0.5 else None))
    # lower jaw, lipless mouth and fangs
    jaw = catmull([hc + Vector((0, -0.08, -0.22)), hc + Vector((0, -0.36, -0.27)), hc + Vector((0, -0.56, -0.28))], 2)
    m.tube(jaw, taper(5, 0.22, 0.12), D, sides=10, sy=0.55)
    m.sphere(hc + Vector((0, -0.38, -0.2)), (0.2, 0.24, 0.04), "Maw", segs=12, rings=6)
    for sx in (-1, 1):
        fang(m, hc + Vector((sx * 0.16, -0.56, -0.17)), (0, -0.15, -1), 0.22, 0.045, "Bone", sides=6)
        teeth_row(m, [hc + Vector((sx * (0.22 - 0.02 * k), -0.2 - 0.09 * k, -0.17)) for k in range(4)], (0, 0, -1),
                  0.07, sides=4)
        P, N = surf(ctx, hc + Vector((0, -0.62, -0.1)), (sx * 0.45, -0.6, 0.65))
        decal(m, ctx, P, N, (0.04, 0.025), "Black", flat=0.4, lift=0.0, segs=8)
    # the glowing green stare: big burning eyes under jutting brow plates
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 68, sx * 44)
        fierce_eye(m, ctx, P, N, 0.135, sx, iris="NeonGreen", style="glow", lid=D, fwd=0.55, tilt=24)
        pts = []
        for k in range(5):
            Q, NQ = head_anchor(ctx, lerp(64, 50, k / 4), sx * lerp(16, 76, k / 4))
            pts.append(Q + NQ * 0.05)
        m.tube(pts, [0.06, 0.09, 0.095, 0.08, 0.04], D, sides=6)
        horn(m, pts[-1] - Vector((sx * 0.02, 0, 0.02)), (sx * 0.5, 0.6, 0.35), 0.36, 0.065, D,
             curl=(0, 0.4, 1), amount=0.2, sides=6, n=3)
    # bony gold crown crest (the Crown / hat traits replace it)
    with body_slot(m, "hat"):
        P, N = head_anchor(ctx, 8, 180)
        d = (N + UP * 2).normalized()
        R = align(d, roll=0)
        rr = 0.3
        m.lathe([(rr * 0.92, -0.04), (rr, 0.0), (rr * 1.06, 0.13), (rr * 0.92, 0.13), (rr * 0.86, -0.02)], GD,
                loc=P - d * 0.06, rot=R, segs=12, sharp=30)
        for i in range(7):
            a = 2 * math.pi * i / 7 - math.pi / 2
            out = R @ Vector((math.cos(a), math.sin(a), 0))
            front = max(0.0, -out.y)
            h = 0.3 + 0.22 * front + (0.08 if i % 2 else 0.0)
            spike(m, P - d * 0.02 + out * rr * 0.95 + d * 0.08, (d + out * 0.28).normalized(), 0.075, h,
                  G if i % 2 == 0 else GD, sides=4)
        m.sphere(P + d * 0.1 + R @ Vector((0, -rr * 1.02, 0)), (0.07, 0.05, 0.09), "NeonGreen", segs=10, rings=6,
                 cls="neon")
    # spiky fan frill flaring round the back of the head
    fc = hc + Vector((0, 0.26, -0.04))
    R = _xframe(SIDE, Vector((0, 0.45, 1)))
    _frill(m, fc, R, list(range(-40, 221, 20)), 0.98, 0.3, D, L, "NeonGreen")
    # armoured scales: plates over the shoulders and flanks
    for sx in (-1, 1):
        for core, d, sz in (((0, -0.72, 1.42), (sx, -0.2, 0.5), (0.28, 0.22)),
                            ((0, -0.3, 1.1), (sx, 0, 0.45), (0.25, 0.2)),
                            ((0, 0.2, 0.9), (sx, 0, 0.5), (0.24, 0.19)), ((0, 0.65, 0.8), (sx, 0, 0.55), (0.22, 0.18)),
                            ((0, -0.05, 0.95), (sx, 0, -0.1), (0.2, 0.16)),
                            ((0, 0.45, 0.82), (sx, 0, -0.05), (0.18, 0.15))):
            P, N = surf(ctx, core, d)
            plate(m, P, N, sz, D, thick=0.08, sides=6)
        for k, (y, z) in enumerate(((-0.55, 1.2), (-0.1, 0.94), (0.35, 0.82), (0.8, 0.74))):
            P, N = surf(ctx, (0, y, z), (sx, 0.0, -0.4))
            decal(m, ctx, P, N, (0.08 - 0.01 * k, 0.05), "NeonGreen", flat=0.3, cls="neon", segs=8)
    # six sprawling clawed legs
    for sx in (-1, 1):
        for hip, knee, foot, r in (((0.44, -0.74, 1.22), (1.1, -0.9, 1.36), (1.2, -1.12, 0.0), 0.25),
                                   ((0.48, 0.12, 0.86), (1.18, 0.08, 1.04), (1.3, -0.02, 0.0), 0.23),
                                   ((0.44, 0.92, 0.74), (1.1, 1.05, 0.96), (1.18, 1.2, 0.0), 0.24)):
            hip, knee, foot = Vector((sx * hip[0], hip[1], hip[2])), Vector((sx * knee[0], knee[1], knee[2])), \
                Vector((sx * foot[0], foot[1], foot[2]))
            m.sphere(hip.lerp(knee, 0.3), (r * 1.25, r * 1.25, r * 1.6), C, rot=align(knee - hip), segs=12, rings=8)
            _leg(m, hip, knee, foot, r, D, toes=3, toe_len=0.26, claw_color="Bone", toe_dir=(sx * 0.45, -1, 0),
                 sides=8)
            spike(m, knee + Vector((sx * 0.05, 0, r * 0.6)), (sx * 0.5, 0.2, 1), 0.06, 0.26, D, sides=4)
    # armoured dorsal scutes down the back (the Spikes trait replaces them)
    with body_slot(m, "spine"):
        for k in range(8):
            t = k / 7
            c0 = Vector((0, -0.85, 1.5)).lerp(Vector((0, 1.0, 0.76)), t)
            P, N = surf(ctx, c0, (0, 0.2, 1))
            R = _xframe(Vector((0, -1, 0.15)), N)
            h = 0.42 - 0.22 * abs(t - 0.3)
            m.extrude([(-0.2, -0.04), (0.2, -0.04), (0.06, h * 0.6), (-0.05, h)], 0.08, D, loc=P - N * 0.03,
                      rot=_xframe(Vector((0, -1, 0)), N) @ Matrix.Rotation(0.0, 3, "Z"), bevel=0.015)
    # heavy armoured tail sweeping round on the ground, ending in a spiked club
    with body_slot(m, "tail"):
        tp = catmull([(0, 1.2, 0.75), (0, 1.62, 0.48), (0.3, 1.95, 0.32), (0.9, 2.04, 0.28), (1.4, 1.75, 0.28),
                      (1.62, 1.22, 0.3)], 3)
        n = len(tp) - 1
        tr = [0.45 * (1 - 0.72 * (i / n) ** 0.9) for i in range(n + 1)]
        tl = m.tube(tp, tr, C, sides=12)
        clamp_z(tl, 0.0)
        for i in range(2, n - 1, 2):
            t = (tp[i + 1] - tp[i - 1]).normalized()
            m.torus(tp[i], tr[i] * 0.98, tr[i] * 0.16, D, rot=align(t), scale=(1, 1, 1), segs=14, rsegs=4)
            spike(m, tp[i] + UP * tr[i] * 0.72, (UP - t * 0.45).normalized(), tr[i] * 0.4, tr[i] * 1.1 + 0.08, D)
        e, t = tp[-1], (tp[-1] - tp[-2]).normalized()
        m.sphere(e + t * 0.1, (0.2, 0.2, 0.26), D, rot=align(t), segs=12, rings=8)
        t1, t2 = tangent_frame(t)
        for k, dd in enumerate((t, t1, -t1, t2, (t + t1).normalized(), (t - t1).normalized())):
            spike(m, e + t * 0.1, (dd + t * 0.3).normalized(), 0.06, 0.32 if k == 0 else 0.24, "Bone", sides=4)
    ctx.spine = [((0, -0.6, 1.3), (0, 0.3, 1)), ((0, -0.1, 1.0), (0, 0.2, 1)), ((0, 0.4, 0.84), (0, 0.1, 1)),
                 ((0, 0.9, 0.76), (0, 0.1, 1))]
    ctx.back_l = ((0, 0.05, 0.95), (-0.85, 0.1, 0.6))
    ctx.back_r = ((0, 0.05, 0.95), (0.85, 0.1, 0.6))
    ctx.wings = ((0, -0.55, 1.4), (0, 0.4, 1))
    ctx.tail = ((0, 1.1, 0.76), (0, 1, 0.05))
    ctx.glow_spots = [((0, -0.4, 1.15), (-1, 0, 0.2)), ((0, -0.4, 1.15), (1, 0, 0.2)),
                      ((0, 0.4, 0.86), (-1, 0, 0.4)), ((0, 0.4, 0.86), (1, 0, 0.4))]
    ctx.horn_ang = (40, 62)
    ctx.eyes3 = [(26, 0), (34, -32), (34, 32)]
    ctx.antenna_ang = (24, 0)
    ctx.hat_ang = (10, 180)
    ctx.unicorn_ang = (30, 0)
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# MINOTAUR (Legendary, power 280): bull-headed brute on hooves, huge horns, nose ring, maze-rune stone belt
# --------------------------------------------------------------------------
_GLYPHS = (
    [(-1, -1), (1, -1), (1, 1), (-0.5, 1), (-0.5, -0.35), (0.4, -0.35), (0.4, 0.4)],
    [(-1, 1), (-1, -1), (1, -1), (1, 0.45), (-0.35, 0.45), (-0.35, -0.3), (0.45, -0.3)],
    [(1, -0.2), (1, 1), (-1, 1), (-1, -1), (0.4, -1), (0.4, 0.35), (-0.35, 0.35)],
)


def _rune(m, P, ex, ey, s, kind=0, color="NeonRed", r=None):
    """Small glowing maze rune (a square meander) lying in the plane (ex, ey) at P."""
    r = r or s * 0.16
    pts = [Vector(P) + ex * x * s + ey * y * s for x, y in _GLYPHS[kind % len(_GLYPHS)]]
    for a, b in zip(pts[:-1], pts[1:]):
        d = (b - a).normalized()
        m.tube([a - d * r, b + d * r], r, color, sides=4, cls="neon")


def _maze_disc(m, c, ex, ey, R, color="NeonRed", r=0.016):
    """Round labyrinth: three broken rings with their gaps turned, joined by short bars."""
    for k, rr in enumerate((0.3, 0.6, 0.9)):
        g = math.pi / 2 if k % 2 == 0 else -math.pi / 2
        n = 7 + 4 * k
        pts = []
        for i in range(n + 1):
            a = g + 0.5 + (2 * math.pi - 1.0) * i / n
            pts.append(c + (ex * math.cos(a) + ey * math.sin(a)) * rr * R)
        m.tube(pts, r, color, sides=4, cls="neon")
    for a0, r0, r1 in ((math.pi / 2, 0.3, 0.6), (-math.pi / 2, 0.6, 0.9), (0.0, 0.3, 0.6), (math.pi, 0.6, 0.9)):
        d = ex * math.cos(a0) + ey * math.sin(a0)
        m.tube([c + d * r0 * R, c + d * r1 * R], r, color, sides=4, cls="neon")
    m.sphere(c, r * 2.2, color, segs=8, rings=5, cls="neon")


def body_minotaur(m):
    n0 = len(m.parts)
    C, D, L = "Rust", "TimberDark", "Tan"
    S, SD, R_ = "Slab", "SlabDark", "NeonRed"
    pelvis = m.sphere((0, 0.12, 1.8), (0.52, 0.38, 0.36), C, segs=16, rings=9)
    belly = m.tube(catmull([(0, 0.1, 1.78), (0, 0.04, 2.1), (0, -0.02, 2.4)], 3),
                   [0.45, 0.43, 0.42, 0.44, 0.5, 0.56, 0.6], C, sides=14)
    chest = m.sphere((0, -0.04, 2.8), (0.92, 0.56, 0.62), C, rot=(10, 0, 0), segs=20, rings=12)
    for v in chest.data.vertices:                    # broad shoulders, narrower ribs
        v.co.x *= 0.86 + 0.16 * max(-1.0, min(1.0, (v.co.z - 2.8) / 0.62))
    hump = m.sphere((0, 0.26, 3.12), (0.66, 0.46, 0.42), C, segs=16, rings=9)
    hc = Vector((0, -0.52, 3.36))
    neck = m.tube([Vector((0, -0.08, 2.98)), Vector((0, -0.28, 3.12)), hc + Vector((0, 0.06, -0.12))],
                  [0.42, 0.4, 0.34], C, sides=12)
    skull = m.sphere(hc, (0.4, 0.4, 0.38), C, segs=18, rings=11)
    mz = catmull([hc + Vector((0, -0.18, -0.15)), hc + Vector((0, -0.34, -0.2)), hc + Vector((0, -0.48, -0.27))], 2)
    muzzle = m.tube(mz, [0.27, 0.27, 0.26, 0.25, 0.24], C, sides=14, sx=1.14)
    shell = [pelvis, belly, chest, hump, neck, skull, muzzle]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc.copy(), head_r=0.46, s=1.05, foot=(0, 0.1, 1.15, 0.95), waist_z=1.98, waist_c=(0, 0.08))
    # muscle: pecs, abs, traps
    for sx in (-1, 1):
        m.sphere((sx * 0.33, -0.44, 2.84), (0.36, 0.16, 0.25), C, rot=(0, sx * 10, 0), segs=12, rings=7)
        m.sphere((sx * 0.42, 0.12, 3.12), (0.3, 0.3, 0.2), C, segs=10, rings=6)
    # bull muzzle: dark wet nose, flared nostrils, heavy chin
    m.sphere(mz[-1] + Vector((0, -0.05, 0.0)), (0.27, 0.13, 0.2), L, segs=14, rings=8)
    for sx in (-1, 1):
        P, N = surf(ctx, mz[-1], (sx * 0.5, -1, 0.1))
        m.sphere(P + Vector((sx * 0.02, -0.06, 0.0)), (0.065, 0.04, 0.05), "Black", segs=8, rings=5)
    m.sphere(hc + Vector((0, -0.4, -0.4)), (0.21, 0.24, 0.1), L, segs=12, rings=7)
    m.sphere(hc + Vector((0, -0.46, -0.34)), (0.23, 0.2, 0.045), "Maw", segs=12, rings=5)
    for sx in (-1, 1):
        fang(m, hc + Vector((sx * 0.14, -0.56, -0.38)), (sx * 0.15, -0.2, 1), 0.13, 0.035, "Bone", sides=6)
    # brass nose ring through the septum
    m.torus(mz[-1] + Vector((0, -0.12, -0.16)), 0.12, 0.03, "Brass", rot=align(SIDE), segs=14, rsegs=5)
    # burning red eyes under a heavy scowling brow
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 64, sx * 40)
        fierce_eye(m, ctx, P, N, 0.13, sx, iris=R_, style="glow", lid=D, fwd=0.55, tilt=24)
        pts = []
        for k in range(5):
            Q, NQ = head_anchor(ctx, lerp(52, 47, k / 4), sx * lerp(10, 66, k / 4))
            pts.append(Q + NQ * 0.02)
        m.tube(pts, [0.05, 0.075, 0.08, 0.065, 0.04], D, sides=6)
    # floppy bull ears out under the horns
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 74, sx * 104)
        ex, ey = Vector((0, 0, -sx)), Vector((sx, 0.2, -0.35))
        leaf = [(-0.09, 0.0), (0.09, 0.0), (0.13, 0.18), (0.06, 0.34), (0.0, 0.38), (-0.06, 0.34), (-0.13, 0.18)]
        _flat(m, leaf, 0.05, C, P - N * 0.04, ex, ey, bevel=0.015)
        nrm = (ex.cross(ey)).normalized()
        _flat(m, [(x * 0.65, y * 0.7 + 0.06) for x, y in leaf], 0.03, L, P - N * 0.04 + nrm * 0.022, ex, ey)
    # shaggy forelock between the horns
    _tufts(m, [(head_anchor(ctx, a, ph)[0], (ph * 0.006, -0.6, 0.8)) for a, ph in ((20, 0), (24, -26), (24, 26),
                                                                                (10, -12), (10, 12))],
           0.07, 0.28, D)
    # huge curved horns sweeping out and forward (the Horns traits replace them)
    with body_slot(m, "horns"):
        for sx in (-1, 1):
            P, N = head_anchor(ctx, 34, sx * 86)
            hp = horn(m, P - N * 0.06, (sx, 0.14, 0.08), 1.14, 0.2, "Bone", curl=(sx * 0.1, -0.8, 1),
                      amount=0.95, ridges=3, ridge_color="BoneDark", sides=10, n=4)
            t = (hp[3] - hp[1]).normalized()
            m.torus(hp[2], 0.19, 0.04, "Brass", rot=align(t), segs=14, rsegs=5)
            tip = hp[-1]
            tt = (hp[-1] - hp[-3]).normalized()
            m.cone(hp[-3] - tt * 0.01, 0.075, (tip - hp[-3]).length + 0.02, "BoneDark", rot=align(tt), segs=8)
    # shaggy chest: hanging locks of dark fur from the throat to the pecs
    for row, (z, xs) in enumerate(((3.04, (-0.42, -0.2, 0.0, 0.2, 0.42)), (2.9, (-0.52, -0.3, -0.1, 0.1, 0.3, 0.52)),
                                   (2.74, (-0.36, -0.14, 0.08, 0.3)), (2.6, (-0.2, 0.0, 0.2)))):
        for i, x in enumerate(xs):
            P, N = surf(ctx, Vector((x * 0.5, 0.0, z)), (x, -1, 0.05))
            j = _hash(row * 11 + i, 4) - 0.5
            d = (N * 0.38 + Vector((j * 0.3, 0, -1))).normalized()
            spike(m, P - N * 0.03, d, 0.085, 0.3 + 0.06 * (row % 2) + 0.05 * j, D, sides=4)
    # huge shoulders and arms: brass bracers, big fists
    for sx in (-1, 1):
        sh = Vector((sx * 1.0, 0.02, 2.95))
        el = Vector((sx * 1.2, 0.18, 2.28))
        wr = Vector((sx * 1.24, -0.12, 1.72))
        m.sphere(sh, (0.36, 0.34, 0.32), C, segs=12, rings=8)
        _ell(m, sh, el, 0.27, 0.27, C, pad=0.08, segs=12, rings=8)
        m.sphere(el, 0.22, C, segs=8, rings=6)
        m.tube([el, el.lerp(wr, 0.4), wr], [0.22, 0.25, 0.19], C, sides=12)
        ad = (wr - el).normalized()
        b0, b1 = el.lerp(wr, 0.36), el.lerp(wr, 0.92)
        m.tube([b0, b1], [0.27, 0.23], "Brass", sides=12)
        for p, rr in ((b0, 0.27), (b1, 0.23)):
            m.torus(p, rr, 0.03, "BrassDark", rot=align(ad), segs=12, rsegs=3)
        out = Vector((sx, -0.35, 0)).normalized()
        bc = el.lerp(wr, 0.64) + out * 0.24
        _rune(m, bc, ad.cross(out).normalized(), -ad, 0.065, kind=1 if sx > 0 else 0, r=0.013)
        hand = wr + ad * 0.16
        m.sphere(hand, (0.21, 0.2, 0.24), C, segs=10, rings=7)
        for k in range(3):
            m.sphere(hand + Vector((sx * 0.05, -0.1 + 0.1 * k, -0.17 + 0.015 * k)), 0.08, C, segs=6, rings=4)
        m.sphere(hand + Vector((-sx * 0.15, -0.1, 0.04)), (0.07, 0.07, 0.1), C, segs=8, rings=5)
        if sx > 0:
            # broken shackle chain swinging from the right bracer
            _chain(m, [b1 + Vector((0, -0.05, -0.12)), b1 + Vector((sx * 0.06, -0.2, -0.45)),
                       b1 + Vector((sx * 0.1, -0.12, -0.78))], link=0.11, r=0.026, color="SteelDark")
    # carved stone pauldron and strap over the left shoulder (the shoulder traits replace them)
    with body_slot(m, "shoulders"):
        sx = -1
        sh = Vector((sx * 1.0, 0.02, 2.95))
        n1 = Vector((sx * 0.5, 0, 1)).normalized()
        n2 = Vector((sx * 0.9, 0, 0.45)).normalized()
        m.box(sh + n1 * 0.32, (0.62, 0.6, 0.14), S, rot=align(n1), bevel=0.04, bseg=1)
        m.box(sh + n2 * 0.34 + Vector((0, 0, -0.08)), (0.5, 0.54, 0.12), SD, rot=align(n2), bevel=0.035, bseg=1)
        ex = Vector((0, -1, 0))
        _rune(m, sh + n1 * 0.4, ex, n1.cross(ex).normalized(), 0.12, kind=2, r=0.018)
        for k in range(3):
            spike(m, sh + n1 * 0.36 + Vector((sx * 0.05, -0.2 + 0.2 * k, 0)), (n1 + Vector((sx * 0.4, 0, 0))),
                  0.06, 0.2, SD, sides=4)
        strap = []
        for i in range(7):
            t = i / 6
            P, N = surf(ctx, Vector((lerp(-0.62, 0.36, t), 0.0, lerp(3.02, 2.08, t))), (0, -1, 0.1))
            strap.append(P + N * 0.035)
        m.tube(strap, 0.055, D, sides=6, sx=1.8)
        bk = []
        for i in range(6):
            t = i / 5
            P, N = surf(ctx, Vector((lerp(-0.62, 0.36, t), 0.1, lerp(3.06, 2.1, t))), (0, 1, 0.15))
            bk.append(P + N * 0.035)
        m.tube(bk, 0.055, D, sides=6, sx=1.8)
    # stone belt: carved blocks round the waist with glowing maze runes, a round labyrinth buckle
    core = Vector((0, 0.08, 1.98))
    nb = 14
    for i in range(nb):
        if i == 0:
            continue
        a = -math.pi / 2 + 2 * math.pi * i / nb
        P, N = surf(ctx, core, (math.cos(a), math.sin(a), 0))
        N = Vector((N.x, N.y, 0)).normalized()
        ex = UP.cross(N).normalized()
        m.box(P + N * 0.03, (0.27, 0.3, 0.14), S if i % 2 else SD, rot=_basis(ex, UP), bevel=0.03, bseg=1)
        if i % 2 and abs(math.cos(a)) > 0.3 or i in (1, 13):
            _rune(m, P + N * 0.105, ex, UP, 0.075, kind=i, r=0.012)
    P, N = surf(ctx, core, (0, -1, 0))
    m.cyl(P - N * 0.02, 0.27, 0.13, S, rot=align(N), segs=18, bevel=0.03, bseg=1)
    m.torus(P + N * 0.1, 0.25, 0.03, SD, rot=align(N), segs=18, rsegs=4)
    _maze_disc(m, P + N * 0.112, Vector((1, 0, 0)), UP, 0.21, r=0.014)
    # leather loincloth flaps under the belt
    fl = [(-0.3, 0.05), (0.3, 0.05), (0.27, -0.42), (0.16, -0.56), (0.05, -0.47), (-0.06, -0.6), (-0.18, -0.5),
          (-0.28, -0.44)]
    _flat(m, fl, 0.05, D, P + N * 0.02 + Vector((0, 0, -0.1)), SIDE, (0, -0.15, 1), bevel=0.015)
    Pb, Nb = surf(ctx, core, (0, 1, 0))
    _flat(m, [(-x, y * 1.1) for x, y in fl], 0.05, D, Pb + Nb * 0.03 + Vector((0, 0, -0.1)), SIDE, (0, 0.15, 1),
          bevel=0.015)
    # digitigrade bull legs with cloven hooves and shaggy fetlocks
    for sx in (-1, 1):
        hip = Vector((sx * 0.38, 0.15, 1.66))
        knee = Vector((sx * 0.46, -0.22, 1.1))
        ankle = Vector((sx * 0.48, 0.34, 0.58))
        ball = Vector((sx * 0.48, 0.16, 0.28))
        _dleg(m, hip, knee, ankle, ball, 0.29, C, hoof="Obsidian")
        m.sphere(hip.lerp(knee, 0.4) + Vector((sx * 0.06, -0.04, 0)), (0.3, 0.28, 0.36), C, rot=align(knee - hip),
                 segs=10, rings=7)
        for k, a in enumerate((-70, -20, 30, 80, 140, 200, 250)):
            t = math.radians(a - 90)
            d = Vector((math.cos(t), math.sin(t), -0.7)).normalized()
            spike(m, ball + Vector((d.x, d.y, 0)) * 0.13 + UP * 0.08, d, 0.07, 0.22, D, sides=4)
    # shaggy dark mane down the hump and the back (the Spikes trait replaces it)
    with body_slot(m, "spine"):
        for row, (y, z) in enumerate(((0.32, 3.42), (0.5, 3.24), (0.6, 3.0), (0.56, 2.72), (0.48, 2.46))):
            for k, x in enumerate((-0.36, -0.12, 0.12, 0.36) if row < 3 else (-0.24, 0.0, 0.24)):
                P, N = surf(ctx, Vector((x * 0.6, 0.1, z)), (x * 1.2, 1, 0.5 - row * 0.12))
                j = _hash(row * 7 + k, 9) - 0.5
                d = (N * 0.5 + Vector((j * 0.3, 0.5, -0.8))).normalized()
                spike(m, P - N * 0.03, d, 0.09, 0.36 - 0.03 * row + 0.06 * j, D, sides=4)
    # long bull tail ending in a dark tuft (the Tail traits replace it)
    with body_slot(m, "tail"):
        tp = catmull([(0, 0.42, 1.86), (0.06, 0.74, 1.62), (0.14, 0.9, 1.2), (0.2, 0.84, 0.82)], 3)
        m.tube(tp, taper(len(tp), 0.075, 0.045), C, sides=8)
        e, t = tp[-1], (tp[-1] - tp[-2]).normalized()
        _tufts(m, [(e, t), (e - t * 0.06, (t + Vector((0.6, 0, 0))).normalized()),
                   (e - t * 0.06, (t + Vector((-0.6, 0.2, 0))).normalized())], 0.07, 0.3, D)
    ctx.spine = [((0, 0.2, z), (0, 1, 0.25)) for z in (3.1, 2.8, 2.5, 2.2)]
    ctx.back_l = ((0, 0.1, 2.6), (-0.7, 0.75, 0.3))
    ctx.back_r = ((0, 0.1, 2.6), (0.7, 0.75, 0.3))
    ctx.wings = ((0, 0.1, 2.85), (0, 1, 0.25))
    ctx.tail = ((0, 0.15, 1.82), (0, 1, -0.1))
    ctx.glow_spots = [((0, 0, 2.6), (-1, -0.2, 0.1)), ((0, 0, 2.6), (1, -0.2, 0.1)),
                      ((0, 0.1, 2.4), (-0.6, 0.8, 0.2)), ((0, 0.1, 2.4), (0.6, 0.8, 0.2))]
    ctx.horn_ang = (34, 80)
    ctx.eyes3 = [(22, 0), (32, -40), (32, 40)]
    ctx.antenna_ang = (16, 0)
    ctx.hat_ang = (8, 180)
    ctx.unicorn_ang = (34, 0)
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# MANTICORE (Legendary, power 460): lion with bat wings, a big dark mane and a scorpion tail
# --------------------------------------------------------------------------
def body_manticore(m):
    n0 = len(m.parts)
    C, D, L, W = "Sandstone", "SandstoneDark", "SandstoneLight", "Membrane"
    G = "NeonGreen"
    chest = m.sphere((0, -0.45, 1.8), (0.68, 0.76, 0.7), C, segs=20, rings=12)
    hips = m.sphere((0, 0.75, 1.74), (0.56, 0.6, 0.58), C, segs=18, rings=10)
    waist = m.tube(catmull([(0, -0.3, 1.76), (0, 0.2, 1.68), (0, 0.65, 1.7)], 3),
                   [0.6, 0.54, 0.5, 0.49, 0.5, 0.52, 0.54], C, sides=14)
    neck = m.tube(catmull([(0, -0.78, 2.0), (0, -0.98, 2.25), (0, -1.1, 2.4)], 2), [0.46, 0.42, 0.4, 0.37, 0.34],
                  C, sides=14)
    hc = Vector((0, -1.2, 2.46))
    skull = m.sphere(hc, (0.4, 0.4, 0.37), C, segs=18, rings=11)
    muzzle = m.sphere(hc + Vector((0, -0.32, -0.16)), (0.28, 0.26, 0.22), L, segs=16, rings=9)
    shell = [chest, hips, waist, neck, skull, muzzle]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc.copy(), head_r=0.44, s=0.95, foot=(0, 0.1, 1.05, 1.75), waist_z=1.72, waist_c=(0, 0.15))
    # pale belly and throat
    for ob in (chest, hips, waist, neck):
        _recolor(ob, lambda c, n: L if n.z < -0.55 else None)
    # snarling lion jaws: dark nose, open mouth, long fangs
    mc = hc + Vector((0, -0.32, -0.16))
    m.sphere(mc + Vector((0, -0.22, 0.1)), (0.12, 0.07, 0.07), D, rot=(-20, 0, 0), segs=10, rings=6)
    m.sphere(mc + Vector((0, -0.02, -0.24)), (0.22, 0.24, 0.09), C, rot=(14, 0, 0), segs=12, rings=7)
    m.sphere(mc + Vector((0, -0.08, -0.15)), (0.21, 0.2, 0.06), "Maw", rot=(8, 0, 0), segs=12, rings=6)
    for sx in (-1, 1):
        fang(m, mc + Vector((sx * 0.13, -0.2, -0.08)), (0, -0.2, -1), 0.24, 0.042, "Bone", sides=6)
        fang(m, mc + Vector((sx * 0.1, -0.2, -0.27)), (0, -0.2, 1), 0.12, 0.03, "Bone", sides=6)
        teeth_row(m, [mc + Vector((sx * (0.17 - 0.0 * k), -0.12 + 0.07 * k, -0.11)) for k in range(3)], (0, 0, -1),
                  0.06, sides=4)
        for k in range(3):
            P, N = surf(ctx, mc, (sx * 0.8, -0.6, 0.05 - 0.08 * k))
            m.sphere(P + N * 0.005, 0.018, D, segs=6, rings=4)
    # burning green eyes under a scowling brow
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 64, sx * 40)
        fierce_eye(m, ctx, P, N, 0.11, sx, iris=G, style="slit", lid=D, fwd=0.55, tilt=22)
        pts = []
        for k in range(5):
            Q, NQ = head_anchor(ctx, lerp(54, 50, k / 4), sx * lerp(8, 64, k / 4))
            pts.append(Q + NQ * 0.02)
        m.tube(pts, [0.04, 0.065, 0.07, 0.055, 0.03], D, sides=6)
    # round ears poking out of the mane
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 32, sx * 64)
        ey = (N + Vector((0, 0.3, 0.4))).normalized()
        ex = Vector((sx, -0.3, 0)).cross(ey).normalized()
        disk = [(math.cos(a) * 0.13, 0.12 + math.sin(a) * 0.15)
                for a in [math.radians(-90 + 30 * i) for i in range(12)]]
        _flat(m, disk, 0.05, C, P - N * 0.02, ex, ey, bevel=0.012)
        nrm = ex.cross(ey).normalized()
        if nrm.y > 0:
            nrm = -nrm
        _flat(m, [(x * 0.6, y * 0.7 + 0.03) for x, y in disk], 0.03, D, P - N * 0.02 + nrm * 0.025, ex, ey)
    # big dark mane: rings of heavy locks round the face, a ruff down the chest
    mcn = hc + Vector((0, 0.24, -0.1))
    m.sphere(mcn, (0.68, 0.36, 0.7), D, segs=16, rings=9)
    for k, (rr, n, h) in enumerate(((0.5, 12, 0.46), (0.62, 13, 0.5), (0.7, 11, 0.42))):
        for i in range(n):
            a = 2 * math.pi * (i + 0.5 * k) / n
            ca, sa = math.cos(a), math.sin(a)
            j = _hash(k * 31 + i, 3) - 0.5
            P = mcn + Vector((ca * rr * 0.86, 0.06 + 0.14 * k, sa * rr * 0.86))
            d = Vector((ca, 0.08 + 0.3 * k, sa - 0.25 * (1 - abs(sa)))).normalized()
            spike(m, P, d, 0.15 - 0.015 * k, h + 0.12 * j, D if (i + k) % 3 else C, sides=5)
    for i in range(12):
        a = 2 * math.pi * (i + 0.5) / 12
        ca, sa = math.cos(a), math.sin(a)
        P = mcn + Vector((ca * 0.5, -0.24, sa * 0.52))
        spike(m, P, (ca, -0.35, sa), 0.1, 0.28 + 0.08 * (_hash(i, 5) - 0.5), D, sides=5)
    for i, (x, z) in enumerate(((-0.3, 2.06), (0.0, 2.0), (0.3, 2.06), (-0.16, 1.84), (0.16, 1.84), (0.0, 1.68))):
        P, N = surf(ctx, Vector((x * 0.5, -0.4, z)), (x, -1, -0.1))
        spike(m, P - N * 0.04, (N * 0.35 - UP).normalized(), 0.12, 0.4, D, sides=5)
    # lion legs: muscled shoulders and haunches, broad clawed paws
    for sx in (-1, 1):
        m.sphere((sx * 0.44, -0.5, 1.6), (0.34, 0.44, 0.54), C, rot=(14, 0, 0), segs=12, rings=8)
        _leg(m, (sx * 0.48, -0.52, 1.36), (sx * 0.5, -0.62, 0.72), (sx * 0.5, -0.78, 0.0), 0.29, C, toes=4,
             toe_len=0.2, claw_color="Claw", sides=10, paw=True)
        m.sphere((sx * 0.44, 0.82, 1.54), (0.38, 0.56, 0.6), C, segs=12, rings=8)
        _leg(m, (sx * 0.48, 0.88, 1.28), (sx * 0.5, 1.14, 0.72), (sx * 0.49, 0.92, 0.0), 0.28, C, toes=4,
             toe_len=0.2, claw_color="Claw", sides=10, paw=True)
    # leathery bat wings raised over the back (the Wings traits replace them)
    with body_slot(m, "wings"):
        for sx in (-1, 1):
            P, N = surf(ctx, (0, -0.25, 1.9), (sx * 0.55, 0.1, 1))
            sh = P - N * 0.05
            el = sh + Vector((sx * 0.55, 0.3, 0.6))
            wr = el + Vector((sx * 0.55, -0.1, 0.52))
            tips = [wr + Vector((sx * 0.6, 0.38, -0.14)), wr + Vector((sx * 0.5, 0.85, -0.82)),
                    wr + Vector((sx * 0.08, 1.05, -1.36))]
            mids = [wr.lerp(tips[0], 0.5) + Vector((0, -0.04, 0.16)),
                    wr.lerp(tips[1], 0.5) + Vector((sx * 0.1, 0, 0.08)),
                    wr.lerp(tips[2], 0.5) + Vector((sx * 0.12, 0.02, 0.0))]
            ank = sh + Vector((sx * 0.04, 0.95, -0.22))
            ctrls = [[wr, mids[k], tips[k]] for k in range(3)]
            ctrls.append([wr, wr.lerp(ank, 0.5) + Vector((sx * 0.1, 0.05, 0)), ank])
            ctrls.append([wr, el, sh])
            _wing_membrane(m, ctrls, [0.22, 0.22, 0.16, 0.0], W, thick=0.04)
            m.tube([sh, sh.lerp(el, 0.5), el], [0.13, 0.11, 0.09], C, sides=8)
            m.tube([el, el.lerp(wr, 0.5), wr], [0.09, 0.075, 0.065], C, sides=8)
            m.sphere(el, 0.1, C, segs=8, rings=6)
            m.sphere(wr, 0.085, D, segs=8, rings=6)
            for k in range(3):
                m.tube([wr, mids[k], tips[k]], [0.05, 0.036, 0.018], D, sides=6)
                m.sphere(mids[k], 0.04, D, segs=6, rings=4)
            thumb = wr + Vector((sx * 0.04, -0.12, 0.1))
            m.tube([wr, thumb], [0.055, 0.045], D, sides=6)
            claw(m, thumb, (sx * 0.1, -0.6, 0.6), 0.22, 0.05, "Claw", bend=(0, -1, -0.4))
            claw(m, tips[0], (sx * 0.8, -0.1, -0.3), 0.13, 0.028, "Claw")
    # dark mane running down the neck and shoulders (the Spikes / Mane traits replace it)
    with body_slot(m, "spine"):
        for i, y in enumerate((-0.86, -0.68, -0.48, -0.28, -0.08)):
            for sx in ((-1, 1) if i < 3 else (0,)):
                P, N = surf(ctx, (0, y, 1.8), (sx * 0.3, 0.15, 1))
                spike(m, P - N * 0.04, (N * 0.6 + Vector((sx * 0.2, 0.7, 0.2))).normalized(), 0.12 - 0.012 * i,
                      0.42 - 0.05 * i, D, sides=5)
    # segmented scorpion tail arching high over the back to a glowing green stinger (the Tail traits replace it)
    with body_slot(m, "tail"):
        path = catmull([(0, 1.18, 1.9), (0, 1.6, 2.28), (0, 1.8, 2.98), (0, 1.52, 3.62), (0, 0.98, 3.98),
                        (0, 0.42, 3.9)], 5)
        cum = [0.0]
        for a, b in zip(path[:-1], path[1:]):
            cum.append(cum[-1] + (b - a).length)
        tot = cum[-1]

        def at(s):
            for j in range(len(cum) - 1):
                if cum[j + 1] >= s:
                    f = (s - cum[j]) / max(1e-6, cum[j + 1] - cum[j])
                    return path[j].lerp(path[j + 1], f), (path[j + 1] - path[j]).normalized()
            return path[-1], (path[-1] - path[-2]).normalized()
        ctr = Vector((0, 1.0, 3.0))
        m.tube([path[0] - Vector((0, 0.12, 0.08)), path[0], at(tot * 0.05)[0]], [0.2, 0.21, 0.2], C, sides=10)
        nseg = 7
        for k in range(nseg):
            s0, s1 = tot * k / nseg, tot * (k + 1) / nseg
            p, t = at((s0 + s1) / 2)
            ln = s1 - s0
            r = 0.23 - 0.014 * k
            m.sphere(p, (r, r * 0.9, ln * 0.62), D, rot=align(t), segs=10, rings=7)
            q, tq = at(s1)
            m.torus(q, r * 0.66, r * 0.12, G, rot=align(tq), segs=12, rsegs=4, cls="neon")
            o = p - ctr
            o = (o - t * o.dot(t)).normalized()
            spike(m, p + o * r * 0.78, (o + t * 0.35).normalized(), 0.055, 0.2, C, sides=4)
        p, t = path[-1], (path[-1] - path[-2]).normalized()
        bulb = p + t * 0.16
        m.sphere(bulb, (0.22, 0.2, 0.28), D, rot=align(t), segs=14, rings=8)
        t1, t2 = tangent_frame(t)
        for a in (0, 120, 240):
            d = (t1 * math.cos(math.radians(a)) + t2 * math.sin(math.radians(a))).normalized()
            m.sphere(bulb + d * 0.16, (0.08, 0.08, 0.13), G, rot=align(t), segs=8, rings=5, cls="neon")
        sp = catmull([bulb + t * 0.2, bulb + t * 0.42 - UP * 0.06, bulb + t * 0.52 - UP * 0.3,
                      bulb + t * 0.46 - UP * 0.5], 3)
        m.tube(sp[:-3], taper(len(sp) - 3, 0.1, 0.05), "Claw", sides=8)
        m.tube(sp[-4:], taper(4, 0.055, 0.0), G, sides=8, cls="neon")
        m.sphere(sp[-1] - UP * 0.1, (0.035, 0.035, 0.055), G, segs=8, rings=5, cls="neon")
    ctx.spine = [((0, y, 1.8), (0, 0.1, 1)) for y in (-0.4, 0.0, 0.4, 0.8)]
    ctx.back_l = ((0, 0.25, 1.8), (-0.8, 0.1, 0.6))
    ctx.back_r = ((0, 0.25, 1.8), (0.8, 0.1, 0.6))
    ctx.wings = ((0, -0.25, 1.9), (0, 0.3, 1))
    ctx.tail = ((0, 1.0, 1.75), (0, 1, 0.1))
    ctx.glow_spots = [((0, -0.3, 1.7), (-1, 0, 0.1)), ((0, -0.3, 1.7), (1, 0, 0.1)),
                      ((0, 0.6, 1.7), (-1, 0, 0.2)), ((0, 0.6, 1.7), (1, 0, 0.2))]
    ctx.horn_ang = (26, 44)
    ctx.eyes3 = [(30, 0), (38, -34), (38, 34)]
    ctx.antenna_ang = (16, 0)
    ctx.hat_ang = (8, 180)
    ctx.unicorn_ang = (36, 0)
    _ground(m, n0)
    return ctx


# --------------------------------------------------------------------------
# CERBERUS (Mythic, power 1,100): three-headed hellhound, spiked collars, lava in its mouths and cracks
# --------------------------------------------------------------------------
def _hound_head(m, c, f, s, C, D, L, brow_horns=True):
    """One hellhound head centred on c, looking along f (horizontal): skull and snout (returned, for the shell),
    jaws wide open on a lava glow, fangs, nose, swept brow horns and pointed ears. Returns (shell, W, X, Y)."""
    c = Vector(c)
    Y = -Vector((f[0], f[1], 0)).normalized()          # local +Y = back of the head
    X = Y.cross(UP).normalized()                        # local +X = the head's right
    Rm = Matrix((X, Y, UP)).transposed()
    W = lambda x, y, z: c + (X * x + Y * y + UP * z) * s  # noqa: E731
    skull = m.sphere(c, (0.4 * s, 0.46 * s, 0.37 * s), C, rot=Rm, segs=16, rings=9)
    snout = m.tube(catmull([W(0, -0.26, -0.02), W(0, -0.54, -0.08), W(0, -0.8, -0.12)], 2),
                   taper(5, 0.27 * s, 0.16 * s), C, sides=10, sy=0.85)
    # lower jaw dropped wide open on a mouthful of lava
    m.tube(catmull([W(0, -0.16, -0.24), W(0, -0.44, -0.4), W(0, -0.68, -0.5)], 2), taper(5, 0.19 * s, 0.1 * s), D,
           sides=8, sy=0.7)
    tilt = Rm @ Matrix.Rotation(math.radians(16), 3, "X")
    m.sphere(W(0, -0.44, -0.27), (0.16 * s, 0.31 * s, 0.1 * s), "NeonOrange", rot=tilt, segs=12, rings=7, cls="neon")
    m.sphere(W(0, -0.4, -0.25), (0.09 * s, 0.2 * s, 0.07 * s), "NeonYellow", rot=tilt, segs=10, rings=6, cls="neon")
    if brow_horns:
        m.sphere(W(0, -0.7, -0.62), (0.03 * s, 0.03 * s, 0.07 * s), "NeonOrange", segs=8, rings=5, cls="neon")
    for sx in (-1, 1):
        fang(m, W(sx * 0.12, -0.74, -0.19), (-UP - Y * 0.25), 0.22 * s, 0.045 * s, "Bone", sides=5)
        fang(m, W(sx * 0.1, -0.62, -0.46), (UP - Y * 0.15), 0.14 * s, 0.035 * s, "Bone", sides=5)
        teeth_row(m, [W(sx * 0.15, y, -0.18) for y in (-0.42, -0.56)], -UP, 0.06 * s, sides=4)
        if brow_horns:
            # swept-back brow horns
            horn(m, W(sx * 0.2, -0.3, 0.24), (X * sx * 0.35 + Y * 1.0 + UP * 0.55), 0.3 * s, 0.065 * s, L,
                 curl=Y, amount=0.3, sides=6, n=3)
        # tall pointed ears
        _ear(m, W(sx * 0.25, 0.06, 0.24), X * sx, C, L, h=0.5 * s, w=0.16 * s)
    m.sphere(W(0, -0.9, -0.07), (0.1 * s, 0.08 * s, 0.075 * s), "Black", rot=Rm, segs=8, rings=5)
    return [skull, snout], W, X, Y


def body_cerberus(m):
    n0 = len(m.parts)
    C, D, L = "Obsidian", "Black", "ObsidianLight"
    O, ST, SD = "NeonOrange", "Steel", "SteelDark"
    chest = m.sphere((0, -0.35, 1.86), (0.8, 0.8, 0.78), C, segs=20, rings=11)
    hips = m.sphere((0, 0.9, 1.76), (0.58, 0.6, 0.58), C, segs=16, rings=9)
    waist = m.tube(catmull([(0, -0.2, 1.84), (0, 0.35, 1.76), (0, 0.8, 1.76)], 3),
                   [0.66, 0.6, 0.55, 0.53, 0.54, 0.56, 0.58], C, sides=14)
    heads = {}
    necks, npaths = [], {}
    for sx in (-1, 0, 1):
        if sx == 0:
            path = [(0, -0.72, 2.2), (0, -0.96, 2.62), (0, -1.12, 2.96)]
            hc, f, s = Vector((0, -1.22, 3.1)), (0, -1, 0), 1.1
        else:
            path = [(sx * 0.42, -0.78, 2.06), (sx * 0.8, -0.96, 2.22), (sx * 1.04, -1.04, 2.34)]
            hc, f, s = Vector((sx * 1.12, -1.12, 2.42)), (sx * 0.7, -1, 0), 0.9
        pts = catmull(path, 3)
        npaths[sx] = pts
        necks.append(m.tube(pts, taper(len(pts), 0.46 if sx == 0 else 0.4, 0.34 * s), C, sides=10))
        heads[sx] = (hc, f, s) + _hound_head(m, hc, f, s, C, D, L, brow_horns=(sx == 0))
    shell = [chest, hips, waist] + necks + [o for sx in (-1, 0, 1) for o in heads[sx][3]]
    hc = heads[0][0]
    ctx = Ctx(bvh=m.bvh(shell), color=C, dark=D, light=L,
              head_c=hc.copy(), head_r=0.5, s=1.0, foot=(0, 0.15, 1.15, 1.95), waist_z=1.8, waist_c=(0, 0.25))
    # burning eyes: the middle head's are the main eyes, the side heads get low-poly ones
    for sx in (-1, 1):
        P, N = head_anchor(ctx, 70, sx * 40)
        fierce_eye(m, ctx, P, N, 0.12, sx, iris=O, style="glow", lid=D, fwd=0.55, tilt=22)
        brow = []
        for k in range(4):
            Q, NQ = head_anchor(ctx, lerp(60, 56, k / 3), sx * lerp(10, 58, k / 3))
            brow.append(Q + NQ * 0.02)
        m.tube(brow, [0.05, 0.07, 0.065, 0.035], D, sides=6)
    for hs in (-1, 1):
        c, f, s, objs, W, X, Y = heads[hs]
        sub = _sub_ctx(m, ctx, objs)
        for sx in (-1, 1):
            P, N = surf(sub, c, X * sx * 0.62 - Y * 0.7 + UP * 0.32)
            _slit_eye(m, P, N, 0.1 * s, sx, O, D, look=(N * 0.45 - Y * 0.55), tilt=22)
            m.tube([P + N * 0.02 + UP * 0.08 * s - X * sx * 0.1 * s, P + N * 0.03 + UP * 0.1 * s + X * sx * 0.1 * s],
                   [0.05 * s, 0.035 * s], D, sides=6)
    # lava cracks over the heads, shoulders, flanks and haunches
    for hs in (-1, 0, 1):
        c, f, s, objs, W, X, Y = heads[hs]
        sub = _sub_ctx(m, ctx, objs)
        _crack(m, sub, c, UP * 1.0 - Y * 0.4, UP * 0.4 + Y * 1.0 + X * 0.3, n=4, jit=0.14, seed=hs + 5, r=0.022)
    for k, (core, d0, d1, seed) in enumerate((
            ((0, -0.4, 1.9), (1, -0.5, 0.6), (1, 0.3, -0.2), 1), ((0, -0.4, 1.9), (-1, -0.5, 0.6), (-1, 0.3, -0.2), 2),
            ((0, 0.4, 1.8), (1, -0.3, 0.7), (1, 0.4, 0.0), 3), ((0, 0.4, 1.8), (-1, -0.3, 0.7), (-1, 0.4, 0.0), 4),
            ((0, 0.9, 1.75), (1, 0.2, 0.8), (0.9, 0.7, -0.3), 6),
            ((0, 0.9, 1.75), (-1, 0.2, 0.8), (-0.9, 0.7, -0.3), 7),
            ((0, -0.4, 1.9), (0.3, -1, -0.2), (-0.2, -1, -0.7), 8))):
        _crack(m, ctx, core, d0, d1, n=6, jit=0.13, seed=seed, r=0.03)
    # spiked steel collars on all three necks, a broken chain hanging from the middle one
    for sx in (-1, 0, 1):
        pts = npaths[sx]
        i = len(pts) // 2
        p, t = pts[i], (pts[i + 1] - pts[i - 1]).normalized()
        rr = (0.4 if sx == 0 else 0.36)
        m.torus(p, rr + 0.02, 0.06, SD, rot=align(t), scale=(1, 1, 1.9), segs=14, rsegs=4)
        t1, t2 = tangent_frame(t)
        for k in range(9):
            a = 2 * math.pi * k / 9
            d = (t1 * math.cos(a) + t2 * math.sin(a)).normalized()
            if d.z < -0.6:
                continue
            spike(m, p + d * (rr + 0.06), d, 0.06, 0.24, ST, sides=5)
        if sx == 0:
            fr = p + Vector((0, -rr - 0.08, -0.05))
            m.torus(fr, 0.07, 0.02, ST, rot=align(SIDE), segs=10, rsegs=4)
            _chain(m, [fr - UP * 0.06, fr + Vector((0.05, -0.12, -0.4)), fr + Vector((0.12, -0.05, -0.75))],
                   link=0.11, r=0.025, color=SD)
    # massive legs: heavy shoulders and haunches, clawed paws
    for sx in (-1, 1):
        m.sphere((sx * 0.48, -0.42, 1.62), (0.36, 0.46, 0.56), C, rot=(12, 0, 0), segs=10, rings=7)
        _leg(m, (sx * 0.5, -0.45, 1.36), (sx * 0.53, -0.52, 0.72), (sx * 0.53, -0.7, 0.0), 0.29, C, toes=3,
             toe_len=0.22, claw_color="Bone", sides=8, paw=True)
        m.sphere((sx * 0.45, 0.95, 1.5), (0.38, 0.55, 0.6), C, segs=10, rings=7)
        _leg(m, (sx * 0.48, 1.0, 1.24), (sx * 0.5, 1.28, 0.7), (sx * 0.49, 1.02, 0.0), 0.28, C, toes=3,
             toe_len=0.22, claw_color="Bone", sides=8, paw=True)
        P, N = surf(ctx, (0, -0.42, 1.8), (sx, -0.1, 0.4))
        plate(m, P, N, (0.3, 0.24), L, thick=0.09, sides=6)
        for k in range(3):
            spike(m, P + N * 0.06 + Vector((0, -0.14 + 0.14 * k, 0)), (N + Vector((0, 0.3, 0.5))).normalized(),
                  0.06, 0.26 - 0.04 * abs(k - 1), ST, sides=5)
    # a mane of flames licking along the back (the Spikes / Mane traits replace it)
    with body_slot(m, "spine"):
        for k, y in enumerate((-0.55, -0.22, 0.12, 0.46, 0.8)):
            P, N = surf(ctx, (0, y, 1.8), (0, 0.15, 1))
            d = (N + Vector((0, 0.55, 0))).normalized()
            _spirit_flame(m, P - N * 0.06, d, 0.62 - 0.07 * abs(k - 1), O, bend=Vector((0, 0.5, 0)), segs=8)
            if k in (0, 1, 2):
                _spirit_flame(m, P - N * 0.02, d, 0.34 - 0.04 * abs(k - 1), "NeonYellow", bend=Vector((0, 0.4, 0)),
                              segs=6)
    # thick spiked tail flicking up, tipped with fire (the Tail traits replace it)
    with body_slot(m, "tail"):
        tp = catmull([(0, 1.34, 1.86), (0, 1.7, 1.86), (0.08, 1.9, 2.2), (0.12, 1.92, 2.62)], 3)
        m.tube(tp, taper(len(tp), 0.18, 0.08), C, sides=10)
        for i in range(2, len(tp) - 1, 2):
            t = (tp[i + 1] - tp[i - 1]).normalized()
            o = (Vector((0, 1, 0.4)) - t * Vector((0, 1, 0.4)).dot(t)).normalized()
            spike(m, tp[i] + o * 0.08, (o + t * 0.3).normalized(), 0.05, 0.2, L, sides=4)
        t = (tp[-1] - tp[-2]).normalized()
        _spirit_flame(m, tp[-1] - t * 0.05, t, 0.5, O, bend=Vector((0, 0.4, 0)), segs=8)
        _spirit_flame(m, tp[-1] - t * 0.02, t, 0.28, "NeonYellow", bend=Vector((0, 0.3, 0)), segs=6)
    # cracked lava ground: scorched rock slabs over a glowing pool (the ground traits replace it)
    with body_slot(m, "ground"):
        m.extrude(circle_poly(1.0, 22), 0.02, O, loc=(0, 0.15, 0.012), scale=(1.3, 1.9, 1.0), cls="neon")
        k = 0
        for row in range(-3, 4):
            for col in range(-2, 3):
                x = col * 0.7 + (0.35 if row % 2 else 0.0)
                y = 0.15 + row * 0.6
                if (x / 1.22) ** 2 + ((y - 0.15) / 1.8) ** 2 > 0.92:
                    continue
                k += 1
                x += 0.08 * (_hash(k, 25) - 0.5)
                y += 0.08 * (_hash(k, 26) - 0.5)
                rr = 0.38 + 0.04 * _hash(k, 21)
                poly = [(math.cos(a) * rr * (0.84 + 0.22 * _hash(k * 7 + i, 22)),
                         math.sin(a) * rr * (0.84 + 0.22 * _hash(k * 7 + i, 23)))
                        for i, a in enumerate(2 * math.pi * (j + 0.6 * _hash(k, 24) + 0.25 * _hash(k * 5 + j, 27))
                                              / 6 for j in range(6))]
                m.extrude(poly, 0.07, "Ash" if k % 3 else L, loc=(x, y, 0.035), bevel=0.012)
    ctx.spine = [((0, y, 1.8), (0, 0.1, 1)) for y in (-0.4, 0.0, 0.4, 0.8)]
    ctx.back_l = ((0, 0.3, 1.8), (-0.8, 0.1, 0.6))
    ctx.back_r = ((0, 0.3, 1.8), (0.8, 0.1, 0.6))
    ctx.wings = ((0, -0.2, 1.9), (0, 0.3, 1))
    ctx.tail = ((0, 1.1, 1.8), (0, 1, 0.1))
    ctx.glow_spots = [((0, -0.2, 1.8), (-1, 0, 0.1)), ((0, -0.2, 1.8), (1, 0, 0.1)),
                      ((0, 0.6, 1.75), (-1, 0, 0.2)), ((0, 0.6, 1.75), (1, 0, 0.2))]
    ctx.horn_ang = (34, 54)
    ctx.eyes3 = [(30, 0), (40, -34), (40, 34)]
    ctx.antenna_ang = (18, 0)
    ctx.hat_ang = (10, 180)
    ctx.unicorn_ang = (40, 0)
    _ground(m, n0)
    return ctx


BODIES = dict(Raptor=body_raptor, Jellyfish=body_jellyfish, Panther=body_panther, Mammoth=body_mammoth,
              Basilisk=body_basilisk, Minotaur=body_minotaur, Manticore=body_manticore, Cerberus=body_cerberus)
BODY_DESC = dict(
    Raptor="Rare, power 35 - lean raptor in a hunting crouch, toothy snout, a crest of mint-tipped quills, dark "
           "stripes and a big sickle claw on each foot",
    Jellyfish="Epic, power 50 - floating jellyfish, a ribbed see-through glass bell with a glowing pink core, slit "
              "eyes on the rim, frilly oral arms and long stinging tentacles with neon tips",
    Panther="Epic, power 75 - sleek black panther prowling low, glowing violet rosettes, sabre fangs, tufted ears "
            "and a long hooked tail",
    Mammoth="Epic, power 120 - shaggy mammoth with a domed head, long curling frosted tusks, a trunk, a heavy fur "
            "skirt and glowing ice crystals growing on its back",
    Basilisk="Legendary, power 200 - six-legged lizard king rearing its armoured chest, a bony gold crown crest, a "
             "spiky frill, a heavy spiked tail and a burning green stare",
    Minotaur="Legendary, power 280 - hulking bull-headed brute on cloven hooves, huge curved horns, a brass nose "
             "ring, a shaggy chest, a broken shackle chain and a stone belt carved with glowing red maze runes",
    Manticore="Legendary, power 460 - snarling lion with a big dark mane, leathery bat wings and a segmented "
              "scorpion tail arching over its back to a glowing green stinger",
    Cerberus="Mythic, power 1,100 - huge three-headed hellhound in black obsidian, jaws wide open on glowing lava, "
             "spiked steel collars, a broken chain, lava cracks all over and a mane of fire along its back",
)
