"""
v0.4 trait pack (cool-creature style): 16 new traits, four of them in new slots.

    horns      Antennae, Antlers          face       Goggles, Visor
    jaw        Tusks                      neck       Bolts
    shoulders  Scythes                    spine      Shell
    back_left  TeslaCoil                  back_right GooTank
    wings      MothWings, Jetpack         waist      Armor, RuneRing
    halo       Storm                      orbit      BlackHole

Each trait fits itself to any body through the Ctx contract in mutant_base.py. The new slots are
derived from the contract too:
  face       the body's own main eyes, found in ctx.prims (every main eye is made with m.eye, whose
             parts have a fixed signature); without eyes, the front of the head.
  jaw        the corners of the body's mouth (Maw / Gum / Mouth parts near the head), else the lower
             front of the head.
  neck       the low sides of the head (head angles, ray cast with a short reach so other body parts
             are ignored).
  shoulders  the first spine ray turned to the left and right.
FIT holds per-body fix-ups for the bodies whose shape the defaults miss.
"""
import math
import bmesh
from mathutils import Vector, Matrix
from .mutant_base import *  # noqa: F401,F403
from .mutant_base import (UP, FWD, SIDE, surf, head_anchor, head_dir, tangent_frame, taper, horn, spike,
                          plate)
from .core import align, catmull, circle_poly, rounded_rect_poly

# --------------------------------------------------------------------------
# per-body fix-ups, keyed by ctx.name. Keys:
#   face=(th, ph)        head angles of the eyes when the body has no m.eye eyes (ph = the right eye)
#   eye_pick=[i, j]      which detected eyes are the main pair (indexes into the near-head eyes, big first)
#   no_strap=True        goggles without the strap round the head
#   jaw=(th, ph)         head angles of the tusk roots (no mouth parts, or a mouth in an odd place)
#   neck=(th, ph)        head angles of the bolts (ph = the right one)
#   shoulders=[(core, dir_right)]  ray for the right shoulder (mirrored for the left)
#   antenna=(th, ph) / antler=(th, ph)   head angles of the antennae / antler roots
#   storm_up, orbit=(x, y, z)  offsets in head radii; rune=(z, R) waist ring height + radius
# --------------------------------------------------------------------------
FIT = {
    "Worm": dict(face=(34, 30), face_r=0.1),            # glowing eye ring over the maw (no m.eye eyes)
    "Sentinel": dict(face=(92, 22), face_r=0.1),        # helm with a visor slit
    "Glitch": dict(face=(77, 25), face_r=0.08),         # pixel eyes
    "Scorpion": dict(face=(74, 34), face_r=0.1),        # tiny median eyes on top: use the carapace front
}
_FWD, _LEFT, _RIGHT = (0, -1, 0), (-1, 0, 0), (1, 0, 0)
FIT["Sentinel"].update(jaw_pts=[((-0.2, -0.34, 3.5), _LEFT, _FWD), ((0.2, -0.34, 3.5), _RIGHT, _FWD)])
FIT["Glitch"].update(jaw_pts=[((-0.22, -2.1, 2.4), _LEFT, _FWD), ((0.22, -2.1, 2.4), _RIGHT, _FWD)])
FIT.update({
    "Crab": dict(jaw_pts=[((-0.3, -0.76, 1.32), _LEFT, _FWD), ((0.3, -0.76, 1.32), _RIGHT, _FWD)]),
    "Reaper": dict(jaw_pts=[((-0.16, -0.6, 2.98), _LEFT, _FWD), ((0.16, -0.6, 2.98), _RIGHT, _FWD)]),
    # head in profile biting its tail: snout to +X, the lower jaw at z ~3.3
    "Ouroboros": dict(jaw_pts=[((-0.64, -0.24, 3.3), (0, -1, 0), (1, 0, 0)), ((-0.64, 0.24, 3.3), (0, 1, 0), (1, 0, 0))]),
    # legs arch over the head: storm cloud and black hole go above the knees
    "Spider": dict(storm_up=2.0, orbit=(1.1, -0.3, 2.0)),
    # quills (a body slot, not in the ray tree) rise behind the head: lift the cloud, black hole up front
    "Porcupine": dict(orbit=(1.7, -0.6, 1.5), storm_up=2.2,
                      jaw_pts=[((-0.13, -1.56, 0.62), _LEFT, _FWD), ((0.13, -1.56, 0.62), _RIGHT, _FWD)]),
    # rearing head: the mouth corners under the snout, not the throat
    "Cobra": dict(jaw_pts=[((-0.17, -0.74, 2.96), _LEFT, _FWD), ((0.17, -0.74, 2.96), _RIGHT, _FWD)]),
})


# ==========================================================================
# helpers
# ==========================================================================
def _cast(ctx, core, d, reach):
    """Ray from core + d * reach back toward core (at most `reach`): the outer surface near core."""
    core, d = Vector(core), Vector(d).normalized()
    hit, nrm, _, _ = ctx.bvh.ray_cast(core + d * reach, -d, reach)
    if hit is None:
        return None, None
    if nrm.dot(d) < 0:
        nrm = -nrm
    return hit, nrm.normalized()


def _cast_out(ctx, core, d, reach):
    """Ray from core outward: the first surface crossed from inside."""
    core, d = Vector(core), Vector(d).normalized()
    hit, nrm, _, _ = ctx.bvh.ray_cast(core + d * 1e-3, d, reach)
    if hit is None:
        return None, None
    if nrm.dot(d) < 0:
        nrm = -nrm
    return hit, nrm.normalized()


def hs(ctx, d, reach=2.0, core=None):
    """Head surface in direction d from the head centre, ignoring body parts further than
    `reach` head radii (a wing, the shell behind a head, the Hydra's other heads)."""
    S = ctx.head_r
    core = Vector(core) if core is not None else ctx.head_c
    R = reach * S + 0.15
    P, N = _cast(ctx, core, d, R)
    if P is None:
        P, N = _cast_out(ctx, core, d, R)
    if P is None:
        P, N = surf(ctx, core, d)
        if (P - core).length > R * 1.6:
            dd = Vector(d).normalized()
            return core + dd * S, dd
    return P, N


def hs_ang(ctx, th, ph, reach=2.0):
    return hs(ctx, head_dir(th, ph), reach)


def _centroid(ob):
    vs = ob.data.vertices
    c = Vector((0, 0, 0))
    for v in vs:
        c += v.co
    return c / max(1, len(vs))


def _body_parts(m, ctx):
    """The body's own primitives (with its body-slot features), in build order."""
    parts = getattr(m, "parts", None) if m is not None else None
    if not parts:
        return list(ctx.prims or [])
    own = set(id(o) for o in (ctx.prims or []))
    out = []
    for o in parts:
        try:
            g = o["sam_group"]
        except (KeyError, ReferenceError):
            continue
        if id(o) in own or g in ("Body", "_ref_body") or g.startswith("BodySlot_"):
            out.append(o)
    return out


def _eyes(m, ctx):
    """The body's eyes made with m.eye: [(centre, r, look), ...] (cached on ctx).
    slit/glow eyes start with a Pupil sphere (18x10 = 164 verts) and a neon iris of the same size,
    the third part (slit pupil / hot core) sits in front along the look; cute eyes are an EyeWhite
    sphere then a Pupil disc (16x8 = 114 verts)."""
    if "_v4_eyes" in ctx:
        return ctx["_v4_eyes"]
    prims = _body_parts(m, ctx)
    out = []
    for i in range(len(prims) - 2):
        a, b, c3 = prims[i], prims[i + 1], prims[i + 2]
        try:
            ca, cb = a["sam_color"], b["sam_color"]
            na, nb = len(a.data.vertices), len(b.data.vertices)
        except (KeyError, ReferenceError):
            continue
        if na != 164:
            continue
        if ca == "Pupil" and b["sam_cls"] == "neon" and nb == 164:
            c = _centroid(a)
            r = max((v.co - c).length for v in a.data.vertices) / 1.22
            d = _centroid(c3) - c
            look = d.normalized() if d.length > 1e-5 else (_centroid(b) - c).normalized()
            out.append((c, r, look))
        elif ca == "EyeWhite" and cb == "Pupil" and nb == 114:
            c = _centroid(a)
            r = max((v.co - c).length for v in a.data.vertices)
            look = (_centroid(b) - c).normalized()
            out.append((c, r, look))
    ctx["_v4_eyes"] = out
    return out


