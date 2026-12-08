"""Draw the constellation VFX recipes onto the per-kit animation frames (preview only).

  python3 _Source/animation/vfx_composite.py <figure_frames_dir> <out_dir>

<figure_frames_dir> comes from `showcase_powers.py -- --fxkits ...`: transparent figure renders f_*.png plus
layout.json (camera + every cell's clips). For each frame this recomputes the rig pose of every cell (same maths
as preview_anim.py), projects anchors through the same orthographic camera, and draws every active layer of the
recipes in Animations/Spec/Powers_VFX.json: additive glow with bloom, opaque particles (leaves, rocks, ink...),
screen flash / darken / shake per cell. Writes c_*.png into <out_dir>.

Effect sizes are in studs in the recipes; the preview squeezes them (comp/sc below) so a 60-stud ring still fits
its cell. The Roblox runtime (PowerVFX.lua) uses the real sizes.
"""
import json
import math
import os
import re
import sys

import cv2
import numpy as np

ROOT = os.environ.get("AK_OUT", os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
DATA = os.path.join(ROOT, "Animations", "Data")
VFX = os.path.join(ROOT, "Animations", "Spec", "Powers_VFX.json")

# ------------------------------------------------------------------------------------------------ rig (from preview_anim)
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "preview_anim.py")).read()
_rig = _src[_src.index("R_COL, L_COL ="): _src.index("STEEL, WOOD, DARK")]
_ns = {}
exec(_rig, _ns)
J, ORDER = _ns["J"], _ns["ORDER"]
GRIP_R, GRIP_L = np.array([1.5, -1.2, 0.0]), np.array([-1.5, -1.2, 0.0])
TIP = {"katana": 3.7, "sword": 3.8, "sword_shield": 3.8, "greatsword": 6.0, "axe": 4.4, "hammer": 4.4, "dagger": 1.6,
       "dual_dagger": 1.6, "spear": 6.6, "staff": 4.7, "scythe": 5.0, "musket": 3.8, "crossbow": 2.4, "pistol": 1.3}


def _rot(axis, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    m = np.eye(4)
    i, j = {"X": (1, 2), "Y": (2, 0), "Z": (0, 1)}[axis]
    m[i, i], m[i, j], m[j, i], m[j, j] = c, -s, s, c
    return m


def _tr(v):
    m = np.eye(4)
    m[:3, 3] = v
    return m


MRB = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], float)   # Roblox -> Blender


def _ease(a, style, direc):
    a = max(0.0, min(1.0, a))
    style = (style or "Linear").capitalize()
    direc = (direc or "Out").capitalize() if style != "Linear" else "In"
    if style == "Constant":
        return 0.0
    if style == "Linear":
        return a
    f = lambda x: x ** 3
    if direc == "In":
        return f(a)
    if direc == "Out":
        return 1 - f(1 - a)
    return f(2 * a) / 2 if a < 0.5 else 1 - f(2 * (1 - a)) / 2


class Clip:
    def __init__(self, folder, name):
        a = json.load(open(os.path.join(DATA, folder, name + ".json")))
        self.name, self.length = name, float(a["length"])
        self.marks = {}
        self.mark_list = []     # every marker in order (marks keeps the first of each name)
        for m in a.get("markers", []):
            self.marks.setdefault(m["name"], float(m["t"]))
            self.mark_list.append((m["name"], float(m["t"])))
        self.tr = {}
        for k in sorted(a["keys"], key=lambda k: k["t"]):
            for j, v in (k.get("pose") or {}).items():
                self.tr.setdefault(j, []).append((k["t"], v.get("r", [0, 0, 0]), v.get("p", [0, 0, 0]), k.get("ease"),
                                                  k.get("dir")))
        self._cache = {}

    def _sample(self, track, t):
        if t <= track[0][0]:
            return track[0][1], track[0][2]
        for (t0, r0, p0, e, d), (t1, r1, p1, _, _) in zip(track, track[1:]):
            if t0 <= t <= t1:
                a = _ease((t - t0) / max(t1 - t0, 1e-6), e, d)
                return [x + (y - x) * a for x, y in zip(r0, r1)], [x + (y - x) * a for x, y in zip(p0, p1)]
        return track[-1][1], track[-1][2]

    def pose(self, t):
        t = round(max(0.0, min(self.length, t)), 4)
        if t in self._cache:
            return self._cache[t]
        W = {}
        for j in ORDER:
            parent, piv = J[j][0], np.array(J[j][1], float)
            Wp = W[parent] if parent else np.eye(4)
            r, p = self._sample(self.tr[j], t) if j in self.tr else ([0, 0, 0], [0, 0, 0])
            T = _tr(p) @ _rot("X", r[0]) @ _rot("Y", r[1]) @ _rot("Z", r[2])
            W[j] = Wp @ _tr(piv) @ T @ _tr(-piv)
        self._cache[t] = W
        return W


# ------------------------------------------------------------------------------------------------ preview scaling
def comp(d):        # distances / radii in studs -> preview units (figure is ~5.5 units tall)
    return 3.9 * (1 - math.exp(-max(d, 0) / 16.0)) + 0.25


def sc(s):          # sizes / widths
    return min(0.42 * s, 1.8)


def comp_h(h):
    return 7.0 * (1 - math.exp(-h / 22.0))


def eo(u):
    u = max(0.0, min(1.0, u))
    return 1 - (1 - u) ** 3


def env_io(a, d, i=0.08, o=0.3):
    if a < 0 or a > d:
        return 0.0
    e = min(1.0, a / i) if i > 0 else 1.0
    if a > d - o:
        e *= max(0.0, (d - a) / o)
    return e


def C(rgb):
    return np.array(rgb, np.float32) / 255.0


WHITE = np.array([1, 1, 1], np.float32)


def mixc(a, b, t):
    return a + (b - a) * t