def _face(m, ctx):
    """The main eyes as a face frame (cached): dict(eyes=[(c, r, look)] left->right, C=centre between them,
    X=right, F=forward (out of the face), U=up, w=half spacing, r=eye radius, found=bool)."""
    if "_v4_face" in ctx:
        return ctx["_v4_face"]
    H, S = ctx.head_c, ctx.head_r
    fit = FIT.get(ctx.name, {})
    near = [e for e in _eyes(m, ctx) if (e[0] - H).length < 1.9 * S + 0.3]
    near.sort(key=lambda e: -e[1])
    pair = []
    if near and not fit.get("face"):
        if fit.get("eye_pick"):
            pair = [near[i] for i in fit["eye_pick"] if i < len(near)]
        else:
            big = near[0][1]
            cand = [e for e in near if e[1] > 0.55 * big]
            best = None
            for i in range(len(cand)):
                for j in range(i + 1, len(cand)):
                    a, b = cand[i], cand[j]
                    gap = (a[0] - b[0]).length
                    if gap < 1.6 * max(a[1], b[1]) or abs(a[1] - b[1]) > 0.35 * max(a[1], b[1]):
                        continue
                    mirror = abs((a[0].x - H.x) + (b[0].x - H.x)) + abs(a[0].z - b[0].z) + abs(a[0].y - b[0].y)
                    score = a[1] + b[1] - 0.25 * mirror * (a[1] + b[1])
                    if best is None or score > best[0]:
                        best = (score, [a, b])
            pair = best[1] if best else [near[0]]
    found = bool(pair)
    if not pair:
        th, ph = fit.get("face", (72, 26))
        for sx in (-1, 1):
            P, N = hs_ang(ctx, th, sx * ph)
            look = (N * 0.35 + FWD).normalized()
            pair.append((P - N * 0.04 * S, fit.get("face_r", 0.11 * S), look))
    pair.sort(key=lambda e: e[0].x)
    if len(pair) == 2:
        (c1, r1, l1), (c2, r2, l2) = pair
        X = (c2 - c1)
        w = X.length / 2
        X.normalize()
        C = (c1 + c2) / 2
        L = l1 + l2
        L = L - X * L.dot(X)
        if L.length < 0.4:                      # eyes looking apart (a head in profile): out of the face
            L = (C - H) - X * (C - H).dot(X)
            if L.length < 1e-3:
                L = FWD - X * FWD.dot(X)
        F = L.normalized()
        r = (r1 + r2) / 2
    else:
        c1, r, L = pair[0]
        F = Vector(L).normalized()
        X = UP.cross(F)
        if X.length < 0.2:
            X = SIDE.copy()
        X.normalize()
        F = (F - X * F.dot(X)).normalized()
        C = c1.copy()
        w = 0.0
    U = F.cross(X).normalized()
    if U.z < 0:                      # keep "up" up (and X then points to the model's right)
        U, X = -U, -X
    f = dict(eyes=pair, C=C, X=X, F=F, U=U, w=w, r=r, found=found)
    ctx["_v4_face"] = f
    return f


def _mouth(m, ctx):
    """Mouth box near the head: (centre, half width, bottom z, X, F) from Maw / Gum / Mouth parts, or None."""
    if "_v4_mouth" in ctx:
        return ctx["_v4_mouth"]
    H, S = ctx.head_c, ctx.head_r
    pts = []
    for ob in _body_parts(m, ctx):
        try:
            col = ob["sam_color"]
        except (KeyError, ReferenceError):
            continue
        if col not in ("Maw", "Gum", "Mouth"):
            continue
        for v in ob.data.vertices:
            p = v.co
            if (p - H).length < 1.7 * S + 0.25 and p.z < H.z + 0.35 * S:
                pts.append(p.copy())
    res = None
    if len(pts) >= 8:
        f = _face(m, ctx)
        X = Vector((f["X"].x, f["X"].y, 0)).normalized() if Vector((f["X"].x, f["X"].y, 0)).length > 0.3 else SIDE
        c = sum(pts, Vector()) / len(pts)
        xs = [(p - c).dot(X) for p in pts]
        hw = (max(xs) - min(xs)) / 2
        mid = c + X * ((max(xs) + min(xs)) / 2)
        zb = min(p.z for p in pts)
        F = Vector((-X.y, X.x, 0)) if Vector((-X.y, X.x, 0)).dot(FWD) > 0 else -Vector((-X.y, X.x, 0))
        res = (mid, hw, zb, X, F)
    ctx["_v4_mouth"] = res
    return res


def _sweep(m, pts, nrms, prof, color, cls="paint", alpha=1.0, closed=False, caps=True, scale=None,
           sharp=None, smooth=True):
    """Sweep a closed 2D profile [(a, b), ...] along pts: a along the normal (out), b along tangent x normal.
    scale = per-point (sa, sb) multipliers (tapered ends)."""
    pts = [Vector(p) for p in pts]
    n = len(pts)
    bm = bmesh.new()
    rings = []
    for i in range(n):
        if closed:
            t = pts[(i + 1) % n] - pts[(i - 1) % n]
        else:
            t = pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]
        t.normalize()
        nn = Vector(nrms[i])
        nn = (nn - t * nn.dot(t)).normalized()
        bb = t.cross(nn)
        sa, sb = scale[i] if scale else (1.0, 1.0)
        rings.append([bm.verts.new(pts[i] + nn * a * sa + bb * b * sb) for a, b in prof])
    k = len(prof)
    for i in range(n if closed else n - 1):
        A, B = rings[i], rings[(i + 1) % n]
        for j in range(k):
            bm.faces.new((A[j], A[(j + 1) % k], B[(j + 1) % k], B[j]))
    if caps and not closed:
        bm.faces.new(list(reversed(rings[0])))
        bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return m._emit(bm, color, cls, alpha, smooth, sharp=sharp)


def _rrect(th, w, seg=2):
    """Rounded rectangle profile: th = thickness (along the normal), w = width."""
    return rounded_rect_poly(th, w, min(th, w) * 0.45, seg)


def _frame(X, Y, Z):
    return Matrix((Vector(X), Vector(Y), Vector(Z))).transposed()


def _zigzag(m, a, b, r, color, kinks=4, amp=0.25, seed=0.0, side=None):
    """A lightning bolt from a to b: a zigzag tube that thins out (neon)."""
    a, b = Vector(a), Vector(b)
    d = b - a
    L = d.length
    t = d.normalized()
    s = Vector(side) if side is not None else t.cross(UP if abs(t.z) < 0.9 else FWD)
    s = (s - t * s.dot(t)).normalized()
    pts = [a]
    for i in range(1, kinks + 1):
        f = i / (kinks + 1)
        sgn = 1 if (i + int(seed)) % 2 else -1
        pts.append(a + d * f + s * (sgn * amp * L * (0.6 + 0.4 * math.sin(seed * 3.1 + i * 1.7))))
    pts.append(b)
    m.tube(pts, taper(len(pts), r, r * 0.25), color, sides=5, cls="neon", smooth=False)
    return pts


def _push_out(ctx, pts, n, clear, reach=6.0):
    """Offset along n that lifts every point in pts at least `clear` above the shell (measured along n)."""
    n = Vector(n).normalized()
    need = 0.0
    for p in pts:
        p = Vector(p)
        hit, _, _, _ = ctx.bvh.ray_cast(p + n * reach, -n, reach * 2)
        if hit is None:
            continue
        gap = (p - hit).dot(n)
        need = max(need, clear - gap)
    return need


# ==========================================================================
# horns slot
# ==========================================================================
def _antenna_roots(ctx):
    fit = FIT.get(ctx.name, {})
    if "antenna" in fit:
        return fit["antenna"]
    th, ph = ctx.horn_ang or (48, 72)
    return max(10, th - 12), min(ph * 0.62, 38)


def trait_antennae(m, ctx):
    """Two long segmented feelers from the forehead, bent at the elbow, with glowing bulb tips."""
    S = ctx.head_r
    th, ph = _antenna_roots(ctx)
    for sx in (-1, 1):
        P, N = hs_ang(ctx, th, sx * ph)
        out = SIDE * sx
        d1 = (N * 0.3 + UP * 0.9 + out * 0.3).normalized()
        base = P - N * 0.06 * S
        elbow = P + d1 * 0.62 * S
        d2 = (FWD * 0.55 + out * 0.6 + UP * 0.45).normalized()
        tip = elbow + d2 * 1.0 * S + UP * 0.12 * S
        mid = elbow.lerp(tip, 0.5) + UP * 0.16 * S - FWD * 0.04 * S
        # socket and scape
        m.sphere(P, (0.11 * S, 0.11 * S, 0.06 * S), "Claw", rot=align(N), segs=12, rings=6)
        sc = catmull([base, P + d1 * 0.3 * S, elbow], 3)
        m.tube(sc, taper(len(sc), 0.07 * S, 0.055 * S), ctx.dark, sides=8)
        m.sphere(elbow, 0.08 * S, "Claw", segs=10, rings=6)
        # flagellum: segments with dark joint rings
        fl = catmull([elbow, mid, tip], 6)
        m.tube(fl, taper(len(fl), 0.05 * S, 0.034 * S), ctx.dark, sides=8)
        for i in range(2, len(fl) - 1, 2):
            t = (fl[i + 1] - fl[i - 1]).normalized()
            rr = 0.05 * S - 0.016 * S * i / len(fl)
            m.torus(fl[i], rr * 1.05, rr * 0.38, "Claw", rot=align(t), segs=10, rsegs=4)
        t = (fl[-1] - fl[-2]).normalized()
        m.cyl(tip - t * 0.02 * S, 0.055 * S, 0.06 * S, "Claw", rot=align(t), segs=10)
        m.sphere(tip + t * 0.12 * S, (0.12 * S, 0.12 * S, 0.14 * S), "NeonYellow", rot=align(t), segs=14,
                 rings=10, cls="neon")


def trait_antlers(m, ctx):
    """Big branching bone antlers with glowing tips."""
    S = ctx.head_r
    fit = FIT.get(ctx.name, {})
    th, ph = fit.get("antler") or ctx.horn_ang or (48, 72)
    ph = min(ph, 62)
    L = 1.05 * S + 0.25
    for sx in (-1, 1):
        P, N = hs_ang(ctx, th, sx * ph)
        out, back = SIDE * sx, Vector((0, 1, 0))

        def at(u, o, b):
            return P + (UP * u + out * o + back * b) * L
        beam = catmull([P - N * 0.06 * S, at(0.22, 0.1, 0.06), at(0.5, 0.3, 0.16), at(0.78, 0.44, 0.08),
                        at(0.98, 0.5, -0.1)], 3)
        n = len(beam)
        rad = taper(n, 0.088 * L, 0.036 * L, 0.85)
        m.tube(beam, rad, "Bone", sides=9)
        m.torus(P + N * 0.01 * S, rad[0] * 1.05, rad[0] * 0.36, "BoneDark", rot=align(N), segs=12, rsegs=5)
        tines = [(beam[-1], (beam[-1] - beam[-2]).normalized(), rad[-1])]
        # (position on the beam, direction, length)
        for f, dd, ln in ((0.16, FWD * 0.85 + UP * 0.4 + out * 0.3, 0.34),
                          (0.42, FWD * 0.55 + UP * 0.8 + out * 0.15, 0.36),
                          (0.66, FWD * 0.2 + UP * 0.9 + out * 0.3, 0.3),
                          (0.84, -FWD * 0.3 + UP * 0.8 + out * 0.5, 0.22)):
            i = int(f * (n - 1))
            q = beam[i]
            dd = dd.normalized()
            tip = q + (dd + UP * 0.45).normalized() * ln * L
            tl = catmull([q - dd * rad[i] * 0.5, q + dd * ln * 0.5 * L, tip], 3)
            r0 = rad[i] * 0.78
            m.tube(tl, taper(len(tl), r0, 0.034 * L, 0.9), "Bone", sides=7)
            tines.append((tl[-1], (tl[-1] - tl[-2]).normalized(), 0.034 * L))
        for q, t, r in tines:
            m.cone(q - t * 0.01 * L, r * 1.08, 0.13 * L, "NeonCyan", rot=align(t), segs=7, cls="neon")


# ==========================================================================
# jaw slot
# ==========================================================================
def _jaw_roots(m, ctx):
    """Two tusk roots (P, N, sx, out, fwd), left then right: the lower corners of the mouth, seen from the front."""
    S = ctx.head_r
    fit = FIT.get(ctx.name, {})
    f = _face(m, ctx)
    Fh = Vector((f["F"].x, f["F"].y, 0))
    Fh = Fh.normalized() if Fh.length > 0.3 else FWD.copy()
    Xh = Vector((-Fh.y, Fh.x, 0))
    if Xh.x < 0 and abs(Xh.x) > 0.3:
        Xh = -Xh
    if "jaw_pts" in fit:                   # explicit roots: (point, outward, forward), left then right
        return [(Vector(P), Vector(fw).normalized(), sx, Vector(o).normalized(), Vector(fw).normalized())
                for sx, (P, o, fw) in zip((-1, 1), fit["jaw_pts"])]
    mo = None if ("jaw" in fit or "jaw_root" in fit) else _mouth(m, ctx)
    qs = []
    if "jaw_root" in fit:
        x, y, z = fit["jaw_root"]
        qs = [Vector((-x, y, z)), Vector((x, y, z))]
    elif mo:
        mid, hw, zb, X, F = mo
        Fh, Xh = F, X
        for sx in (-1, 1):
            q = mid + X * sx * max(hw * 0.78, 0.12 * S)
            q.z = zb + 0.02 * S
            qs.append(q)
    elif "jaw" in fit:
        th, ph = fit["jaw"]
        out = []
        for sx in (-1, 1):
            P, N = hs_ang(ctx, th, sx * ph)
            out.append((P, N, sx, Xh * sx, Fh))
        return out
    else:
        for sx in (-1, 1):
            qs.append(ctx.head_c + Xh * sx * 0.28 * S - UP * 0.3 * S)
    out = []
    for sx, q in zip((-1, 1), qs):
        R = 1.6 * S + 0.3
        hit, nrm, _, _ = ctx.bvh.ray_cast(q + Fh * R, -Fh, 2 * R)
        if hit is None:
            P, N = q, Fh.copy()
        else:
            P, N = hit, (nrm if nrm.dot(Fh) > 0 else -nrm).normalized()
        out.append((P, N, sx, Xh * sx, Fh))
    return out


def trait_tusks(m, ctx):
    """A pair of curved bone tusks jutting up from the lower jaw, with dark rings."""
    S = ctx.head_r
    L, r = 0.6 * S + 0.2, 0.085 * S + 0.03
    for P, N, sx, out, Fw in _jaw_roots(m, ctx):
        d = (UP * 0.85 + Fw * 0.42 + out * 0.3).normalized()
        base = P - N * 0.4 * r - d * 0.3 * r
        m.sphere(P - N * 0.2 * r, (r * 1.35, r * 1.35, r * 0.6), ctx.dark, rot=align(N), segs=12, rings=6)
        pts = horn(m, base, d, L, r, "Bone", curl=(out * 0.6 - Fw * 0.4 + UP * 0.1), amount=0.55, ridges=0)
        for i in (2, 4, 6):
            if i + 1 < len(pts):
                t = (pts[i + 1] - pts[i - 1]).normalized()
                rr = r * (1 - i / (len(pts) - 1)) ** 1.25
                m.torus(pts[i], rr * 1.02, max(rr * 0.22, 0.012), "Claw", rot=align(t), segs=12, rsegs=4)


# ==========================================================================
# neck slot
# ==========================================================================
def trait_bolts(m, ctx):
    """Two steel bolts in the sides of the head with sparking tips, and a stapled scar across the top."""
    S = ctx.head_r
    Sb = max(0.8 * S, 0.5)
    fit = FIT.get(ctx.name, {})
    th, ph = fit.get("neck", (100, 90))
    for sx in (-1, 1):
        P, N = hs_ang(ctx, th, sx * ph)
        a = (N * 0.7 + SIDE * sx * 0.5).normalized()
        Ra = align(a)
        m.cyl(P - a * 0.06 * Sb, 0.2 * Sb, 0.08 * Sb, "SteelDark", r2=0.17 * Sb, rot=Ra, segs=12, bevel=0.015 * Sb)
        m.cyl(P - a * 0.02 * Sb, 0.14 * Sb, 0.14 * Sb, "Steel", rot=align(a, roll=15), segs=6, smooth=False)
        m.cyl(P + a * 0.1 * Sb, 0.075 * Sb, 0.3 * Sb, "Steel", rot=Ra, segs=10)
        for k in range(4):
            m.torus(P + a * (0.15 + 0.055 * k) * Sb, 0.077 * Sb, 0.014 * Sb, "SteelDark", rot=Ra, segs=10, rsegs=4)
        head = P + a * 0.38 * Sb
        m.cyl(head, 0.13 * Sb, 0.1 * Sb, "Steel", rot=align(a, roll=30), segs=6, smooth=False, bevel=0.01 * Sb)
        tip = head + a * 0.11 * Sb
        m.sphere(tip, 0.06 * Sb, "NeonCyan", segs=10, rings=6, cls="neon")
        t1, t2 = tangent_frame(a)
        for k, (u, v) in enumerate(((1, 0.4), (-0.7, 0.9), (-0.5, -1.0), (0.6, -0.8))):
            sd = (t1 * u + t2 * v).normalized()
            _zigzag(m, tip, tip + (sd * 0.9 + a * 0.45).normalized() * (0.3 + 0.06 * (k % 2)) * Sb, 0.03 * Sb,
                    "NeonCyan", kinks=2, amp=0.25, seed=k + sx)
    # stapled scar over the crown, a little slanted
    pts, nrm = [], []
    for i in range(11):
        u = -1 + 2 * i / 10
        d = head_dir(18 + 52 * abs(u) ** 1.3, (95 * u) + 10)
        P, N = hs(ctx, d)
        pts.append(P + N * 0.006 * S)
        nrm.append(N)
    pts = catmull(pts, 2)
    nrm = [nrm[min(len(nrm) - 1, int(i / 2))] for i in range(len(pts))]
    m.tube(pts, [0.035 * Sb * (0.5 + 0.5 * math.sin(math.pi * i / (len(pts) - 1))) for i in range(len(pts))],
           "Claw", sides=6)
    for i in range(2, len(pts) - 2, 3):
        t = (pts[i + 1] - pts[i - 1]).normalized()
        n = nrm[i]
        b = t.cross(n).normalized()
        a0, a1 = pts[i] - b * 0.1 * Sb, pts[i] + b * 0.1 * Sb
        m.tube([a0 - n * 0.02 * Sb, a0 + n * 0.025 * Sb, a1 + n * 0.025 * Sb, a1 - n * 0.02 * Sb], 0.02 * Sb,
               "Steel", sides=5)


# ==========================================================================
# face slot
# ==========================================================================
def _strap(ctx, f, start_l, start_r, lift):
    """Points + normals of a strap running round the back of the head, from the left cup to the right one."""
    S = ctx.head_r
    X, F, U = f["X"], f["F"], f["U"]
    H = ctx.head_c
    O = H + U * (f["C"] - H).dot(U)            # head centre at the eye height
    e1, e2 = X, -F                              # angle 0 = right, 90 = back

    def ang(p):
        v = p - O
        return math.atan2(v.dot(e2), v.dot(e1))
    a0, a1 = ang(start_r), ang(start_l)
    if a1 < a0:
        a1 += 2 * math.pi
    pts, nrms = [], []
    n = 26
    last = None
    for i in range(1, n):
        a = a0 + (a1 - a0) * i / n
        d = e1 * math.cos(a) + e2 * math.sin(a)
        P, N = _cast(ctx, O, d, 2.4 * S + 0.3)
        if P is None:
            P, N = _cast_out(ctx, O, d, 2.4 * S + 0.3)
        if P is None:
            if last is None:
                continue
            P, N = O + d * last, d
        last = (P - O).length
        pts.append(P + N * lift)
        nrms.append(N)
    return pts, nrms