# ------------------------------------------------------------------------------------------------ canvas
class Canvas:
    """One cell: additive light under/over the figure, premultiplied RGBA solids under/over, screen effects."""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.under = np.zeros((h, w, 3), np.float32)
        self.over = np.zeros((h, w, 3), np.float32)
        self.sol_u = np.zeros((h, w, 4), np.float32)
        self.sol_o = np.zeros((h, w, 4), np.float32)
        self.flash = np.zeros(3, np.float32)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        self.radial = np.exp(-(((xx - w * 0.5) / (w * 0.42)) ** 2 + ((yy - h * 0.62) / (h * 0.42)) ** 2))[..., None]
        self.darken = 0.0
        self.shake = [0.0, 0.0]

    # --- low level: draw a shape into a bbox-sized mask, then blend it into a buffer
    def _mask(self, pts_list, pad, draw):
        allp = np.concatenate([np.asarray(p, np.float32).reshape(-1, 2) for p in pts_list])
        x0 = int(max(0, math.floor(allp[:, 0].min() - pad - 1)))
        y0 = int(max(0, math.floor(allp[:, 1].min() - pad - 1)))
        x1 = int(min(self.w, math.ceil(allp[:, 0].max() + pad + 2)))
        y1 = int(min(self.h, math.ceil(allp[:, 1].max() + pad + 2)))
        if x1 <= x0 or y1 <= y0:
            return None
        m = np.zeros((y1 - y0, x1 - x0), np.uint8)
        off = np.array([x0, y0], np.float32)
        draw(m, [((np.asarray(p, np.float32).reshape(-1, 2) - off) * 16).astype(np.int32) for p in pts_list])
        return m, x0, y0, x1, y1

    def _blend(self, res, target, col, a):
        if res is None or a <= 0.003:
            return
        m, x0, y0, x1, y1 = res
        mf = m.astype(np.float32)[..., None] * (a / 255.0)
        if target in ("over", "under"):
            buf = self.over if target == "over" else self.under
            buf[y0:y1, x0:x1] += mf * col
        else:
            buf = self.sol_o if target == "sol_o" else self.sol_u
            mf = np.minimum(mf, 1.0)
            reg = buf[y0:y1, x0:x1]
            reg *= (1 - mf)
            reg[..., :3] += mf[..., 0:1] * col
            reg[..., 3:4] += mf

    def poly(self, pts, col, a, target="over"):
        if len(pts) < 3:
            return
        self._blend(self._mask([pts], 1, lambda m, P: cv2.fillPoly(m, P, 255, cv2.LINE_AA, 4)), target, col, a)

    def polys(self, plist, col, a, target="over"):
        """Union of several polygons, blended once (afterimages, ghosts: no double-bright overlaps)."""
        plist = [p for p in plist if len(p) >= 3]
        if plist:
            self._blend(self._mask(plist, 1, lambda m, P: cv2.fillPoly(m, P, 255, cv2.LINE_AA, 4)), target, col, a)

    def line(self, pts, col, a, th=2.0, target="over", closed=False):
        if len(pts) < 2:
            return
        th = max(1, int(round(th)))
        self._blend(self._mask([pts], th, lambda m, P: cv2.polylines(m, P, closed, 255, th, cv2.LINE_AA, 4)),
                    target, col, a)

    def circle(self, c, r, col, a, target="over", th=-1):
        if r < 0.4:
            r = 0.4
        c = np.asarray(c, np.float32)
        box = np.array([[c[0] - r, c[1] - r], [c[0] + r, c[1] + r]])
        th = th if th < 0 else max(1, int(round(th)))
        self._blend(self._mask([box], abs(th) + 1,
                               lambda m, P: cv2.circle(m, tuple(((P[0][0] + P[0][1]) // 2).tolist()),
                                                       int(r * 16), 255, th, cv2.LINE_AA, 4)), target, col, a)

    def ellipse(self, c, ax, ay, ang, col, a, target="over", th=-1):
        c = np.asarray(c, np.float32)
        R = max(ax, ay)
        box = np.array([[c[0] - R, c[1] - R], [c[0] + R, c[1] + R]])
        th = th if th < 0 else max(1, int(round(th)))
        self._blend(self._mask([box], abs(th) + 1,
                               lambda m, P: cv2.ellipse(m, tuple(((P[0][0] + P[0][1]) // 2).tolist()),
                                                        (max(1, int(ax * 16)), max(1, int(ay * 16))), ang, 0, 360, 255,
                                                        th, cv2.LINE_AA, 4)), target, col, a)

    def strip(self, pts, widths, col, a, target="over"):
        """Tapered ribbon through screen points with per-point widths (px)."""
        pts = np.asarray(pts, np.float32)
        if len(pts) < 2:
            return
        d = np.gradient(pts, axis=0)
        n = np.stack([-d[:, 1], d[:, 0]], 1)
        n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-5)
        w = np.asarray(widths, np.float32)[:, None] / 2
        self.poly(np.concatenate([pts + n * w, (pts - n * w)[::-1]]), col, a, target)


# ------------------------------------------------------------------------------------------------ particles
SOLID = {"leaf", "rock", "dust", "smoke", "ink", "card"}


def particle(cv, motif, p, s, ang, col, a, inv=False, layer="over"):
    """One motif particle at screen point p, size s px."""
    x, y = float(p[0]), float(p[1])
    ca, sa = math.cos(ang), math.sin(ang)
    R = lambda pts: np.array([[x + px * ca - py * sa, y + px * sa + py * ca] for px, py in pts], np.float32)
    tgt_solid = "sol_o" if layer == "over" else "sol_u"
    if motif == "leaf":
        cv.ellipse((x, y), s * 0.62, s * 0.3, math.degrees(ang), col, a * 0.95, tgt_solid)
        cv.line(R([(-s * 0.6, 0), (s * 0.6, 0)]), col * 0.55, a * 0.8, 1, tgt_solid)
    elif motif == "petal":
        cv.ellipse((x, y), s * 0.45, s * 0.26, math.degrees(ang), mixc(col, WHITE, 0.3), a * 0.9)
    elif motif == "feather":
        cv.ellipse((x, y), s * 0.8, s * 0.2, math.degrees(ang), col, a * 0.9)
        cv.line(R([(-s * 0.9, 0), (s * 0.8, 0)]), WHITE, a * 0.7, 1)
    elif motif == "coin":
        cv.circle((x, y), s * 0.36, C((255, 196, 64)), a, tgt_solid)
        cv.circle((x - s * 0.1, y - s * 0.1), s * 0.12, WHITE, a * 1.2)
    elif motif == "note":
        cv.circle((x, y), s * 0.24, col, a * 1.1)
        cv.line(np.array([[x + s * 0.2, y], [x + s * 0.2, y - s * 0.9], [x + s * 0.5, y - s * 0.65]]), col, a, 1.5)
    elif motif == "snow":
        for k in range(3):
            t = ang + k * math.pi / 3
            cv.line(np.array([[x - math.cos(t) * s * 0.5, y - math.sin(t) * s * 0.5],
                              [x + math.cos(t) * s * 0.5, y + math.sin(t) * s * 0.5]]), mixc(col, WHITE, 0.5), a, 1)
    elif motif == "shard":
        cv.poly(R([(s * 0.7, 0), (-s * 0.4, s * 0.22), (-s * 0.4, -s * 0.22)]), mixc(col, WHITE, 0.35), a)
    elif motif in ("ember", "drop"):
        cv.circle((x, y), s * 0.26, col, a * 1.2)
        cv.circle((x, y), s * 0.12, WHITE, a * 0.8)
    elif motif == "spark":
        cv.line(R([(-s * 0.7, 0), (s * 0.7, 0)]), mixc(col, WHITE, 0.4), a * 1.2, 1.5)
    elif motif == "star":
        pts = []
        for k in range(8):
            r = s * (0.55 if k % 2 == 0 else 0.16)
            t = ang + k * math.pi / 4
            pts.append((r * math.cos(t), r * math.sin(t)))
        cv.poly(R([(px - 0, py) for px, py in [(p_[0], p_[1]) for p_ in pts]]) - np.array([x, y]) * 0 if False else
                np.array([[x + px, y + py] for px, py in pts], np.float32), mixc(col, WHITE, 0.45), a * 1.2)
    elif motif == "glyph":
        cv.line(R([(-s * 0.4, -s * 0.4), (s * 0.4, -s * 0.4), (0, s * 0.45), (-s * 0.4, -s * 0.4)]), col, a * 1.1, 1.5)
    elif motif == "bolt":
        cv.line(R([(-s * 0.6, -s * 0.3), (0, s * 0.1), (-s * 0.1, -s * 0.1), (s * 0.6, s * 0.3)]),
                mixc(col, WHITE, 0.5), a * 1.2, 1.5)
    elif motif == "bubble":
        cv.circle((x, y), s * 0.4, mixc(col, WHITE, 0.4), a, "over", th=1)
    elif motif == "ink":
        cv.ellipse((x, y), s * 0.45, s * 0.32, math.degrees(ang), C((16, 14, 22)), a * 0.9, tgt_solid)
    elif motif == "card":
        cv.poly(R([(-s * 0.3, -s * 0.42), (s * 0.3, -s * 0.42), (s * 0.3, s * 0.42), (-s * 0.3, s * 0.42)]),
                C((240, 236, 226)), a * 0.95, tgt_solid)
        cv.line(R([(-s * 0.3, -s * 0.42), (s * 0.3, -s * 0.42), (s * 0.3, s * 0.42), (-s * 0.3, s * 0.42)]), col,
                a, 1, tgt_solid, closed=True)
    elif motif == "rock":
        pts = [(s * 0.4 * math.cos(ang + k * 1.26) * (0.8 + 0.2 * (k % 2)), s * 0.4 * math.sin(ang + k * 1.26))
               for k in range(5)]
        rc = C((16, 14, 22)) if inv else mixc(C((96, 84, 74)), col, 0.15)
        cv.poly(np.array([[x + px, y + py] for px, py in pts], np.float32), rc, a, tgt_solid)
    elif motif == "dust":
        cv.circle((x, y), s * 0.6, C((150, 128, 100)) if not inv else C((20, 18, 26)), a * 0.35, tgt_solid)
    elif motif == "smoke":
        cv.circle((x, y), s * 0.75, C((20, 18, 26)) if inv else mixc(C((130, 130, 140)), col, 0.2), a * 0.32, tgt_solid)
    else:
        cv.circle((x, y), s * 0.3, col, a)


# ------------------------------------------------------------------------------------------------ scene
class Scene:
    def __init__(self, layout, rec_kit):
        self.L = layout
        self.cam = np.array(layout["cam_matrix"], float)
        self.icam = np.linalg.inv(self.cam)
        self.W, self.H = layout["res"]
        self.S = max(self.W, self.H) / layout["ortho_scale"] if layout["sensor_fit"] == "AUTO" else \
            self.H / layout["ortho_scale"]
        self.FIG = _rot("Z", layout["fig_rot_deg"]) @ MRB
        self.fwd = (self.FIG @ np.array([0, 0, -1, 0.0]))[:3]
        self.right = (self.FIG @ np.array([1, 0, 0, 0.0]))[:3]
        self.up = np.array([0, 0, 1.0])
        self.weapon = layout["weapon"]
        self.rec = rec_kit
        self.by_clip = {}
        for key, a in rec_kit["abilities"].items():
            a["grade"] = rec_kit["grade"]
            if "hits" in a:
                for i, cl in enumerate(a["clips"]):
                    self.by_clip[cl] = (a, a["hits"][i % len(a["hits"])])
            else:
                self.by_clip[a["clip"]] = (a, a["layers"])
        self.clips = {}
        for c in layout["cells"]:
            for n in c["clips"]:
                if n not in self.clips:
                    self.clips[n] = Clip(layout["folder"], n)

    def proj(self, P):
        P = np.atleast_2d(np.asarray(P, float))
        h = np.c_[P, np.ones(len(P))] @ self.icam.T
        return np.stack([self.W / 2 + h[:, 0] * self.S, self.H / 2 - h[:, 1] * self.S], 1)

    def world(self, W, joint, v, off):
        return (self.FIG @ (W[joint] @ np.r_[v, 1.0]))[:3] + off


class CellCtx:
    """Pose/anchor lookup for one cell at cell-time tau (seconds since the cell's sequence started)."""

    def __init__(self, sc_, cell):
        self.sc, self.cell = sc_, cell
        self.off = np.array(cell["off"], float)
        self.ground = self.off[2] - 3.02
        self.seq = [sc_.clips[n] for n in cell["clips"]]
        self.starts = np.cumsum([0] + [c.length for c in self.seq])[:-1]
        self.total = sum(c.length for c in self.seq)
        P = sc_.L["period"]
        self.k = max(1, int(P // (self.total + sc_.L["pause"])))
        self.sub = P / self.k
        x0, x1 = self.off[0] - sc_.L["cw"] / 2, self.off[0] + sc_.L["cw"] / 2
        z0, z1 = self.off[2] - 4.6, self.off[2] + sc_.L["ch"] - 4.6
        pts = sc_.proj([[x0, 0, z0], [x1, 0, z0], [x0, 0, z1], [x1, 0, z1]])
        self.rx0, self.ry0 = int(max(0, pts[:, 0].min())), int(max(0, pts[:, 1].min()))
        self.rx1, self.ry1 = int(min(sc_.W, pts[:, 0].max())), int(min(sc_.H, pts[:, 1].max()))

    def clip_at(self, tau):
        for c, s in zip(self.seq, self.starts):
            if tau <= s + c.length:
                return c, max(0.0, tau - s)
        return self.seq[-1], self.seq[-1].length

    def pose(self, tau):
        c, lt = self.clip_at(tau)
        return c.pose(lt)

    def anchor(self, name, tau, dist=None):
        sc_ = self.sc
        W = self.pose(tau)
        w = lambda j, v: sc_.world(W, j, np.asarray(v, float), self.off)
        if name == "hand_r":
            return w("RightHand", GRIP_R)
        if name == "hand_l":
            return w("LeftHand", GRIP_L)
        if name == "hands":
            return (w("RightHand", GRIP_R) + w("LeftHand", GRIP_L)) / 2
        if name == "tip":
            L = TIP.get(sc_.weapon)
            return w("RightHand", GRIP_R + np.array([0, 0, -L])) if L else w("RightHand", GRIP_R)
        if name == "head":
            return w("Head", (0, 1.6, 0))
        root = w("LowerTorso", (0, 0, 0))
        if name == "root":
            return root
        feet = np.array([root[0], root[1], self.ground])
        if name == "feet":
            return feet
        if name == "front":
            return feet + sc_.fwd * comp(dist if dist is not None else 6)
        return root

    def to_px(self, P):
        p = self.sc.proj(P)
        p[:, 0] -= self.rx0
        p[:, 1] -= self.ry0
        return p

    def boxes(self, W, off, scale=1.0, base=None):
        """Screen polygons (convex hulls) of every body box -- for afterimages and ghosts."""
        out = []
        for j in ORDER:
            _, _, c, s, _ = J[j]
            hx, hy, hz = [x / 2 for x in s]
            cs = np.array([[c[0] + sx * hx, c[1] + sy * hy, c[2] + sz * hz, 1.0]
                           for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)])
            if W is None:
                pw = (self.sc.FIG @ (cs * [scale, scale, scale, 1]).T).T[:, :3] + base
            else:
                pw = (self.sc.FIG @ (W[j] @ cs.T)).T[:, :3] + off
            px = self.to_px(pw).astype(np.float32)
            out.append(cv2.convexHull(px).reshape(-1, 2))
        return out


# ------------------------------------------------------------------------------------------------ effects
def circle_pts(c, r, n=48, a0=0.0, a1=2 * math.pi, u=None, v=None):
    u = np.array([1.0, 0, 0]) if u is None else u
    v = np.array([0, 1.0, 0]) if v is None else v
    t = np.linspace(a0, a1, n)
    return c + r * (np.cos(t)[:, None] * u + np.sin(t)[:, None] * v)


class FX:
    def __init__(self, cv, ctx, rec, lay, idx, fire, now):
        self.cv, self.ctx, self.rec, self.l = cv, ctx, rec, lay
        self.a = now - fire                         # age
        self.fire, self.now = fire, now
        self.d = float(lay.get("dur", 0.4))
        self.u = self.a / self.d if self.d > 0 else 1.0
        self.rng = np.random.default_rng((rec["seed"] * 131 + idx * 7919) & 0xFFFFFFFF)
        pal = rec["palette"]
        self.pal = {k: C(v) for k, v in pal.items()}
        ck = lay.get("color", "main")
        self.inv = bool(rec.get("inverted")) or ck == "dark"
        self.col = self.pal.get(ck if ck != "dark" else "main", self.pal["main"])
        self.outer = rec.get("grade") == "Outer God"
        self.rimc = self.pal["rim"] if self.outer else mixc(self.pal["rim"], self.pal["accent"], 0.0)
        self.cols = [self.pal["main"], self.pal["second"], self.pal["accent"]]
        self.motif = lay.get("motif") or rec.get("motif") or "spark"
        self.motif2 = rec.get("motif2") or "spark"
        self.S = ctx.sc.S
        sc_ = ctx.sc
        self.fwd, self.right, self.up = sc_.fwd, sc_.right, sc_.up

    def P(self, pts):
        return self.ctx.to_px(np.atleast_2d(pts))

    def anc(self, at_fire=True):
        l = self.l
        return self.ctx.anchor(l.get("anchor", "root"), self.fire if at_fire else self.now, l.get("dist"))

    def fill(self, pts, a, target="over", col=None):
        """Main-colour shape: glowing fill, or (inverted) a black shape with a hairline bright rim."""
        col = self.col if col is None else col
        if self.inv:
            self.dark(pts, min(1.0, a * 1.2), target)
        else:
            self.cv.poly(pts, col, a, target)

    def dark(self, pts, a, target="over", alpha=0.88):
        """Inverted style: an ink-black shape with a glowing rim (hairline white for the Outer God)."""
        self.cv.poly(pts, C((6, 5, 10)), a * alpha, "sol_o" if target == "over" else "sol_u")
        if self.outer:
            self.cv.line(pts, self.pal["rim"], a * 1.1, 1, target, closed=True)
        else:
            self.cv.poly(pts, self.pal["main"], 0.12 * a, target)
            self.cv.line(pts, self.rimc, a * 1.25, 2, target, closed=True)

    def spray(self, p0, n, spread, ttl_u, size_px, gravity=0.0, layer="over", motifs=None, up_bias=0.35):
        motifs = motifs or [self.motif, self.motif, self.motif2]
        rng = np.random.default_rng(self.rng.integers(1 << 30))
        for i in range(n):
            d = rng.normal(size=3)
            d[2] = abs(d[2]) * up_bias + d[2] * (1 - up_bias)
            d /= np.linalg.norm(d) + 1e-6
            k = rng.uniform(0.5, 1.0)
            u = min(1.0, ttl_u * rng.uniform(0.85, 1.15))
            pos = p0 + d * spread * k * eo(u)
            pos[2] -= gravity * u * u
            m = motifs[i % len(motifs)]
            col = self.cols[(i + 1) % 3]
            if self.inv and m not in ("star", "spark"):
                m = "smoke" if i % 2 else "star"
            a = (1 - u) ** 0.8
            if a <= 0.02:
                continue
            ang = rng.uniform(0, 6.28) + u * rng.uniform(-4, 4)
            particle(self.cv, m, self.P(pos)[0], size_px * (1 - 0.45 * u), ang, col, a, self.inv, layer)

    # --- each fx -----------------------------------------------------------------------------
    def charge(self):
        u, a = self.u, self.a
        c = self.anc(False)
        pc = self.P(c)[0]
        r = (sc(self.l.get("size", 1.5)) * 0.42 * (0.35 + 0.65 * eo(u)) + 0.12) * self.S
        r *= 1 + 0.08 * math.sin(a * 40)
        if self.inv:
            self.cv.circle(pc, r, C((6, 5, 10)), 0.95, "sol_o")
            self.cv.circle(pc, r, self.pal["rim"], 1.0, "over", th=1)
        else:
            self.cv.circle(pc, r, self.col, 1.1)
            self.cv.circle(pc, r * 0.5, WHITE, 0.9)
        R0 = (sc(self.l.get("size", 1.5)) * 1.6 + 0.9)
        for i in range(12):
            ph = (i * 0.37) % 1
            v = (a / 0.38 + ph) % 1
            th, el = i * 2.4, (i % 5 - 2) * 0.45
            d = np.array([math.cos(th) * math.cos(el), math.sin(th) * math.cos(el), math.sin(el)])
            p_out = c + d * R0 * (1 - v)
            p_in = c + d * R0 * max(0.0, 1 - v - 0.18)
            col = self.cols[i % 3] if not self.inv else self.pal["rim"]
            self.cv.line(self.P([p_out, p_in]), mixc(col, WHITE, 0.3), (0.4 + 0.6 * v) * min(1, u * 3 + 0.3), 2)

    def burst(self, p0=None, d=None, a=None, size=None, count=None):
        a = self.a if a is None else a
        d = self.d if d is None else d
        u = a / d
        if u > 1:
            return
        p0 = self.anc() if p0 is None else p0
        size = sc(self.l.get("size", 1.5) if size is None else size)
        pc = self.P(p0)[0]
        rr = min(1.35, 0.3 + size * (0.25 + 0.9 * eo(u))) * self.S
        if u < 0.55:
            k = 1 - u / 0.55
            if self.inv:
                self.cv.circle(pc, rr, C((6, 5, 10)), 0.9 * k, "sol_o")
                self.cv.circle(pc, rr, self.pal["rim"], k, "over", th=1)
            else:
                self.cv.circle(pc, rr, self.col, 0.95 * k)
                self.cv.circle(pc, rr * 0.5, WHITE, 0.8 * k)
        self.cv.circle(pc, rr * 1.35, mixc(self.col, WHITE, 0.4), 0.9 * (1 - u) ** 2, "over", th=2)
        n = int(min(count if count is not None else self.l.get("count", 10), 26))
        self.spray(p0, n, 0.8 + size * 1.7, u, 9 + 6 * size,
                   gravity=1.2 if self.motif in SOLID else 0.3)

    def projectile(self):
        l = self.l
        p0 = self.anc()
        D = comp(l.get("range", 30))
        tau = max(0.18, min(0.6, l.get("range", 30) / max(l.get("speed", 80), 1)))
        size = sc(l.get("size", 1.5))
        end = p0 + self.fwd * D
        if l.get("lob"):
            end[2] = self.ctx.ground + 0.3

        def pos(t):
            s = max(0.0, min(1.0, t / tau))
            p = p0 + (end - p0) * s
            if l.get("lob"):
                p = p.copy()
                p[2] += 2.4 * 4 * s * (1 - s)
            return p

        a = self.a
        if a <= tau:
            trail = np.array([pos(a - k * 0.022) for k in range(9)])
            tp = self.P(trail)
            widths = np.linspace(size * 0.8 * self.S, 0.5, len(tp))
            if self.inv:
                self.cv.strip(tp, widths, C((6, 5, 10)), 0.9, "sol_o")
            else:
                self.cv.strip(tp, widths, self.col, 0.75)
            pc = tp[0]
            r = (size * 0.42 + 0.1) * self.S
            if self.inv:
                self.cv.circle(pc, r, C((6, 5, 10)), 1, "sol_o")
                self.cv.circle(pc, r, self.pal["rim"], 1.0, "over", th=1)
            else:
                self.cv.circle(pc, r, self.col, 1.3)
                self.cv.circle(pc, r * 0.5, WHITE, 1.0)
            rng = np.random.default_rng(int(a * 1000) + 7)
            for k in range(5):
                q = pos(a - rng.uniform(0.02, 0.12)) + rng.normal(size=3) * 0.15
                particle(self.cv, self.motif if k % 2 == 0 else self.motif2, self.P(q)[0], 6 + 4 * size,
                         rng.uniform(0, 6.3), self.cols[k % 3], 0.8, self.inv)
        elif l.get("impact", True):
            self.burst(p0=pos(tau), d=0.38, a=a - tau, size=l.get("size", 1.5) * 1.3, count=12)

    def beam(self):
        l = self.l
        p0 = self.anc()
        Lb = comp(l.get("length", 30)) + 0.8
        w = (sc(l.get("width", 2)) * 0.55 + 0.15) * self.S
        e = min(1.0, self.a / 0.07)
        k = 1.0 if self.u < 0.7 else max(0.0, (1 - self.u) / 0.3)
        p1 = p0 + self.fwd * Lb * e
        n = 12
        pts = self.P(np.linspace(p0, p1, n))
        flick = 1 + 0.12 * math.sin(self.a * 55)
        prof = np.r_[np.linspace(0.55, 1, 3), np.ones(n - 4), [0.85]]
        if self.inv:
            self.cv.strip(pts, prof * w * k * flick, C((6, 5, 10)), 0.95, "sol_o")
            self.cv.line(pts, self.rimc, k * 1.2, 1 if self.outer else 2)
        else:
            self.cv.strip(pts, prof * w * k * flick, self.col, 1.0)
            self.cv.strip(pts, prof * w * 0.55 * k, mixc(self.col, WHITE, 0.5), 0.9)
            self.cv.strip(pts, prof * w * 0.22 * k, WHITE, 1.0)
        self.cv.circle(pts[0], w * 0.9 * k, self.col, 0.8)
        if l.get("impact") and e >= 1:
            self.cv.circle(pts[-1], w * 1.4 * k * flick, mixc(self.col, WHITE, 0.3), 0.9)
            rng = np.random.default_rng(int(self.a * 60))
            for i in range(6):
                d = -self.fwd * rng.uniform(0.2, 1.0) + rng.normal(size=3) * 0.6
                particle(self.cv, "spark", self.P(p1 + d * 0.9)[0], 7, rng.uniform(0, 6.3), self.cols[i % 3], k)

    def cone(self):
        l = self.l
        p0 = self.anc()
        A = math.radians(l.get("angle", 50))
        Lc = comp(l.get("length", 20)) * eo(min(1.0, self.u * 1.6))
        k = (1 - self.u) ** 0.8
        ths = np.linspace(-A / 2, A / 2, 12)
        dirs = [self.fwd * math.cos(t) + self.right * math.sin(t) for t in ths]
        arc = [p0 + d * Lc for d in dirs]
        pts = self.P([p0] + arc)
        self.fill(pts, 0.45 * k)
        self.cv.line(self.P(arc), mixc(self.col, WHITE, 0.5), k, 2)
        rng = np.random.default_rng(self.l.get("seed", 3) + 11)
        for i in range(18):
            t = rng.uniform(-A / 2, A / 2)
            f = rng.uniform(0.3, 1.0)
            q = p0 + (self.fwd * math.cos(t) + self.right * math.sin(t)) * Lc * f + self.up * rng.normal() * 0.3
            particle(self.cv, self.motif if i % 2 else self.motif2, self.P(q)[0], 8, rng.uniform(0, 6.3),
                     self.cols[i % 3], k, self.inv)

    def slash(self):
        l = self.l
        c = self.anc() + self.up * 0.3
        R = comp(l.get("radius", 8))
        if self.ctx.sc.weapon in TIP:
            tip = self.ctx.anchor("tip", self.fire)
            R = max(R, min(4.6, np.linalg.norm((tip - c)[:2]) * 0.95))
        else:
            R = max(R, 2.2)
        R = min(R, 4.6)
        t_deg = l.get("tilt", 0)
        t_deg = math.copysign(max(abs(t_deg), 40), t_deg if t_deg else 1)   # preview camera is low: open flat arcs up
        tilt = math.radians(t_deg)
        rp = self.right * math.cos(tilt) + self.up * math.sin(tilt)
        arc = math.radians(l.get("arc", 160))
        spin = l.get("spin", 1)
        t0, t1 = (-arc / 2, arc / 2) if spin > 0 else (arc / 2, -arc / 2)
        hp = eo(min(1.0, self.u / 0.45))
        tp = max(0.0, (self.u - 0.2) / 0.8) ** 0.8
        head, tail = t0 + (t1 - t0) * hp, t0 + (t1 - t0) * tp
        if abs(head - tail) < 1e-3:
            return
        ths = np.linspace(tail, head, 30)
        dirs = np.cos(ths)[:, None] * self.fwd + np.sin(ths)[:, None] * rp
        wmax = sc(l.get("width", 1)) * 0.9 + 0.25
        f = np.linspace(0, 1, len(ths))
        wv = wmax * np.sin(np.pi * np.clip(f * 0.85 + 0.15, 0, 1)) ** 0.7 * (0.35 + 0.65 * f)
        outer = c + dirs * R
        inner = c + dirs * (R - wv)[:, None]
        k = 1.0 if self.u < 0.5 else max(0.0, (1 - self.u) / 0.5) ** 0.7
        po, pi_ = self.P(outer), self.P(inner)
        self.fill(np.concatenate([po, pi_[::-1]]), 1.0 * k)
        if not self.inv:
            core = c + dirs * (R - wv * 0.3)[:, None]
            self.cv.poly(np.concatenate([po, self.P(core)[::-1]]), WHITE, 0.9 * k)
        if l.get("particles"):
            rng = np.random.default_rng(int(self.fire * 1000) + 5)
            for i in range(10):
                t = rng.uniform(min(tail, head), max(tail, head))
                dd = math.cos(t) * self.fwd + math.sin(t) * rp
                q = c + dd * (R + rng.uniform(0, 0.8) * self.u * 2) + self.up * (-0.6 * self.u ** 2)
                particle(self.cv, self.motif if i % 3 else self.motif2, self.P(q)[0], 9, rng.uniform(0, 6.3) + self.u * 3,
                         self.cols[(i + 1) % 3], k, self.inv)

    def ring(self):
        l = self.l
        n = int(l.get("count", 1))
        base = self.anc()
        for j in range(n):
            a = self.a - j * 0.09
            if a < 0:
                continue
            uk = a / self.d
            if uk > 1:
                continue
            col = self.cols[j % 2] if not self.inv else self.pal["rim"]
            if l.get("air"):
                c = base + self.fwd * (0.5 + 2.6 * eo(uk))
                r = 0.4 + comp(l.get("radius", 10)) * 0.42 * eo(uk)
                pts = circle_pts(c, r, 40, u=self.right, v=self.up)
                tgt = "over"
            else:
                c = base.copy()
                c[2] = self.ctx.ground + 0.03
                r = comp(l.get("radius", 10)) * (0.12 + 0.88 * eo(uk))
                pts = circle_pts(c, r, 56)
                tgt = "under"
            th = max(1.5, (sc(l.get("width", 1.5)) * 0.45 + 0.12) * self.S * (1 - uk))
            self.cv.line(self.P(pts), mixc(col, WHITE, 0.2), (1 - uk) ** 1.2 * 1.2, th, tgt, closed=True)
            if j == 0 and not l.get("air") and uk < 0.5 and not self.inv:
                self.cv.poly(self.P(pts), col, 0.18 * (1 - uk * 2), "under")

    def pillar(self):
        l = self.l
        b = self.anc()
        b = np.array([b[0], b[1], self.ctx.ground])
        rp = max(0.3, min(0.95, sc(l.get("radius", 3)) * 0.36))
        H = comp_h(l.get("height", 30)) + (2.5 if l.get("sky") else 0)
        if l.get("sky"):
            top = H
            bot = H - H * eo(min(1.0, self.u / 0.18))
        else:
            bot, top = 0.0, H * eo(min(1.0, self.u / 0.2))
        k = 1.0 if self.u < 0.6 else max(0.0, (1 - self.u) / 0.4)
        pb, pt = self.P([b + self.up * bot, b + self.up * top])
        w = rp * self.S * (0.6 + 0.4 * k)
        quad = lambda ww: np.array([[pb[0] - ww, pb[1]], [pb[0] + ww, pb[1]], [pt[0] + ww * 0.8, pt[1]],
                                    [pt[0] - ww * 0.8, pt[1]]])
        if self.inv:
            self.dark(quad(w * 0.8), k, alpha=0.72)
        else:
            self.cv.poly(quad(w), self.col, 0.6 * k)
            self.cv.poly(quad(w * 0.3), WHITE, 0.7 * k)
        gp = self.P(b)[0]
        if self.inv:
            self.cv.ellipse(gp, w * 2.2, w * 0.7, 0, C((6, 5, 10)), 0.8 * k, "sol_u")
            self.cv.ellipse(gp, w * 2.2, w * 0.7, 0, self.rimc, k, "under", th=1)
        else:
            self.cv.ellipse(gp, w * 2.2, w * 0.7, 0, self.col, 0.45 * k, "under")
        rng = np.random.default_rng(int(self.fire * 977))
        for i in range(8):
            z = (rng.uniform(0, 1) + self.u * 1.5) % 1
            q = b + self.up * (bot + (top - bot) * z) + self.right * rng.normal() * rp * 0.6
            particle(self.cv, self.motif2 if not self.inv else "star", self.P(q)[0], 7, rng.uniform(0, 6), self.cols[i % 3],
                     k * (1 - z))

    def zone(self):
        l = self.l
        c = self.anc()
        c = np.array([c[0], c[1], self.ctx.ground + 0.02])
        R = min(comp(l.get("radius", 20)), 4.4) * eo(min(1.0, self.a / 0.15))
        e = env_io(self.a, self.d, 0.1, self.d * 0.25)
        pts = self.P(circle_pts(c, max(R, 0.05), 64))
        dark = self.inv or l.get("color") == "dark"
        if dark:
            self.cv.poly(pts, C((6, 5, 10)), 0.75 * e, "sol_u")
        else:
            self.cv.poly(pts, self.col, 0.2 * e, "under")
        self.cv.line(pts, mixc(self.col, WHITE, 0.25) if not dark else self.pal["rim"], 1.1 * e, 2, "under", closed=True)
        self.cv.line(self.P(circle_pts(c, max(R * 0.7, 0.05), 48)), self.col, 0.5 * e, 1, "under", closed=True)
        if l.get("runes"):
            for i in range(6):
                t = i * math.pi / 3 + self.a * 1.1
                q = c + R * 0.85 * np.array([math.cos(t), math.sin(t), 0])
                particle(self.cv, "glyph", self.P(q)[0], 9, t, self.cols[i % 3], e, False, "under")
        if l.get("dome"):
            cc = self.P(c)[0]
            rr = R * self.S
            if dark:
                self.cv.ellipse((cc[0], cc[1]), rr, rr, 0, C((6, 5, 10)), 0.82 * e, "sol_o")
                self.cv.ellipse((cc[0], cc[1]), rr, rr, 0, self.pal["rim"], 1.0 * e, "over", th=1)
                rng = np.random.default_rng(5)
                for i in range(14):
                    q = cc + rng.uniform(-0.75, 0.75, 2) * rr
                    tw = 0.5 + 0.5 * math.sin(self.a * 6 + i)
                    particle(self.cv, "star", q, 5, 0.3 * i, self.pal["accent"], 0.7 * e * tw)
            else:
                self.cv.ellipse((cc[0], cc[1]), rr, rr, 0, self.col, 0.12 * e)
                self.cv.ellipse((cc[0], cc[1]), rr, rr, 0, mixc(self.col, WHITE, 0.3), 0.8 * e, "over", th=2)

    def shield(self):
        c = self.anc(False)
        R = max(1.4, min(2.6, comp(self.l.get("radius", 4)) * 0.85)) * self.S
        e = env_io(self.a, self.d, 0.06, 0.12)
        pc = self.P(c)[0]
        self.cv.circle(pc, R, self.col, 0.16 * e)
        self.cv.circle(pc, R, mixc(self.col, WHITE, 0.4), 1.0 * e, "over", th=2)
        self.cv.circle(pc, R * (0.75 + 0.25 * ((self.a * 3) % 1)), self.col, 0.4 * e, "over", th=1)

    def aura(self):
        e = env_io(self.a, self.d, 0.15, 0.4)
        if e <= 0:
            return
        W = self.ctx.pose(self.now)
        sc_ = self.ctx.sc
        js = ["UpperTorso", "LowerTorso", "Head", "RightUpperArm", "LeftUpperArm", "RightLowerLeg", "LeftLowerLeg",
              "RightLowerArm", "LeftLowerArm"]
        cen = [sc_.world(W, j, np.array(J[j][2], float), self.ctx.off) for j in js]
        tor = self.P(cen[0])[0]
        sz = self.l.get("size", 1.2)
        if self.inv:
            self.cv.ellipse(tor, 1.7 * self.S, 2.6 * self.S, 0, C((6, 5, 10)), 0.3 * e, "sol_u")
        else:
            self.cv.ellipse(tor, 1.5 * self.S, 2.4 * self.S, 0, self.col, 0.22 * e)
        rng = np.random.default_rng(17)
        for i in range(26):
            ph = rng.uniform()
            v = (self.a / 0.55 + ph) % 1
            b = cen[i % len(cen)] + rng.normal(size=3) * 0.35
            q = b + self.up * v * 1.5 * (0.6 + 0.3 * sz) + self.right * math.sin(v * 6 + i) * 0.15
            pq = self.P(q)[0]
            col = mixc(self.cols[i % 2], WHITE, 0.15) if not self.inv else self.pal["rim"]
            s = (1 - v) * 7 * (0.7 + 0.3 * sz)
            if self.motif in ("star", "spark", "note", "glyph", "snow", "coin", "petal", "feather", "leaf") and i % 3 == 0:
                particle(self.cv, self.motif, pq, s * 1.4, v * 4 + i, col, (1 - v) * e, self.inv)
            elif self.inv:
                particle(self.cv, "smoke", pq, s * 1.2, 0, col, (1 - v) * e * 1.2, True)
            else:
                self.cv.ellipse(pq, s * 0.45, s, 0, col, (1 - v) * 0.85 * e)

    def trail(self):
        e = env_io(self.a, self.d, 0.04, 0.15)
        if e <= 0:
            return
        l = self.l
        ts = [self.now - k * 0.028 for k in range(9)]
        pts = self.P([self.ctx.anchor("root", t) for t in ts])
        w = (sc(l.get("width", 2)) * 0.6 + 0.3) * self.S
        widths = np.linspace(w, 1, len(pts))
        if self.inv:
            self.cv.strip(pts, widths, C((6, 5, 10)), 0.85 * e, "sol_o")
        else:
            self.cv.strip(pts, widths, self.col, 0.65 * e)
            self.cv.strip(pts, widths * 0.35, WHITE, 0.6 * e)
        for k in range(1, int(l.get("afterimages", 0)) + 1):
            hulls = self.ctx.boxes(self.ctx.pose(self.now - k * 0.06), self.ctx.off)
            if self.inv:
                self.cv.polys(hulls, C((6, 5, 10)), (0.45 - 0.08 * k) * e, "sol_u")
            else:
                self.cv.polys(hulls, self.cols[k % 2], (0.3 - 0.06 * k) * e, "under")
        rng = np.random.default_rng(int(self.now * 24))
        root = self.ctx.anchor("root", self.now)
        for i in range(6):
            q0 = root - self.fwd * rng.uniform(0.8, 1.6) + self.up * rng.uniform(-1.8, 1.8) + self.right * rng.normal() * 0.4
            q1 = q0 - self.fwd * rng.uniform(1.5, 3.0)
            self.cv.line(self.P([q0, q1]), mixc(self.col, WHITE, 0.5), 0.55 * e, 1)

    def tether(self):
        l = self.l
        e = env_io(self.a, self.d, 0.02, self.d * 0.2)
        if e <= 0:
            return
        h = self.ctx.anchor(l.get("anchor", "hand_r"), self.now)
        feet = self.ctx.anchor("feet", self.now)
        tgt = feet + self.fwd * comp(l.get("dist", 10)) + self.up * 1.6
        ext = eo(min(1.0, self.u / 0.25))
        end = h + (tgt - h) * ext
        n = 22
        s = np.linspace(0, 1, n)[:, None]
        pts = h + (end - h) * s
        pts = pts + self.up * (np.sin(s * math.pi * 3 + self.a * 12) * 0.22 * (1 - ext * 0.7) - np.sin(s * math.pi) * 0.25)
        pp = self.P(pts)
        th = max(2, (sc(l.get("width", 0.5)) * 0.5 + 0.1) * self.S)
        if self.inv:
            self.cv.line(pp, C((6, 5, 10)), e, th + 1, "sol_o")
            self.cv.line(pp, self.pal["rim"], e * 0.8, 1)
        else:
            self.cv.line(pp, self.col, 1.0 * e, th)
            self.cv.line(pp, WHITE, 0.8 * e, max(1, th * 0.35))
        for q in pp[::3]:
            self.cv.circle(q, th * 0.9, mixc(self.col, WHITE, 0.3), 0.6 * e, "over", th=1)
        if l.get("hand"):
            pe = pp[-1]
            for t in (-0.6, 0, 0.6):
                d = self.fwd * math.cos(t) + self.up * math.sin(t)
                q = self.P([end, end + d * 0.7])
                self.cv.line(q, mixc(self.col, WHITE, 0.3) if not self.inv else self.pal["rim"], e, th)
            self.cv.circle(pe, th * 2.2, self.col, 0.5 * e)

    def summon(self):
        l = self.l
        e = env_io(self.a, self.d, 0.12, 0.35)
        if e <= 0:
            return
        c = self.anc()
        c = np.array([c[0], c[1], self.ctx.ground + 0.02])
        pr = 1.6
        ring = self.P(circle_pts(c, pr * eo(min(1, self.a / 0.15)) + 0.01, 40))
        self.cv.poly(ring, self.col if not self.inv else C((6, 5, 10)), 0.35 * e, "under" if not self.inv else "sol_u")
        self.cv.line(ring, mixc(self.col, WHITE, 0.3) if not self.inv else self.pal["rim"], e, 2, "under", closed=True)
        n = int(min(l.get("count", 3), 4))
        sc_ = 0.62
        for i in range(n):
            x = (i - (n - 1) / 2) * 1.25
            rise = eo(min(1.0, max(0.0, (self.a - 0.08 * i) / 0.45)))
            base = c + self.right * x - self.fwd * 0.3 * abs(x) + self.up * (3.02 * sc_ - 1.6 * (1 - rise))
            a = e * rise
            hulls = self.ctx.boxes(None, None, scale=sc_, base=base)
            if self.inv:
                self.cv.polys(hulls, C((6, 5, 10)), 0.75 * a, "sol_o")
            else:
                self.cv.polys(hulls, self.cols[i % 2], 0.4 * a)
                for hl in hulls[:3]:
                    self.cv.line(hl, mixc(self.cols[i % 2], WHITE, 0.4), 0.5 * a, 1, closed=True)
            head = base + (self.ctx.sc.FIG @ np.array([0, 1.6 * sc_, -0.55 * sc_, 0]))[:3]
            hp = self.P(head)[0]
            self.cv.circle(hp + [-2, 0], 1.3, WHITE, a * 1.5)
            self.cv.circle(hp + [2, 0], 1.3, WHITE, a * 1.5)

    def meteor(self):
        l = self.l
        c = self.anc()
        c = np.array([c[0], c[1], self.ctx.ground])
        n = int(min(l.get("count", 6), 9))
        R = comp(l.get("radius", 10)) * 0.8
        rng = np.random.default_rng(l.get("count", 6) * 17 + 3)
        size = sc(l.get("size", 2))
        for i in range(n):
            t0 = i * (self.d * 0.55 / n)
            a = self.a - t0
            if a < 0:
                continue
            tgt = c + np.r_[rng.uniform(-1, 1, 2) * R * np.array([1, 0.6]), 0]
            start = tgt - self.fwd * 1.8 + self.up * 7.5
            fall = 0.26
            if a < fall:
                s = a / fall
                trail = np.array([start + (tgt - start) * max(0.0, s - k * 0.05) for k in range(7)])
                tp = self.P(trail)
                self.cv.strip(tp, np.linspace(size * 0.6 * self.S, 0.5, len(tp)),
                              self.col if not self.inv else C((6, 5, 10)), 0.8, "over" if not self.inv else "sol_o")
                self.cv.circle(tp[0], size * 0.35 * self.S, WHITE if not self.inv else self.pal["rim"], 1.0)
            elif a < fall + 0.4:
                self.burst(p0=tgt + self.up * 0.2, d=0.4, a=a - fall, size=l.get("size", 2), count=8)
                rr = self.P(circle_pts(tgt + self.up * 0.03, 0.3 + 1.3 * eo((a - fall) / 0.4), 32))
                self.cv.line(rr, self.col, 1 - (a - fall) / 0.4, 2, "under", closed=True)

    def lightning(self):
        l = self.l
        if self.u > 0.8:
            return
        tgt = self.anc()
        if not l.get("sky"):
            tgt = tgt + self.up * 1.6
        on = (int(self.a * 30) % 3) != 2
        k = (1 - self.u / 0.8) * (1.0 if on else 0.35)
        rng = np.random.default_rng(int(self.a / 0.05) + 101)
        n = int(l.get("count", 2))
        for b in range(n):
            if l.get("sky"):
                end = tgt + np.r_[rng.uniform(-1.2, 1.2, 2), 0] * (0 if b == 0 else 1)
                start = end + self.up * 8 + self.right * rng.uniform(-1, 1)
            else:
                start = self.ctx.anchor("hand_r", self.now)
                end = tgt + np.r_[rng.uniform(-0.6, 0.6, 2), rng.uniform(-0.5, 0.5)]
            s = np.linspace(0, 1, 10)[:, None]
            pts = start + (end - start) * s
            perp = np.cross(end - start, self.fwd if l.get("sky") else self.up)
            perp /= np.linalg.norm(perp) + 1e-6
            jit = rng.uniform(-1, 1, (10, 1)) * 0.38
            jit[0] = jit[-1] = 0
            pts = pts + perp * jit
            pp = self.P(pts)
            self.cv.line(pp, self.col if not self.inv else C((6, 5, 10)), 0.9 * k, 4, "over" if not self.inv else "sol_o")
            self.cv.line(pp, WHITE if not self.inv else self.pal["rim"], 1.2 * k, 1.5)
            j = rng.integers(3, 7)
            br = [pts[j], pts[j] + (rng.normal(size=3) * 0.5 + (end - start) * 0.12)]
            self.cv.line(self.P(br), mixc(self.col, WHITE, 0.5), 0.8 * k, 1.5)
            self.cv.circle(self.P(end)[0], 0.5 * self.S, self.col, 0.7 * k)

    def cracks(self):
        l = self.l
        c = self.anc()
        c = np.array([c[0], c[1], self.ctx.ground + 0.02])
        R = comp(l.get("radius", 10)) * 0.95
        g = eo(min(1.0, self.u / 0.15))
        e = 1.0 if self.u < 0.6 else max(0.0, (1 - self.u) / 0.4)
        rng = np.random.default_rng(int(R * 100) + 7)
        for b in range(7):
            ang = b * 2 * math.pi / 7 + rng.uniform(-0.3, 0.3)
            Lb = R * rng.uniform(0.55, 1.0) * g
            pts = [c]
            for s in range(1, 6):
                ang += rng.uniform(-0.45, 0.45)
                pts.append(pts[-1] + np.array([math.cos(ang), math.sin(ang), 0]) * Lb / 5)
            pp = self.P(pts)
            self.cv.line(pp, C((8, 7, 10)), 0.7 * e, 3, "sol_u")
            self.cv.line(pp, mixc(self.col, WHITE, 0.2) if not self.inv else self.pal["rim"], 1.0 * e, 1.5, "under")

    def debris(self):
        l = self.l
        c = self.anc()
        c = np.array([c[0], c[1], self.ctx.ground])
        n = int(min(l.get("count", 10), 14))
        rng = np.random.default_rng(n * 31 + 1)
        e = 1.0 if self.u < 0.75 else max(0.0, (1 - self.u) / 0.25)
        for i in range(n):
            ang = rng.uniform(0, 6.28)
            vh = rng.uniform(1.0, 2.4)
            vz = rng.uniform(3.0, 5.5)
            t = self.a
            p = c + np.array([math.cos(ang), math.sin(ang), 0]) * vh * t
            p[2] = max(self.ctx.ground + 0.1, c[2] + vz * t - 7 * t * t)
            s = (0.16 + 0.1 * rng.uniform()) * (0.7 + 0.3 * l.get("size", 1)) * self.S
            particle(self.cv, "rock", self.P(p)[0], s * 2.2, ang + t * 6, self.col, e, self.inv)

    def spikes(self):
        l = self.l
        feet = self.ctx.anchor("feet", self.fire)
        n = int(min(l.get("count", 6), 9))
        Ls = comp(l.get("length", 20))
        Hs = max(1.0, min(3.0, 0.42 * l.get("height", 6)))
        e = 1.0 if self.u < 0.75 else max(0.0, (1 - self.u) / 0.25)
        for i in range(n):
            if l.get("pattern") == "ring":
                t = i * 2 * math.pi / n
                b = feet + np.array([math.cos(t), math.sin(t), 0]) * Ls * 0.6
                lean = np.array([math.cos(t), math.sin(t), 0]) * 0.3
            else:
                b = feet + self.fwd * (0.9 + (Ls - 0.9) * i / max(1, n - 1)) + self.right * (0.25 if i % 2 else -0.25)
                lean = self.fwd * 0.35
            g = eo(min(1.0, max(0.0, (self.a - i * 0.045) / 0.12)))
            if g <= 0:
                continue
            h = Hs * g * (0.7 + 0.3 * ((i * 7) % 3) / 2)
            bw = 0.32 + 0.06 * h
            pts = self.P([b - self.right * bw, b + self.right * bw, b + self.up * h + lean * h / Hs])
            if self.inv:
                self.dark(pts, e)
            else:
                self.cv.poly(pts, mixc(self.col, C((20, 18, 24)), 0.35), 0.95 * e, "sol_o")
                self.cv.poly(pts, self.col, 0.35 * e)
                self.cv.line(pts[[0, 2, 1]], mixc(self.col, WHITE, 0.4), 0.9 * e, 1.5)

    def cyclone(self):
        e = env_io(self.a, self.d, 0.08, 0.25)
        if e <= 0:
            return
        c = self.ctx.anchor("root", self.now)
        g = self.ctx.ground
        R = max(1.2, min(3.0, comp(self.l.get("radius", 8)) * 0.6))
        H = 4.8
        for k in range(6):
            z = g + k * H / 5
            r = R * (0.5 + 0.5 * k / 5)
            a0 = self.a * 9 + k * 1.3
            pts = circle_pts(np.array([c[0], c[1], z]), r, 18, a0, a0 + 2.3)
            self.cv.line(self.P(pts), self.cols[k % 2] if not self.inv else self.pal["rim"], 0.85 * e, 2.5)
        for i in range(14):
            t = self.a * 11 + i * 0.9
            z = g + ((i * 0.37 + self.a * 0.8) % 1) * H
            r = R * (0.5 + 0.5 * (z - g) / H)
            q = np.array([c[0] + r * math.cos(t), c[1] + r * math.sin(t), z])
            particle(self.cv, self.motif, self.P(q)[0], 8, t, self.cols[i % 3], e, self.inv)

    def flash(self):
        k = (1 - self.u) ** 2
        if self.outer:                      # the Outer God's "flash" is a pulse of black
            self.cv.darken = max(self.cv.darken, self.l.get("intensity", 0.5) * 0.8 * k)
            return
        self.cv.flash += mixc(self.col, WHITE, 0.5) * self.l.get("intensity", 0.5) * 0.55 * k

    def darken(self):
        e = env_io(self.a, self.d, 0.2, 0.35)
        self.cv.darken = max(self.cv.darken, self.l.get("intensity", 0.5) * e)

    def shake(self):
        k = (1 - self.u)
        rng = np.random.default_rng(int(self.now * 60))
        amp = self.l.get("intensity", 0.5) * 7 * k
        self.cv.shake[0] += rng.uniform(-1, 1) * amp
        self.cv.shake[1] += rng.uniform(-1, 1) * amp


EXTRA_TAIL = {"projectile": 1.0, "meteor": 0.0}


def layer_span(lay):
    d = float(lay.get("dur", 0.4))
    if lay["fx"] == "projectile":
        d = max(0.18, min(0.6, lay.get("range", 30) / max(lay.get("speed", 80), 1))) + 0.4
    if lay["fx"] == "ring":
        d += 0.09 * (int(lay.get("count", 1)) - 1)
    return d


def draw_cell(sc_, ctx, cell, t, fig, out):
    tau = (t + cell.get("shift", 0.0)) % ctx.sub
    w, h = ctx.rx1 - ctx.rx0, ctx.ry1 - ctx.ry0
    cv = Canvas(w, h)
    # floor + contact shadow
    o = ctx.off
    floor = np.array([[o[0] + x, o[1] + y, ctx.ground] for x, y in ((4.2, -2.8), (-4.2, -2.8), (-4.2, 2.4), (4.2, 2.4))])
    base = np.zeros((h, w, 3), np.float32)
    grad = np.linspace(0.075, 0.035, h, dtype=np.float32)[:, None, None]
    base[:] = grad * np.array([1.0, 1.04, 1.3], np.float32)
    fp = ctx.to_px(floor).astype(np.int32)
    cv2.fillPoly(base, [fp], (0.17, 0.175, 0.21), cv2.LINE_AA)
    cv2.polylines(base, [fp], True, (0.26, 0.27, 0.32), 1, cv2.LINE_AA)
    feet = ctx.anchor("feet", tau)
    cv.ellipse(ctx.to_px(feet)[0], 1.3 * sc_.S, 0.45 * sc_.S, 0, C((0, 0, 0)), 0.45, "sol_u")
    # every layer of every clip in the sequence
    for j, (clip, s) in enumerate(zip(ctx.seq, ctx.starts)):
        rec, layers = sc_.by_clip.get(clip.name, (None, []))
        if rec is None:
            continue
        for idx, lay in enumerate(layers):
            m = clip.marks.get(lay["at"])
            if m is None:
                continue
            fire = s + m + float(lay.get("delay", 0.0))
            a = tau - fire
            if a < 0 or a > layer_span(lay):
                continue
            fx = FX(cv, ctx, rec, lay, idx + 37 * j, fire, tau)
            fn = getattr(fx, lay["fx"], None)
            if fn:
                fn()
    # composite
    img = base + cv.under
    a = cv.sol_u[..., 3:4]
    img = img * (1 - a) + cv.sol_u[..., :3]
    fr = fig[ctx.ry0:ctx.ry1, ctx.rx0:ctx.rx1]
    fa = fr[..., 3:4]
    img = img * (1 - fa) + fr[..., :3] * fa
    a = cv.sol_o[..., 3:4]
    img = img * (1 - a) + cv.sol_o[..., :3]
    img *= (1 - cv.darken)
    light = cv.under + cv.over
    bloom = (cv2.GaussianBlur(light, (0, 0), 2.5) * 0.5 + cv2.GaussianBlur(light, (0, 0), 7) * 0.45 +
             cv2.GaussianBlur(light, (0, 0), 16) * 0.3)
    img += cv.over + bloom + cv.flash * cv.radial
    ex = np.maximum(img - 1, 0).sum(2, keepdims=True)
    img = np.clip(img + ex * 0.35, 0, 1)
    if abs(cv.shake[0]) + abs(cv.shake[1]) > 0.3:
        M = np.float32([[1, 0, cv.shake[0]], [0, 1, cv.shake[1]]])
        img = cv2.warpAffine(img, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
    out[ctx.ry0:ctx.ry1, ctx.rx0:ctx.rx1] = img


def main():
    src, dst = sys.argv[1], sys.argv[2]
    os.makedirs(dst, exist_ok=True)
    layout = json.load(open(os.path.join(src, "layout.json")))
    rec = json.load(open(VFX))["kits"][layout["kit"]]
    sc_ = Scene(layout, rec)
    ctxs = [(c, CellCtx(sc_, c)) for c in layout["cells"]]
    W, H = layout["res"]
    for f in range(layout["frames"]):
        t = f / layout["fps"]
        fig = cv2.imread(os.path.join(src, "f_%04d.png" % f), cv2.IMREAD_UNCHANGED)
        fig = cv2.cvtColor(fig, cv2.COLOR_BGRA2RGBA).astype(np.float32) / 255.0
        out = np.zeros((H, W, 3), np.float32)
        out[:] = np.array([0.035, 0.036, 0.046], np.float32)
        fa = fig[..., 3:4]
        out = out * (1 - fa) + fig[..., :3] * fa       # title text outside the cells
        for cell, ctx in ctxs:
            draw_cell(sc_, ctx, cell, t, fig, out)
        cv2.imwrite(os.path.join(dst, "c_%04d.png" % f),
                    cv2.cvtColor((out * 255 + 0.5).astype(np.uint8), cv2.COLOR_RGB2BGR))
    print("[vfx] %s: %d frames -> %s" % (layout["kit"], layout["frames"], dst))


if __name__ == "__main__":
    main()