def trait_goggles(m, ctx):
    """Brass lab goggles with glowing green lenses on a strap round the head."""
    f = _face(m, ctx)
    S = ctx.head_r
    X, F, U = f["X"], f["F"], f["U"]
    eyes = f["eyes"]
    w = f["w"]
    R = max(f["r"] * 1.55, 0.13 * S)
    if w > 0:
        R = min(R, w * 0.92)
    D = 0.85 * f["r"] + 0.3 * R
    cups = []
    for c, r, look in eyes:
        A = (Vector(look) + F * 1.2).normalized()
        base = c + A * 0.05 * r
        Rm = align(A)
        prof = [(R * 0.86, -0.55 * R), (R * 0.98, -0.2 * R), (R * 1.04, D * 0.6), (R * 1.14, D * 0.92),
                (R * 1.08, D * 1.08), (R * 0.9, D * 1.04), (R * 0.84, D * 0.86)]
        m.lathe(prof, "Brass", loc=base, rot=Rm, segs=16, cap_bottom=False, cap_top=False, sharp=40)
        m.torus(base + A * D * 1.02, R * 0.98, R * 0.075, "BrassDark", rot=Rm, segs=16, rsegs=5)
        m.sphere(base + A * D * 0.86, (R * 0.86, R * 0.86, R * 0.26), "Biomass", rot=Rm, segs=16, rings=8,
                 cls="neon")
        m.sphere(base + A * D * 0.86 + (U * 0.35 - X * 0.3) * R + A * R * 0.2, R * 0.12, "EyeWhite", segs=8,
                 rings=4)
        for k in range(4):                              # rivets round the cup
            ang = math.radians(45 + 90 * k)
            t1, t2 = tangent_frame(A)
            m.sphere(base + A * D * 0.45 + (t1 * math.cos(ang) + t2 * math.sin(ang)) * R * 1.06, R * 0.09,
                     "BrassDark", segs=8, rings=4)
        cups.append((base, A))
    if len(cups) == 2:
        (b1, A1), (b2, A2) = cups
        p1 = b1 + A1 * D * 0.6 + X * R * 0.95
        p2 = b2 + A2 * D * 0.6 - X * R * 0.95
        mid = (p1 + p2) / 2 + F * 0.06 * R
        lift = _push_out(ctx, [mid], F, 0.06 * R, reach=1.5)
        mid = mid + F * lift
        br = catmull([p1, mid + U * 0.05 * R, p2], 3)
        m.tube(br, 0.12 * R, "BrassDark", sides=8)
    # strap: only when the eyes sit on the head (not on stalks)
    fit = FIT.get(ctx.name, {})
    on_head = True
    for c, r, look in eyes:
        P, N = _cast(ctx, c, F, 4 * r + 0.1)
        if P is None or (P - c).length > 2.5 * r + 0.05:
            on_head = False
    if on_head and not fit.get("no_strap") and len(cups) == 2:
        sl = cups[0][0] + cups[0][1] * D * 0.45 - X * R * 1.0
        sr = cups[1][0] + cups[1][1] * D * 0.45 + X * R * 1.0
        th = 0.2 * R
        pts, nrms = _strap(ctx, f, sl, sr, th * 0.5)
        if len(pts) > 4:
            pts = [sr] + pts + [sl]
            nrms = [(sr - cups[1][0]).normalized()] + nrms + [(sl - cups[0][0]).normalized()]
            _sweep(m, pts, nrms, _rrect(th, 0.62 * R), "Claw")
            # buckle at the back
            k = len(pts) // 2
            m.box(pts[k] + nrms[k] * th * 0.6, (0.34 * R, 0.34 * R, 0.34 * R), "Brass",
                  rot=_frame(*_bframe(pts, nrms, k)), bevel=0.04 * R)


def _bframe(pts, nrms, k):
    t = (pts[min(k + 1, len(pts) - 1)] - pts[max(k - 1, 0)]).normalized()
    n = (nrms[k] - t * nrms[k].dot(t)).normalized()
    return t, n.cross(t), n


def trait_visor(m, ctx):
    """A sleek dark visor across the eyes with a glowing neon strip."""
    f = _face(m, ctx)
    S = ctx.head_r
    X, F, U, C = f["X"], f["F"], f["U"], f["C"]
    r, w = f["r"], f["w"]
    eyes = f["eyes"]
    Hh = max(2.5 * r, 0.24 * S)
    if w > 0:
        Hh = min(Hh, 1.0 * w + 0.6 * r)
    ext = max(1.3 * r, 0.12 * S)
    W = w + ext
    # how far forward the eyes reach (relative to C, along F)
    front = max((c + Vector(l) * 0.7 * rr - C).dot(F) for c, rr, l in eyes) + 0.05 * Hh
    K = 0.55 * W
    ue = w / W
    D0 = front + K * ue * ue
    n = 21
    pts, nrms = [], []
    for i in range(n):
        u = -1 + 2 * i / (n - 1)
        p = C + X * (u * W) + F * (D0 - K * u * u)
        # clear the face (nose bridge, brow) but ignore a snout far ahead
        P, _ = _cast(ctx, p - F * 0.5 * S, F, 0.5 * S + 1.0 * W)
        if P is not None:
            gap = (p - P).dot(F)
            if -0.6 * W < gap < 0.08 * Hh:
                p = p + F * (0.08 * Hh - gap)
        pts.append(p)
        nn = (F + X * (2 * K * u / W)).normalized()
        nrms.append(nn)
    for _ in range(2):                                    # smooth the bumps
        pts = [pts[0]] + [(pts[i - 1] + pts[i] * 2 + pts[i + 1]) / 4 for i in range(1, n - 1)] + [pts[-1]]
    th = 0.13 * Hh
    prof = [(th * 0.5, -Hh * 0.5), (th * 0.5, Hh * 0.5)]
    # wraparound shell: a curved band, thicker at the top edge
    prof = []
    for j in range(9):
        b = -1 + 2 * j / 8
        prof.append((th * 0.5 - 0.12 * Hh * b * b, b * Hh * 0.5))
    for j in range(8, -1, -1):
        b = -1 + 2 * j / 8
        prof.append((-th * 0.5 - 0.12 * Hh * b * b, b * Hh * 0.5 * 0.96))
    sc = [(1.0, 1.0 - 0.35 * max(0.0, abs(-1 + 2 * i / (n - 1)) - 0.7) / 0.3) for i in range(n)]
    _sweep(m, pts, nrms, prof, "Obsidian", scale=sc)
    # glossy dark lens face
    lens = [p + nn * th * 0.52 for p, nn in zip(pts, nrms)][2:-2]
    _sweep(m, lens, nrms[2:-2], _rrect(th * 0.25, Hh * 0.62), "ObsidianLight", scale=sc[2:-2])
    # neon strip along the middle
    strip = [p + nn * th * 0.72 + U * 0.04 * Hh for p, nn in zip(pts, nrms)][3:-3]
    _sweep(m, strip, nrms[3:-3], _rrect(th * 0.3, Hh * 0.16), "NeonRed", cls="neon")
    # hinges and arms back to the head
    for sx, i in ((-1, 0), (1, n - 1)):
        p = pts[i]
        m.sphere(p, (0.13 * Hh, 0.13 * Hh, 0.3 * Hh), "SteelDark", rot=_frame(X, F, U), segs=10, rings=6)
        tgt_dir = ((p - ctx.head_c).normalized() * 0.4 - F * 0.9).normalized()
        P, N = hs(ctx, ((p - F * 0.8 * W) - ctx.head_c).normalized())
        if (P - p).length < 2.2 * W + 0.3:
            arm = catmull([p, p.lerp(P, 0.5) + N * 0.05 * Hh, P - N * 0.04 * Hh], 3)
            m.tube(arm, taper(len(arm), 0.07 * Hh, 0.05 * Hh), "SteelDark", sides=6)


# ==========================================================================
# spine / back slots
# ==========================================================================
def _mid_spine(ctx):
    sp = ctx.spine or [ctx.wings]
    core, d = sp[min(1, len(sp) - 1)] if len(sp) < 4 else sp[1]
    return core, d


def trait_shell(m, ctx):
    """A spiral snail shell on the back, ridged, with a glowing rim."""
    S = ctx.s
    core, d = _mid_spine(ctx)
    P, N = surf(ctx, core, d)
    A = SIDE.copy()                                              # coil axis (the spire points to the right)
    e_n = (N - A * N.dot(A))
    e_n = e_n.normalized() if e_n.length > 0.3 else UP.copy()
    e_b = A.cross(e_n).normalized()                              # in the YZ plane
    if e_b.dot(Vector((0, 1, 0))) < 0:
        e_b = -e_b
    b = math.log(2.3) / (2 * math.pi)
    k = 0.46
    th_max = 2.3 * 2 * math.pi
    phi_end = math.radians(-112)
    size = 0.6 * S                                               # rho at the aperture
    pts, rad = [], []
    th = 0.0
    while th <= th_max + 1e-6:
        rho = size * math.exp(b * (th - th_max))
        phi = phi_end + (th_max - th)
        x = 0.95 * size * (1 - rho / size) ** 1.15                # trochospiral: a cone-shaped spire
        pts.append((rho, phi, x))
        rad.append(k * rho)
        th += 0.3 if th < th_max * 0.55 else 0.2
    rmax = rad[-1]
    Cc = P + e_n * (size + rmax * 0.5) - A * 0.25 * size
    W = [Cc + (e_b * math.cos(phi) + e_n * math.sin(phi)) * rho + A * x for rho, phi, x in pts]
    lift = min(_push_out(ctx, W[-10:], e_n, 0.0), 0.5 * S)
    W = [p + e_n * lift for p in W]
    rad[0] = 0.0
    m.tube(W, rad, "Sandstone", sides=10)
    # growth ridges on the last whorl
    for i in range(len(W) - 3, 2, -3):
        if pts[i][0] < 0.42 * size:
            break
        t = (W[i + 1] - W[i - 1]).normalized()
        m.torus(W[i], rad[i] * 1.0, rad[i] * 0.1, "SandstoneDark", rot=align(t), segs=10, rsegs=3)
    # pale spiral band along the whorls
    n0 = len(W) // 4
    band = [p + (e_b * math.cos(phi) + e_n * math.sin(phi)) * rr * 0.5 + A * rr * 0.84
            for p, (rho, phi, x), rr in zip(W, pts, rad)][n0:]
    m.tube(band, [rr * 0.14 for rr in rad[n0:]], "SandstoneLight", sides=5)
    # aperture: dark mouth and glowing rim
    t = (W[-1] - W[-2]).normalized()
    m.sphere(W[-1] + t * 0.01, (rmax * 0.86, rmax * 0.86, rmax * 0.2), "Black", rot=align(t), segs=14, rings=6)
    m.torus(W[-1] + t * 0.02, rmax * 0.98, rmax * 0.13, "NeonMint", rot=align(t), segs=20, rsegs=6, cls="neon")


def trait_tesla_coil(m, ctx):
    """A copper coil on a little tower on the back, with a glowing ball and electric arcs."""
    S = ctx.s * 1.45
    core, d = ctx.back_l
    P, N = surf(ctx, core, d)
    ax = (N * 0.4 + UP).normalized()
    Ra = align(ax)
    m.cyl(P - ax * 0.08 * S, 0.27 * S, 0.12 * S, "SteelDark", r2=0.21 * S, rot=Ra, segs=8, smooth=False,
          bevel=0.02 * S)
    for k in range(4):                                   # bolts on the base
        a = math.radians(45 + 90 * k)
        t1, t2 = tangent_frame(ax)
        m.cyl(P + ax * 0.03 * S + (t1 * math.cos(a) + t2 * math.sin(a)) * 0.2 * S, 0.035 * S, 0.03 * S, "Steel",
              rot=Ra, segs=6, smooth=False)
    m.cyl(P + ax * 0.02 * S, 0.09 * S, 0.8 * S, "Charcoal", rot=Ra, segs=10)
    t1, t2 = tangent_frame(ax)
    for h in (0.12, 0.66):
        m.cyl(P + ax * h * S, 0.2 * S, 0.05 * S, "Steel", rot=Ra, segs=14, bevel=0.012 * S)
    helix = []
    turns, n = 6, 66
    for i in range(n + 1):
        f = i / n
        a = 2 * math.pi * turns * f
        helix.append(P + ax * (0.2 + 0.43 * f) * S + (t1 * math.cos(a) + t2 * math.sin(a)) * 0.15 * S)
    m.tube(helix, 0.035 * S, "Bronze", sides=6)
    top = P + ax * 0.84 * S
    m.torus(top, 0.19 * S, 0.07 * S, "Steel", rot=Ra, segs=16, rsegs=6)
    ball = top + ax * 0.14 * S
    m.sphere(ball, 0.14 * S, "NeonCyan", segs=14, rings=10, cls="neon")
    for k in range(4):
        a = 2 * math.pi * k / 4 + 0.4
        sd = (t1 * math.cos(a) + t2 * math.sin(a))
        end = ball + (sd * 0.95 + ax * (0.45 - 0.3 * k)).normalized() * (0.42 + 0.08 * (k % 2)) * S
        _zigzag(m, ball + sd * 0.12 * S, end, 0.03 * S, "NeonCyan", kinks=3, amp=0.2, seed=k)


def trait_goo_tank(m, ctx):
    """A glass tank of glowing green goo strapped on the back, with tubes running into the body."""
    S = ctx.s
    core, d = ctx.back_r
    P, N = surf(ctx, core, d)
    ax = (N * 0.35 + UP).normalized()
    Rr, H = 0.26 * S, 0.86 * S
    c0 = P + N * (Rr * 0.85) + ax * 0.02 * S                # bottom centre
    side = [c0 + ax * H * f for f in (0.0, 0.5, 1.0)]
    need = _push_out(ctx, [p - N * Rr for p in side], N, 0.02 * S, reach=3.0)
    c0 = c0 + N * need
    Rm = align(ax)
    m.cyl(c0, Rr, H, "GlassGreen", rot=Rm, segs=16, cls="glass", alpha=0.4)
    m.cyl(c0 + ax * 0.05 * S, Rr * 0.82, H * 0.66, "NeonGreen", rot=Rm, segs=12, cls="neon")
    t1, t2 = tangent_frame(ax)
    for k, (u, v, h, r) in enumerate(((0.3, 0.4, 0.78, 0.06), (-0.4, 0.2, 0.86, 0.045), (0.1, -0.5, 0.93, 0.035))):
        m.sphere(c0 + ax * H * h + (t1 * u + t2 * v) * Rr * 0.7, r * S, "Bubble", segs=8, rings=6, cls="neon")
    for z, s in ((0.0, -1), (H, 1)):
        q = c0 + ax * z
        m.lathe([(Rr * 1.1, 0.0), (Rr * 1.1, 0.07 * S), (Rr * 0.8, 0.13 * S), (Rr * 0.3, 0.16 * S), (0.0, 0.16 * S)],
                "Steel", loc=q, rot=align(ax * s), segs=14)
        m.torus(q + ax * s * 0.035 * S, Rr * 1.12, 0.03 * S, "SteelDark", rot=Rm, segs=16, rsegs=4)
    # valve on top
    q = c0 + ax * (H + 0.15 * S)
    m.cyl(q, 0.05 * S, 0.1 * S, "SteelDark", rot=Rm, segs=8)
    m.cyl(q + ax * 0.1 * S, 0.1 * S, 0.04 * S, "Red", rot=Rm, segs=8, smooth=False)
    # straps round the tank, into the body
    for h in (0.25, 0.75):
        m.torus(c0 + ax * H * h, Rr * 1.04, 0.035 * S, "Rubber", rot=Rm, scale=(1, 1, 1.6), segs=18, rsegs=4)
    # tubes from the bottom cap into the body
    for k, sgn in enumerate((-1, 1)):
        s0 = c0 - ax * 0.12 * S + t1 * sgn * Rr * 0.5
        tgt_dir = (Vector(d).normalized() - UP * 0.6 + SIDE * sgn * 0.25).normalized()
        Q, NQ = surf(ctx, core, tgt_dir)
        mid = s0.lerp(Q, 0.5) - ax * 0.15 * S + NQ * 0.12 * S
        tb = catmull([s0, s0 - ax * 0.12 * S, mid, Q + NQ * 0.06 * S, Q - NQ * 0.06 * S], 3)
        m.tube(tb, 0.045 * S, "Rubber", sides=8)
        m.torus(Q + NQ * 0.02 * S, 0.06 * S, 0.02 * S, "SteelDark", rot=align(NQ), segs=10, rsegs=4)


# ==========================================================================
# wings slot
# ==========================================================================
def _wing_frame(sx, tilt=-14, sweep=22):
    """Local XY plane (x = outward, y = up) -> wing plane behind the body."""
    return (Matrix.Rotation(math.radians(tilt), 3, "X") @ Matrix.Rotation(math.radians(sx * sweep), 3, "Z")
            @ Matrix.Rotation(math.radians(90), 3, "X"))


def _wing_root(ctx, sx):
    S = ctx.s
    core, d = ctx.wings
    P, N = surf(ctx, core, d)
    return P + Vector((sx * 0.2 * S, 0, 0)) + N * 0.05, S


def trait_moth_wings(m, ctx):
    """Two pairs of broad furry moth wings with big glowing eye spots."""
    fore = [(0.0, 0.12), (0.28, 0.55), (0.7, 1.0), (1.2, 1.38), (1.72, 1.6), (2.05, 1.5), (2.0, 1.1),
            (1.78, 0.7), (1.4, 0.36), (0.85, 0.12), (0.35, -0.02)]
    hind = [(0.0, -0.02), (0.45, -0.04), (0.95, -0.16), (1.28, -0.42), (1.32, -0.76), (1.08, -1.0),
            (0.72, -0.98), (0.38, -0.72), (0.12, -0.36)]
    spots = [(fore, (1.38, 0.98), 0.32), (hind, (0.84, -0.56), 0.25)]
    for sx in (-1, 1):
        root, S = _wing_root(ctx, sx)
        R = _wing_frame(sx, tilt=-12, sweep=24)
        Z = R @ Vector((0, 0, 1))

        def W(x, y, z=0.0):
            return root + R @ Vector((x * S * sx, y * S, z * S))
        for poly, (ex, ey), er in spots:
            m.extrude([(x * S * sx, y * S) for x, y in poly], 0.05 * S, "TimberDark", loc=root, rot=R,
                      bevel=0.015 * S)
            # warm inner band and the eye spot: centred slabs, thicker than the wing, so both faces show them
            cx = sum(x for x, _ in poly) / len(poly)
            cy = sum(y for _, y in poly) / len(poly)
            inner = [((x - cx) * 0.74 + cx, (y - cy) * 0.74 + cy) for x, y in poly]
            m.extrude([(x * S * sx, y * S) for x, y in inner], 0.066 * S, "Timber", loc=root, rot=R)
            for rr, col, cls, th in ((er, "Tan", "paint", 0.078), (er * 0.78, "NeonOrange", "neon", 0.09),
                                     (er * 0.36, "Black", "paint", 0.102)):
                m.extrude(circle_poly(rr * S, 14), th * S, col, loc=W(ex, ey), rot=R, cls=cls)
            for zs in (-1, 1):
                m.sphere(W(ex - 0.07, ey + 0.08) + Z * zs * 0.052 * S, er * 0.09 * S, "EyeWhite", segs=8, rings=4)
            # furry edge
            ring = catmull([(x, y) for x, y in poly] + [poly[0], poly[1]], 2)[: 2 * len(poly) + 1]
            m.tube([W(x, y) for x, y in ring], 0.05 * S, "Tan", sides=5, caps=False)
            # veins
            for x, y in poly[2:-2:2]:
                m.tube([W(0.05, 0.0 if y > 0 else -0.05), W(x * 0.85, y * 0.85)], 0.016 * S, "TimberDark", sides=4)
        # fuzzy shoulder tuft
        for u, v, r in ((0.0, 0.0, 0.2), (0.14, 0.1, 0.14), (0.12, -0.12, 0.13)):
            m.ico(W(u, v), r * S, "Tan", subdiv=1)


def trait_jetpack(m, ctx):
    """Twin rocket thrusters strapped on the back, with neon flames."""
    S = ctx.s
    core, d = ctx.wings
    P, N = surf(ctx, core, d)
    Uv = UP - N * UP.dot(N)
    if Uv.length < 0.3:
        Uv = (Vector((0, 1, 0)) - N * N.y)
    Uv.normalize()
    X = N.cross(Uv).normalized()
    if X.x < 0:
        X = -X
    Nf = X.cross(Uv).normalized()            # back direction, square to the rockets
    if Nf.dot(N) < 0:
        Nf = -Nf
    L, Rr = 0.95 * S, 0.17 * S
    centres = [P + Nf * (0.2 * S + Rr) + X * sx * 0.27 * S + Uv * 0.05 * S for sx in (-1, 1)]
    samples = []
    for c in centres:
        for h in (-0.45, 0.0, 0.4):
            samples.append(c + Uv * h * L - Nf * Rr)
    need = _push_out(ctx, samples, Nf, 0.03 * S, reach=3.0)
    centres = [c + Nf * need for c in centres]
    # back plate + struts
    pc = P + Nf * (0.05 * S + need * 0.5)
    m.box(pc + Nf * 0.06 * S, (0.78 * S, 0.12 * S + need * 0.9, 0.62 * S), "SteelDark",
          rot=_frame(X, Nf, Uv), bevel=0.04 * S)
    m.box(pc + Nf * (0.13 * S + need * 0.45) + Uv * 0.0, (0.3 * S, 0.06 * S, 0.3 * S), "Hazard",
          rot=_frame(X, Nf, Uv), bevel=0.02 * S)
    for c in centres:
        b = c - Uv * 0.45 * L
        Rm = align(Uv)
        m.cyl(b, Rr, 0.8 * L, "Steel", rot=Rm, segs=16)
        m.torus(b + Uv * 0.62 * L, Rr * 1.02, 0.03 * S, "Red", rot=Rm, segs=16, rsegs=4)
        m.torus(b + Uv * 0.2 * L, Rr * 1.02, 0.03 * S, "Red", rot=Rm, segs=16, rsegs=4)
        m.lathe([(Rr, 0.0), (Rr * 0.9, 0.12 * L), (Rr * 0.55, 0.24 * L), (0.0, 0.34 * L)], "Red",
                loc=b + Uv * 0.8 * L, rot=Rm, segs=16)
        m.cyl(b - Uv * 0.12 * L, Rr * 0.95, 0.13 * L, "Charcoal", r2=Rr * 0.7, rot=Rm, segs=14)
        for sgn in (-1, 1):                 # fins
            fx = X * sgn
            fin = [(0.0, 0.0), (0.22 * S, -0.12 * S), (0.22 * S, -0.3 * S), (0.0, -0.18 * S)]
            m.extrude(fin, 0.03 * S, "Red", loc=b + fx * Rr * 0.9 + Uv * 0.18 * L, rot=_frame(fx, Uv, fx.cross(Uv)))
        # flame (neon), kept above the ground
        top = b - Uv * 0.12 * L
        fl = 0.62 * S
        if top.z - fl < 0.06:
            fl = max(0.2 * S, top.z - 0.06)
        dn = -Uv
        m.lathe([(0.0, 0.0), (Rr * 0.85, 0.06 * fl), (Rr * 0.75, 0.35 * fl), (Rr * 0.35, 0.75 * fl), (0.0, fl)],
                "NeonOrange", loc=top, rot=align(dn), segs=12, cls="neon")
        m.lathe([(0.0, 0.0), (Rr * 0.55, 0.06 * fl), (Rr * 0.4, 0.4 * fl), (0.0, 0.62 * fl)], "NeonYellow",
                loc=top + dn * 0.02 * S, rot=align(dn), segs=10, cls="neon")
    # shoulder straps into the body
    for sx in (-1, 1):
        s0 = pc + X * sx * 0.3 * S + Uv * 0.28 * S + Nf * 0.04 * S
        Q, NQ = surf(ctx, core, (Vector(d).normalized() + X * sx * 0.5 - Nf * 0.6 + UP * 0.3).normalized())
        st = catmull([s0, s0 + Uv * 0.1 * S - Nf * 0.05 * S, Q + NQ * 0.04 * S, Q - NQ * 0.05 * S], 3)
        m.tube(st, 0.045 * S, "Rubber", sides=6, sx=1.0, sy=0.5)


# ==========================================================================
# shoulders slot
# ==========================================================================
def _shoulders(ctx):
    fit = FIT.get(ctx.name, {})
    res = []
    if "shoulders" in fit:
        core, dr = fit["shoulders"]
        for sx in (-1, 1):
            dd = Vector((dr[0] * sx, dr[1], dr[2]))
            P, N = surf(ctx, core, dd)
            res.append((P, N, sx))
        return res
    sp = ctx.spine or [ctx.wings]
    core, d = sp[0]
    d = Vector(d).normalized()
    for sx in (-1, 1):
        dd = (d + SIDE * sx * 0.85).normalized()
        P, N = surf(ctx, core, dd)
        res.append((P, N, sx))
    return res


def trait_scythes(m, ctx):
    """Two jointed bone arms on the shoulders, each with a big dark scythe blade and a neon edge."""
    S = ctx.s
    blade = [(0.0, 0.0), (-0.06, 0.38), (0.06, 0.74), (0.32, 1.02), (0.7, 1.14), (1.06, 1.06), (1.3, 0.84),
             (1.42, 0.58), (1.18, 0.78), (0.86, 0.86), (0.54, 0.8), (0.28, 0.6), (0.16, 0.3), (0.14, 0.0)]
    edge = [(1.42, 0.58), (1.18, 0.78), (0.86, 0.86), (0.54, 0.8), (0.28, 0.6), (0.16, 0.3)]
    for P, N, sx in _shoulders(ctx):
        out = SIDE * sx
        st_d = (N * 0.45 + UP * 0.8 + out * 0.3 + Vector((0, 0.2, 0))).normalized()
        m.sphere(P, (0.2 * S, 0.2 * S, 0.11 * S), "BoneDark", rot=align(N), segs=12, rings=6)
        m.torus(P + N * 0.03 * S, 0.17 * S, 0.035 * S, "Claw", rot=align(N), segs=14, rsegs=4)
        top = P + st_d * 0.5 * S
        st = catmull([P - N * 0.05 * S, P + st_d * 0.25 * S, top], 3)
        m.tube(st, taper(len(st), 0.12 * S, 0.09 * S), "Bone", sides=8)
        for u in (0.18, 0.34):
            m.torus(P + st_d * u * S, 0.105 * S, 0.03 * S, "Claw", rot=align(st_d), segs=12, rsegs=4)
        m.sphere(top, 0.12 * S, "Claw", segs=10, rings=6)
        # blade plane: x forward (a little outward), y up (leaning out)
        bx = (FWD + out * 0.18).normalized()
        by = (UP + out * 0.35 - FWD * 0.05).normalized()
        by = (by - bx * by.dot(bx)).normalized()
        bz = bx.cross(by)
        Rb = _frame(bx, by, bz)
        L = 1.12 * S
        o = top - by * 0.02 * S
        m.extrude([(x * L, y * L) for x, y in blade], 0.07 * S, "Obsidian", loc=o, rot=Rb, bevel=0.02 * S)
        m.extrude([(x * L, y * L) for x, y in blade[:8]] + [(1.2 * L, 0.92 * L), (0.7 * L, 1.0 * L),
                                                            (0.3 * L, 0.88 * L), (0.08 * L, 0.5 * L)],
                  0.09 * S, "ObsidianLight", loc=o, rot=Rb)
        ed = [o + Rb @ Vector((x * L, y * L - 0.015 * S, 0)) for x, y in edge]
        m.tube(catmull(ed, 2), taper(len(ed) * 2 - 1, 0.045 * S, 0.025 * S), "NeonPurple", sides=6, cls="neon")
        # a bone hook on the back of the blade
        hk = [o + Rb @ Vector((x * L, y * L, 0)) for x, y in ((0.5, 1.1), (0.46, 1.3), (0.32, 1.42))]
        m.tube(catmull(hk, 2), taper(5, 0.06 * S, 0.012 * S), "Bone", sides=6)


# ==========================================================================
# waist slot
# ==========================================================================
def _waist_ring(ctx, n=32, z=None):
    """Smoothed ring round the body at the waist: [(point, normal, dir)]."""
    cx, cy = ctx.waist_c or (0, 0)
    z = ctx.waist_z if z is None else z
    C = Vector((cx, cy, z))
    raw = []
    for i in range(n):
        a = 2 * math.pi * i / n - math.pi / 2           # starts at the front (-Y)
        d = Vector((math.cos(a), math.sin(a), 0))
        P, N = surf(ctx, C, d)
        rr = Vector((P.x - cx, P.y - cy, 0)).length
        raw.append((rr, P.z, N, d))
    rs = sorted(r for r, *_ in raw)
    med = rs[len(rs) // 2]
    out = []
    for i in range(n):
        win = sorted(raw[(i + k) % n][0] for k in (-2, -1, 0, 1, 2))
        r = min(max(win[2], med * 0.55), med * 1.3)
        rr, pz, N, d = raw[i]
        N2 = Vector((N.x, N.y, N.z * 0.5))
        if N2.length < 0.2 or N2.dot(d) < 0.2:
            N2 = d.copy()
        out.append((C + d * r, N2.normalized(), d))
    # smooth the radii once more
    pts = [p for p, _, _ in out]
    pts = [(pts[(i - 1) % n] + pts[i] * 2 + pts[(i + 1) % n]) / 4 for i in range(n)]
    return [(pts[i], out[i][1], out[i][2]) for i in range(n)]


def trait_armor(m, ctx):
    """Riveted steel armour plates belted round the body, with a glowing badge."""
    S = ctx.s
    ring = _waist_ring(ctx, 32)
    n = len(ring)
    pts = [p for p, _, _ in ring]
    nrm = [nn for _, nn, _ in ring]
    th = 0.07 * S
    _sweep(m, [p + nn * th * 0.5 for p, nn in zip(pts, nrm)], nrm, _rrect(th, 0.2 * S), "Charcoal", closed=True)
    # plates: 7 riveted plates, the front one replaced by the badge
    k = 5
    for j in range(1, 8):
        c = int(round(j * n / 8))
        idx = [(c + o) % n for o in range(-k // 2 - 1, k // 2 + 2)]
        pp = [pts[i] + nrm[i] * (th * 0.9 + 0.02 * S) for i in idx]
        nn = [nrm[i] for i in idx]
        col = "Steel" if j % 2 else "SteelDark"
        _sweep(m, pp, nn, _rrect(0.06 * S, 0.44 * S), col, sharp=40,
               scale=[(1.0, 0.9 + 0.1 * math.sin(math.pi * q / (len(idx) - 1))) for q in range(len(idx))])
        for q in (1, len(idx) - 2):
            i = idx[q]
            t = (pts[(i + 1) % n] - pts[(i - 1) % n]).normalized()
            up = t.cross(nrm[i]).normalized()
            if up.z < 0:
                up = -up
            m.sphere(pp[q] + nrm[i] * 0.035 * S + up * (0.15 if q == 1 else -0.15) * S, 0.04 * S, "Silver",
                     segs=8, rings=4)
    # badge at the front
    p0, n0 = pts[0] + nrm[0] * (th + 0.03 * S), nrm[0]
    plate(m, p0, n0, (0.24 * S, 0.24 * S), "Brass", thick=0.08 * S, sides=6, roll=90, bevel=0.025 * S)
    m.star(p0 + n0 * 0.07 * S, 0.15 * S, 0.05 * S, "NeonCyan", r_in=0.065 * S, n=5, rot=align(n0), cls="neon")
    m.torus(p0 + n0 * 0.06 * S, 0.19 * S, 0.02 * S, "BrassDark", rot=align(n0), segs=18, rsegs=4)


_RUNES = [
    [((0, -1), (0, 1)), ((0, 0.25), (0.6, 0.75)), ((0, -0.25), (0.6, 0.25))],
    [((0, -1), (0, 1)), ((0, 0.2), (-0.6, 0.85)), ((0, 0.2), (0.6, 0.85))],
    [((0, -1), (0, 1)), ((0, 1), (0.5, 0.45)), ((0.5, 0.45), (0, 0)), ((0, 0), (0.55, -1))],
    [((0, 1), (0.5, 0.25)), ((0.5, 0.25), (0, -0.5)), ((0, -0.5), (-0.5, 0.25)), ((-0.5, 0.25), (0, 1)),
     ((0, -0.5), (0.4, -1)), ((0, -0.5), (-0.4, -1))],
    [((0, -1), (0, 1)), ((0, 1), (-0.5, 0.4)), ((0, 1), (0.5, 0.4))],
    [((0, -1), (0, 1)), ((-0.45, 0.35), (0.45, -0.35))],
    [((-0.5, -1), (-0.5, 1)), ((0.5, -1), (0.5, 1)), ((-0.5, 1), (0.5, -1)), ((-0.5, -1), (0.5, 1))],
    [((0, -1), (0, 1)), ((0, 0.55), (0.5, 0.05)), ((0.5, 0.05), (0, -0.45))],
]


def _rune(m, c, out, up, size, color, k):
    side = up.cross(out).normalized()
    for (x0, y0), (x1, y1) in _RUNES[k % len(_RUNES)]:
        a = c + side * x0 * size * 0.5 + up * y0 * size * 0.5
        b = c + side * x1 * size * 0.5 + up * y1 * size * 0.5
        d = b - a
        L = d.length
        if L < 1e-4:
            continue
        t = d / L
        m.box((a + b) / 2, (size * 0.13, L + size * 0.1, size * 0.06), color, rot=_frame(t.cross(out), t, out),
              bevel=0.0, cls="neon")


def trait_rune_ring(m, ctx):
    """Two glowing rune rings floating round the body at different tilts."""
    S = ctx.s
    cx, cy = ctx.waist_c or (0, 0)
    fit = FIT.get(ctx.name, {})
    z0 = fit.get("rune", (None, None))[0]
    z0 = (ctx.waist_z + 0.15 * S) if z0 is None else z0
    C = Vector((cx, cy, z0))
    specs = ((Matrix.Rotation(math.radians(16), 3, "X") @ Matrix.Rotation(math.radians(-8), 3, "Y"), 0.18, 1.0,
              "NeonCyan"),
             (Matrix.Rotation(math.radians(-14), 3, "Y") @ Matrix.Rotation(math.radians(-10), 3, "X"), -0.22, 1.12,
              "NeonPurple"))
    for R, dz, grow, col in specs:
        Cc = C + UP * dz * S
        dists = []
        for i in range(24):
            a = 2 * math.pi * i / 24
            d = R @ Vector((math.cos(a), math.sin(a), 0))
            P, _ = surf(ctx, Cc, d)
            dists.append((P - Cc).length)
        dists.sort()
        Rr = dists[int(len(dists) * 0.85)] + 0.32 * S
        if fit.get("rune", (None, None))[1]:
            Rr = fit["rune"][1]
        Rr = min(max(Rr * grow, 0.75 * S), 2.5)
        low = Cc.z - Rr * math.sin(math.radians(18))
        if low < 0.15:
            Cc = Cc + UP * (0.15 - low)
        ax = R @ UP
        for off in (-1, 1):
            m.torus(Cc + ax * off * 0.09 * S, Rr, 0.024 * S, col, rot=R, segs=40, rsegs=4, cls="neon")
        m.torus(Cc, Rr, 0.07 * S, "VoidBlack", rot=R, scale=(1, 1, 1.3), segs=40, rsegs=5, cls="glass", alpha=0.45)
        nr = 8
        for i in range(nr):
            a = 2 * math.pi * (i + 0.5) / nr
            out = R @ Vector((math.cos(a), math.sin(a), 0))
            _rune(m, Cc + out * (Rr + 0.03 * S), out, ax, 0.15 * S, col, i * 3 + (1 if grow > 1 else 0))


# ==========================================================================
# halo / orbit slots
# ==========================================================================
def trait_storm(m, ctx):
    """A small dark thundercloud floating over the head, with lightning bolts dropping from it."""
    S = ctx.head_r
    fit = FIT.get(ctx.name, {})
    top, _ = hs(ctx, UP, reach=2.4)
    Sc = max(S, 0.42) * 1.25
    c = top + UP * (fit.get("storm_up", 0.95) * S + 0.12 * Sc) + FWD * 0.05 * S
    # float above anything in the way (raised legs, wings, a shell over the head)
    foot = [c + Vector((x, y, -0.2)) * Sc for x in (-0.6, 0.0, 0.6) for y in (-0.3, 0.3)]
    c = c + UP * _push_out(ctx, foot, UP, 0.12 * Sc, reach=8.0)
    puffs = [((0, 0, 0.05), 0.4, "Charcoal"), ((0.36, 0.05, -0.02), 0.3, "DarkGrey"), ((-0.38, 0.02, -0.03), 0.31,
             "Charcoal"), ((0.14, 0.24, 0.12), 0.3, "Ash"), ((-0.14, -0.2, 0.1), 0.3, "DarkGrey"),
             ((0.6, -0.05, -0.1), 0.2, "Ash"), ((-0.62, 0.08, -0.1), 0.19, "DarkGrey"), ((0.0, 0.3, -0.05), 0.26,
                                                                                       "Charcoal")]
    for (x, y, z), r, col in puffs:
        p = c + Vector((x, y, z)) * Sc
        m.sphere(p, (r * Sc, r * Sc, r * Sc * 0.82), col, segs=14, rings=8, cut_below=c.z - 0.14 * Sc)
    m.sphere(c + Vector((0, 0, -0.14)) * Sc, (0.7 * Sc, 0.36 * Sc, 0.05 * Sc), "Charcoal", segs=16, rings=6)
    for k, (x, y, ln) in enumerate(((0.42, -0.05, 0.62), (-0.36, -0.1, 0.55), (0.05, -0.3, 0.42))):
        a = c + Vector((x, y, -0.15)) * Sc
        b = a + Vector((x * 0.35, -0.15, -ln)) * Sc
        _zigzag(m, a, b, 0.045 * Sc, "NeonYellow", kinks=3, amp=0.18, seed=k, side=SIDE)
    for k, (x, y) in enumerate(((0.2, -0.12), (-0.15, 0.1), (0.48, 0.12))):
        m.sphere(c + Vector((x, y, -0.36 - 0.12 * k)) * Sc, (0.03 * Sc, 0.03 * Sc, 0.06 * Sc), "Water", segs=8,
                 rings=6)


def _clear_point(ctx, c, d, clear, iters=12):
    """Move c along d until it is outside the body and at least `clear` from its surface."""
    d = Vector(d).normalized()
    c = Vector(c)
    for _ in range(iters):
        hit, nrm, _, dist = ctx.bvh.find_nearest(c)
        if hit is None:
            break
        inside = (c - hit).dot(nrm) < 0
        if not inside and dist >= clear:
            break
        c = c + d * (clear * 0.5 if not inside else clear)
    return c


def trait_black_hole(m, ctx):
    """A tiny black hole orbiting the head: a black core in a lensed orange halo and a flat glowing disc."""
    S = ctx.head_r
    fit = FIT.get(ctx.name, {})
    side = ctx.cosmic_side or 1
    ox, oy, oz = fit.get("orbit", (1.3, 0.1, 0.95))
    Sc = max(S, 0.45) * 1.1
    c = ctx.head_c + Vector((side * ox * S, oy * S, oz * S))
    c = _clear_point(ctx, c, Vector((side, 0.1, 0.8)), 0.8 * Sc, iters=16)
    view = Vector((0.75, -0.85, 0.5)).normalized()
    face = align(view)
    m.sphere(c, 0.24 * Sc, "Black", segs=18, rings=12)
    # photon ring and the lensed far side of the disc, both facing the viewer
    m.torus(c, 0.255 * Sc, 0.022 * Sc, "NeonWhite", rot=face, segs=28, rsegs=4, cls="neon")
    m.torus(c - view * 0.04 * Sc, 0.34 * Sc, 0.075 * Sc, "NeonOrange", rot=face, scale=(1, 1, 0.35), segs=28,
            rsegs=6, cls="neon")
    m.torus(c - view * 0.06 * Sc, 0.44 * Sc, 0.03 * Sc, "NeonYellow", rot=face, scale=(1, 1, 0.5), segs=28,
            rsegs=4, cls="neon")
    # accretion disc: nearly flat, tipped a little toward the viewer
    disc = Matrix.Rotation(math.radians(side * 10), 3, "Y") @ Matrix.Rotation(math.radians(-16), 3, "X")
    m.torus(c, 0.42 * Sc, 0.08 * Sc, "NeonYellow", rot=disc, scale=(1, 1, 0.22), segs=32, rsegs=6, cls="neon")
    m.torus(c, 0.6 * Sc, 0.11 * Sc, "NeonOrange", rot=disc, scale=(1, 1, 0.16), segs=32, rsegs=6, cls="neon")
    m.torus(c, 0.82 * Sc, 0.12 * Sc, "NeonMagenta", rot=disc, scale=(1, 1, 0.1), segs=32, rsegs=5, cls="glass",
            alpha=0.55)
    m.sphere(c, 0.5 * Sc, "VoidPurple", segs=16, rings=10, cls="glass", alpha=0.2)
    # debris spiralling in
    for k in range(5):
        a = 2.2 * k + 0.6
        rr = (0.98 + 0.08 * k) * Sc
        p = c + disc @ Vector((math.cos(a) * rr, math.sin(a) * rr, 0.0))
        m.ico(p, (0.05 - 0.005 * k) * Sc, "Ash" if k % 2 else "Violet", subdiv=1)


# ==========================================================================
TRAITS = dict(Antennae=trait_antennae, Tusks=trait_tusks, Bolts=trait_bolts, Goggles=trait_goggles,
              Shell=trait_shell, TeslaCoil=trait_tesla_coil, GooTank=trait_goo_tank, MothWings=trait_moth_wings,
              Antlers=trait_antlers, Scythes=trait_scythes, Visor=trait_visor, Armor=trait_armor,
              Storm=trait_storm, Jetpack=trait_jetpack, BlackHole=trait_black_hole, RuneRing=trait_rune_ring)
TRAIT_ORDER = ["Antennae", "Tusks", "Bolts", "Goggles", "Shell", "TeslaCoil", "GooTank", "MothWings", "Antlers",
               "Scythes", "Visor", "Armor", "Storm", "Jetpack", "BlackHole", "RuneRing"]
TRAIT_DESC = dict(
    Antennae="common +12% - two long segmented feelers bent at the elbow, with glowing bulb tips",
    Tusks="common +16% - a pair of curved bone tusks jutting up from the lower jaw, with dark rings",
    Bolts="common +20% - two steel neck bolts with sparking tips and a stapled scar over the head",
    Goggles="uncommon +31% - brass lab goggles with glowing green lenses on a strap round the head",
    Shell="uncommon +33% - a ridged spiral snail shell on the back with a glowing rim",
    TeslaCoil="uncommon +37% - a copper coil on a little tower on the back, glowing ball and electric arcs",
    GooTank="uncommon +42% - a glass tank of glowing green goo strapped on the back, tubes into the body",
    MothWings="rare +46% - two pairs of broad furry moth wings with big glowing eye spots",
    Antlers="rare +52% - big branching bone antlers with glowing tips",
    Scythes="rare +56% - two jointed bone arms on the shoulders holding big dark scythe blades with glowing edges",
    Visor="rare +58% - a sleek dark wraparound visor across the eyes with a glowing neon strip",
    Armor="epic +78% - riveted steel armour plates belted round the body, with a glowing badge",
    Storm="epic +82% - a small dark thundercloud over the head, dropping lightning bolts",
    Jetpack="epic +88% - twin rocket thrusters strapped on the back, with neon flames",
    BlackHole="legendary +115% - a tiny black hole orbiting the head: black core, lensed orange halo, glowing disc",
    RuneRing="legendary +125% - two glowing rune rings floating round the body at different tilts",
)
TRAIT_INFO = dict(  # name: (slot, rarity, suggested income bonus %) - see models_mutants.TRAIT_INFO
    Antennae=("horns", "common", 12), Tusks=("jaw", "common", 16), Bolts=("neck", "common", 20),
    Goggles=("face", "uncommon", 31), Shell=("spine", "uncommon", 33), TeslaCoil=("back_left", "uncommon", 37),
    GooTank=("back_right", "uncommon", 42), MothWings=("wings", "rare", 46), Antlers=("horns", "rare", 52),
    Scythes=("shoulders", "rare", 56), Visor=("face", "rare", 58), Armor=("waist", "epic", 78),
    Storm=("halo", "epic", 82), Jetpack=("wings", "epic", 88), BlackHole=("orbit", "legendary", 115),
    RuneRing=("waist", "legendary", 125),
)
# which body part each trait rides on in the walk animations
TRAIT_RIG = dict(Antennae="head", Tusks="head", Bolts="head", Goggles="head", Visor="head", Antlers="head",
                 Storm="head", BlackHole="head", Shell="body", TeslaCoil="body", GooTank="body",
                 MothWings="wings", Jetpack="body", Scythes="body", Armor="body", RuneRing="body")
# traits that read best from behind in their stand-alone Trait_<Id> icon (view (0.75, 0.9, 0.45), like Tail/Wings)
TRAIT_ICON_BACK = ["Shell", "TeslaCoil", "GooTank", "MothWings", "Jetpack"]
