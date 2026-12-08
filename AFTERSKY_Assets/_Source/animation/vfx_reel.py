"""Showcase reels: every constellation ability at real scale, in an arena, with a game camera and training dummies.

  python3 _Source/animation/vfx_reel.py <out_dir> [kit names...]        (AK_JOBS=4 parallel kits, AK_FPS=24)

For each kit this plays the kit's own animation clips (Animations/Data) on a box rig coloured from the kit palette and
draws every layer of the ability's recipe (Animations/Spec/Powers_VFX.json) in true studs with a perspective camera:
the caster dashes / leaps / rises as the recipe's `motion` says, training dummies stand where the recipe's `strike`
lands and get launched, pulled or slammed with damage numbers, and each ability's hero set-piece (dragons, giant
blades, tidal waves, mountain-sized eyes, ...) is drawn procedurally. One MP4 per kit: a title card, then Z X C V F,
the M1 string and the Awakening, each with its own camera move. No Blender needed (numpy + OpenCV + PIL + ffmpeg).
"""
import json
import math
import os
import subprocess
import sys
import zlib
from functools import lru_cache

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vfx_composite as VC  # noqa: E402  (rig maths + clip sampling)

ROOT = VC.ROOT
J, ORDER, TIP = VC.J, VC.ORDER, VC.TIP
Clip = VC.Clip
MANIFEST = os.path.join(ROOT, "Animations", "Spec", "Powers_Manifest.json")
DATA_V3 = os.path.join(ROOT, "Redesign_v3", "data", "constellations_v3.json")

W, H = int(os.environ.get("AK_W", 854)), int(os.environ.get("AK_H", 480))
FPS = int(os.environ.get("AK_FPS", 24))
FOV = 44.0
FOC = (H / 2) / math.tan(math.radians(FOV / 2))
HFOV_T = math.tan(math.radians(FOV / 2)) * W / H
UP = np.array([0.0, 1.0, 0.0])
FWD = np.array([0.0, 0.0, -1.0])         # the caster always faces -Z (Roblox LookVector)
RIGHT = np.array([1.0, 0.0, 0.0])
GROUND_Y = 3.02                           # rig feet sit 3.02 below the LowerTorso pivot
GRAV = 110.0

# weapon props (same boxes as preview_anim.py)
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "preview_anim.py")).read()
_ns = {"Vector": lambda t: np.array(t, float)}
exec(_src[_src.index("STEEL, WOOD, DARK"): _src.index("PROPS = {")], _ns)
_ps = _src.index("PROPS = {")
exec(_src[_ps: _src.index("\n}\n", _ps) + 3], _ns)
PROPS = _ns["PROPS"]
GRIP_R, GRIP_L = np.array([1.5, -1.2, 0.0]), np.array([-1.5, -1.2, 0.0])

FONT_DIR = "/usr/share/fonts/opentype/inter"


def font(name, size):
    for p in (os.path.join(FONT_DIR, name), "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


# ------------------------------------------------------------------------------------------------ small maths
def nrm(v):
    v = np.asarray(v, float)
    n = np.linalg.norm(v, axis=-1, keepdims=True)
    return v / np.maximum(n, 1e-9)


def clamp(x, a, b):
    return a if x < a else b if x > b else x


def sstep(a, b, x):
    t = clamp((x - a) / (b - a), 0.0, 1.0) if b != a else float(x >= a)
    return t * t * (3 - 2 * t)


def eo(u):
    u = clamp(u, 0.0, 1.0)
    return 1 - (1 - u) ** 3


def ei(u):
    u = clamp(u, 0.0, 1.0)
    return u ** 3


def eio(u):
    u = clamp(u, 0.0, 1.0)
    return 4 * u ** 3 if u < 0.5 else 1 - (-2 * u + 2) ** 3 / 2


def env(a, d, i=0.08, o=0.3):
    """0..1 envelope for age a within duration d: fade in over i, out over the last o."""
    if a < 0 or a > d:
        return 0.0
    e = min(1.0, a / i) if i > 0 else 1.0
    if a > d - o:
        e *= max(0.0, (d - a) / o)
    return e


def rot_y(deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def rot_axis(axis, ang):
    axis = nrm(axis)
    x, y, z = axis
    c, s = math.cos(ang), math.sin(ang)
    C = 1 - c
    return np.array([[c + x * x * C, x * y * C - z * s, x * z * C + y * s],
                     [y * x * C + z * s, c + y * y * C, y * z * C - x * s],
                     [z * x * C - y * s, z * y * C + x * s, c + z * z * C]])


class RNG:
    def __init__(self, seed):
        self.r = np.random.default_rng(int(seed) & 0xFFFFFFFF)

    def u(self, a=0.0, b=1.0, n=None):
        return self.r.uniform(a, b, n)

    def sph(self, n, up_bias=0.0):
        v = self.r.normal(size=(n, 3))
        v = nrm(v)
        v[:, 1] = np.abs(v[:, 1]) * up_bias + v[:, 1] * (1 - up_bias)
        return nrm(v)


def C(rgb):
    return np.array(rgb, np.float32)[:3] / 255.0


def mixc(a, b, t):
    return np.asarray(a, np.float32) * (1 - t) + np.asarray(b, np.float32) * t


# ------------------------------------------------------------------------------------------------ camera
class Cam:
    def __init__(self, pos, target):
        self.pos = np.asarray(pos, float)
        f = nrm(np.asarray(target, float) - self.pos)
        r = nrm(np.cross(f, UP))
        u = np.cross(r, f)
        self.R = np.stack([r, u, f])

    def cs(self, P):
        return (np.atleast_2d(P) - self.pos) @ self.R.T

    def proj_cs(self, c):
        z = np.maximum(c[:, 2], 0.05)
        return np.stack([W / 2 + FOC * c[:, 0] / z, H / 2 - FOC * c[:, 1] / z], 1)

    def proj(self, P):
        c = self.cs(P)
        return self.proj_cs(c), c[:, 2]

    def px(self, P):
        """Screen point of one world point, its depth, and studs->pixels scale there."""
        c = self.cs(P)[0]
        z = max(c[2], 0.05)
        return np.array([W / 2 + FOC * c[0] / z, H / 2 - FOC * c[1] / z]), c[2], FOC / z


NEAR = 0.6


def clip_near(cpts):
    """Sutherland-Hodgman clip of a camera-space polygon against z = NEAR."""
    out = []
    n = len(cpts)
    for i in range(n):
        a, b = cpts[i], cpts[(i + 1) % n]
        ia, ib = a[2] >= NEAR, b[2] >= NEAR
        if ia:
            out.append(a)
        if ia != ib:
            t = (NEAR - a[2]) / (b[2] - a[2])
            out.append(a + (b - a) * t)
    return np.array(out) if len(out) >= 3 else None


# ------------------------------------------------------------------------------------------------ frame buffers
class Frame:
    """img8: LDR canvas (sky/floor + opaque solids); g1: ground glow (under solids); g2: air glow (over solids)."""

    def __init__(self, cam):
        self.cam = cam
        self.g1 = np.zeros((H, W, 3), np.float32)
        self.g2 = np.zeros((H, W, 3), np.float32)
        self.img8 = None
        self.lights = []          # (world pos, colour, intensity, radius) lighting the floor
        self.flash = np.zeros(3, np.float32)
        self.dark = 0.0
        self.shake = 0.0
        self.whiten = 0.0
        self.post = []            # callables run on the final float image (screen-space overlays)
        self.live = False         # canvas ops (blend / disc on buf 0) are deferred until the canvas exists
        self.deferred = []

    def go_live(self):
        self.live = True
        for fn, args, kw in self.deferred:
            fn(*args, **kw)
        self.deferred = []

    # -- low level: AA mask in a clipped ROI
    @staticmethod
    def _roi(pts_list, pad=2):
        allp = np.concatenate([p.reshape(-1, 2) for p in pts_list], 0)
        x0, y0 = np.floor(allp.min(0)).astype(int) - pad
        x1, y1 = np.ceil(allp.max(0)).astype(int) + pad
        x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, W), min(y1, H)
        if x1 <= x0 or y1 <= y0:
            return None
        return x0, y0, x1, y1

    @staticmethod
    def _mask(pts_list, roi, kind="poly", thick=1, closed=False):
        x0, y0, x1, y1 = roi
        m = np.zeros((y1 - y0, x1 - x0), np.uint8)
        sh = [np.round((p.reshape(-1, 2) - [x0, y0]) * 16).astype(np.int32) for p in pts_list]
        if kind == "poly":
            for s in sh:      # one at a time: fillPoly on a list XORs the overlaps into holes
                cv2.fillPoly(m, [s], 255, cv2.LINE_AA, shift=4)
        else:
            cv2.polylines(m, sh, closed, 255, max(1, int(round(thick))), cv2.LINE_AA, shift=4)
        return m.astype(np.float32) * (1 / 255.0)

    def _ok(self, pts_list):
        pts_list = [np.asarray(p, float) for p in pts_list if p is not None and len(p) >= 2]
        pts_list = [p for p in pts_list if np.all(np.isfinite(p)) and np.abs(p).max() < 2e5]
        return pts_list

    def add(self, buf, pts_list, col, a=1.0, kind="poly", thick=1, closed=False, blur=0):
        col = cap_lum(col)
        pts_list = self._ok(pts_list)
        if not pts_list or a <= 0.002:
            return
        roi = self._roi(pts_list, pad=2 + int(thick) + 3 * blur)
        if roi is None:
            return
        m = self._mask(pts_list, roi, kind, thick, closed)
        if blur:
            m = cv2.GaussianBlur(m, (0, 0), blur)
        x0, y0, x1, y1 = roi
        (self.g1 if buf == 1 else self.g2)[y0:y1, x0:x1] += m[..., None] * (np.asarray(col, np.float32) * a)

    def blend(self, pts_list, col, a=1.0, kind="poly", thick=1, closed=False, blur=0):
        """Alpha-blend a colour onto the LDR canvas (opaque-ish things: smoke, ink, hero bodies, dark effects)."""
        if not self.live:
            self.deferred.append((self.blend, ([np.array(p, float) for p in pts_list if p is not None], col, a),
                                  dict(kind=kind, thick=thick, closed=closed, blur=blur)))
            return
        pts_list = self._ok(pts_list)
        if not pts_list or a <= 0.002:
            return
        roi = self._roi(pts_list, pad=2 + int(thick) + 3 * blur)
        if roi is None:
            return
        m = self._mask(pts_list, roi, kind, thick, closed)
        if blur:
            m = cv2.GaussianBlur(m, (0, 0), blur)
        x0, y0, x1, y1 = roi
        sub = self.img8[y0:y1, x0:x1].astype(np.float32)
        aa = (m * a)[..., None]
        c = np.asarray(col, np.float32)[::-1] * 255.0
        self.img8[y0:y1, x0:x1] = np.clip(sub * (1 - aa) + c * aa, 0, 255).astype(np.uint8)

    def disc(self, buf, p, r, col, a=1.0, soft=True):
        """Soft glowing disc (screen space). buf 1/2 = glow buffers, 0 = alpha on canvas."""
        r = float(r)
        if r < 0.4 or a <= 0.002 or not np.all(np.isfinite(p)) or r > 4000:
            return
        if buf == 0 and not self.live:
            self.deferred.append((self.disc, (0, np.array(p, float), r, col, a), dict(soft=soft)))
            return
        R = int(math.ceil(r * (2.2 if soft else 1.0))) + 1
        x, y = int(round(p[0])), int(round(p[1]))
        x0, y0, x1, y1 = max(x - R, 0), max(y - R, 0), min(x + R + 1, W), min(y + R + 1, H)
        if x1 <= x0 or y1 <= y0:
            return
        if soft:
            spr = cv2.resize(_GAUSS, (2 * R + 1, 2 * R + 1), interpolation=cv2.INTER_LINEAR)
        else:
            spr = np.zeros((2 * R + 1, 2 * R + 1), np.uint8)
            cv2.circle(spr, (R * 16 + 8, R * 16 + 8), int(r * 16), 255, -1, cv2.LINE_AA, shift=4)
            spr = spr.astype(np.float32) * (1 / 255.0)
        m = spr[y0 - (y - R):y1 - (y - R), x0 - (x - R):x1 - (x - R)]
        if buf == 0:
            sub = self.img8[y0:y1, x0:x1].astype(np.float32)
            aa = (m * a)[..., None]
            c = np.asarray(col, np.float32)[::-1] * 255.0
            self.img8[y0:y1, x0:x1] = np.clip(sub * (1 - aa) + c * aa, 0, 255).astype(np.uint8)
        else:
            (self.g1 if buf == 1 else self.g2)[y0:y1, x0:x1] += m[..., None] * (cap_lum(col) * a)


def cap_lum(col, cap=0.62):
    """Glow colours keep their hue but bright ones (white, gold) are capped so stacked layers do not blow out."""
    c = np.asarray(col, np.float32)
    L = float(0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2])
    return c * (cap / L) if L > cap else c


_gy, _gx = np.mgrid[-32:33, -32:33].astype(np.float32) / 32 * 2.2
_GAUSS = np.exp(-(_gx ** 2 + _gy ** 2) * 1.6).astype(np.float32)


# ------------------------------------------------------------------------------------------------ world -> screen shapes
def ribbon(cam, P, widths, cap=True):
    """Screen polygon of a 3D polyline with per-point world widths (studs). Returns (poly, mean depth) or None."""
    P = np.asarray(P, float)
    c = cam.cs(P)
    keep = c[:, 2] > NEAR
    if keep.sum() < 2:
        return None
    c, w = c[keep], np.broadcast_to(np.asarray(widths, float), (len(P),))[keep]
    s = cam.proj_cs(c)
    pw = w * FOC / np.maximum(c[:, 2], NEAR) * 0.5
    d = np.gradient(s, axis=0)
    n = np.stack([-d[:, 1], d[:, 0]], 1)
    n = n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-6)
    a = s + n * pw[:, None]
    b = s - n * pw[:, None]
    return np.concatenate([a, b[::-1]], 0), float(c[:, 2].mean())


def ground_circle(cam, centre, r, n=72, y=0.06, a0=0.0, a1=2 * math.pi):
    ang = np.linspace(a0, a1, n)
    P = np.stack([centre[0] + r * np.cos(ang), np.full(n, y), centre[2] + r * np.sin(ang)], 1)
    return P


def poly3(cam, P):
    """Project a planar 3D polygon (clipped to the near plane)."""
    c = cam.cs(np.asarray(P, float))
    if (c[:, 2] < NEAR).any():
        c = clip_near(c)
        if c is None:
            return None
    return cam.proj_cs(c)


def line3(cam, P):
    """Project a 3D polyline, dropping points behind the near plane."""
    c = cam.cs(np.asarray(P, float))
    c = c[c[:, 2] > NEAR]
    return cam.proj_cs(c) if len(c) >= 2 else None


def annulus(cam, centre, r0, r1, n=72, y=0.07):
    """Screen contours (outer, inner) of a flat ring on the ground."""
    o = poly3(cam, ground_circle(cam, centre, r1, n, y))
    i = poly3(cam, ground_circle(cam, centre, max(r0, 0.01), n, y)) if r0 > 0.05 else None
    return [p for p in (o, i) if p is not None]


# ------------------------------------------------------------------------------------------------ arena (per-pixel floor + sky)
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_DIRS = np.stack([(_xx - W / 2) / FOC, -(_yy - H / 2) / FOC, np.ones_like(_xx)], -1)
_DIRS /= np.linalg.norm(_DIRS, axis=-1, keepdims=True)


_Q = 4
_DIRS_Q = np.ascontiguousarray(_DIRS[::_Q, ::_Q])


def arena(cam, tint, dark, lights, shadows, night=False):
    """Sky gradient + a 10-stud grid floor with 25-stud range rings around the start mark, fog and light from the
    effects (lighting at quarter resolution). Returns float32 HxWx3 (RGB, 0..1)."""
    R = cam.R.astype(np.float32)
    pos = cam.pos.astype(np.float32)
    d = _DIRS @ R
    dy = d[..., 1]
    hor = mixc([0.30, 0.33, 0.45], tint, 0.12).astype(np.float32)
    zen = np.array([0.05, 0.06, 0.12], np.float32)
    if night:
        zen, hor = np.array([0.0, 0.0, 0.01], np.float32), np.array([0.02, 0.02, 0.035], np.float32)
    g = dy < -1e-4
    t = np.where(g, -pos[1] / np.where(g, dy, np.float32(-1)), np.float32(0))
    gx = pos[0] + t * d[..., 0]
    gz = pos[2] + t * d[..., 2]
    inv_foot = 1.0 / (t * np.float32(1.15 / FOC) + np.float32(0.04))
    lx = np.abs((gx * 0.1 + 0.5) % 1 - 0.5) * 10
    lz = np.abs((gz * 0.1 + 0.5) % 1 - 0.5) * 10
    line = np.clip(1 - np.minimum(lx, lz) * inv_foot, 0, 1)
    mx = np.abs((gx * 0.02 + 0.5) % 1 - 0.5) * 50
    mz = np.abs((gz * 0.02 + 0.5) % 1 - 0.5) * 50
    major = np.clip(1 - np.minimum(mx, mz) * (inv_foot * np.float32(1 / 1.6)), 0, 1)
    rr = np.sqrt(gx * gx + gz * gz)
    ring = np.clip(1 - np.abs((rr * 0.04 + 0.5) % 1 - 0.5) * 25 * (inv_foot * np.float32(1 / 1.3)), 0, 1)
    ring *= (rr > 5) & (rr < 160)
    chk = ((np.floor(gx * 0.1) + np.floor(gz * 0.1)) % 2) * np.float32(0.012)
    base = np.array([0.15, 0.16, 0.19], np.float32) if not night else np.array([0.03, 0.03, 0.04], np.float32)
    ringc = (mixc([0.05, 0.05, 0.06], tint, 0.3) * 0.9).astype(np.float32)
    floor = base + (chk + line * np.float32(0.07) + major * np.float32(0.06))[..., None] + ring[..., None] * ringc
    floor[..., 2] += line * np.float32(0.03) + major * np.float32(0.02)
    if lights:
        dq = _DIRS_Q @ R
        dyq = dq[..., 1]
        gq = dyq < -1e-4
        tq = np.where(gq, -pos[1] / np.where(gq, dyq, np.float32(-1)), np.float32(0))
        qx, qz = pos[0] + tq * dq[..., 0], pos[2] + tq * dq[..., 2]
        lit = np.zeros(qx.shape + (3,), np.float32)
        for (p, col, inten, rad) in lights[:5]:
            q = ((qx - p[0]) ** 2 + (qz - p[2]) ** 2) / max(rad * rad, 1) + (max(p[1], 0) / max(rad, 1)) ** 2
            lit += (inten / (1 + q * 3.0))[..., None] * np.asarray(col, np.float32)
        lit = lit / (1.0 + 0.6 * lit.max(axis=2, keepdims=True))
        floor += cv2.resize(lit, (W, H), interpolation=cv2.INTER_LINEAR) * np.float32(0.4)
    fog = (1 - np.exp(-t * np.float32(1 / 420.0)))[..., None]
    floor = floor * (1 - fog) + hor * fog
    sky = hor + (zen - hor) * (np.clip(dy, 0, 1) ** 0.55)[..., None]
    out = np.where(g[..., None], floor, sky)
    if dark > 0:
        out *= np.float32(1 - dark * 0.85)
    return out


def draw_shadows(fr, shadows):
    for (p, r, k) in shadows:
        q = poly3(fr.cam, ground_circle(fr.cam, np.array([p[0], 0, p[2]]), r * 1.2, 28, 0.05))
        if q is not None and k > 0.01:
            fr.blend([q], [0, 0, 0], k, blur=2)


# ------------------------------------------------------------------------------------------------ box figures
FACES = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
LDIR = nrm([-0.45, 0.8, 0.4])
_SIGNS = np.array([[sx, sy, sz] for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)], float)


def box_faces(M3, t3, centre, size, col, out, alpha=1.0, glow=None, tag=None):
    """Append the 6 faces of an oriented box: world = M3 @ (centre + signs*size/2) + t3."""
    corners = (np.asarray(centre, float) + _SIGNS * (np.asarray(size, float) / 2)) @ M3.T + t3
    for f in FACES:
        q = corners[list(f)]
        out.append((q, col, alpha, glow, tag))


def figure_boxes(Wm, root_pos, yaw, scale, colours, weapon, out, alpha=1.0, glow=None, tilt=None, tag=None):
    """Box rig at root_pos (feet on the ground at y=root_pos.y), facing yaw degrees from -Z."""
    Ry = rot_y(yaw)
    if tilt is not None:
        Ry = Ry @ tilt
    base = np.asarray(root_pos, float) + np.array([0, GROUND_Y * scale, 0])
    for j in ORDER:
        _, _, c, s, _ = J[j]
        m = Wm[j]
        M3 = Ry @ m[:3, :3] * scale
        t3 = Ry @ (m[:3, 3] * scale) + base
        box_faces(M3, t3, c, s, colours.get(j, (0.5, 0.5, 0.5)), out, alpha, glow, tag)
    for joint, c, s, col in PROPS.get(weapon, []):
        m = Wm[joint]
        M3 = Ry @ m[:3, :3] * scale
        t3 = Ry @ (m[:3, 3] * scale) + base
        box_faces(M3, t3, c, s, colours.get("_steel", col) if col == (0.75, 0.77, 0.8) else col, out, alpha, glow, tag)


def joint_world(Wm, joint, v, root_pos, yaw, scale=1.0):
    m = Wm[joint]
    return rot_y(yaw) @ ((m[:3, :3] @ np.asarray(v, float) + m[:3, 3]) * scale) + \
        np.asarray(root_pos, float) + np.array([0, GROUND_Y * scale, 0])


def draw_faces(fr, faces, outline=(0.04, 0.04, 0.06)):
    """Painter's algorithm over every queued face (back-face culled, Lambert shaded, AA, outlined)."""
    cam = fr.cam
    items = []
    for q, col, alpha, glow, tag in faces:
        n = np.cross(q[1] - q[0], q[2] - q[0])
        nn = np.linalg.norm(n)
        if nn < 1e-9:
            continue
        n /= nn
        cen = q.mean(0)
        if np.dot(n, cam.pos - cen) <= 0:
            continue
        c = cam.cs(q)
        if (c[:, 2] < NEAR).any():
            c = clip_near(c)
            if c is None:
                continue
        items.append((float(c[:, 2].mean()), cam.proj_cs(c), n, col, alpha, glow, tag))
    items.sort(key=lambda x: -x[0])
    img = fr.img8
    for z, p, n, col, alpha, glow, tag in items:
        sh = 0.42 + 0.58 * max(0.0, float(np.dot(n, LDIR))) + 0.1 * max(0.0, n[1])
        c = np.clip(np.asarray(col, np.float32) * sh, 0, 1)
        if alpha >= 0.999:
            pts = np.round(p * 16).astype(np.int32)
            cv2.fillConvexPoly(img, pts, tuple(float(x) for x in (c[::-1] * 255)), cv2.LINE_AA, shift=4)
            ol = tag if tag is not None else outline
            if ol is not None:
                cv2.polylines(img, [pts], True, tuple(float(x) * 255 for x in ol[::-1]), 1, cv2.LINE_AA, shift=4)
        else:
            fr.blend([p], c, alpha)
            if glow is not None:
                fr.add(2, [p], glow, 0.5, kind="line", thick=1.2, closed=True)
        if glow is not None and alpha >= 0.999:
            fr.add(2, [p], glow, 0.35, kind="line", thick=1, closed=True)


# ------------------------------------------------------------------------------------------------ particles
SOLID = {"leaf", "rock", "dust", "smoke", "ink", "card", "petal", "feather", "coin"}
_STAR4 = np.array([[0, -1], [0.22, -0.22], [1, 0], [0.22, 0.22], [0, 1], [-0.22, 0.22], [-1, 0], [-0.22, -0.22]], float)
_LEAF = np.array([[0, -1], [0.45, -0.45], [0.5, 0.2], [0, 1], [-0.5, 0.2], [-0.45, -0.45]], float)
_SHARD = np.array([[0, -1.3], [0.28, 0], [0, 1.3], [-0.28, 0]], float)
_DROP = np.array([[0, -1.2], [0.5, 0.2], [0.35, 0.75], [0, 0.95], [-0.35, 0.75], [-0.5, 0.2]], float)
_ROCK = np.array([[-0.9, -0.5], [-0.2, -1], [0.7, -0.7], [1, 0.1], [0.5, 0.9], [-0.5, 0.8], [-1, 0.2]], float)


def _rot2(pts, ang, s, p):
    c, si = math.cos(ang), math.sin(ang)
    return pts @ np.array([[c, si], [-si, c]]) * s + p


def particle(fr, motif, p, s, ang, col, a, inv=False):
    """One motif particle at screen point p, size s px, rotation ang. Glowing motifs go to the air glow buffer,
    solid ones (leaves, rocks, ink, smoke...) are alpha-blended onto the canvas."""
    if a <= 0.01 or s < 0.3:
        return
    s = min(s, 90.0)
    col = np.asarray(col, np.float32)
    if motif in ("smoke", "dust"):
        fr.disc(0, p, s * 1.4, col if motif == "dust" else mixc(col, [0.2, 0.2, 0.22], 0.6), a * 0.45)
        return
    if motif == "ink":
        fr.disc(0, p, s * 1.1, [0.03, 0.03, 0.05], a * 0.85, soft=False)
        return
    if motif in ("leaf", "petal", "feather", "card"):
        shp = {"leaf": _LEAF, "petal": _LEAF * [0.8, 0.7], "feather": _LEAF * [0.35, 1.4],
               "card": np.array([[-0.6, -0.85], [0.6, -0.85], [0.6, 0.85], [-0.6, 0.85]])}[motif]
        q = _rot2(shp, ang, s * 1.2, p)
        fr.blend([q], col, a * 0.95)
        if motif == "feather":
            fr.add(2, [q], col, a * 0.5, kind="line", thick=1, closed=True)
        return
    if motif == "rock":
        fr.blend([_rot2(_ROCK, ang, s, p)], mixc(col, [0.3, 0.28, 0.26], 0.7), a)
        return
    if motif == "coin":
        q = _rot2(np.stack([np.cos(np.linspace(0, 6.283, 14)) * abs(math.cos(ang * 2)) * 0.9 + 0.1,
                            np.sin(np.linspace(0, 6.283, 14))], 1), 0, s, p)
        fr.blend([q], [1.0, 0.78, 0.25], a)
        fr.add(2, [q], [1.0, 0.85, 0.4], a * 0.6, kind="line", thick=1, closed=True)
        return
    if inv:
        fr.disc(0, p, s * 0.9, [0.02, 0.02, 0.03], a * 0.9, soft=False)
        fr.add(2, [_rot2(_STAR4, ang, s * 1.1, p)], col, a * 0.5, kind="line", thick=1, closed=True)
        return
    if motif in ("star", "spark"):
        fr.add(2, [_rot2(_STAR4, ang, s * 1.6, p)], col, a * 1.4)
        fr.disc(2, p, s * 0.9, col, a * 0.8)
    elif motif == "snow":
        for k in range(3):
            d = np.array([math.cos(ang + k * 1.047), math.sin(ang + k * 1.047)]) * s * 1.3
            fr.add(2, [np.stack([p - d, p + d])], col, a, kind="line", thick=1)
    elif motif == "shard":
        fr.add(2, [_rot2(_SHARD, ang, s * 1.2, p)], col, a * 1.2)
    elif motif == "drop":
        fr.add(2, [_rot2(_DROP, 0, s, p)], col, a * 1.1)
    elif motif == "bubble":
        fr.add(2, [_rot2(np.stack([np.cos(np.linspace(0, 6.283, 16)), np.sin(np.linspace(0, 6.283, 16))], 1), 0, s, p)],
               col, a, kind="line", thick=1, closed=True)
    elif motif == "note":
        fr.disc(2, p, s * 0.7, col, a * 1.2, soft=False)
        fr.add(2, [np.stack([p + [s * 0.6, 0], p + [s * 0.6, -s * 2.2], p + [s * 1.4, -s * 1.6]])], col, a, kind="line",
               thick=1.2)
    elif motif == "glyph":
        q = _rot2(np.array([[-1, -1], [1, -1], [1, 0], [-1, 0], [-1, 1], [1, 1]], float), ang, s * 0.9, p)
        fr.add(2, [q], col, a * 1.2, kind="line", thick=1.2)
    elif motif == "bolt":
        q = _rot2(np.array([[0, -1.4], [0.4, -0.3], [-0.3, 0.1], [0.2, 1.4]], float), ang, s, p)
        fr.add(2, [q], col, a * 1.4, kind="line", thick=1.5)
    else:   # ember and anything else: hot dot
        fr.disc(2, p, s * 0.9, col, a * 1.3)
        fr.disc(2, p, s * 0.35, [1, 1, 1], a * 0.8)


def jag(a, b, rng, n=9, amp=0.12):
    """Jagged lightning polyline between world points a and b."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = b - a
    L = np.linalg.norm(d)
    side = nrm(np.cross(d, UP if abs(nrm(d)[1]) < 0.9 else RIGHT))
    side2 = nrm(np.cross(d, side))
    t = np.linspace(0, 1, n)
    off = rng.u(-1, 1, n)[:, None] * side + rng.u(-1, 1, n)[:, None] * side2
    off[0] = off[-1] = 0
    return a + d * t[:, None] + off * L * amp


# ------------------------------------------------------------------------------------------------ element styling
EL_MOTION = {  # particle behaviour per element: (gravity factor, drag, upward drift)
    "fire": (-0.15, 1.6, 6.0), "lightning": (0.0, 3.0, 0.0), "ice": (0.6, 1.0, 0.0), "water": (1.0, 0.6, 0.0),
    "wind": (0.0, 1.2, 2.0), "earth": (1.0, 0.4, 0.0), "shadow": (-0.05, 1.8, 2.0), "light": (-0.05, 2.0, 3.0),
    "nature": (0.25, 1.8, 0.5), "wealth": (0.9, 0.5, 0.0), "sound": (0.0, 2.0, 1.0), "venom": (0.7, 1.0, 0.0),
    "mist": (-0.05, 2.4, 1.5), "arcane": (-0.05, 2.0, 2.0),
}


# ------------------------------------------------------------------------------------------------ one ability on screen
class Shot:
    """One ability segment: the caster's clip(s), root motion, the recipe's layers and the dummies."""

    def __init__(self, kit, key, rec, clips, folder, weapon, colours, seed):
        self.kit, self.key, self.rec = kit, key, rec
        self.clips = clips                     # list of (Clip, layers or None, strike or None)
        self.folder, self.weapon, self.colours = folder, weapon, colours
        self.pal = {k: C(v) for k, v in rec["palette"].items()}
        self.inv = bool(rec.get("inverted"))
        self.outer = rec.get("grade") == "Outer God"
        self.el = rec.get("element", "light")
        self.motif, self.motif2 = rec.get("motif", "spark"), rec.get("motif2", "spark")
        self.seed = seed
        self.starts = np.cumsum([0.0] + [c.length for c, _, _ in clips])[:-1]
        self.clip_len = float(sum(c.length for c, _, _ in clips))
        self.motion = rec.get("motion")
        self.pre = 0.45
        # every layer with an absolute start time (clip time)
        self.layers = []
        for ci, (c, layers, _) in enumerate(clips):
            for li, l in enumerate(layers or []):
                if l["at"] not in c.marks:
                    continue
                t0 = self.starts[ci] + c.marks[l["at"]] + float(l.get("delay", 0.0))
                self.layers.append((t0, l, seed * 131 + ci * 17 + li))
        end = max([t0 + layer_span(l) for t0, l, _ in self.layers] + [self.clip_len])
        self.tail = clamp(end - self.clip_len + 0.35, 0.8, 3.2)
        self.length = self.pre + self.clip_len + self.tail

    # -- time / pose / root
    def clip_at(self, tc):
        tc = clamp(tc, 0.0, self.clip_len)
        for (c, _, _), s in zip(self.clips, self.starts):
            if tc <= s + c.length + 1e-6:
                return c, tc - s
        c = self.clips[-1][0]
        return c, c.length

    def mark_time(self, name, default=None):
        for (c, _, _), s in zip(self.clips, self.starts):
            if name in c.marks:
                return s + c.marks[name]
        return default

    def pose(self, tc):
        c, lt = self.clip_at(tc)
        return c.pose(lt)

    def root(self, tc):
        """Caster root offset (feet position) at clip time tc."""
        m = self.motion
        p = np.zeros(3)
        if not m:
            return p
        t0 = self.mark_time(m.get("from"), 0.0)
        if m["type"] == "dash":
            t1 = self.mark_time(m.get("to"), t0 + 0.3)
            t1 = max(t1, t0 + 0.12)
            return FWD * m["dist"] * eio((tc - t0) / (t1 - t0)) if tc > t0 else p
        if m["type"] == "teleport":
            return FWD * m["dist"] if tc >= t0 else p
        if m["type"] == "leap":
            t1 = max(self.mark_time(m.get("to"), t0 + 0.4), t0 + 0.15)
            u = clamp((tc - t0) / (t1 - t0), 0, 1)
            return FWD * m["dist"] * u + UP * m["height"] * 4 * u * (1 - u)
        if m["type"] == "hop":
            u = (tc - t0) / m.get("dur", 0.7)
            return UP * m["height"] * 4 * u * (1 - u) if 0 < u < 1 else p
        if m["type"] == "rise":
            t1 = max(self.mark_time(m.get("to"), t0 + 0.8), t0 + 0.2)
            up = eio((tc - t0) / (t1 - t0)) if tc > t0 else 0.0
            down = eio((tc - t1 - m.get("hold", 0.8)) / 0.6)
            return UP * m["height"] * up * (1 - down)
        return p

    def anchor(self, name, tc, dist=None):
        Wm = self.pose(tc)
        rp = self.root(tc)
        w = lambda j, v: joint_world(Wm, j, v, rp, 0.0)
        if name == "hand_r":
            return w("RightHand", GRIP_R)
        if name == "hand_l":
            return w("LeftHand", GRIP_L)
        if name == "hands":
            return (w("RightHand", GRIP_R) + w("LeftHand", GRIP_L)) / 2
        if name == "tip":
            L = TIP.get(self.weapon)
            return w("RightHand", GRIP_R + np.array([0, 0, -L])) if L else w("RightHand", GRIP_R)
        if name == "head":
            return w("Head", (0, 1.6, 0))
        root = w("LowerTorso", (0, 0, 0))
        if name == "root":
            return root
        feet = np.array([root[0], 0.0, root[2]])
        if name == "feet":
            return feet
        if name == "front":
            return feet + FWD * (dist if dist is not None else 6.0)
        return root

    def col(self, key, l=None):
        k = (l or {}).get(key, key) if l is not None else key
        c = self.pal.get(k, self.pal["main"])
        if self.outer:     # ??? effects are starless black with a hairline white rim
            return c
        return c

    def hot(self, key, l=None, k=1.5):
        return np.clip(self.col(key, l) * k, 0, 3)


def layer_span(l):
    d = float(l.get("dur", 0.5))
    fx = l["fx"]
    if fx == "projectile":
        d = l.get("range", 30) / max(l.get("speed", 60), 1) + 0.6
    if fx == "ring":
        d += 0.12 * (int(l.get("count", 1)) - 1)
    if fx == "meteor":
        d += 0.6
    return d


# ------------------------------------------------------------------------------------------------ effect layers
class FX:
    """Draw recipe layers in world space (studs) through the shot's perspective camera."""

    def __init__(self, shot, fr, tc):
        self.s, self.fr, self.cam, self.tc = shot, fr, fr.cam, tc

    def run(self):
        for t0, l, seed in self.s.layers:
            a = self.tc - t0
            if a < 0 or a > layer_span(l) + 0.05:
                continue
            fn = getattr(self, "fx_" + l["fx"], None)
            if fn:
                fn(l, a, RNG(seed), t0)

    # helpers
    def px(self, P):
        return self.cam.px(P)

    def col(self, l, key="color"):
        return self.s.col(l.get(key, "main"))

    def glow_pt(self, P, r_world, col, a, buf=2, min_px=1.0):
        p, z, k = self.px(P)
        if z > NEAR:
            self.fr.disc(buf, p, max(r_world * k, min_px), col, a)
        return p, z, k

    def dark_or_glow(self, polys, col, a, rim=True, buf=2, thick=2):
        """Normal style: additive glow fill + bright rim. Inverted style: black fill + hairline rim."""
        if self.s.inv:
            self.fr.blend(polys, [0.01, 0.01, 0.02], min(0.92, a * 1.1))
            if rim:
                self.fr.add(2, polys, self.s.pal["rim"] if self.s.outer else col, a * 0.9, kind="line",
                            thick=1 if self.s.outer else thick, closed=True)
        else:
            self.fr.add(buf, polys, col, a * 0.55)
            if rim:
                self.fr.add(buf, polys, np.clip(col * 1.6, 0, 3), a * 0.9, kind="line", thick=thick, closed=True)

    def light(self, P, col, inten, rad):
        if self.s.inv:
            inten *= 0.25 if not self.s.outer else 0.0
        self.fr.lights.append((np.asarray(P, float), np.asarray(col, np.float32), inten, rad))

    def spray(self, origin, n, speed, size, life, motif, col, a, rng, up=0.5, age=0.0, spread=1.0, base_v=None):
        """Analytic particles: origin + v t + gravity; drawn as motif shapes."""
        g, drag, drift = EL_MOTION.get(self.s.el, (0.5, 1.0, 0.0))
        if motif in ("leaf", "petal", "feather", "card"):
            g, drag = 0.15, 2.2
        if motif in ("rock", "coin", "drop"):
            g, drag = 1.0, 0.3
        dirs = rng.sph(n, up)
        sp = speed * rng.u(0.45, 1.0, n)
        lf = life * rng.u(0.6, 1.25, n)
        sz = size * rng.u(0.5, 1.2, n)
        rot0 = rng.u(0, 6.283, n)
        spin = rng.u(-6, 6, n)
        for i in range(n):
            t = age
            if t > lf[i] or t < 0:
                continue
            v = dirs[i] * sp[i] * spread + (base_v if base_v is not None else 0)
            k = (1 - math.exp(-drag * t)) / drag if drag > 0 else t
            P = np.asarray(origin, float) + v * k + UP * (drift * t - 0.5 * GRAV * 0.35 * g * t * t)
            if P[1] < 0.05 and g > 0:
                P[1] = 0.05
            p, z, kk = self.px(P)
            if z <= NEAR:
                continue
            fa = a * (1 - (t / lf[i]) ** 2)
            particle(self.fr, motif, p, sz[i] * kk, rot0[i] + spin[i] * t, col, fa, self.s.inv and motif not in SOLID)

    # -------------------------------------------------------------------------------------------- layer types
    def fx_charge(self, l, a, rng, t0):
        d = float(l.get("dur", 0.4))
        if a > d + 0.1:
            return
        P = self.s.anchor(l.get("anchor", "hand_r"), self.tc)
        u = clamp(a / max(d, 0.05), 0, 1)
        size = float(l.get("size", 2))
        col = self.col(l)
        gs = min(size, 3.5)
        if self.s.inv:
            p, z, k = self.px(P)
            if z > NEAR:
                self.fr.disc(0, p, gs * (0.3 + 0.5 * u) * k * 0.6, [0, 0, 0], 0.95, soft=False)
                ring = p + np.stack([np.cos(np.linspace(0, 6.283, 32)), np.sin(np.linspace(0, 6.283, 32))], 1) * \
                    gs * (0.3 + 0.5 * u) * k * 0.62
                self.fr.add(2, [ring], self.s.pal["rim"], 0.9, kind="line", thick=1, closed=True)
        else:
            self.glow_pt(P, gs * (0.35 + 0.65 * u) * 0.55, col, 0.7)
            self.glow_pt(P, gs * (0.2 + 0.3 * u) * 0.35, self.s.pal["core"], 0.9)
        n = 18
        ang = rng.u(0, 6.283, n)
        el = rng.u(-0.8, 1.2, n)
        ph = rng.u(0, 1, n)
        for i in range(n):
            q = (ph[i] + a * 1.6) % 1.0
            r = size * 3.2 * (1 - q)
            off = np.array([math.cos(ang[i] + q * 3) * math.cos(el[i]), math.sin(el[i]), math.sin(ang[i] + q * 3) * math.cos(el[i])])
            p, z, k = self.px(P + off * r)
            if z > NEAR:
                particle(self.fr, self.s.motif if i % 2 else "spark", p, 0.22 * size * k, ang[i], col, 0.9 * q * env(a, d + 0.1, 0.1, 0.15),
                         self.s.inv)
        self.light(P, col, 0.4 * u, size * 4)

    def fx_projectile(self, l, a, rng, t0):
        rng0 = float(l.get("range", 30))
        sp = float(l.get("speed", 80))
        size = float(l.get("size", 2))
        tfly = rng0 / sp
        A = self.s.anchor(l.get("anchor", "hand_r"), t0)
        target = np.array([A[0], 0, A[2]]) + FWD * rng0
        col = self.col(l)
        if l.get("lob"):
            def pos(u):
                return A + (target - A) * u + UP * (rng0 * 0.28) * 4 * u * (1 - u)
        else:
            def pos(u):
                return A + (target + UP * max(A[1] * (1 - 0.6), 1.2) - A) * u
        if a < tfly:
            u = a / tfly
            P = pos(u)
            us = np.linspace(max(0, u - 0.35), u, 14)
            tr = ribbon(self.cam, np.array([pos(x) for x in us]), np.linspace(0.1, size * 1.3, 14))
            if tr:
                self.dark_or_glow([tr[0]], col, 0.8, rim=False)
            self.glow_pt(P, size * 1.4, col, 1.0)
            self.glow_pt(P, size * 0.7, self.s.pal["core"], 1.4)
            if self.s.inv:
                p, z, k = self.px(P)
                self.fr.disc(0, p, size * 0.8 * k, [0, 0, 0], 0.95, soft=False)
            self.spray(P, 10, size * 2, size * 0.35, 0.4, self.s.motif, col, 0.9, RNG(rng.r.integers(1 << 30)), 0.3,
                       age=(a * 7) % 0.4)
            self.light(P, col, 0.9, size * 6)
        if l.get("impact", True) and a >= tfly:
            b = a - tfly
            self._impact(target + UP * 0.5, size * 2.2, col, b, rng, big=size > 4)

    def _impact(self, P, size, col, b, rng, big=False):
        if b > 0.9:
            return
        e = 1 - eo(b / 0.9)
        if self.s.inv:      # black burst with a hairline rim, no light
            p, z, k = self.px(P)
            if z > NEAR:
                rr = size * k * (0.6 + 1.6 * eo(b / 0.3))
                self.fr.disc(0, p, rr, [0, 0, 0], 0.95 * e, soft=False)
                ring = p + np.stack([np.cos(np.linspace(0, 6.283, 40)), np.sin(np.linspace(0, 6.283, 40))], 1) * rr
                self.fr.add(2, [ring], self.s.pal["rim"], e, kind="line", thick=1, closed=True)
            rr = size * (1 + 5 * eo(b / 0.5))
            q = poly3(self.cam, ground_circle(self.cam, P, rr, 64, 0.08))
            if q is not None:
                self.fr.add(2, [q], self.s.pal["rim"], 0.8 * e, kind="line", thick=1, closed=True)
            self.spray(P, 14 if big else 8, size * 9, size * 0.28, 0.8, self.s.motif, col, 1.0, rng, 0.55, age=b)
            if b < 0.25:
                self.fr.shake = max(self.fr.shake, 0.25 if big else 0.12)
            return
        self.glow_pt(P, size * (0.6 + 1.3 * eo(b / 0.25)), col, 0.75 * e)
        self.glow_pt(P, size * 0.5 * (1 - b / 0.3) if b < 0.3 else 0.01, [1, 1, 1], 0.9)
        rr = size * (1 + 5 * eo(b / 0.5))
        ring = annulus(self.cam, P, rr * 0.82, rr)
        if ring:
            self.fr.add(1, ring, col, 1.1 * e)
        self.spray(P, 22 if big else 14, size * 9, size * 0.28, 0.8, self.s.motif, col, 1.0, rng, 0.55, age=b)
        self.light(P, col, 1.6 * e, size * 7)
        if b < 0.25:
            self.fr.shake = max(self.fr.shake, 0.25 if big else 0.12)

    def fx_beam(self, l, a, rng, t0):
        d = float(l.get("dur", 0.5)) + 0.2
        if a > d:
            return
        A = self.s.anchor(l.get("anchor", "hands"), self.tc)
        L = float(l.get("length", 40))
        w = float(l.get("width", 3))
        grow = eo(a / 0.12)
        e = env(a, d, 0.04, 0.25)
        B = np.array([A[0], 0.6, A[2]]) + FWD * L * grow
        B[1] = max(0.6, A[1] * 0.5)
        n = 24
        P = A + (B - A) * np.linspace(0, 1, n)[:, None]
        flick = 1 + 0.12 * math.sin(a * 60)
        col = self.col(l)
        for wf, cc, k in ((2.4, col, 0.45), (1.0, col, 0.9), (0.4, self.s.pal["core"], 1.6)):
            rb = ribbon(self.cam, P, w * wf * flick * np.r_[np.linspace(0.4, 1, 4), np.ones(n - 4)])
            if rb:
                if self.s.inv:
                    if wf == 1.0:
                        self.fr.blend([rb[0]], [0.01, 0.01, 0.02], 0.95 * e)
                        self.fr.add(2, [rb[0]], self.s.pal["rim"], 0.9 * e, kind="line", thick=1, closed=True)
                else:
                    self.fr.add(2, [rb[0]], cc, k * e)
        for i in range(3):
            self.light(A + (B - A) * (i + 0.5) / 3, col, 0.8 * e, w * 5)
        self._impact(B, w * 1.3, col, (a * 3) % 0.6, rng)
        self.spray(A, 8, w * 3, w * 0.2, 0.3, "spark", col, 0.8, rng, 0.2, age=(a * 5) % 0.3)
        if a < d - 0.2:
            self.fr.shake = max(self.fr.shake, 0.15)

    def fx_cone(self, l, a, rng, t0):
        d = float(l.get("dur", 0.45)) + 0.2
        A = self.s.anchor("feet", t0)
        L = float(l.get("length", 20)) * eo(a / (d * 0.6))
        ang = math.radians(float(l.get("angle", 60)) / 2)
        e = env(a, d, 0.03, 0.3)
        col = self.col(l)
        n = 20
        th = np.linspace(-ang, ang, n)
        arc = np.stack([A[0] + L * np.sin(th), np.full(n, 0.08), A[2] - L * np.cos(th)], 1)
        inner = np.stack([A[0] + L * 0.6 * np.sin(th[::-1]), np.full(n, 0.08), A[2] - L * 0.6 * np.cos(th[::-1])], 1)
        q = poly3(self.cam, np.r_[[A + [0, 0.08, 0]], arc])
        if q is not None:
            self.dark_or_glow([q], col, 0.55 * e, buf=1)
        q2 = poly3(self.cam, np.r_[arc, inner])
        if q2 is not None:
            self.fr.add(1, [q2], col, 0.6 * e)
        H0 = self.s.anchor(l.get("anchor", "hand_r"), t0)
        self.spray(H0, 26, L * 1.4 + 8, 0.6, d, self.s.motif, col, 1.0, rng, 0.05, age=a, spread=1.0,
                   base_v=FWD * (L * 0.8 + 10))
        self.light(A + FWD * L * 0.5, col, 1.0 * e, L)

    def fx_slash(self, l, a, rng, t0):
        d = float(l.get("dur", 0.25)) + 0.25
        if a > d:
            return
        r = float(l.get("radius", 8))
        arc = math.radians(float(l.get("arc", 160)))
        tilt = math.radians(float(l.get("tilt", 0)))
        spin = float(l.get("spin", 1))
        w = float(l.get("width", 1.5))
        root = self.s.anchor("root", t0)
        fly = float(l.get("fly", 0) or 0)
        if fly:
            root = root + FWD * fly * eo(a / d)
        # plane: around the vertical axis, tilted about the forward axis
        R = rot_axis(FWD, tilt)
        sweep = eo(a / (d * 0.45))
        head = -arc / 2 + arc * sweep
        tail = head - arc * 0.75
        tail = max(tail, -arc / 2)
        n = 28
        th = np.linspace(tail, head, n) * spin
        base = np.stack([np.sin(th), np.zeros(n), -np.cos(th)], 1) * r
        P = base @ R.T + root
        taper = np.sin(np.linspace(0, math.pi, n)) ** 0.7 * np.linspace(0.3, 1.0, n)
        e = env(a, d, 0.02, 0.22)
        col = self.col(l)
        for wf, cc, k in ((2.2, col, 0.5), (1.0, col, 1.0), (0.35, self.s.pal["core"], 1.5)):
            rb = ribbon(self.cam, P, w * wf * taper + 0.05)
            if rb:
                if self.s.inv:
                    if wf == 1.0:
                        self.fr.blend([rb[0]], [0.01, 0.01, 0.02], 0.95 * e)
                        self.fr.add(2, [rb[0]], self.s.pal["rim"], 0.9 * e, kind="line", thick=1, closed=True)
                else:
                    self.fr.add(2, [rb[0]], cc, k * e)
        self.light(P[-1], col, 0.8 * e, r * 2)
        if l.get("particles"):
            self.spray(P[-1], 16, r * 1.4, w * 0.35, 0.7, self.s.motif, col, 1.0, rng, 0.4, age=a)

    def fx_ring(self, l, a, rng, t0):
        cnt = int(l.get("count", 1))
        d = float(l.get("dur", 0.5)) + 0.25
        R = float(l.get("radius", 10))
        w = float(l.get("width", 2))
        if l.get("anchor") == "front":
            A = self.s.anchor("feet", t0) + FWD * float(l.get("dist", 6))
        else:
            A = self.s.anchor("feet", t0)
        col = self.col(l)
        y = 0.08
        if l.get("air"):
            y = self.s.anchor("head", t0)[1]
        for i in range(cnt):
            b = a - 0.12 * i
            if b < 0 or b > d:
                continue
            u = eo(b / d)
            rr = max(R * u, 0.3)
            e = (1 - u) ** 0.8
            ww = w * (1.6 - u)
            q = annulus(self.cam, np.array([A[0], y, A[2]]), max(rr - ww, 0), rr, y=y)
            if q:
                if self.s.inv:
                    self.fr.blend(q, [0.01, 0.01, 0.02], 0.9 * e)
                    o = poly3(self.cam, ground_circle(self.cam, A, rr, 72, y))
                    if o is not None:
                        self.fr.add(2, [o], self.s.pal["rim"], e, kind="line", thick=1, closed=True)
                else:
                    self.fr.add(1 if not l.get("air") else 2, q, col, 0.9 * e)
                    o = poly3(self.cam, ground_circle(self.cam, A, rr, 72, y))
                    if o is not None:
                        self.fr.add(2, [o], np.clip(col * 1.5, 0, 3), 0.8 * e, kind="line", thick=2, closed=True)
            # a dust/element wall riding the ring edge
            if i == 0 and not l.get("air") and b < d * 0.8:
                m = 22
                ang = np.linspace(0, 6.283, m, endpoint=False) + rng.u(0, 0.3)
                hgt = w * (2.5 + 2 * (1 - u))
                for k in range(m):
                    P = A + np.array([math.cos(ang[k]) * rr, hgt * 0.5, math.sin(ang[k]) * rr])
                    p, z, kk = self.px(P)
                    if z > NEAR:
                        particle(self.fr, "dust" if self.s.el in ("earth", "wind") else self.s.motif, p, hgt * 0.4 * kk,
                                 ang[k], col if self.s.el not in ("earth",) else [0.55, 0.5, 0.45], 0.7 * e, self.s.inv)
            self.light(A, col, 1.2 * e, rr)

    def fx_pillar(self, l, a, rng, t0):
        d = float(l.get("dur", 0.6)) + 0.4
        if a > d:
            return
        if l.get("anchor") == "front":
            A = self.s.anchor("feet", t0) + FWD * float(l.get("dist", 6))
        else:
            A = self.s.anchor("feet", t0)
        r = float(l.get("radius", 3))
        h = float(l.get("height", 30))
        col = self.col(l)
        e = env(a, d, 0.03, 0.6) * (1 - 0.5 * eo(a / d))
        if l.get("sky"):
            top = h * 1.6
            bot = top - (top + 1) * eo(a / 0.12)
            P0, P1 = A + UP * max(bot, 0), A + UP * top
        else:
            P0, P1 = A, A + UP * h * eo(a / 0.18)
        n = 10
        P = P0 + (P1 - P0) * np.linspace(0, 1, n)[:, None]
        wob = 1 + 0.08 * np.sin(np.linspace(0, 6, n) + a * 30)
        for wf, cc, k in ((2.2, col, 0.16), (1.3, col, 0.5), (0.4, mixc(col, [1, 1, 1], 0.5), 0.7)):
            rb = ribbon(self.cam, P, r * wf * wob * (1 - 0.5 * eo(a / d)))
            if rb:
                if self.s.inv:
                    if wf == 1.3:
                        self.fr.blend([rb[0]], [0.0, 0.0, 0.01], 0.95 * e)
                        self.fr.add(2, [rb[0]], self.s.pal["rim"], 0.9 * e, kind="line", thick=1, closed=True)
                else:
                    self.fr.add(2, [rb[0]], cc, k * e)
        q = annulus(self.cam, A, 0, r * 3.2 * (0.6 + 0.4 * eo(a / 0.3)))
        if q:
            self.fr.add(1, q, col, 0.6 * e)
        self.spray(A + UP * 0.5, 16, r * 5, r * 0.25, 0.8, self.s.motif, col, 0.9, rng, 0.85, age=a)
        self.light(A + UP * 2, col, 2.0 * e, r * 9)
        if a < 0.2:
            self.fr.shake = max(self.fr.shake, 0.2)

    def fx_zone(self, l, a, rng, t0):
        d = float(l.get("dur", 2))
        if a > d + 0.3:
            return
        if l.get("anchor") == "front":
            A = self.s.anchor("feet", t0) + FWD * float(l.get("dist", 6))
        else:
            A = self.s.anchor("feet", t0)
        R = float(l.get("radius", 10)) * eo(a / 0.35)
        e = env(a, d + 0.3, 0.05, 0.5)
        col = self.s.col(l.get("color", "second"))
        if l.get("color") == "dark" or (self.s.outer and l.get("dome")):
            q = annulus(self.cam, A, 0, R)
            if q:
                self.fr.blend(q, [0.0, 0.0, 0.0], 0.9 * e)
            self._dome(A, R, [0.0, 0.0, 0.0], e, dark=True)
            return
        q = annulus(self.cam, A, 0, R)
        if q:
            self.dark_or_glow(q, col, 0.22 * e, rim=False, buf=1)
            q2 = annulus(self.cam, A, R * 0.8, R)
            if q2 and not self.s.inv:
                self.fr.add(1, q2, col, 0.25 * e, blur=2)
        o = poly3(self.cam, ground_circle(self.cam, A, R, 96, 0.1))
        if o is not None:
            self.fr.add(1, [o], np.clip(col * 1.6, 0, 3), 1.0 * e, kind="line", thick=3, closed=True)
        if l.get("runes") or self.s.el == "arcane":
            m = 12
            for k in range(m):
                th = k / m * 6.283 + a * 0.8
                P = A + np.array([math.cos(th) * R * 0.86, 0.1, math.sin(th) * R * 0.86])
                p, z, kk = self.px(P)
                if z > NEAR:
                    particle(self.fr, "glyph", p, R * 0.05 * kk, th, col, 0.9 * e)
            i2 = poly3(self.cam, ground_circle(self.cam, A, R * 0.72, 72, 0.1))
            if i2 is not None:
                self.fr.add(1, [i2], col, 0.6 * e, kind="line", thick=2, closed=True)
        if l.get("dome"):
            self._dome(A, R, col, e)
        self.spray(A, 14, 3, R * 0.04 + 0.4, 1.4, self.s.motif, col, 0.7 * e, rng, 0.9, age=(a % 1.4))
        self.light(A, col, 0.9 * e, R)

    def _dome(self, A, R, col, e, dark=False):
        for k in range(1, 5):
            phi = k / 5 * math.pi / 2
            ring = ground_circle(self.cam, A, R * math.cos(phi), 64, R * math.sin(phi))
            q = line3(self.cam, np.r_[ring, ring[:1]])
            if q is not None:
                self.fr.add(2, [q], self.s.pal["rim"] if dark else col, 0.5 * e, kind="line", thick=1)
        for k in range(8):
            th = k / 8 * 6.283
            ph = np.linspace(0, math.pi / 2, 16)
            P = np.stack([A[0] + R * np.cos(ph) * math.cos(th), R * np.sin(ph), A[2] + R * np.cos(ph) * math.sin(th)], 1)
            q = line3(self.cam, P)
            if q is not None:
                self.fr.add(2, [q], self.s.pal["rim"] if dark else col, 0.35 * e, kind="line", thick=1)
        p, z, k = self.px(A + UP * R * 0.4)
        if z > NEAR:
            if dark:
                self.fr.disc(0, p, R * k * 0.95, [0, 0, 0], 0.55 * e)
            else:
                self.fr.disc(2, p, R * k * 0.8, col, 0.18 * e)

    def fx_shield(self, l, a, rng, t0):
        d = float(l.get("dur", 0.5)) + 0.1
        if a > d:
            return
        P = self.s.anchor("root", self.tc)
        r = float(l.get("radius", 5))
        p, z, k = self.px(P)
        if z <= NEAR:
            return
        e = env(a, d, 0.05, 0.15)
        col = self.col(l)
        circ = np.stack([np.cos(np.linspace(0, 6.283, 48)), np.sin(np.linspace(0, 6.283, 48))], 1) * r * k + p
        self.dark_or_glow([circ], col, 0.35 * e)
        hexr = r * k * 0.35
        for i in range(-2, 3):
            for j in range(-2, 3):
                c = p + [i * hexr * 1.5, (j + (i % 2) * 0.5) * hexr * 1.73]
                if np.linalg.norm(c - p) < r * k * 0.85:
                    hx = np.stack([np.cos(np.arange(7) * 1.047), np.sin(np.arange(7) * 1.047)], 1) * hexr * 0.9 + c
                    self.fr.add(2, [hx], col, 0.25 * e, kind="line", thick=1)
        self.light(P, col, 0.6 * e, r * 3)

    def fx_aura(self, l, a, rng, t0):
        d = float(l.get("dur", 2))
        if a > d and not l.get("persist"):
            return
        e = env(a, d, 0.1, 0.5) if not l.get("persist") else min(1.0, a / 0.1)
        size = float(l.get("size", 1.2))
        col = self.col(l)
        Wm = self.s.pose(self.tc)
        rp = self.s.root(self.tc)
        pts = [joint_world(Wm, j, J[j][2], rp, 0.0) for j in ("UpperTorso", "Head", "RightHand", "LeftHand",
                                                             "RightFoot", "LeftFoot", "LowerTorso")]
        for i, P in enumerate(pts[:2]):
            self.glow_pt(P, 0.9 * size, col, 0.14 * e)
        if l.get("persist"):     # an awakened form: a slow rune ring under the feet and flame tongues off the body
            F = rp * np.array([1, 0, 1]) + UP * 0.08
            rr = 3.2 * size
            q = annulus(self.cam, F, rr * 0.86, rr)
            if q:
                self.fr.add(1, q, col, 0.55 * e, blur=1)
            for k in range(8):
                th = a * 0.9 + k * 0.785
                P = F + np.array([math.cos(th) * rr * 0.93, 0, math.sin(th) * rr * 0.93])
                p, z, kk = self.px(P)
                if z > NEAR:
                    particle(self.fr, "glyph", p, 0.5 * kk, th, col, 0.8 * e, self.s.inv)
            tor = pts[0]
            for k in range(6):
                ph2 = (a * 1.8 + k / 6) % 1.0
                base = tor + rot_y(k * 60 + a * 40) @ (FWD * 0.9 * size)
                tip = base + UP * (1.5 + 3 * ph2) * size
                rb = ribbon(self.cam, np.stack([base, (base + tip) / 2 + RIGHT * 0.3 * math.sin(a * 7 + k), tip]),
                            0.35 * size * (1 - ph2) + 0.05)
                if rb:
                    if self.s.inv:      # ink / void forms smoke black instead of glowing
                        self.fr.blend([rb[0]], [0.0, 0.0, 0.01], 0.5 * e * (1 - ph2))
                    else:
                        self.fr.add(2, [rb[0]], col, 0.45 * e * (1 - ph2))
        n = 22
        ph = rng.u(0, 1, n)
        ji = rng.r.integers(0, len(pts), n)
        off = rng.sph(n)
        for i in range(n):
            q = (ph[i] + a * 1.4) % 1.0
            P = pts[ji[i]] + off[i] * 0.8 * size + UP * q * 4 * size
            p, z, k = self.px(P)
            if z > NEAR:
                particle(self.fr, "ember" if self.s.el == "fire" else self.s.motif if i % 3 else "spark", p,
                         0.45 * size * k * (1 - q), off[i][0] * 3, col, 0.9 * e * (1 - q), self.s.inv)
        self.light(rp, col, 0.35 * e, 10)

    def fx_burst(self, l, a, rng, t0):
        d = float(l.get("dur", 0.4)) + 0.5
        if a > d:
            return
        if l.get("anchor") == "front":
            P = self.s.anchor("feet", t0) + FWD * float(l.get("dist", 6)) + UP * 1.2
        else:
            P = self.s.anchor(l.get("anchor", "root"), t0)
        size = float(l.get("size", 2))
        col = self.s.col(l.get("color", "core"))
        e = 1 - eo(a / d)
        if not self.s.inv:
            self.glow_pt(P, size * (0.5 + 1.2 * eo(a / 0.2)), col, 0.9 * e)
            if a < 0.12:
                self.glow_pt(P, size * 0.8, [1, 1, 1], 1.0 * (1 - a / 0.12))
        if self.s.inv and a < 0.4:
            p, z, k = self.px(P)
            self.fr.disc(0, p, size * k * (0.5 + eo(a / 0.2)), [0, 0, 0], 0.9 * (1 - a / 0.4), soft=False)
        mot = l.get("motif", self.s.motif)
        self.spray(P, int(l.get("count", 12)), size * 7, size * 0.22, d, mot, self.s.col("main") if mot not in ("dust", "smoke") else [0.6, 0.56, 0.5], 1.0, rng, 0.45, age=a)
        self.light(P, col, 1.4 * e, size * 6)

    def fx_trail(self, l, a, rng, t0):
        d = float(l.get("dur", 0.3)) + 0.35
        if a > d:
            return
        w = float(l.get("width", 2))
        col = self.col(l)
        ts = np.linspace(max(t0, self.tc - 0.35), self.tc, 12)
        P = np.array([self.s.anchor("root", t) for t in ts])
        if np.linalg.norm(P[-1] - P[0]) > 0.5:
            e = env(a, d, 0.02, 0.3)
            rb = ribbon(self.cam, P, w * np.linspace(0.1, 1.0, 12))
            if rb:
                self.dark_or_glow([rb[0]], col, 0.9 * e, rim=False)
            rb = ribbon(self.cam, P, w * 0.35 * np.linspace(0.1, 1.0, 12))
            if rb and not self.s.inv:
                self.fr.add(2, [rb[0]], self.s.pal["core"], 1.2 * e)
            for i in range(10):
                q = rng.u(0, 1)
                Pp = P[int(q * 11)] + rng.sph(1)[0] * w
                p, z, k = self.px(Pp)
                if z > NEAR:
                    particle(self.fr, self.s.motif, p, 0.4 * k, q * 6, col, e * 0.9, self.s.inv)
        n_after = int(l.get("afterimages", 0))
        for i in range(n_after):
            ta = self.tc - 0.06 * (i + 1)
            if ta < t0:
                continue
            Wm = self.s.pose(ta)
            faces = []
            figure_boxes(Wm, self.s.root(ta), 0.0, 1.0, {}, "none", faces)
            for q, _, _, _, _ in faces:
                pq = poly3(self.cam, q)
                if pq is not None:
                    self.fr.add(2, [pq], col, 0.06 * (1 - i / max(n_after, 1)))

    def fx_tether(self, l, a, rng, t0):
        d = float(l.get("dur", 0.6)) + 0.15
        if a > d:
            return
        A = self.s.anchor(l.get("anchor", "hand_r"), self.tc)
        B = self.s.anchor("feet", t0) + FWD * float(l.get("dist", 10)) + UP * 2.5
        u = eo(a / 0.15)
        e = env(a, d, 0.02, 0.2)
        n = 26
        tt = np.linspace(0, u, n)
        sag = np.sin(tt * math.pi) * (1 - u) * 2
        P = A + (B - A) * tt[:, None] - UP * sag[:, None] + np.sin(tt * 18 + a * 20)[:, None] * RIGHT * 0.25
        col = self.col(l)
        w = float(l.get("width", 0.6))
        rb = ribbon(self.cam, P, w)
        if rb:
            self.dark_or_glow([rb[0]], col, 1.0 * e, rim=self.s.inv)
        for k in range(0, n, 3):
            self.glow_pt(P[k], w * 0.9, col, 0.6 * e)
        if l.get("hand"):
            self.glow_pt(P[-1], w * 4, col, 0.9 * e)
        self.light(P[-1], col, 0.6 * e, 8)

    def fx_summon(self, l, a, rng, t0):
        d = float(l.get("dur", 1.4)) + 0.3
        if a > d:
            return
        A = self.s.anchor("feet", t0) + FWD * float(l.get("dist", 6))
        cnt = int(l.get("count", 3))
        size = float(l.get("size", 1.2))
        col = self.col(l)
        e = env(a, d, 0.1, 0.4)
        q = annulus(self.cam, A, 0, 4 + cnt * 1.5 * eo(a / 0.3))
        if q:
            self.dark_or_glow(q, col, 0.6 * e, buf=1)
        Wm = idle_pose()
        for i in range(cnt):
            off = (i - (cnt - 1) / 2) * 4.0 * size
            rise = eo((a - 0.1 * i) / 0.5)
            P = A + RIGHT * off + FWD * (abs(off) * -0.3 + a * 10) + UP * (-6 * size * (1 - rise))
            faces = []
            figure_boxes(Wm, P, 0.0, size * 1.1, {}, "spear" if i % 2 else "sword_shield", faces)
            for qf, _, _, _, _ in faces:
                pq = poly3(self.cam, qf)
                if pq is not None:
                    self.fr.add(2, [pq], col, 0.08 * e * rise)
            self.light(P, col, 0.3 * e, 6)

    def fx_meteor(self, l, a, rng, t0):
        cnt = int(l.get("count", 6))
        R = float(l.get("radius", 10))
        size = float(l.get("size", 2))
        C0 = self.s.anchor("feet", t0) + FWD * float(l.get("dist", 10))
        col = self.col(l)
        for i in range(cnt):
            r2 = RNG(int(rng.r.integers(1 << 30)))
            ti = i * 0.09
            b = a - ti
            if b < 0:
                continue
            tgt = C0 + np.array([r2.u(-R, R), 0, r2.u(-R, R)])
            src = tgt + np.array([r2.u(-20, 20), 70, 40])
            tf = 0.42
            if b < tf:
                u = b / tf
                P = src + (tgt - src) * u
                tr = ribbon(self.cam, np.array([src + (tgt - src) * max(0, u - 0.25), P]), [0.2, size * 1.4])
                if tr:
                    self.fr.add(2, [tr[0]], col, 0.9)
                self.glow_pt(P, size * 1.2, col, 1.1)
                self.glow_pt(P, size * 0.5, [1, 1, 1], 1.0)
            else:
                self._impact(tgt + UP * 0.4, size * 1.2, col, b - tf, r2)

    def fx_lightning(self, l, a, rng, t0):
        d = float(l.get("dur", 0.35)) + 0.25
        if a > d:
            return
        cnt = int(l.get("count", 2))
        C0 = self.s.anchor("feet", t0) + FWD * float(l.get("dist", 8))
        col = self.s.col(l.get("color", "core"))
        e = env(a, d, 0.01, 0.2)
        frame_seed = int(a * 30)
        for i in range(cnt):
            r2 = RNG(self.s.seed + i * 7 + frame_seed * 131)
            tgt = C0 + np.array([r2.u(-8, 8), 0, r2.u(-8, 8)]) * (1 if i else 0.3)
            src = tgt + np.array([r2.u(-10, 10), 90, r2.u(-10, 10)]) if l.get("sky") else \
                self.s.anchor("hand_r", self.tc)
            P = jag(src, tgt, r2, 12, 0.08)
            q = line3(self.cam, P)
            if q is not None:
                self.fr.add(2, [q], col, 1.6 * e, kind="line", thick=3)
                self.fr.add(2, [q], self.s.col("main"), 0.8 * e, kind="line", thick=9, blur=2)
            self.light(tgt, col, 1.5 * e, 30)
            self._impact(tgt + UP * 0.3, 1.5, col, min(a, 0.3), r2)
        if a < 0.1:
            self.fr.flash = np.maximum(self.fr.flash, col * 0.25)

    def fx_cracks(self, l, a, rng, t0):
        d = float(l.get("dur", 1.2)) + 0.4
        if a > d:
            return
        if l.get("anchor") == "front":
            A = self.s.anchor("feet", t0) + FWD * float(l.get("dist", 4))
        else:
            A = self.s.anchor("feet", t0)
        R = float(l.get("radius", 12))
        u = eo(a / 0.3)
        e = env(a, d, 0.02, 0.6)
        col = self.col(l)
        n = 9
        polys = []
        for i in range(n):
            th = i / n * 6.283 + rng.u(-0.3, 0.3)
            L = R * rng.u(0.55, 1.0) * u
            m = 7
            ts = np.linspace(0, 1, m)
            wig = rng.u(-0.25, 0.25, m)
            pts = np.stack([A[0] + np.cos(th + wig) * ts * L, np.full(m, 0.09), A[2] + np.sin(th + wig) * ts * L], 1)
            q = line3(self.cam, pts)
            if q is not None:
                polys.append(q)
            if i % 2 == 0:
                th2 = th + rng.u(0.3, 0.7)
                b0 = pts[3]
                pts2 = np.stack([b0[0] + np.cos(th2) * ts * L * 0.4, np.full(m, 0.09), b0[2] + np.sin(th2) * ts * L * 0.4], 1)
                q = line3(self.cam, pts2)
                if q is not None:
                    polys.append(q)
        if polys:
            self.fr.blend(polys, [0.02, 0.02, 0.03], 0.8 * e, kind="line", thick=4)
            self.fr.add(1, polys, np.clip(col * 1.5, 0, 3), 1.0 * e, kind="line", thick=2)
        self.light(A, col, 0.7 * e, R)

    def fx_debris(self, l, a, rng, t0):
        d = float(l.get("dur", 0.9)) + 0.5
        if a > d:
            return
        if l.get("anchor") == "front":
            A = self.s.anchor("feet", t0) + FWD * float(l.get("dist", 4))
        else:
            A = self.s.anchor("feet", t0)
        n = int(l.get("count", 10))
        size = float(l.get("size", 1))
        dirs = rng.sph(n, 0.85)
        sp = rng.u(12, 30, n)
        rs = rng.u(0.5, 1.3, n)
        for i in range(n):
            v = dirs[i] * sp[i] + UP * 8
            P = A + v * a - UP * 0.5 * GRAV * 0.55 * a * a
            if P[1] < 0:
                continue
            ax = nrm(dirs[i][::-1] + 0.1)
            M = rot_axis(ax, a * 8 + i) * size * rs[i] * 1.6
            self.s._debris_faces.append((M, P, (0.42, 0.38, 0.34)))

    def fx_spikes(self, l, a, rng, t0):
        d = float(l.get("dur", 1.0)) + 0.4
        if a > d:
            return
        A = self.s.anchor("feet", t0)
        n = int(l.get("count", 6))
        L = float(l.get("length", 20))
        hgt = float(l.get("height", 5))
        col = self.col(l)
        e = env(a, d, 0.02, 0.4)
        ring = l.get("pattern") == "ring"
        for i in range(n):
            if ring:
                th = i / n * 6.283
                P = A + np.array([math.cos(th), 0, math.sin(th)]) * L * 0.5
            else:
                P = A + FWD * (4 + (L - 4) * (i + 0.5) / n) + RIGHT * rng.u(-1.5, 1.5)
            b = a - (i / n) * 0.25
            if b < 0:
                continue
            h = hgt * (0.7 + 0.6 * rng.u()) * eo(b / 0.12) * (1 - ei(max(0, a - d + 0.4) / 0.4))
            wv = hgt * 0.28
            lean = rng.sph(1)[0] * 0.25
            tip = P + (UP + lean) * h
            base = [P + RIGHT * wv, P + FWD * wv, P - RIGHT * wv, P - FWD * wv]
            for k in range(4):
                tri = poly3(self.cam, np.array([base[k], base[(k + 1) % 4], tip]))
                if tri is not None:
                    shade = 0.55 + 0.45 * (k % 2)
                    if self.s.el in ("earth",):
                        self.fr.blend([tri], np.array([0.45, 0.4, 0.36]) * shade, 1.0 * e)
                        self.fr.add(2, [tri], col, 0.25 * e, kind="line", thick=1, closed=True)
                    else:
                        self.dark_or_glow([tri], col * shade, 0.8 * e, thick=1)
            if b < 0.3:
                self.spray(P, 6, 10, 0.4, 0.5, "dust" if self.s.el == "earth" else self.s.motif, col, 0.8, rng, 0.8, age=b)
            self.light(P, col, 0.4 * e, hgt * 2)

    def fx_cyclone(self, l, a, rng, t0):
        d = float(l.get("dur", 0.8)) + 0.3
        if a > d:
            return
        A = self.s.anchor("feet", self.tc)
        R = float(l.get("radius", 8))
        hgt = float(l.get("height", 10))
        col = self.col(l)
        e = env(a, d, 0.06, 0.3)
        for k in range(9):
            ph = k / 9 * 6.283
            ts = np.linspace(0, 1, 18)
            th = ph + a * 9 + ts * 2.6
            rr = R * (0.45 + 0.55 * ts)
            P = np.stack([A[0] + np.cos(th) * rr, ts * hgt, A[2] + np.sin(th) * rr], 1)
            rb = ribbon(self.cam, P, 0.5 + ts * 0.8)
            if rb:
                self.dark_or_glow([rb[0]], col, 0.55 * e, rim=False)
        self.spray(A + UP * hgt * 0.4, 14, R * 1.5, 0.5, 0.6, self.s.motif, col, 0.9 * e, rng, 0.3, age=(a % 0.6))
        self.light(A, col, 0.8 * e, R * 1.5)

    def fx_flash(self, l, a, rng, t0):
        d = float(l.get("dur", 0.2))
        if a > d + 0.15:
            return
        k = float(l.get("intensity", 0.4)) * (1 - a / (d + 0.15))
        if self.s.outer:
            self.fr.dark = max(self.fr.dark, k)
        else:
            self.fr.flash = np.maximum(self.fr.flash, self.s.pal["core"] * k * 0.8)

    def fx_darken(self, l, a, rng, t0):
        d = float(l.get("dur", 1.0))
        k = float(l.get("intensity", 0.5)) * env(a, d, 0.25, 0.5)
        if self.s.outer:
            k = min(0.95, k * 1.8)
        self.fr.dark = max(self.fr.dark, k)

    def fx_shake(self, l, a, rng, t0):
        d = float(l.get("dur", 0.4))
        if a <= d:
            self.fr.shake = max(self.fr.shake, float(l.get("intensity", 0.4)) * (1 - a / d))

    def fx_lift(self, l, a, rng, t0):
        d = float(l.get("dur", 1.0)) + 0.2
        if a > d:
            return
        A = self.s.anchor("feet", t0)
        R = float(l.get("radius", 20))
        n = int(l.get("count", 24))
        col = self.col(l)
        rad = R * np.sqrt(rng.u(0.05, 1, n))
        th = rng.u(0, 6.283, n)
        ph = rng.u(0, 0.6, n)
        sz = rng.u(0.4, 1.4, n)
        for i in range(n):
            b = a - ph[i]
            if b < 0:
                continue
            hgt = b * b * 14 + b * 3
            P = A + np.array([math.cos(th[i] + b * 0.6) * rad[i], hgt, math.sin(th[i] + b * 0.6) * rad[i]])
            p, z, k = self.px(P)
            if z > NEAR:
                m = "rock" if i % 3 == 0 else self.s.motif
                particle(self.fr, m, p, sz[i] * k * (1.2 if m == "rock" else 0.4), b * 3 + i, col, 0.95, self.s.inv)
        q = annulus(self.cam, A, 0, R * (0.3 + 0.7 * eo(a / d)))
        if q:
            self.fr.add(1, q, col, 0.18)
        self.light(A, col, 0.6 * a / d, R)
        self.fr.shake = max(self.fr.shake, 0.08 * a / d)

    def fx_rays(self, l, a, rng, t0):
        d = float(l.get("dur", 1.6))
        if a > d:
            return
        A = self.s.anchor("feet", t0)
        R = float(l.get("radius", 20))
        n = int(l.get("count", 7))
        hgt = float(l.get("height", 160))
        col = self.s.col(l.get("color", "core"))
        e = env(a, d, 0.05, 0.8)
        for i in range(n):
            th = rng.u(0, 6.283)
            rr = R * math.sqrt(rng.u(0, 1))
            P0 = A + np.array([math.cos(th) * rr, 0, math.sin(th) * rr])
            w = rng.u(1.5, 4.0) * (1 + R / 60)
            rb = ribbon(self.cam, np.array([P0, P0 + UP * hgt + np.array([rng.u(-15, 15), 0, rng.u(-15, 15)])]),
                        [w, w * 3.5])
            if rb:
                if self.s.inv:
                    self.fr.blend([rb[0]], [0, 0, 0], 0.6 * e)
                else:
                    self.fr.add(2, [rb[0]], col, 0.16 * e, blur=2)

    def fx_field(self, l, a, rng, t0):
        d = float(l.get("dur", 3.0))
        if a > d:
            return
        A = self.s.anchor("feet", t0)
        R = float(l.get("radius", 30)) * eo(a / 0.5)
        col = self.col(l)
        if float(np.max(col) - np.min(col)) < 0.25 * max(float(np.max(col)), 1e-3):
            col = vivid(self.s.pal)        # a white ground wash just bleaches the arena
        e = env(a, d, 0.1, 1.2)
        el = self.s.el
        q = annulus(self.cam, A, 0, R)
        if q:
            if self.s.inv:
                self.fr.blend(q, [0, 0, 0], 0.42 * e, blur=3)
            else:
                self.fr.add(1, q, col, 0.11 * e, blur=3)
                qr = annulus(self.cam, A, R * 0.96, R)
                if qr:
                    self.fr.add(1, qr, col, 0.6 * e, blur=1)
        # element-specific aftermath scattered over the area
        r2 = RNG(self.s.seed + 99)
        m = 26
        rad = R * np.sqrt(r2.u(0.02, 1, m))
        th = r2.u(0, 6.283, m)
        for i in range(m):
            P = A + np.array([math.cos(th[i]) * rad[i], 0.1, math.sin(th[i]) * rad[i]])
            p, z, k = self.px(P)
            if z <= NEAR:
                continue
            fl = 0.6 + 0.4 * math.sin(a * 13 + i * 2.1)
            if el in ("fire", "light", "wealth", "arcane", "sound", "venom") and not self.s.inv:
                hgt = (1.5 + 2.5 * fl) * (1 + R / 80)
                tongue = np.array([p + [-0.5 * hgt * k * 0.35, 0], p + [0, -hgt * k], p + [0.5 * hgt * k * 0.35, 0]])
                self.fr.add(2, [tongue], col, 0.7 * e * fl)
                self.fr.disc(1, p, hgt * k * 0.6, col, 0.25 * e)
            elif el in ("ice",):
                tri = np.array([p + [-0.6 * k, 0], p + [0, -3.5 * k * fl], p + [0.6 * k, 0]])
                self.fr.add(2, [tri], col, 0.6 * e)
            elif el in ("lightning",):
                if (i + int(a * 20)) % 5 == 0:
                    P2 = P + np.array([r2.u(-4, 4), 0, r2.u(-4, 4)])
                    qq = line3(self.cam, jag(P, P2 + UP * 0.2, RNG(i + int(a * 30)), 6, 0.2))
                    if qq is not None:
                        self.fr.add(2, [qq], col, 1.2 * e, kind="line", thick=2)
            elif el in ("water", "mist", "wind"):
                self.fr.disc(1, p, 2.5 * k * fl, col, 0.25 * e)
            elif el in ("nature",):
                particle(self.fr, "petal" if i % 2 else "leaf", p, 0.7 * k, i, col if i % 2 else [0.3, 0.7, 0.3], 0.9 * e)
            elif el in ("earth",):
                particle(self.fr, "rock", p, 0.9 * k, i, [0.45, 0.4, 0.35], e)
            else:
                particle(self.fr, self.s.motif, p, 0.6 * k, i + a, col, 0.8 * e, self.s.inv)
        self.light(A, col, 0.7 * e, R)


# ------------------------------------------------------------------------------------------------ poses for spirits
def make_pose(rots, rp=None):
    """Rig world matrices from per-joint (rx, ry, rz) degrees (same maths as Clip.pose)."""
    Wd = {}
    for j in ORDER:
        parent, piv = J[j][0], np.array(J[j][1], float)
        Wp = Wd[parent] if parent else np.eye(4)
        r = rots.get(j, (0, 0, 0))
        p = (rp or {}).get(j, (0, 0, 0))
        T = VC._tr(p) @ VC._rot("X", r[0]) @ VC._rot("Y", r[1]) @ VC._rot("Z", r[2])
        Wd[j] = Wp @ VC._tr(piv) @ T @ VC._tr(-piv)
    return Wd


@lru_cache(maxsize=4)
def idle_pose():
    return make_pose({"RightUpperArm": (0, 0, -8), "LeftUpperArm": (0, 0, 8)})


def run_pose(ph, arms=True):
    s = math.sin(ph)
    return make_pose({"UpperTorso": (-12, 0, 0), "RightUpperLeg": (45 * s, 0, 0), "LeftUpperLeg": (-45 * s, 0, 0),
                      "RightLowerLeg": (-40 * max(0, -s), 0, 0), "LeftLowerLeg": (-40 * max(0, s), 0, 0),
                      "RightUpperArm": (-40 * s + (60 if arms else 0), 0, 0), "LeftUpperArm": (40 * s, 0, 0),
                      "RightLowerArm": (30, 0, 0), "LeftLowerArm": (30, 0, 0)})


def slam_pose(u):
    """Giant spirit: arms rise overhead (u 0..0.8) then crash down (0.8..1)."""
    up = eio(u / 0.8)
    down = eo((u - 0.8) / 0.2) if u > 0.8 else 0.0
    ang = 175 * up - 120 * down
    return make_pose({"UpperTorso": (8 * up - 25 * down, 0, 0), "RightUpperArm": (ang, 0, -10),
                      "LeftUpperArm": (ang, 0, 10), "RightLowerArm": (20, 0, 0), "LeftLowerArm": (20, 0, 0),
                      "RightUpperLeg": (20 * down, 0, 0), "LeftUpperLeg": (-15 * down, 0, 0)})


# ------------------------------------------------------------------------------------------------ hero set-pieces
def ribbon2(cam, P, widths):
    """Like ribbon() but returns the centre line and both screen edges (for scales, spikes, heads)."""
    P = np.asarray(P, float)
    c = cam.cs(P)
    keep = c[:, 2] > NEAR
    if keep.sum() < 3:
        return None
    c = c[keep]
    w = np.broadcast_to(np.asarray(widths, float), (len(P),))[keep]
    s = cam.proj_cs(c)
    pw = w * FOC / np.maximum(c[:, 2], NEAR) * 0.5
    d = np.gradient(s, axis=0)
    n = np.stack([-d[:, 1], d[:, 0]], 1)
    n = n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-6)
    return s, s + n * pw[:, None], s - n * pw[:, None], pw, keep


def bez(P0, P1, P2, P3, v):
    v = np.asarray(v, float)[..., None]
    return (1 - v) ** 3 * P0 + 3 * (1 - v) ** 2 * v * P1 + 3 * (1 - v) * v * v * P2 + v ** 3 * P3


class HeroFX:
    """The hero set-piece of one ability (recipe layer fx = "hero")."""

    def __init__(self, fx, l, a, rng, t0):
        self.fx, self.l, self.a, self.rng, self.t0 = fx, l, a, rng, t0
        self.s, self.fr, self.cam = fx.s, fx.fr, fx.cam
        self.size = float(l.get("size", 30))
        self.st = float(l.get("strike", 0.5))
        self.dur = float(l.get("dur", 2.0))
        self.C0 = self.s.anchor("feet", t0)
        self.dist = float(l.get("dist", 0))
        self.T = self.C0 + FWD * self.dist
        self.col = self.s.col(l.get("color", "main"))
        self.col2 = self.s.col(l.get("color2", "second"))
        self.core = self.s.pal["core"]
        self.e = env(a, self.dur, 0.12, 0.6)
        self.q = a / max(self.st, 1e-3)

    def spirit(self, polys, a=1.0, fill=0.5, thick=2, col=None):
        col = self.col if col is None else col
        polys = [p for p in polys if p is not None]
        if not polys:
            return
        a *= self.e
        if self.s.inv:
            self.fr.blend(polys, [0.0, 0.0, 0.01], min(0.94, a))
            self.fr.add(2, polys, self.s.pal["rim"], a * (0.9 if self.s.outer else 0.8), kind="line",
                        thick=1 if self.s.outer else thick, closed=True)
        else:
            self.fr.blend(polys, col * 0.35, fill * a * 0.8)
            self.fr.add(2, polys, col, fill * a * 0.6)
            self.fr.add(2, polys, np.clip(col * 1.7, 0, 3), a, kind="line", thick=thick, closed=True)

    def strike_fx(self, P, scale, ring=True):
        b = self.a - self.st
        if b < 0 or b > 1.4:
            return
        self.fx._impact(P + UP * 0.5, scale, self.col, b, self.rng, big=True)
        if ring:
            rr = scale * (2 + 9 * eo(b / 0.7))
            q = annulus(self.cam, P, rr * 0.9, rr)
            if q:
                self.fr.add(1, q, self.col2, 1.2 * (1 - b / 1.4))
        if b < 0.12:
            if self.s.outer:
                self.fr.dark = max(self.fr.dark, 0.5)
            else:
                self.fr.flash = np.maximum(self.fr.flash, self.core * 0.35)
        if b < 0.5:
            self.fr.shake = max(self.fr.shake, 0.9 * (1 - b / 0.5))
        self.s.dust.append((P, scale, b))

    def shadow(self, P, r, k):
        q = poly3(self.cam, ground_circle(self.cam, np.array([P[0], 0, P[2]]), r, 40, 0.09))
        if q is not None:
            self.fr.blend([q], [0, 0, 0], clamp(k, 0, 0.6), blur=3)

    def draw(self):
        fn = getattr(self, "h_" + self.l.get("shape", "emblem"), None)
        if fn:
            fn()

    # ---------------------------------------------------------------------------------------- creatures
    def h_serpent(self):
        L, a = self.size, self.a
        thick = clamp(L * 0.075, 2.5, 15)
        dragon = self.l.get("species") in ("dragon",)
        vine = self.l.get("species") == "vine"
        side = RIGHT if self.dist > 0 else nrm(RIGHT - FWD * 0.3)
        T = self.T if self.dist > 0 else self.C0 + FWD * L * 0.25
        P0 = self.C0 - FWD * L * 0.22 + side * L * 0.25 + UP * -6
        P1 = self.C0 - FWD * L * 0.15 + side * L * 0.1 + UP * L * 0.55
        P2 = T - FWD * L * 0.05 + UP * L * 0.5 - side * L * 0.1
        plen = np.linalg.norm(P1 - P0) + np.linalg.norm(P2 - P1) + np.linalg.norm(T - P2)

        def path(v):
            v = np.atleast_1d(v)
            out = np.empty((len(v), 3))
            lo, hi, mid = v < 0, v > 1, (v >= 0) & (v <= 1)
            out[mid] = bez(P0, P1, P2, T, v[mid])
            out[lo] = P0 + UP[None] * (v[lo] * plen)[:, None]
            dv = nrm(T - P2)
            out[hi] = T + (dv + UP * -0.6)[None] * ((v[hi] - 1) * plen)[:, None]
            return out
        vh = 1.0 * eio(min(self.q, 1.0)) + max(0.0, self.q - 1.0) * 0.35
        frac = min(0.95, L / plen)
        n = 48
        us = np.linspace(0, 1, n)
        v = vh - us * frac
        P = path(v)
        tang = np.gradient(P, axis=0)
        sdir = nrm(np.cross(tang, UP))
        P = P + sdir * (np.sin(v * 16 - a * 9) * thick * 1.1)[:, None]
        prof = np.interp(us, [0, 0.06, 0.25, 0.6, 1.0], [1.1, 0.9, 1.15, 0.8, 0.12]) * thick
        vis = P[:, 1] > -0.3
        if vis.sum() < 4:
            if self.q > 1:
                self.strike_fx(T, L * 0.05)
            return
        idx = np.where(vis)[0]
        r2 = ribbon2(self.cam, P[idx], prof[idx])
        if r2 is None:
            return
        s, ea, eb, pw, keep = r2
        body = np.concatenate([ea, eb[::-1]], 0)
        if vine:
            self.spirit([body], fill=0.7, col=np.array([0.25, 0.6, 0.25]))
        else:
            self.spirit([body], fill=0.55)
        # scales / ridge
        for k in range(2, len(s) - 2, 3):
            if self.s.inv:
                break
            self.fr.add(2, [np.stack([ea[k], s[k + 1], eb[k]])], self.col2, 0.5 * self.e, kind="line", thick=1)
        if dragon:
            for k in range(3, len(s) - 4, 3):
                tip = ea[k] + (ea[k] - s[k]) * 0.9
                self.spirit([np.stack([ea[k - 1], tip, ea[k + 1]])], fill=0.8, thick=1)
        # head
        if idx[0] == 0 and keep[0]:
            hp = s[0]
            d = s[0] - s[min(3, len(s) - 1)]
            d = d / max(np.linalg.norm(d), 1e-6)
            nn = np.array([-d[1], d[0]])
            k = pw[0] * 2.0
            mouth = 0.35 if 0.7 < self.q < 1.25 else 0.08
            head = np.array([hp - d * k * 0.6 + nn * k * 0.8, hp + d * k * 1.6 + nn * k * 0.25,
                             hp + d * k * 1.9 + nn * k * (0.05 + mouth * 0.3), hp + d * k * 0.9,
                             hp + d * k * 1.8 - nn * k * (0.15 + mouth), hp + d * k * 1.4 - nn * k * 0.45,
                             hp - d * k * 0.6 - nn * k * 0.8])
            self.spirit([head], fill=0.75)
            for sg in (1, -1):
                eye = hp + d * k * 0.55 + nn * k * 0.42 * sg
                self.fr.disc(2, eye, max(1.5, k * 0.14), self.core if not self.s.inv else self.s.pal["rim"], 1.4 * self.e)
            if dragon:
                for sg in (1, -1):
                    horn = np.array([hp + nn * k * 0.5 * sg, hp - d * k * 1.8 + nn * k * 1.3 * sg,
                                     hp - d * k * 0.2 + nn * k * 0.35 * sg])
                    self.spirit([horn], fill=0.9, thick=1)
                    wh = np.array([hp + d * k * 1.5 + nn * k * 0.3 * sg + (-d * k * 0.9 + nn * k * 0.9 * sg) * t
                                   + nn * k * 0.4 * math.sin(t * 5 + a * 8) for t in np.linspace(0, 2.4, 10)])
                    self.fr.add(2, [wh], self.col2, 0.8 * self.e, kind="line", thick=1.5)
            self.fx.light(P[0], self.col, 1.2 * self.e, thick * 6)
        for k in range(0, len(idx), 6):
            pp, z, kk = self.cam.px(P[idx[k]])
            if z > NEAR:
                particle(self.fr, self.s.motif, pp + self.rng.u(-1, 1, 2) * pw[min(k, len(pw) - 1)],
                         thick * 0.25 * kk, a * 4 + k, self.col2, 0.8 * self.e, self.s.inv)
        if self.q >= 1:
            self.strike_fx(T, L * 0.05)

    def h_bird(self):
        S, a = self.size, self.a
        sp = self.l.get("species", "eagle")
        if self.dist > 0:
            S0 = self.C0 - FWD * S * 0.4 + UP * S * 0.9 + RIGHT * S * 0.5
            M = self.C0 + FWD * self.dist * 0.35 + UP * S * 0.75 - RIGHT * S * 0.2
            Tg = self.T + UP * 2.5
            if self.q <= 1:
                u = eio(self.q)
                pos = bez(S0, M, Tg + UP * S * 0.4, Tg, u)
                pos2 = bez(S0, M, Tg + UP * S * 0.4, Tg, min(1, u + 0.03))
            else:
                b = (self.q - 1) * self.st
                pos = Tg + FWD * S * 0.8 * b + UP * S * 1.2 * b * b
                pos2 = pos + FWD + UP * 2 * b
            flap = 0.9 if 0.55 < self.q < 1.0 else 0.55 * math.sin(a * 10)
        else:
            th = a * 2.0
            rr = S * 0.55
            hgt = S * 0.25 + 8
            pos = self.C0 + np.array([math.cos(th) * rr, hgt, math.sin(th) * rr])
            pos2 = self.C0 + np.array([math.cos(th + 0.05) * rr, hgt, math.sin(th + 0.05) * rr])
            flap = 0.6 * math.sin(a * 7) if abs(self.q - 1) > 0.15 else -0.8
        f = nrm(pos2 - pos)
        r = nrm(np.cross(f, UP))
        u = np.cross(r, f)
        wing = np.array([(0.02, 0.07), (0.16, 0.09), (0.32, 0.05), (0.5, -0.02), (0.46, -0.06), (0.41, -0.1),
                         (0.36, -0.06), (0.31, -0.12), (0.26, -0.07), (0.2, -0.13), (0.14, -0.08), (0.02, -0.06)])
        if sp == "owl":
            wing = wing * [0.85, 1.25]
        polys = []
        for sg in (1, -1):
            x, y = wing[:, 0] * S, wing[:, 1] * S
            P = pos + (r * sg)[None] * (x * math.cos(flap))[:, None] + u[None] * (x * math.sin(flap))[:, None] + \
                f[None] * y[:, None]
            polys.append(poly3(self.cam, P))
        body = np.array([pos + f * S * 0.17, pos + f * S * 0.08 + r * S * 0.05, pos - f * S * 0.15 + r * S * 0.035,
                         pos - f * S * 0.15 - r * S * 0.035, pos + f * S * 0.08 - r * S * 0.05])
        tl = 0.3 if sp not in ("phoenix", "swan") else 0.2
        tail = np.array([pos - f * S * 0.13 + r * S * 0.03, pos - f * S * tl + r * S * 0.09,
                         pos - f * S * (tl + 0.03), pos - f * S * tl - r * S * 0.09, pos - f * S * 0.13 - r * S * 0.03])
        head = pos + f * S * 0.2 + (u * S * 0.06 if sp == "swan" else 0)
        beak = np.array([head + f * S * 0.03 + r * S * 0.02, head + f * S * 0.1, head + f * S * 0.03 - r * S * 0.02])
        for p in polys:
            self.spirit([p], fill=0.55)
        self.spirit([poly3(self.cam, body), poly3(self.cam, tail)], fill=0.8)
        hp, z, k = self.cam.px(head)
        if z > NEAR:
            self.fr.disc(2 if not self.s.inv else 0, hp, S * 0.05 * k * (1.4 if sp == "owl" else 1),
                         self.col if not self.s.inv else [0, 0, 0], 1.0 * self.e, soft=False)
            self.fr.disc(2, hp + [k * S * 0.01, -k * S * 0.01], max(1.2, S * 0.012 * k), self.core, 1.5 * self.e)
        self.spirit([poly3(self.cam, beak)], fill=0.9, thick=1, col=np.array([1.0, 0.75, 0.3]))
        if sp == "phoenix" or self.s.el == "fire":
            for j in range(3):
                ts = np.linspace(0, 1, 14)
                trail = pos[None] - f[None] * (S * (0.2 + 0.7 * ts))[:, None] + \
                    (r * (j - 1) * S * 0.08)[None] * ts[:, None] + \
                    u[None] * (np.sin(ts * 6 + a * 9 + j) * S * 0.05)[:, None]
                rb = ribbon(self.cam, trail, S * 0.05 * (1 - ts) + 0.2)
                if rb:
                    self.fr.add(2, [rb[0]], self.col2 if j % 2 else self.col, 0.9 * self.e)
        self.fx.light(pos, self.col, 1.0 * self.e, S)
        self.fx.spray(pos, 8, S * 0.2, S * 0.012, 0.5, "feather" if self.s.motif in ("feather",) or sp != "phoenix"
                      else "ember", self.col2, 0.9 * self.e, self.rng, 0.3, age=(a * 3) % 0.5)
        if self.q >= 1:
            self.strike_fx(self.T, S * 0.06)

    def h_beast(self):
        h, a = self.size, self.a
        sp = self.l.get("species", "wolf")
        x0 = -1.2 * h
        xs = self.dist + 0.5 * h
        if self.q <= 1:
            x = x0 + (self.dist - x0) * eo(self.q ** 0.9)
        else:
            x = self.dist + (xs - self.dist) * eo((self.q - 1) * 2)
        pounce = 0.0
        if 0.75 < self.q < 1.05:
            w = (self.q - 0.75) / 0.3
            pounce = 4 * w * (1 - w) * h * 0.45
        bob = abs(math.sin(a * 11)) * h * 0.06
        base = self.C0 + FWD * x + UP * (bob + pounce) + RIGHT * h * 0.15
        ph = a * 11
        for ghost, ga in ((0.0, 1.0), (0.09, 0.35), (0.18, 0.15)):
            bb = base - FWD * ghost * (self.dist + 1.2 * h) / max(self.st, 0.2)
            self._beast_at(bb, h, sp, ph - ghost * 11, ga)
        self.fx.light(base + UP * h * 0.6, self.col, 1.0 * self.e, h * 3)
        self.fx.spray(base, 6, h * 0.5, h * 0.03, 0.5, "dust", np.array([0.6, 0.55, 0.5]), 0.6, self.rng, 0.6,
                      age=(a * 4) % 0.5)
        if self.q >= 1:
            self.strike_fx(self.T, h * 0.18)

    def _beast_at(self, base, h, sp, ph, ga):
        f, u = FWD, UP

        def W2(pts):
            pts = np.asarray(pts, float)
            return poly3(self.cam, base[None] + f[None] * (pts[:, 0] * h)[:, None] + u[None] * (pts[:, 1] * h)[:, None])
        bl, bh = 0.55, 0.22
        if sp in ("elephant", "bear", "ox"):
            bl, bh = 0.6, 0.3
        if sp == "frog":
            bl, bh = 0.4, 0.25
        th = np.linspace(0, 6.283, 18)
        body = W2(np.stack([np.cos(th) * bl, 0.72 + np.sin(th) * bh], 1))
        hx, hy = 0.72, 1.02
        if sp in ("horse",):
            hx, hy = 0.78, 1.2
        if sp in ("elephant", "bear", "boar", "frog", "tortoise"):
            hx, hy = 0.62, 0.86
        neck = W2([(bl * 0.6, 0.85), (hx - 0.05, hy + 0.1), (hx + 0.05, hy - 0.12), (bl * 0.8, 0.6)])
        if sp in ("wolf", "fox", "lion"):
            head = W2([(hx - 0.12, hy + 0.12), (hx + 0.1, hy + 0.1), (hx + 0.38, hy - 0.04), (hx + 0.36, hy - 0.12),
                       (hx + 0.05, hy - 0.16), (hx - 0.1, hy - 0.08)])
        elif sp == "horse":
            head = W2([(hx - 0.08, hy + 0.12), (hx + 0.1, hy + 0.08), (hx + 0.38, hy - 0.22), (hx + 0.3, hy - 0.3),
                       (hx - 0.05, hy - 0.1)])
        else:
            head = W2(np.stack([hx + np.cos(th) * 0.2, hy + np.sin(th) * 0.18], 1))
        parts = [body, neck, head]
        if sp == "lion":
            parts.append(W2(np.stack([hx + np.cos(th) * 0.3, hy + np.sin(th) * 0.32], 1)))
        if sp in ("wolf", "fox", "lion", "horse", "bear", "monkey"):
            parts.append(W2([(hx - 0.06, hy + 0.1), (hx - 0.02, hy + 0.32), (hx + 0.06, hy + 0.12)]))
        if sp == "fox":
            for k in range(3):
                parts.append(W2([(-bl, 0.8), (-bl - 0.35, 0.95 + 0.2 * k + 0.08 * math.sin(ph + k)),
                                 (-bl - 0.6, 1.0 + 0.25 * k), (-bl - 0.2, 0.7)]))
        elif sp == "elephant":
            parts.append(W2([(hx + 0.15, hy), (hx + 0.32, hy - 0.4), (hx + 0.26, hy - 0.75), (hx + 0.2, hy - 0.72),
                             (hx + 0.22, hy - 0.42), (hx + 0.05, hy - 0.08)]))
            parts.append(W2(np.stack([hx - 0.12 + np.cos(th) * 0.16, hy - 0.02 + np.sin(th) * 0.22], 1)))
        elif sp in ("boar", "ox"):
            parts.append(W2([(hx + 0.12, hy - 0.05), (hx + 0.36, hy + (0.2 if sp == "ox" else 0.05)),
                             (hx + 0.16, hy - 0.12)]))
        elif sp == "tortoise":
            parts.append(W2(np.stack([np.cos(th[:10] / 2) * 0.62, 0.62 + np.sin(th[:10] / 2) * 0.48], 1)))
        else:
            parts.append(W2([(-bl, 0.82), (-bl - 0.35, 0.98 + 0.06 * math.sin(ph)), (-bl - 0.4, 0.94),
                             (-bl - 0.05, 0.74)]))
        self.spirit(parts, a=ga, fill=0.6)
        legs = []
        for hip, off in ((bl * 0.62, 0.0), (bl * 0.55, 1.4), (-bl * 0.62, 3.1), (-bl * 0.55, 4.6)):
            sw = math.sin(ph + off) * 0.55
            knee = (hip + math.sin(sw) * 0.25, 0.55 - math.cos(sw) * 0.25)
            paw = (knee[0] + math.sin(sw * 0.4) * 0.28, max(0.0, knee[1] - 0.3))
            legs.append(W2([(hip, 0.62), knee, paw]))
        legs = [lg for lg in legs if lg is not None]
        if legs:
            k = FOC / max(self.cam.cs(base)[0][2], NEAR)
            if self.s.inv:
                self.fr.blend(legs, [0, 0, 0], 0.9 * self.e * ga, kind="line", thick=max(2, h * 0.09 * k))
            else:
                self.fr.add(2, legs, self.col, 0.8 * self.e * ga, kind="line", thick=max(2, h * 0.09 * k))
        hp, z, k = self.cam.px(base + f * (hx + 0.1) * h + u * (hy + 0.03) * h)
        if z > NEAR:
            self.fr.disc(2, hp, max(1.5, 0.04 * h * k), self.core if not self.s.inv else self.s.pal["rim"],
                         1.6 * self.e * ga)

    def h_giant(self):
        sz, a = self.size, self.a
        sc = sz / 5.4
        avatar = self.l.get("species") == "avatar"
        if avatar:      # the caster's own spirit, towering behind them and copying the move; dissolves after it strikes
            self.e *= 1 - sstep(self.st + 0.35, self.st + 1.2, a)
            if self.e <= 0.01:
                return
            G = self.s.root(self.fx.tc) * np.array([1, 0, 1]) - FWD * sz * 0.22
        else:
            G = (self.T - FWD * sz * 0.45) if self.dist > 0 else (self.C0 - FWD * sz * 0.12 + RIGHT * sz * 0.18)
        rise = eo(a / (0.9 if avatar else 0.6))
        G = G + UP * (-sz * 0.9 * (1 - rise))
        Wm = self.s.pose(clamp(self.fx.tc, 0, self.s.clip_len)) if avatar else slam_pose(clamp(self.q, 0, 1.2))
        faces = []
        figure_boxes(Wm, G, 0.0, sc, {j: tuple(self.col * 0.6) for j in ORDER}, self.s.weapon if avatar else "none",
                     faces, alpha=0.5)
        sub = Frame(self.cam)
        sub.img8 = self.fr.img8
        items = []
        for q, col, alpha, glow, tag in faces:
            n = np.cross(q[1] - q[0], q[2] - q[0])
            if np.linalg.norm(n) < 1e-9 or np.dot(n, self.cam.pos - q.mean(0)) <= 0:
                continue
            pq = poly3(self.cam, q)
            if pq is not None:
                items.append((float(self.cam.cs(q.mean(0)[None])[0][2]), pq))
        items.sort(key=lambda x: -x[0])
        polys = [p for _, p in items]
        stone = ("stone" in (self.s.rec.get("text") or "") or self.s.el == "earth") and not avatar
        if stone and not self.s.inv:
            for q, col, alpha, glow, tag in faces:
                self.s.extra_faces.append((q, (0.42, 0.42, 0.46), 1.0, None, None))
            r2 = RNG(5)
            for _, p in items[::3]:
                c0 = p.mean(0)
                self.fr.add(2, [np.stack([c0 + r2.u(-0.4, 0.4, 2) * (p.max(0) - p.min(0)), c0,
                                          c0 + r2.u(-0.4, 0.4, 2) * (p.max(0) - p.min(0))])],
                            np.clip(self.col * 1.4, 0, 3), 0.9 * self.e, kind="line", thick=2)
        elif polys and avatar:
            # one solid silhouette (union of the boxes) with a soft halo - no box edges
            pal = self.s.pal
            col = vivid(pal)
            e2 = self.e
            if self.s.inv:
                self.fr.blend(polys, [0.0, 0.0, 0.01], 0.82 * e2)
                self.fr.add(2, polys, pal["rim"], 0.35 * e2, blur=6)
            else:
                self.fr.blend(polys, col * 0.55, 0.4 * e2)
                self.fr.add(2, polys, col, 0.28 * e2)
                self.fr.add(2, polys, col, 0.45 * e2, blur=9)
                self.fr.blend(polys, col * 0.25, 0.28 * e2, kind="line", thick=1, closed=True)
        elif polys:
            if self.s.inv:
                self.fr.blend(polys, [0, 0, 0], 0.85 * self.e)
                self.fr.add(2, polys, self.s.pal["rim"], 0.5 * self.e, kind="line", thick=1, closed=True)
            else:
                self.fr.blend(polys, self.col * 0.45, 0.4 * self.e)
                self.fr.add(2, polys, self.col, 0.1 * self.e)
                self.fr.add(2, polys, np.clip(self.col * 1.3, 0, 3), 0.22 * self.e, kind="line", thick=1, closed=True)
        eye = joint_world(Wm, "Head", (0.25, 1.7, -0.58), G, 0.0, sc)
        self.fx.glow_pt(eye, sz * 0.02, self.core, 1.5 * self.e, min_px=2)
        hand = joint_world(Wm, "RightHand", GRIP_R, G, 0.0, sc)
        self.fx.light(hand, self.col, 1.0 * self.e, sz * 0.5)
        if avatar:
            eye2 = joint_world(Wm, "Head", (-0.25, 1.7, -0.58), G, 0.0, sc)
            self.fx.glow_pt(eye2, sz * 0.02, self.core, 1.5 * self.e, min_px=2)
            # motes streaming up off the avatar's body
            self.fx.spray(G + UP * sz * 0.5, 10, sz * 0.25, sz * 0.012, 0.8, self.s.motif, self.col2, 0.8 * self.e,
                          self.rng, 0.8, age=(a * 1.3) % 0.8)
            if self.q >= 1:
                self.strike_fx(self.C0, sz * 0.1)
        elif self.q >= 1:
            self.strike_fx(np.array([hand[0], 0, hand[2]]), sz * 0.08)

    # ---------------------------------------------------------------------------------------- objects
    def h_hand(self):
        sz, a = self.size, self.a
        sp = self.l.get("species", "hand")
        T = self.T if self.dist > 0 else self.C0 + FWD * sz * 0.6
        hgt = sz * 0.18 + sz * 2.4 * (1 - eio(min(self.q, 1.0))) + max(0, self.q - 1.6) * sz * 1.5
        Hc = T + UP * hgt
        self.shadow(T, sz * 0.45 * (0.4 + 0.6 * eio(min(self.q, 1))), 0.5 * self.e)
        palm_w, palm_l = sz * 0.5, sz * 0.5
        polys = [poly3(self.cam, np.array([Hc - RIGHT * palm_w / 2 + FWD * palm_l * 0.1,
                                           Hc + RIGHT * palm_w / 2 + FWD * palm_l * 0.1,
                                           Hc + RIGHT * palm_w / 2 - FWD * palm_l * 0.7,
                                           Hc - RIGHT * palm_w / 2 - FWD * palm_l * 0.7]))]
        curl = 0.25 if sp == "hand" else 0.9 if sp == "fist" else 0.55
        if self.q < 0.85:
            curl *= 0.4
        fl = sz * (0.42 if sp != "fist" else 0.22)
        for i in range(4):
            x = (i - 1.5) / 1.5 * palm_w * 0.42
            P0 = Hc + RIGHT * x + FWD * palm_l * 0.1
            pts = [P0]
            d = FWD.copy()
            for k in range(3):
                d = rot_axis(RIGHT, -curl * 0.7) @ d
                pts.append(pts[-1] + d * fl / 3 * (1.0 - 0.15 * k))
            rb = ribbon(self.cam, np.array(pts), np.array([0.12, 0.11, 0.1, 0.05 if sp == "claw" else 0.08]) * sz)
            if rb:
                polys.append(rb[0])
        th = [Hc + RIGHT * palm_w * 0.5 - FWD * palm_l * 0.3, Hc + RIGHT * palm_w * 0.8 + FWD * palm_l * 0.05,
              Hc + RIGHT * palm_w * 0.85 + FWD * palm_l * 0.3]
        rb = ribbon(self.cam, np.array(th), np.array([0.13, 0.11, 0.07]) * sz)
        if rb:
            polys.append(rb[0])
        self.spirit(polys, fill=0.6, thick=2)
        self.fx.light(Hc, self.col, 0.9 * self.e, sz)
        if self.q >= 1:
            self.strike_fx(T, sz * 0.12)

    def h_eye(self):
        sz, a = self.size, self.a
        C = (self.T if self.dist > 0 else self.C0 + FWD * sz * 0.3) + UP * (sz * 0.3 + 10)
        cr, cu = self.cam.R[0], self.cam.R[1]
        opn = eo(min(self.q, 1.0)) * (1 - eio(max(0, a - self.dur + 0.6) / 0.6))
        xs = np.linspace(-1, 1, 30)
        top = C[None] + (cr[None] * xs[:, None] * sz * 0.5) + cu[None] * ((1 - xs ** 2) * sz * 0.2 * opn + 0.05)[:, None]
        bot = C[None] + (cr[None] * xs[::-1, None] * sz * 0.5) - cu[None] * ((1 - xs[::-1] ** 2) * sz * 0.16 * opn + 0.05)[:, None]
        alm = poly3(self.cam, np.r_[top, bot])
        if alm is None:
            return
        cp, z, k = self.cam.px(C)
        ir = sz * 0.16 * k * min(1, opn * 1.3)
        look = (self.cam.px(self.T)[0] - cp)
        look = look / max(np.linalg.norm(look), 1) * ir * 0.25
        if self.s.inv:
            self.fr.blend([alm], [0, 0, 0], 0.97 * self.e)
            self.fr.add(2, [alm], self.s.pal["rim"], 1.0 * self.e, kind="line", thick=1, closed=True)
            r2 = RNG(7)
            for i in range(24):
                ang = r2.u(0, 6.283) + a * 0.3
                rr = r2.u(0, 1) ** 0.5 * ir * 1.1
                pp = cp + look + [math.cos(ang) * rr, math.sin(ang) * rr * 0.8]
                self.fr.disc(2, pp, 1.2, [0.8, 0.8, 1.0], 0.9 * self.e * opn, soft=False)
            ring = cp + look + np.stack([np.cos(np.linspace(0, 6.283, 40)), np.sin(np.linspace(0, 6.283, 40))], 1) * ir
            self.fr.add(2, [ring], self.s.pal["rim"], 0.6 * self.e * opn, kind="line", thick=1, closed=True)
        else:
            self.fr.blend([alm], self.col * 0.25, 0.85 * self.e)
            self.fr.add(2, [alm], np.clip(self.col * 1.8, 0, 3), 1.2 * self.e, kind="line", thick=3, closed=True)
            self.fr.disc(2, cp + look, ir, self.col2, 1.0 * self.e * opn, soft=False)
            self.fr.disc(2, cp + look, ir * 1.3, self.col2, 0.5 * self.e * opn)
            pupil = cp + look + np.stack([np.cos(np.linspace(0, 6.283, 20)) * ir * 0.25,
                                          np.sin(np.linspace(0, 6.283, 20)) * ir * 0.85], 1)
            self.fr.blend([pupil], [0, 0, 0], 0.95 * self.e * opn)
        if self.q >= 1:   # the gaze: a column down onto the area
            b = a - self.st
            ge = env(b, min(1.0, self.dur - self.st), 0.05, 0.5)
            G0 = (self.T if self.dist > 0 else self.C0 + FWD * sz * 0.3)
            rb = ribbon(self.cam, np.array([C, G0]), [sz * 0.05, sz * 0.12])
            if rb:
                if self.s.inv:
                    self.fr.blend([rb[0]], [0, 0, 0], 0.55 * ge)
                    self.fr.add(2, [rb[0]], self.s.pal["rim"], 0.5 * ge, kind="line", thick=1, closed=True)
                else:
                    self.fr.add(2, [rb[0]], self.col, 0.35 * ge, blur=2)
            self.strike_fx(G0, sz * 0.06)

    def h_blade(self):
        sz, a = self.size, self.a
        sp = self.l.get("species", "sword")
        T = self.T if self.dist > 0 else self.C0 + FWD * sz * 0.35
        drop = sz * 2.0 * (1 - ei(min(self.q, 1.0)))
        tip = T + UP * (drop - sz * 0.12)
        ax = nrm(UP + FWD * 0.12)
        cr = self.cam.R[0]
        cr = nrm(cr - ax * np.dot(cr, ax))
        def Q(pts):
            pts = np.asarray(pts, float)
            return poly3(self.cam, tip[None] + ax[None] * (pts[:, 1] * sz)[:, None] + cr[None] * (pts[:, 0] * sz)[:, None])
        if sp in ("spear",):
            parts = [Q([(-0.012, 0.15), (0.012, 0.15), (0.012, 1.0), (-0.012, 1.0)]),
                     Q([(0, 0), (0.05, 0.1), (0.02, 0.17), (-0.02, 0.17), (-0.05, 0.1)])]
        elif sp == "axe":
            parts = [Q([(-0.015, 0.0), (0.015, 0.0), (0.015, 1.0), (-0.015, 1.0)]),
                     Q([(0.0, 0.02), (0.22, -0.02), (0.26, 0.12), (0.2, 0.24), (0.0, 0.2)])]
        elif sp == "hammer":
            parts = [Q([(-0.015, 0.1), (0.015, 0.1), (0.015, 1.0), (-0.015, 1.0)]),
                     Q([(-0.16, 0.0), (0.16, 0.0), (0.16, 0.2), (-0.16, 0.2)])]
        else:
            parts = [Q([(0, 0), (0.05, 0.12), (0.055, 0.72), (-0.055, 0.72), (-0.05, 0.12)]),
                     Q([(-0.2, 0.72), (0.2, 0.72), (0.2, 0.76), (-0.2, 0.76)]),
                     Q([(-0.025, 0.76), (0.025, 0.76), (0.025, 0.95), (-0.025, 0.95)]),
                     Q(np.stack([np.cos(np.linspace(0, 6.283, 12)) * 0.04, 0.98 + np.sin(np.linspace(0, 6.283, 12)) * 0.04], 1))]
        self.spirit(parts, fill=0.75, thick=2)
        if sp not in ("spear", "axe", "hammer") and not self.s.inv:
            ful = line3(self.cam, np.array([tip + ax * sz * 0.15, tip + ax * sz * 0.68]))
            if ful is not None:
                self.fr.add(2, [ful], self.core, 1.2 * self.e, kind="line", thick=2)
        if self.q < 1:
            portal = T + UP * sz * 2.2
            q = poly3(self.cam, ground_circle(self.cam, portal, sz * 0.25 * eo(self.q / 0.3), 40, portal[1]))
            if q is not None:
                self.spirit([q], fill=0.5)
            self.shadow(T, sz * 0.2 * (0.3 + self.q), 0.45 * self.e)
            if not self.s.inv:
                tr = ribbon(self.cam, np.array([tip + ax * sz * 1.0, tip + ax * sz * 1.8]), [sz * 0.06, 0.1])
                if tr:
                    self.fr.add(2, [tr[0]], self.col, 0.4 * self.e)
        self.fx.light(tip + ax * sz * 0.4, self.col, 1.2 * self.e, sz)
        if self.q >= 1:
            self.strike_fx(T, sz * 0.1)

    def h_meteor(self):
        sz, a = self.size, self.a
        mountain = self.l.get("species") == "mountain"
        T = self.T if self.dist > 0 else self.C0 + FWD * sz * 2
        src = T + UP * sz * 9 - FWD * sz * 4 + RIGHT * sz * 2.5
        if self.q <= 1:
            u = ei(self.q)
            P = src + (T - src) * u + UP * sz * 0.6
            d = nrm(T - src)
            tr = ribbon(self.cam, np.array([P - d * sz * 6 * (0.3 + u), P - d * sz * 2, P]), [0.4, sz * 1.4, sz * 2.0])
            if tr:
                self.fr.add(2, [tr[0]], self.col, 0.8 * self.e)
            tr = ribbon(self.cam, np.array([P - d * sz * 3, P]), [0.3, sz * 1.2])
            if tr:
                self.fr.add(2, [tr[0]], self.core, 0.9 * self.e)
            p, z, k = self.cam.px(P)
            if z > NEAR:
                r = sz * k
                if mountain:
                    shp = np.array([[-1.3, 0.7], [-0.5, -0.4], [-0.15, -1.1], [0.2, -0.6], [0.55, -0.9], [1.3, 0.7]]) * r + p
                else:
                    shp = _rot2(_ROCK, a * 2, r, p)
                self.fr.blend([shp], [0.18, 0.14, 0.14], 1.0)
                self.fr.add(2, [shp], np.clip(self.col * 1.6, 0, 3), 1.0, kind="line", thick=2, closed=True)
                for i in range(4):
                    c0 = p + self.rng.u(-0.5, 0.5, 2) * r
                    self.fr.add(2, [np.stack([c0, c0 + self.rng.u(-0.4, 0.4, 2) * r])], self.col2, 1.0, kind="line", thick=2)
                self.fr.disc(2, p, r * 1.6, self.col, 0.45)
            self.fx.light(P, self.col, 2.0 * self.e, sz * 6)
            self.shadow(T, sz * (0.6 + 1.5 * u), 0.5)
        else:
            self.strike_fx(T, sz * 0.5)
            self.fx.spray(T, 30, sz * 4, sz * 0.25, 1.2, "rock", np.array([0.4, 0.35, 0.3]), 1.0, self.rng, 0.8,
                          age=self.a - self.st)

    def h_rain(self):
        sz, a = self.size, self.a
        C0 = self.T if self.dist > 0 else self.C0 + FWD * sz * 0.5
        sp = self.l.get("species", "stars")
        n = 26
        r2 = RNG(self.s.seed + 5)
        offs = np.stack([r2.u(-1, 1, n), np.zeros(n), r2.u(-1, 1, n)], 1) * sz
        tt = self.st - 0.25 + r2.u(0, 0.9, n)
        cloud = C0 + UP * 60
        q = poly3(self.cam, ground_circle(self.cam, cloud, sz * 1.1, 40, cloud[1]))
        if q is not None:
            self.spirit([q], a=0.6, fill=0.35)
        for i in range(n):
            b = a - tt[i]
            G = C0 + offs[i]
            src = G + UP * 60 + np.array([8, 0, 14])
            if b < -0.3:
                continue
            if b < 0:
                u = (b + 0.3) / 0.3
                P = src + (G - src) * u
                d = nrm(G - src)
                tr = line3(self.cam, np.array([P - d * 6, P]))
                if tr is not None:
                    self.fr.add(2, [tr], self.col, 1.0 * self.e, kind="line", thick=2)
                p, z, k = self.cam.px(P)
                if z > NEAR:
                    particle(self.fr, "coin" if sp == "coins" else "star" if sp != "arrows" else "shard", p, 0.8 * k,
                             0, self.col2, self.e, self.s.inv)
            elif b < 1.2:
                if sp == "arrows":
                    st = line3(self.cam, np.array([G, G + nrm(np.array([8, 60, 14])) * 3]))
                    if st is not None:
                        self.fr.blend([st], [0.3, 0.25, 0.2], self.e, kind="line", thick=2)
                if b < 0.3 and i % 2 == 0:
                    self.fx.glow_pt(G + UP * 0.3, 1.2 * (1 - b / 0.3), self.col, 0.6)
                    self.fx.spray(G, 4, 6, 0.3, 0.3, self.s.motif, self.col2, 0.8, r2, 0.6, age=b)
        if self.q >= 1:
            self.fr.shake = max(self.fr.shake, 0.3 * self.e)

    def h_wave(self):
        sz, a = self.size, self.a
        hgt = sz * 0.3
        travel = self.dist
        u = eio(clamp(a / (self.st + 0.5), 0, 1))
        x = -2 + (travel + 2) * u
        hh = hgt * min(1, a / 0.3) * (1 - eio(max(0, a - self.st - 0.5) / 0.6))
        if hh < 0.2:
            return
        n = 20
        ys = np.linspace(-sz / 2, sz / 2, n)
        wob = 1 + 0.15 * np.sin(ys / sz * 12 + a * 6)
        front = self.C0[None] + FWD[None] * x + RIGHT[None] * ys[:, None]
        crest = front + UP[None] * (hh * wob)[:, None] - FWD[None] * hh * 0.1
        lip = front + UP[None] * (hh * wob * 0.75)[:, None] + FWD[None] * hh * 0.35
        back = front - FWD[None] * hgt * 1.4
        col = self.col
        self.spirit([poly3(self.cam, np.r_[back, crest[::-1]])], fill=0.55, col=col)
        self.spirit([poly3(self.cam, np.r_[crest, lip[::-1]])], fill=0.8, col=col)
        self.spirit([poly3(self.cam, np.r_[lip, front[::-1]])], fill=0.4, col=col)
        for i in range(0, n, 2):
            p, z, k = self.cam.px(crest[i])
            if z > NEAR:
                particle(self.fr, "drop" if self.s.el == "water" else self.s.motif, p, 0.6 * k, i, self.core,
                         0.9 * self.e, self.s.inv)
        self.fx.light(self.C0 + FWD * x + UP * hh * 0.5, col, 1.2 * self.e, sz * 0.6)
        if a > self.st:
            self.fr.shake = max(self.fr.shake, 0.25 * self.e)

    def h_tornado(self):
        sz, a = self.size, self.a
        T = self.T if self.dist > 0 else self.C0 + FWD * sz * 0.25
        grow = eo(a / 0.4) * (1 - eio(max(0, a - self.dur + 0.5) / 0.5))
        hT = sz * grow
        if hT < 1:
            return
        rb, rt = sz * 0.05, sz * 0.32
        n = 16
        ys = np.linspace(0, 1, n)
        cen = T[None] + UP[None] * (ys * hT)[:, None] + RIGHT[None] * (np.sin(ys * 3 + a * 2) * sz * 0.05)[:, None]
        rad = rb + (rt - rb) * ys ** 1.5
        body = ribbon(self.cam, cen, rad * 2)
        if body:
            self.spirit([body[0]], fill=0.35)
        for k in range(n):
            th = np.linspace(0, 4.2, 18) + a * (9 - ys[k] * 4) + k
            P = np.stack([cen[k][0] + np.cos(th) * rad[k], np.full(18, cen[k][1]), cen[k][2] + np.sin(th) * rad[k]], 1)
            q = line3(self.cam, P)
            if q is not None:
                self.fr.add(2, [q], self.col2 if k % 2 else self.col, 0.7 * self.e, kind="line", thick=2)
        r2 = RNG(3)
        for i in range(24):
            yy = r2.u(0, 1)
            th = r2.u(0, 6.283) + a * 7
            P = T + UP * yy * hT + np.array([math.cos(th), 0, math.sin(th)]) * (rb + (rt - rb) * yy ** 1.5) * 1.1
            p, z, k = self.cam.px(P)
            if z > NEAR:
                particle(self.fr, "rock" if i % 3 == 0 else self.s.motif, p, 0.7 * k, th, self.col, 0.9 * self.e, self.s.inv)
        self.fx.light(T + UP * 3, self.col, 1.0 * self.e, sz * 0.5)
        self.s.pull_points.append((T, sz * 0.4))
        if self.q >= 1:
            self.fr.shake = max(self.fr.shake, 0.15)

    def h_army(self):
        sz, a = self.size, self.a
        n = 7 if sz > 30 else 5
        sc = 1.35
        for i in range(n):
            row, colm = divmod(i, 3)
            lat = (colm - 1) * 5.0 + (row % 2) * 2.5
            start = -10 - row * 6
            x = start + (self.dist + 6 - start) * eo(clamp((a - 0.05 * i) / (self.st + 0.4), 0, 1))
            P = self.C0 + FWD * x + RIGHT * lat
            rise = eo(a / 0.35)
            Wm = run_pose(a * 12 + i)
            faces = []
            figure_boxes(Wm, P + UP * (-3 * (1 - rise)), 0.0, sc, {}, "spear" if i % 2 else "sword_shield", faces)
            polys = []
            for q, _, _, _, _ in faces:
                nn = np.cross(q[1] - q[0], q[2] - q[0])
                if np.linalg.norm(nn) > 1e-9 and np.dot(nn, self.cam.pos - q.mean(0)) > 0:
                    pq = poly3(self.cam, q)
                    if pq is not None:
                        polys.append(pq)
            if polys:
                if self.s.inv:
                    self.fr.blend(polys, [0, 0, 0], 0.6 * self.e)
                    self.fr.add(2, polys, self.s.pal["rim"], 0.3 * self.e, kind="line", thick=1, closed=True)
                else:
                    self.fr.add(2, polys, self.col, 0.07 * self.e)
                    self.fr.add(2, polys, self.col, 0.22 * self.e, kind="line", thick=1, closed=True)
        if self.q >= 1:
            self.strike_fx(self.T, 1.5, ring=False)

    def h_storm(self):
        sz, a = self.size, self.a
        T = self.T if self.dist > 0 else self.C0 + FWD * sz * 0.3
        cl = T + UP * 55
        grow = eo(a / 0.5)
        r2 = RNG(11)
        for i in range(16):
            th = r2.u(0, 6.283)
            rr = sz * grow * r2.u(0.1, 0.9)
            P = cl + np.array([math.cos(th) * rr, r2.u(-3, 3), math.sin(th) * rr])
            p, z, k = self.cam.px(P)
            if z > NEAR:
                self.fr.disc(0, p, sz * 0.22 * k * grow, [0.12, 0.1, 0.16], 0.7 * self.e)
                if (i + int(a * 14)) % 7 == 0:
                    self.fr.disc(2, p, sz * 0.15 * k, self.col, 0.6 * self.e)
        if self.q >= 0.8:
            for j in range(4):
                if (int(a * 12) + j) % 3:
                    continue
                r3 = RNG(int(a * 12) * 7 + j)
                G = T + np.array([r3.u(-1, 1), 0, r3.u(-1, 1)]) * sz * 0.7
                q = line3(self.cam, jag(cl + (G - T) * 0.3, G, r3, 12, 0.07))
                if q is not None:
                    self.fr.add(2, [q], self.core, 1.6 * self.e, kind="line", thick=3)
                    self.fr.add(2, [q], self.col, 0.8 * self.e, kind="line", thick=10, blur=2)
                self.fx._impact(G + UP * 0.3, 2.5, self.col, 0.05, r3)
                self.fx.light(G, self.col, 2.0 * self.e, 40)
            self.fr.flash = np.maximum(self.fr.flash, self.col * 0.12 * ((int(a * 12) % 3) == 0))
        if self.q >= 1:
            self.strike_fx(T, 3)

    def h_wings(self):
        sz, a = self.size, self.a
        Wm = self.s.pose(self.s.tc_now)
        rp = self.s.root(self.s.tc_now)
        back = joint_world(Wm, "UpperTorso", (0, 0.6, 0.7), rp, 0.0)
        spread = eo(a / 0.45)
        flap = math.sin(clamp((a - self.st) / 0.35, 0, 1) * math.pi) * 0.7
        polys = []
        wing = np.array([(0, 0), (0.18, 0.12), (0.42, 0.24), (0.62, 0.3), (0.58, 0.18), (0.66, 0.12), (0.52, 0.04),
                         (0.6, -0.06), (0.44, -0.08), (0.5, -0.2), (0.32, -0.16), (0.3, -0.3), (0.14, -0.14)])
        for sg in (1, -1):
            dirx = nrm(RIGHT * sg * (0.3 + 0.7 * spread) - FWD * (0.9 - 0.5 * spread) + UP * (0.25 - flap))
            diry = nrm(UP + FWD * 0.15)
            P = back[None] + dirx[None] * (wing[:, 0] * sz * (0.4 + 0.6 * spread))[:, None] + \
                diry[None] * (wing[:, 1] * sz * 0.8)[:, None]
            polys.append(poly3(self.cam, P))
        self.spirit(polys, fill=0.55)
        self.fx.light(back, self.col, 1.0 * self.e, sz)
        self.fx.spray(back, 8, sz * 0.1, 0.5, 1.2, "feather", self.col2, 0.8 * self.e, self.rng, 0.0,
                      age=(a * 2) % 1.2)

    def h_cage(self):
        sz, a = self.size, self.a
        T = self.T if self.dist > 0 else self.C0
        drop = 40 * (1 - ei(min(self.q, 1)))
        R, Hh = sz * 0.5, sz * 1.1
        burst = eo(max(0, a - self.st - 0.6) / 0.4)
        lines = []
        for k in range(12):
            th = k / 12 * 6.283
            ys = np.linspace(0, 1, 12)
            rr = R * np.sqrt(1 - ys ** 2.2) * (1 + burst * 1.5)
            P = np.stack([T[0] + np.cos(th) * rr, drop + ys * Hh, T[2] + np.sin(th) * rr], 1)
            q = line3(self.cam, P)
            if q is not None:
                lines.append(q)
        for yy in (0.0, 0.33, 0.66):
            rr = R * math.sqrt(1 - yy ** 2.2) * (1 + burst * 1.5)
            q = line3(self.cam, np.r_[ground_circle(self.cam, T, rr, 40, drop + yy * Hh)])
            if q is not None:
                lines.append(q)
        if lines:
            self.fr.add(2, lines, np.clip(self.col * 1.5, 0, 3), self.e * (1 - burst), kind="line", thick=3)
            self.fr.add(2, lines, self.col, 0.5 * self.e * (1 - burst), kind="line", thick=8, blur=2)
        if self.q >= 1:
            self.strike_fx(T, 2.0)

    def h_chains(self):
        sz, a = self.size, self.a
        T = self.T if self.dist > 0 else self.C0 + FWD * 8
        n = 6
        grow = eo(clamp((self.q - 0.6) / 0.5, 0, 1))
        for i in range(n):
            th = i / n * 6.283 + 0.3
            S0 = T + np.array([math.cos(th), 0, math.sin(th)]) * sz
            M = (S0 + T) / 2 + UP * sz * 0.5
            vs = np.linspace(0, grow, 22)
            P = bez(S0, M, T + UP * (sz * 0.2), T + UP * 2.5, vs)
            for k in range(len(P) - 1):
                c, z, kk = self.cam.px(P[k])
                if z <= NEAR:
                    continue
                d = self.cam.px(P[k + 1])[0] - c
                ang = math.atan2(d[1], d[0])
                rx, ry = max(2, np.linalg.norm(d) * 0.7), max(1, 0.6 * kk * (1.0 if k % 2 else 0.35))
                e = cv2.ellipse2Poly((int(c[0]), int(c[1])), (int(rx), int(ry)), int(math.degrees(ang)), 0, 360, 30)
                self.fr.add(2, [e.astype(float)], self.col, 0.9 * self.e, kind="line", thick=2, closed=True)
        if self.q >= 1:
            self.strike_fx(T, 1.5, ring=False)

    def h_tree(self):
        sz, a = self.size, self.a
        T = self.T if self.dist > 0 else self.C0 - FWD * sz * 0.2 + RIGHT * sz * 0.2
        g = eo(min(1.0, self.q * 1.05))
        ink = self.s.inv
        r2 = RNG(self.s.seed + 21)
        segs = []

        def branch(P, d, L, w, depth):
            if depth > 3 or L < 1:
                return
            m = 8
            ts = np.linspace(0, 1, m)
            bend = nrm(np.cross(d, UP) + 1e-6) * r2.u(-0.25, 0.25)
            pts = P[None] + (d[None] + bend[None] * ts[:, None]) * (L * ts * g)[:, None]
            pts += (np.sin(ts * 4 + a * 3 + depth) * L * 0.03)[:, None] * RIGHT[None]
            segs.append((pts, np.linspace(w, w * 0.55, m)))
            nb = 3 if depth == 0 else 2
            for k in range(nb):
                tpos = 0.55 + 0.4 * k / max(nb - 1, 1) if depth == 0 else 1.0
                Pk = pts[int(tpos * (m - 1))]
                dk = nrm(d + rot_y(r2.u(0, 360)) @ np.array([r2.u(0.5, 1.0), r2.u(0.1, 0.5), 0]))
                branch(Pk, dk, L * 0.55, w * 0.5, depth + 1)
        branch(T, nrm(UP + RIGHT * 0.12), sz * 0.6, sz * 0.09, 0)
        polys = []
        for pts, ws in segs:
            rb = ribbon(self.cam, pts, ws)
            if rb:
                polys.append(rb[0])
        if ink:
            self.fr.blend(polys, [0.02, 0.02, 0.03], 0.95 * self.e)
        else:
            self.fr.blend(polys, [0.24, 0.16, 0.1], 0.95 * self.e)
            self.fr.add(2, polys, self.col, 0.12 * self.e)
        for pts, ws in segs[len(segs) // 3:]:
            p, z, k = self.cam.px(pts[-1])
            if z > NEAR:
                for j in range(3):
                    particle(self.fr, "leaf" if not ink else "ink", p + RNG(j + len(pts)).u(-1, 1, 2) * sz * 0.04 * k,
                             sz * 0.02 * k * g, a + j, self.col2, 0.9 * self.e)
        if self.q >= 1:
            self.strike_fx(T, sz * 0.05)

    def h_wall(self):
        sz, a = self.size, self.a
        T = self.T if self.dist > 0 else self.C0 + FWD * sz * 0.3
        hgt = sz * 0.25 * eo(a / 0.35) * (1 - eio(max(0, a - self.dur + 0.5) / 0.5))
        if hgt < 0.3:
            return
        Wd = sz
        n = 10
        solid = self.s.el in ("earth", "nature", "wealth") and not self.s.inv
        for i in range(n):
            x0 = -Wd / 2 + Wd * i / n
            x1 = x0 + Wd / n * 0.96
            top = hgt * (1.0 + 0.18 * (i % 2))
            M3 = np.eye(3)
            c = np.array([(x0 + x1) / 2, top / 2, 0])
            sizev = np.array([x1 - x0, top, 2.5])
            P = T + RIGHT * c[0] + UP * c[1]
            if solid:
                box_faces(M3, P, np.zeros(3), sizev, (0.5, 0.45, 0.4), self.s.extra_faces)
            else:
                q = poly3(self.cam, np.array([T + RIGHT * x0, T + RIGHT * x1, T + RIGHT * x1 + UP * top, T + RIGHT * x0 + UP * top]))
                self.spirit([q], fill=0.6)
        if a < 0.4:
            self.fx.spray(T, 16, 12, 0.8, 0.6, "dust", np.array([0.6, 0.55, 0.5]), 0.8, self.rng, 0.7, age=a)
        if self.q >= 1:
            self.fr.shake = max(self.fr.shake, 0.2 * self.e)

    def h_tower(self):
        sz, a = self.size, self.a
        T = self.T if self.dist > 0 else self.C0 - FWD * sz * 0.15 + RIGHT * sz * 0.2
        crystal = self.l.get("species") == "crystal" or self.s.el == "ice"
        grow = eo(min(1.0, self.q)) * (1 - eio(max(0, a - self.dur + 0.5) / 0.5))
        r2 = RNG(31)
        spires = [(np.zeros(3), 1.0, 0.1)] + ([(np.array([r2.u(-1, 1), 0, r2.u(-1, 1)]) * sz * 0.12, r2.u(0.4, 0.75),
                                                 0.06) for _ in range(4)] if crystal else [])
        for off, hf, wf in spires:
            B = T + off
            hgt = sz * hf * grow
            if hgt < 0.5:
                continue
            w = sz * wf
            lean = nrm(UP + off * 0.02)
            top = B + lean * hgt
            m = 6
            ring = [B + (RIGHT * math.cos(k / m * 6.283) + FWD * math.sin(k / m * 6.283)) * w for k in range(m)]
            ringt = [r + lean * hgt * (0.85 if crystal else 1.0) - (r - B) * (0.3 if crystal else 0.15) for r in ring]
            polys = []
            for k in range(m):
                polys.append(poly3(self.cam, np.array([ring[k], ring[(k + 1) % m], ringt[(k + 1) % m], ringt[k]])))
                if crystal:
                    polys.append(poly3(self.cam, np.array([ringt[k], ringt[(k + 1) % m], top + lean * w * 2])))
            self.spirit(polys, fill=0.5, thick=1)
            self.fx.light(top, self.col, 0.8 * self.e, sz * 0.3)
        if a < 0.5:
            self.fx.spray(T, 14, 14, 0.8, 0.6, "dust" if not crystal else "shard", self.col2, 0.8, self.rng, 0.7, age=a)
        if self.q >= 1:
            self.strike_fx(T, sz * 0.04, ring=False)

    def h_emblem(self):
        sz, a = self.size, self.a
        sp = self.l.get("species", "sigil")
        if sp in ("crown", "halo", "clock", "gear"):
            return self._sky_emblem(sp)
        if sp == "coin":
            return self._coin()
        C0 = self.T if self.dist > 0 else self.C0
        R = sz * 0.6
        rev = eo(min(1.0, self.q))
        rot = a * 0.6
        lines = []
        for rr in (R, R * 0.92, R * 0.55):
            g = ground_circle(self.cam, C0, rr, 90, 0.12, rot, rot + 6.283 * rev)
            q = line3(self.cam, g)
            if q is not None:
                lines.append(q)
        for k in range(6):
            th = rot + k / 6 * 6.283
            th2 = rot + (k + 2) / 6 * 6.283
            P = np.array([C0 + np.array([math.cos(th), 0.12, math.sin(th)]) * R * 0.92,
                          C0 + np.array([math.cos(th2), 0.12, math.sin(th2)]) * R * 0.92])
            P[:, 1] = 0.12
            q = line3(self.cam, P[0] + (P[1] - P[0]) * np.linspace(0, rev, 6)[:, None])
            if q is not None:
                lines.append(q)
        e = self.e * (1.0 + (1.2 if 0 <= a - self.st < 0.25 else 0))
        if self.s.inv:
            self.fr.add(2, lines, self.s.pal["rim"], e, kind="line", thick=1)
        else:
            self.fr.add(1, lines, np.clip(self.col * 1.6, 0, 3), e, kind="line", thick=3)
            self.fr.add(1, lines, self.col, 0.4 * e, kind="line", thick=10, blur=3)
        for k in range(16):
            th = rot * -1.5 + k / 16 * 6.283
            p, z, kk = self.cam.px(C0 + np.array([math.cos(th), 0.12, math.sin(th)]) * R * 0.74)
            if z > NEAR:
                particle(self.fr, "glyph", p, R * 0.03 * kk, th, self.col2, 0.9 * self.e * rev)
        self.fx.light(C0, self.col, 1.0 * self.e, R)
        if self.q >= 1:
            b = a - self.st
            for k in range(6):
                th = rot + k / 6 * 6.283
                P0 = C0 + np.array([math.cos(th), 0, math.sin(th)]) * R * 0.92
                rb = ribbon(self.cam, np.array([P0, P0 + UP * sz * 1.2 * eo(b / 0.2)]), [R * 0.05, R * 0.02])
                if rb:
                    self.fr.add(2, [rb[0]], self.col, 0.8 * env(b, 1.2, 0.02, 0.6))
            self.strike_fx(C0, R * 0.06)

    def _sky_emblem(self, sp):
        sz, a = self.size, self.a
        head = self.s.anchor("head", self.s.tc_now)
        big = sz > 60
        if sp in ("crown", "halo"):
            R = sz * 0.22 if big else max(1.6, sz * 0.05)
            C = head + UP * (R * 0.5 + 6 if big else 1.2 + sz * 0.02)
            if not big:
                R, C = 1.8, head + UP * 1.6
            rot = a * 0.7
            ring = ground_circle(self.cam, C, R, 48, C[1], rot, rot + 6.283)
            polys = [line3(self.cam, ring)]
            if sp == "crown":
                n = 7
                spikes = []
                for k in range(n):
                    th = rot + k / n * 6.283
                    b0 = C + np.array([math.cos(th - 0.25), 0, math.sin(th - 0.25)]) * R
                    b1 = C + np.array([math.cos(th + 0.25), 0, math.sin(th + 0.25)]) * R
                    tp = C + np.array([math.cos(th), 0, math.sin(th)]) * R * 1.05 + UP * R * 0.7
                    spikes.append(poly3(self.cam, np.array([b0, tp, b1])))
                self.spirit(spikes, fill=0.7, thick=2)
                if self.s.el == "lightning" and self.q >= 0.9 and big:
                    for k in range(n):
                        if (int(a * 14) + k) % 3:
                            continue
                        th = rot + k / n * 6.283
                        tp = C + np.array([math.cos(th), 0, math.sin(th)]) * R
                        r3 = RNG(int(a * 14) * 13 + k)
                        G = self.C0 + np.array([r3.u(-1, 1), 0, r3.u(-1, 1)]) * sz * 0.6
                        q = line3(self.cam, jag(tp, G, r3, 12, 0.07))
                        if q is not None:
                            self.fr.add(2, [q], self.core, 1.5 * self.e, kind="line", thick=3)
                            self.fr.add(2, [q], self.col, 0.7 * self.e, kind="line", thick=10, blur=2)
                        self.fx._impact(G + UP * 0.3, 3, self.col, 0.05, r3)
                        self.fx.light(G, self.col, 1.5, 40)
            polys = [p for p in polys if p is not None]
            if polys:
                if self.s.inv:
                    self.fr.add(2, polys, self.s.pal["rim"], self.e, kind="line", thick=1)
                else:
                    self.fr.add(2, polys, np.clip(self.col * 1.6, 0, 3), self.e, kind="line", thick=3)
                    self.fr.add(2, polys, self.col, 0.4 * self.e, kind="line", thick=10, blur=3)
            self.fx.light(C, self.col, 1.0 * self.e, max(R * 2, 10))
            if self.q >= 1 and big:
                self.strike_fx(self.C0, 4, ring=True)
            return
        # clock / gear: vertical disc behind the caster facing the camera
        C = self.C0 - FWD * sz * 0.1 + UP * sz * 0.45
        cr, cu = self.cam.R[0], self.cam.R[1]
        R = sz * 0.4
        th = np.linspace(0, 6.283, 64)
        if sp == "gear":
            rr = R * (1 + 0.08 * (np.sin(th * 12 + a * 2) > 0))
        else:
            rr = np.full(64, R)
        P = C[None] + cr[None] * (np.cos(th + a * 0.5) * rr)[:, None] + cu[None] * (np.sin(th + a * 0.5) * rr)[:, None]
        q = poly3(self.cam, P)
        self.spirit([q], fill=0.25)
        ticks = []
        for k in range(12):
            t2 = k / 12 * 6.283
            ticks.append(line3(self.cam, np.array([C + (cr * math.cos(t2) + cu * math.sin(t2)) * R * 0.8,
                                                   C + (cr * math.cos(t2) + cu * math.sin(t2)) * R * 0.92])))
        spd = 9 if self.q < 1 else 0.3
        for L_, w_ in ((0.75, 2), (0.5, 3)):
            ang = a * spd * (1 if L_ > 0.6 else 0.25) + math.pi / 2
            ticks.append(line3(self.cam, np.array([C, C + (cr * math.cos(ang) + cu * math.sin(ang)) * R * L_])))
        ticks = [t for t in ticks if t is not None]
        if ticks:
            self.fr.add(2, ticks, np.clip(self.col * 1.6, 0, 3) if not self.s.inv else self.s.pal["rim"], self.e,
                        kind="line", thick=2)
        self.fx.light(C, self.col, 0.8 * self.e, R * 2)
        if self.q >= 1:
            self.strike_fx(self.C0 + FWD * 6, 3)

    def _coin(self):
        sz, a = self.size, self.a
        T = self.T if self.dist > 0 else self.C0 + FWD * sz * 0.4
        R = sz * 0.3
        if self.q < 1:
            C = T + UP * (R + 30 * (1 - eio(self.q)))
            spin = a * 8
            ax = nrm(RIGHT * math.cos(spin) + FWD * math.sin(spin))
            th = np.linspace(0, 6.283, 40)
            P = C[None] + ax[None] * (np.cos(th) * R)[:, None] + UP[None] * (np.sin(th) * R)[:, None]
        else:
            th = np.linspace(0, 6.283, 40)
            P = ground_circle(self.cam, T, R, 40, 0.3)
        q = poly3(self.cam, P)
        if q is not None:
            self.fr.blend([q], [1.0, 0.75, 0.2], 0.9 * self.e)
            self.fr.add(2, [q], [1.6, 1.3, 0.5], self.e, kind="line", thick=3, closed=True)
        if self.q >= 1:
            self.strike_fx(T, R * 0.2)

    def h_orb(self):
        sz, a = self.size, self.a
        sp = self.l.get("species", "sun")
        T = self.T if self.dist > 0 else self.C0
        C = T + UP * (sz * 1.1 + 12 - 6 * eo(min(self.q, 1))) - FWD * sz * 0.2
        p, z, k = self.cam.px(C)
        if z <= NEAR:
            return
        r = sz * k
        grow = eo(a / 0.5)
        if sp == "moon":
            self.fr.disc(2, p, r * grow, [0.85, 0.88, 1.0], 0.9 * self.e, soft=False)
            self.fr.disc(0, p + [r * 0.35, -r * 0.15], r * 0.9 * grow, [0.04, 0.05, 0.1], 0.9 * self.e, soft=False)
            self.fr.disc(2, p, r * 1.8, self.col, 0.25 * self.e)
        elif sp == "egg":
            crack = clamp(self.q, 0, 1)
            egg = np.stack([np.cos(np.linspace(0, 6.283, 40)) * r * 0.75, np.sin(np.linspace(0, 6.283, 40)) * r], 1)
            egg[:, 1] *= np.where(egg[:, 1] < 0, 1.15, 0.9)
            if self.q < 1:
                self.fr.blend([egg + p], self.col * 0.6, 0.9 * self.e)
                self.fr.add(2, [egg + p], np.clip(self.col * 1.8, 0, 3), self.e, kind="line", thick=3, closed=True)
                for i in range(int(crack * 7)):
                    c0 = p + RNG(i).u(-0.4, 0.4, 2) * r
                    self.fr.add(2, [np.stack([c0, c0 + RNG(i + 9).u(-0.5, 0.5, 2) * r])], self.core, 1.5, kind="line",
                                thick=2)
            self.fr.disc(2, p, r * 1.6, self.col, 0.4 * self.e)
        else:
            if self.s.inv:
                self.fr.disc(0, p, r * grow, [0, 0, 0], 0.97 * self.e, soft=False)
                ring = p + np.stack([np.cos(np.linspace(0, 6.283, 60)), np.sin(np.linspace(0, 6.283, 60))], 1) * r * grow
                self.fr.add(2, [ring], self.s.pal["rim"], self.e, kind="line", thick=1, closed=True)
            else:
                self.fr.disc(2, p, r * grow, self.core, 1.2 * self.e, soft=False)
                self.fr.disc(2, p, r * 2.2, self.col, 0.6 * self.e)
                for i in range(12):
                    ang = i / 12 * 6.283 + a * 0.4
                    d = np.array([math.cos(ang), math.sin(ang)])
                    nn = np.array([-d[1], d[0]])
                    tri = np.array([p + d * r * 1.1 + nn * r * 0.12, p + d * r * (1.7 + 0.2 * math.sin(a * 5 + i)),
                                    p + d * r * 1.1 - nn * r * 0.12])
                    self.fr.add(2, [tri], self.col, 0.8 * self.e)
        self.fx.light(C, self.col, 1.5 * self.e, sz * 5)
        if self.q >= 1:
            b = a - self.st
            rb = ribbon(self.cam, np.array([C, T]), [sz * 0.5, sz * 0.9])
            if rb:
                if self.s.inv:
                    self.fr.blend([rb[0]], [0, 0, 0], 0.5 * env(b, 1.4, 0.03, 0.6))
                else:
                    self.fr.add(2, [rb[0]], self.col, 0.5 * env(b, 1.4, 0.03, 0.6), blur=2)
            self.strike_fx(T, sz * 0.15)


def _fx_hero(self, l, a, rng, t0):
    if a > float(l.get("dur", 2)) + 0.05:
        return
    HeroFX(self, l, a, rng, t0).draw()


FX.fx_hero = _fx_hero


# ------------------------------------------------------------------------------------------------ training dummies
DUMMY_COL = {j: (0.74, 0.62, 0.42) for j in ORDER}
DUMMY_COL.update({"Head": (0.8, 0.7, 0.52), "UpperTorso": (0.7, 0.56, 0.36), "LowerTorso": (0.45, 0.33, 0.22),
                  "RightFoot": (0.35, 0.26, 0.18), "LeftFoot": (0.35, 0.26, 0.18)})
WHITE_COL = {j: (1.0, 1.0, 1.0) for j in ORDER}
DMG = [0, 140, 260, 430, 680, 980, 1400]


class Dummy:
    def __init__(self, pos, caster):
        self.home = np.array(pos, float)
        self.p = self.home.copy()
        self.v = np.zeros(3)
        self.rot, self.rv = 0.0, 0.0
        self.axis = RIGHT.copy()
        self.yaw = math.degrees(math.atan2(-(caster[0] - pos[0]), -(caster[2] - pos[2])))
        self.hits = []           # (time, knock, power, dir, damage, big)
        self.flash = -9.0
        self.lie = 0.0
        self.nums = []           # (time, value, big)

    def step(self, t, dt):
        for h in self.hits:
            if t - dt < h[0] <= t:
                _, knock, power, d, dmg, big = h
                d = nrm(np.array([d[0], 0, d[2]]) + 1e-6)
                p = max(power, 4.0)
                if knock == "up":
                    self.v = UP * math.sqrt(2 * GRAV * p * 0.8) + d * 4
                    self.rv = 7.0
                elif knock == "back":
                    self.v = d * p * 1.6 + UP * (6 + p * 0.5)
                    self.rv = 6.0
                elif knock == "pull":
                    self.v = -d * p * 1.7 + UP * 9
                    self.rv = -4.0
                elif knock == "down":
                    self.v = UP * 7 + d * 3
                    self.rv = 9.0
                else:
                    self.v = d * 4 + UP * 2
                    self.rv = 1.5
                self.axis = nrm(np.cross(UP, d))
                self.flash = t
                self.nums.append((t, dmg, big))
        air = self.p[1] > 0.01 or self.v[1] > 0
        if air:
            self.v[1] -= GRAV * dt
        self.p = self.p + self.v * dt
        self.rot += self.rv * dt
        if self.p[1] <= 0:
            self.p[1] = 0
            if self.v[1] < -12:
                self.v[1] = -self.v[1] * 0.28
                self.rv *= 0.5
            else:
                self.v[1] = 0
            self.v[0] *= math.exp(-7 * dt)
            self.v[2] *= math.exp(-7 * dt)
            if abs(self.rot) > 0.6:      # flat on the ground, then get back up
                self.lie += dt
                target = math.copysign(math.pi / 2, self.rot)
                if self.lie > 0.9:
                    target = 0.0
                self.rot += (target - self.rot) * min(1, dt * 9)
                self.rv = 0
            else:
                self.rot *= math.exp(-6 * dt)
                self.rv = 0

    def faces(self, t, out):
        Wm = idle_pose()
        tilt = rot_axis(rot_y(-self.yaw) @ self.axis, self.rot) if abs(self.rot) > 1e-3 else None
        cols = WHITE_COL if t - self.flash < 0.09 else DUMMY_COL
        figure_boxes(Wm, self.p, self.yaw, 1.0, cols, "none", out, tilt=tilt)


def place_dummies(strike, shot):
    if not strike:
        return []
    sh = strike["shape"]
    pts = []
    if sh == "line":
        R = min(strike.get("reach", 20), 110)
        pts = [FWD * R * f + RIGHT * x for f, x in ((0.3, -1.6), (0.62, 1.8), (0.92, -0.6))]
    elif sh == "cone":
        R = min(strike.get("reach", 14), 70)
        for f, ang in ((0.45, -22), (0.8, 3), (0.62, 26)):
            pts.append(rot_y(ang) @ (FWD * R * f))
    elif sh == "circle":
        R = min(strike.get("radius", 20), 160)
        for f, ang in ((0.3, 0), (0.55, 42), (0.55, -42), (0.78, 105), (0.78, -100)):
            pts.append(rot_y(ang) @ (FWD * max(R * f, 5)))
    elif sh == "point":
        c, R = strike.get("centre", 20), strike.get("radius", 8)
        pts = [FWD * c + RIGHT * R * -0.3, FWD * (c + R * 0.4) + RIGHT * R * 0.35, FWD * (c - R * 0.35) + RIGHT * R * 0.2]
    # per-kit jitter so no two kits share a layout (and so no two kits roll the same damage numbers)
    jr = RNG(shot.seed * 7 + 3)
    out = []
    for p in pts:
        p = rot_y(jr.u(-11, 11)) @ (np.asarray(p, float) * jr.u(0.88, 1.1))
        out.append(Dummy(p, np.zeros(3)))
    return out


def roll(seed, *parts):
    """Deterministic 0..1 from a seed and some ints (python's hash() of floats repeats across kits)."""
    h = zlib.crc32(("%d:" % seed + ":".join("%d" % p for p in parts)).encode())
    return (h % 10007) / 10007.0


def schedule_hits(shot, dummies, strike, at_offset=0.0, tier=3, big=False):
    if not strike or not dummies:
        return
    t_at = shot.mark_time(strike["at"])
    if t_at is None:
        return
    t_at += at_offset
    proj = next((l for t0, l, _ in shot.layers if l["fx"] == "projectile"), None)
    for dm in dummies:
        rel = dm.home
        d = float(np.linalg.norm(rel))
        dirv = nrm(rel + 1e-6) if strike["knock"] != "pull" else nrm(rel + 1e-6)
        for k, tt in enumerate(strike["times"]):
            delay = 0.0
            sh = strike["shape"]
            if sh == "circle":
                delay = 0.2 * d / max(strike.get("radius", 20), 1)
            elif sh == "cone":
                delay = 0.08 * d / max(strike.get("reach", 10), 1)
            elif sh == "line":
                if proj is not None and k == 0:
                    delay = d / max(proj.get("speed", 80), 1) - tt
                elif shot.motion and shot.motion["type"] in ("dash", "teleport") and k == 0:
                    delay = find_pass(shot, d) - t_at
                else:
                    delay = 0.1 * d / max(strike.get("reach", 20), 1)
            last = k == len(strike["times"]) - 1
            knock = strike["knock"] if last else ("none" if strike["knock"] != "up" else "up")
            power = strike["power"] * (1.0 if last else 0.4)
            dmg = int(DMG[min(tier, 6)] * (0.8 + 0.4 * roll(shot.seed, int(d * 10), k)) * (0.6 if not last else 1.0))
            dm.hits.append((t_at + tt + delay + shot.pre, knock, power, dirv, dmg, big or last))


def find_pass(shot, d):
    lo, hi = 0.0, shot.clip_len
    for _ in range(30):
        mid = (lo + hi) / 2
        if -shot.root(mid)[2] >= d - 1.5:
            hi = mid
        else:
            lo = mid
    return hi


# ------------------------------------------------------------------------------------------------ text sprites
@lru_cache(maxsize=512)
def text_sprite(text, fname, size, rgb=(255, 255, 255), stroke=0):
    f = font(fname, size)
    x0, y0, x1, y1 = f.getbbox(text, stroke_width=stroke)
    im = Image.new("RGBA", (x1 - x0 + 4, y1 - y0 + 4), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((2 - x0, 2 - y0), text, font=f, fill=tuple(rgb) + (255,), stroke_width=stroke,
                            stroke_fill=(10, 10, 14, 255))
    a = np.asarray(im).astype(np.float32) / 255.0
    return a


def blit(img, spr, x, y, alpha=1.0):
    """Alpha-blit an RGBA float sprite onto a float RGB image at top-left (x, y)."""
    h, w = spr.shape[:2]
    x, y = int(round(x)), int(round(y))
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0:
        return
    s = spr[y0 - y:y1 - y, x0 - x:x1 - x]
    a = s[..., 3:4] * alpha
    img[y0:y1, x0:x1] = img[y0:y1, x0:x1] * (1 - a) + s[..., :3] * a


def rounded(img, x0, y0, x1, y1, col, alpha=1.0, r=6):
    x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
    X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x1 + 1, W), min(y1 + 1, H)
    if X1 <= X0 or Y1 <= Y0:
        return
    m = np.zeros((Y1 - Y0, X1 - X0), np.uint8)
    ox, oy = X0, Y0
    cv2.rectangle(m, (x0 + r - ox, y0 - oy), (x1 - r - ox, y1 - oy), 255, -1)
    cv2.rectangle(m, (x0 - ox, y0 + r - oy), (x1 - ox, y1 - r - oy), 255, -1)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)):
        cv2.circle(m, (cx - ox, cy - oy), r, 255, -1, cv2.LINE_AA)
    a = (m.astype(np.float32) / 255 * alpha)[..., None]
    img[Y0:Y1, X0:X1] = img[Y0:Y1, X0:X1] * (1 - a) + np.asarray(col, np.float32) * a


# ------------------------------------------------------------------------------------------------ camera plan
class CamPlan:
    def __init__(self, shot, dummies, strike):
        self.shot = shot
        xs = [0.0, 6.0]
        lat = [0.0]
        tall = 8.0
        for dm in dummies:
            xs.append(-dm.home[2])
            lat.append(dm.home[0])
        if shot.motion and shot.motion.get("dist"):
            xs.append(shot.motion["dist"] + 4)
        if strike and strike["shape"] == "circle":
            r = min(strike.get("radius", 20), 160)
            xs += [r * 0.85, -r * 0.35]
            lat += [r * 0.6, -r * 0.6]
        t_hero = None
        for t0, l, _ in shot.layers:
            if l["fx"] == "hero":
                sz = float(l.get("size", 20))
                xs.append(float(l.get("dist", 0)) + 4)
                shp = l.get("shape")
                if shp in ("tower", "tornado", "giant", "tree", "serpent", "storm"):
                    tall = max(tall, sz * (0.75 if shp != "serpent" else 0.45))
                elif shp in ("eye", "orb", "blade", "meteor", "bird", "hand", "wings", "cage"):
                    tall = max(tall, sz * 0.7 + 10)
                t_hero = t0 if t_hero is None else min(t_hero, t0)
            if l["fx"] in ("ring", "zone", "field") and l.get("anchor", "feet") == "feet":
                r = min(float(l.get("radius", 10)), 160)
                xs += [r * 0.8, -r * 0.25]
        x0, x1 = min(xs), max(xs)
        self.wide_c = FWD * (x0 + x1) / 2 + RIGHT * (sum(lat) / len(lat)) * 0.3
        span = max(x1 - x0 + 10, 26)
        self.wide_w = clamp(max(span * 0.86, tall * 0.9), 30, 125)
        self.tall = tall
        hit = shot.mark_time(strike["at"]) if strike else None
        if hit is None:
            hit = shot.clip_len * 0.5
        t_w = hit - 0.3
        if t_hero is not None:
            t_w = min(t_w, t_hero + 0.15)
        self.t_wide = max(0.15, t_w)
        self.hit = hit
        self.az0 = 14.0
        self.close_w = 21.0
        # sky set-pieces: tilt the camera up to reveal them, then back down for the impact
        self.look = None
        for t0, l, _ in shot.layers:
            if l["fx"] != "hero":
                continue
            shp, sz, dist = l.get("shape"), float(l.get("size", 20)), float(l.get("dist", 0))
            sp = l.get("species")
            hgt = {"eye": sz * 0.3 + 10, "orb": sz * 1.1 + 12, "blade": sz * 1.1, "meteor": sz * 2.5, "storm": 50,
                   "hand": sz * 1.2, "bird": sz * 0.45, "giant": sz * 0.7, "tower": sz * 0.6, "tornado": sz * 0.55,
                   "tree": sz * 0.5}.get(shp)
            if shp == "emblem" and sp in ("crown", "halo") and sz > 60:
                hgt = sz * 0.22 * 1.2 + 8
            if shp == "emblem" and sp in ("clock", "gear"):
                hgt = sz * 0.45
            if hgt is None or hgt < 14:
                continue
            fwd = dist if dist > 0 else {"eye": sz * 0.3, "blade": sz * 0.35, "hand": sz * 0.6, "meteor": sz * 2,
                                         "giant": 0, "tower": 0, "tree": 0}.get(shp, 0)
            lw = clamp(hgt * (2.1 if sp == "avatar" else 1.5), 30, 150)
            self.look = (t0, t0 + float(l.get("strike", 0.5)), FWD * fwd * 0.6 + UP * hgt * 0.55, lw)
            break

    def at(self, t, shake, frame_i):
        s = self.shot
        tc = t - s.pre
        u = eio((tc - self.t_wide) / 0.55)
        rp = s.root(clamp(tc, 0, s.clip_len))
        close_c = rp + UP * 2.6 + FWD * 2.0
        wide_c = self.wide_c + UP * (2.0 + min(self.tall * 0.28, 40)) + UP * rp[1] * 0.5
        if s.motion and s.motion["type"] in ("dash", "teleport"):
            wide_c = wide_c * 0.6 + (rp + FWD * 4) * 0.4 + UP * 3
        c = close_c * (1 - u) + wide_c * u
        w = self.close_w * (1 - u) + self.wide_w * u
        v = 0.0
        if self.look:
            t0, ts, lc, lw = self.look
            v = sstep(t0, t0 + 0.45, tc) * (1 - sstep(ts - 0.05, ts + 0.45, tc))
            c = c * (1 - v) + (lc + rp * 0.5) * v
            w = w * (1 - v) + max(lw, w) * v
        w *= 1.0 - 0.06 * clamp((tc - self.hit) / 2.5, 0, 1)
        az = math.radians(self.az0 + 10 * math.sin(t * 0.45) - 8 * u)
        el = math.radians((14 + 14 * u + (8 if self.tall > 40 else 0) * u) * (1 - v) + 5 * v)
        if s.key == "Awaken":    # after the detonation, swing in on the transformed caster and orbit them
            z = sstep(self.hit + 0.6, self.hit + 1.5, tc)
            if z > 0:
                c = c * (1 - z) + (rp + UP * 4.5) * z
                w = w * (1 - z) + 30.0 * z
                az += math.radians(60.0 * z * clamp((tc - self.hit - 0.6) / 3.0, 0, 1.5))
                el = el * (1 - z) + math.radians(9.0) * z
        d = (w / 2) / HFOV_T
        dirv = np.array([math.cos(az) * math.cos(el), math.sin(el), -math.sin(az) * math.cos(el)])
        pos = c + dirv * d
        pos[1] = max(pos[1], 1.5)
        if shake > 0:
            r = RNG(frame_i * 7 + 3)
            j = r.u(-1, 1, 3) * shake * w * 0.012
            pos = pos + j
            c = c + j * 0.6
        return Cam(pos, c)


# ------------------------------------------------------------------------------------------------ rendering
def vivid(pal):
    """The palette colour to paint a whole figure with: main, unless it is near-white/grey (then second)."""
    def sat(c):
        c = np.asarray(c, float)
        return float(np.max(c) - np.min(c)) / max(float(np.max(c)), 1e-3)
    for k in ("main", "second"):
        if sat(pal[k]) >= 0.3:
            return np.asarray(pal[k], float)
    return np.asarray(pal["main"], float)


def kit_colours(pal, outer):
    if outer:
        k = (0.035, 0.035, 0.05)
        return {**{j: k for j in ORDER}, "_steel": (0.05, 0.05, 0.07)}
    main, sec, acc = C(pal["main"]), C(pal["second"]), C(pal["accent"])
    dark = mixc(main, [0.08, 0.08, 0.1], 0.65)
    skin = (0.86, 0.72, 0.6)
    col = {"LowerTorso": tuple(dark), "UpperTorso": tuple(mixc(main, [0.2, 0.2, 0.25], 0.25)), "Head": skin,
           "RightUpperArm": tuple(mixc(main, [0.15, 0.15, 0.2], 0.4)), "LeftUpperArm": tuple(mixc(main, [0.15, 0.15, 0.2], 0.4)),
           "RightLowerArm": tuple(mixc(sec, [0.2, 0.2, 0.2], 0.35)), "LeftLowerArm": tuple(mixc(sec, [0.2, 0.2, 0.2], 0.35)),
           "RightHand": skin, "LeftHand": skin,
           "RightUpperLeg": tuple(mixc(dark, acc, 0.15)), "LeftUpperLeg": tuple(mixc(dark, acc, 0.15)),
           "RightLowerLeg": tuple(dark), "LeftLowerLeg": tuple(dark),
           "RightFoot": (0.12, 0.1, 0.1), "LeftFoot": (0.12, 0.1, 0.1)}
    return col


def tone(x):
    """Soft shoulder above 0.8 and white-hot overflow (bright glow turns white like real VFX)."""
    over = np.clip(x.max(axis=2, keepdims=True) - 1.0, 0, None)
    x = x + over * 0.25
    return np.where(x < 0.8, x, 0.8 + 0.2 * (1 - np.exp(-(x - 0.8) / 0.2)))


def render_frame(shot, dummies, plan, t, fi, labels, extra_post=None):
    tc = t - shot.pre
    cam = plan.at(t, shot.shake_prev, fi)
    fr = Frame(cam)
    shot._debris_faces, shot.dust, shot.pull_points, shot.extra_faces = [], [], [], []
    shot.tc_now = clamp(tc, 0, shot.clip_len)
    FX(shot, fr, tc).run()
    shot.shake_prev = fr.shake
    # arena
    rp = shot.root(clamp(tc, 0, shot.clip_len))
    shadows = [(rp, 1.6, 0.45)] + [(dm.p, 1.6, 0.4 * clamp(1 - dm.p[1] / 30, 0, 1)) for dm in dummies]
    lights = sorted(fr.lights, key=lambda x: -x[2])
    base = arena(cam, vivid(shot.pal) if not shot.outer else np.zeros(3), fr.dark, lights, [],
                 night=shot.outer and fr.dark > 0.3)
    g1 = fr.g1 / (1.0 + 0.5 * fr.g1.max(axis=2, keepdims=True))
    base = tone(base + g1 * (1.0 if not shot.inv else 0.6))
    fr.img8 = np.clip(base[..., ::-1] * 255, 0, 255).astype(np.uint8)
    fr.live = True
    draw_shadows(fr, shadows)
    # solids: caster, dummies, debris, walls
    faces = []
    Wm = shot.pose(clamp(tc, 0, shot.clip_len))
    ol = (0.85, 0.86, 0.95) if shot.outer else None
    cglow = None
    if shot.key == "Awaken":    # awakened: the caster's silhouette burns in the kit colour
        ta = shot.mark_time("VFX_Awaken")
        if ta is not None and tc >= ta:
            cglow = np.clip(vivid(shot.pal) * (0.45 + 0.35 * min(1.0, (tc - ta) / 0.3)), 0, 2.0)
            if shot.inv:
                cglow = None if shot.outer else shot.pal["rim"] * 0.6
    figure_boxes(Wm, rp, 0.0, 1.0, shot.colours, shot.weapon, faces, tag=ol, glow=cglow)
    for dm in dummies:
        dm.faces(t, faces)
    for M, P, col in shot._debris_faces:
        box_faces(M, P, np.zeros(3), np.ones(3), col, faces)
    faces += shot.extra_faces
    draw_faces(fr, faces)
    for P, sc_, b in shot.dust:
        r2 = RNG(int(P[0] * 7 + P[2] * 13))
        for k in range(10):
            th = k / 10 * 6.283 + r2.u(0, 0.5)
            Q = P + np.array([math.cos(th), 0.25 + 0.15 * r2.u(), math.sin(th)]) * sc_ * (2 + 7 * eo(b / 1.2))
            p, z, kk = cam.px(Q)
            if z > NEAR:
                fr.disc(0, p, sc_ * kk * (1.5 + 2 * b), [0.5, 0.47, 0.44], 0.35 * (1 - b / 1.4))
    fr.go_live()
    # composite
    img = fr.img8[..., ::-1].astype(np.float32) / 255.0
    glow = fr.g2
    small = cv2.resize(fr.g1 * 0.5 + glow, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    bloom = cv2.resize(cv2.GaussianBlur(small, (0, 0), 3.0), (W, H)) * 0.9 + \
        cv2.resize(cv2.GaussianBlur(small, (0, 0), 9.0), (W, H)) * 0.6
    gl = glow + bloom
    lum = gl.max(axis=2, keepdims=True)
    gl = gl / (1.0 + 0.6 * lum)
    img = img + gl * 1.25
    img = img + fr.flash[None, None, :]
    img = tone(img)
    # damage numbers
    for dm in dummies:
        for (th, val, big) in dm.nums:
            b = t - th
            if 0 <= b < 0.9:
                p, z, k = cam.px(dm.p + UP * 7.5 + UP * b * 3)
                if z > NEAR:
                    spr = text_sprite("{:,}".format(val), "InterDisplay-Black.otf", 26 if big else 19,
                                      (255, 214, 64) if big else (255, 255, 255), 3)
                    sc_ = 1.0 + 0.35 * max(0, 1 - b / 0.12)
                    if sc_ > 1.01:
                        spr = cv2.resize(spr, None, fx=sc_, fy=sc_)
                    blit(img, spr, p[0] - spr.shape[1] / 2, p[1] - spr.shape[0] / 2, alpha=1 - eio(max(0, b - 0.6) / 0.3))
    for fn in labels:
        fn(img, t)
    if extra_post:
        extra_post(img, t)
    return (np.clip(img, 0, 1) * 255).astype(np.uint8)[..., ::-1]


def segment_labels(kit_name, grade, key_label, name, info, pal, outer):
    main = C(pal["main"]) if not outer else np.array([0.95, 0.95, 1.0])
    title = text_sprite(name, "InterDisplay-Black.otf", 34, (255, 255, 255), 0)
    sub = text_sprite(info, "Inter-SemiBold.otf", 15, (205, 210, 225), 0)
    keyspr = text_sprite(key_label, "InterDisplay-Black.otf", 26 if len(key_label) <= 2 else 18, (12, 12, 16), 0)
    kitspr = text_sprite(kit_name if kit_name != "???" else "???", "InterDisplay-ExtraBold.otf", 18, (240, 240, 248), 0)
    grspr = text_sprite(grade.upper(), "Inter-Bold.otf", 12, tuple(int(x * 255) for x in np.clip(main * 1.1, 0, 1)), 0)

    def draw(img, t):
        a = clamp(t / 0.25, 0, 1)
        x = 28 - 30 * (1 - eo(t / 0.35))
        y = H - 92
        rounded(img, x - 10, y - 8, x + 52 + max(title.shape[1], sub.shape[1]) + 22, y + 66, (0.03, 0.03, 0.05), 0.55 * a, 10)
        kw = max(44, keyspr.shape[1] + 20)
        rounded(img, x, y + 4, x + kw, y + 44, main, a, 8)
        blit(img, keyspr, x + kw / 2 - keyspr.shape[1] / 2, y + 24 - keyspr.shape[0] / 2, a)
        blit(img, title, x + kw + 14, y, a)
        blit(img, sub, x + kw + 15, y + 42, a)
        blit(img, kitspr, 22, 16, 0.95)
        blit(img, grspr, 23, 16 + kitspr.shape[0] + 4, 0.95)
    return draw


# ------------------------------------------------------------------------------------------------ reels
class StillClip:
    def __init__(self, length):
        self.name, self.length, self.marks = "Idle", length, {}

    def pose(self, t):
        return idle_pose()


KIND_LABEL = {"aoe": "area", "projectile": "projectile", "zone": "zone", "dash": "dash", "summon": "summon",
              "transform": "transform", "construct": "construct", "grab": "grab", "trap": "trap", "buff": "buff",
              "counter": "counter", "swap": "swap", "stance": "stance"}


def kit_segments(kit_name, rk, mk, kd):
    folder, weapon = mk["folder"], mk["weapon"]
    outer = rk["grade"] == "Outer God"
    colours = kit_colours(rk["palette"], outer)
    moves = {m["key"]: m for m in kd["moves"]}
    segs = []
    for key in ("Z", "X", "C", "V", "F"):
        a = dict(rk["abilities"][key], grade=rk["grade"])
        clip = Clip(folder, mk["moves"][key]["tap"])
        shot = Shot(kit_name, key, a, [(clip, a["layers"], a.get("strike"))], folder, weapon, colours, a["seed"])
        dummies = place_dummies(a.get("strike"), shot)
        mv = moves[key]
        schedule_hits(shot, dummies, a.get("strike"), tier=int(mv["damage_tier"]), big=key == "F")
        info = "Range %d studs  ·  Tier %d  ·  %s" % (mv["range_studs"], mv["damage_tier"], KIND_LABEL.get(mv["kind"], mv["kind"]))
        stg = mk["moves"][key].get("stages") or []
        if len(stg) > 1:
            info += "  ·  %d stages" % len(stg)
        segs.append((key, a["name"], info, shot, dummies, a.get("strike")))
        # v5: a key with one clip per kit state (Musashi's rings) shows every state
        for vname, v in (mk["moves"][key].get("variants") or {}).items():
            vk = "%s_%s" % (key, vname)
            if v["clip"] == mk["moves"][key]["tap"] or vk not in rk["abilities"]:
                continue
            va = dict(rk["abilities"][vk], grade=rk["grade"])
            vshot = Shot(kit_name, key, va, [(Clip(folder, v["clip"]), va["layers"], va.get("strike"))], folder,
                         weapon, colours, va["seed"])
            vd = place_dummies(va.get("strike"), vshot)
            schedule_hits(vshot, vd, va.get("strike"), tier=int(mv["damage_tier"]), big=False)
            segs.append((vk, va["name"], "%s  ·  %s" % (info.split("  ·  ")[0], vname), vshot, vd, va.get("strike")))
    # M1 string
    a = dict(rk["abilities"]["M1"], grade=rk["grade"])
    m1 = mk["moves"]["M1"]
    clips = [(Clip(folder, c), a["hits"][i % len(a["hits"])], a["strikes"][i % len(a["strikes"])])
             for i, c in enumerate(m1["clips"])]
    shot = Shot(kit_name, "M1", a, clips, folder, weapon, colours, a["seed"])
    shot.motion = {"type": "dash", "from": None, "to": None, "dist": 0.0}
    shot.motion = None
    dummies = [Dummy(FWD * 7.0 + RIGHT * 0.5, np.zeros(3)), Dummy(FWD * 9.5 - RIGHT * 3.0, np.zeros(3))]
    for i, (c, _, st) in enumerate(shot.clips):
        if "HitStart" not in c.marks:
            continue
        t_at = shot.starts[i] + c.marks["HitStart"] + shot.pre
        last = i == len(shot.clips) - 1
        for dm in dummies:
            dmg = int(DMG[2] * (1.6 if last else 0.6) * (0.85 + 0.3 * roll(shot.seed, i, int(dm.home[0] * 10))))
            dm.hits.append((t_at + 0.02, st["knock"], st["power"], nrm(dm.home), dmg, last))
    segs.append(("M1", "M1 string", "%d-hit combo  ·  finisher launches" % len(clips), shot, dummies, None))
    # Awakening
    a = dict(rk["abilities"]["Awaken"], grade=rk["grade"])
    clip = Clip(folder, mk["moves"]["Awaken"]["clips"][0])
    shot = Shot(kit_name, "Awaken", a, [(clip, a["layers"], a.get("strike"))], folder, weapon, colours, a["seed"])
    dummies = place_dummies(a.get("strike"), shot)
    schedule_hits(shot, dummies, a.get("strike"), tier=4, big=True)
    segs.append(("AWAKEN", a["name"], "Awakening", shot, dummies, a.get("strike")))
    return segs, colours


def title_card(kit_name, rk, kd, colours, mk):
    outer = rk["grade"] == "Outer God"
    pal = rk["palette"]
    a = {"palette": pal, "inverted": rk["inverted"], "grade": rk["grade"], "element": rk["element"],
         "motif": rk["motif"], "motif2": "star", "layers": [
             {"fx": "aura", "at": "Start", "anchor": "root", "size": 1.4, "dur": 3.0, "color": "main"}]}
    still = StillClip(2.0)
    still.marks = {"Start": 0.0}
    shot = Shot(kit_name, "Title", a, [(still, a["layers"], None)], mk["folder"], mk["weapon"], colours, 7)
    shot.pre = 0.0
    shot.tail = 0.0
    shot.length = 2.0
    main = C(pal["main"]) if not outer else np.array([0.95, 0.95, 1.0])
    big = text_sprite(kit_name, "InterDisplay-Black.otf", 58, (255, 255, 255), 0)
    grade = text_sprite(rk["grade"].upper() + "  ·  " + rk["element"].upper(), "Inter-Bold.otf", 16,
                        tuple(int(x * 255) for x in np.clip(main * 1.1, 0, 1)), 0)
    sig = kd["signature_color"]
    sig = sig if len(sig) < 90 else sig[:87].rsplit(" ", 1)[0] + "..."
    sigs = text_sprite(sig, "Inter-SemiBold.otf", 15, (200, 205, 220), 0)
    keys = text_sprite("Z   X   C   V   F   ·   M1   ·   AWAKENING", "Inter-Bold.otf", 14, (170, 176, 196), 0)

    def draw(img, t):
        a_ = clamp(t / 0.3, 0, 1) * (1 - eio(max(0, t - 1.7) / 0.3))
        g = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
        img[:] = img * (1 - 0.55 * a_ * (0.4 + 0.6 * g))
        y = H * 0.56
        x = W / 2 - big.shape[1] / 2 + 20 * (1 - eo(t / 0.5))
        blit(img, big, x, y - big.shape[0], a_)
        cv2.line(img, (int(W / 2 - 120), int(y + 12)), (int(W / 2 + 120), int(y + 12)), tuple(float(v) for v in main), 2,
                 cv2.LINE_AA)
        blit(img, grade, W / 2 - grade.shape[1] / 2, y + 22, a_)
        blit(img, sigs, W / 2 - sigs.shape[1] / 2, y + 48, a_)
        blit(img, keys, W / 2 - keys.shape[1] / 2, y + 80, a_ * 0.9)
    plan = CamPlan(shot, [], None)
    plan.t_wide = 99
    plan.close_w = 18.0
    plan.az0 = 30.0
    return shot, plan, draw


HITSTOP_SECONDS = {"Light": 0.04, "Medium": 0.07, "Heavy": 0.10, "Ultimate": 0.16}


def hitstop_holds(shot):
    """v5: (segment time, seconds) of every contact freeze in the shot: Hitstop_<Tier> markers, +0.04 s with a Payoff
    marker at the same moment. The reel shows them as if every hit landed."""
    if os.environ.get("AK_NO_HITSTOP"):
        return []
    out = []
    for i, (c, _, _) in enumerate(shot.clips):
        ml = getattr(c, "mark_list", [])
        pay = [t for nm, t in ml if nm == "Payoff"]
        for nm, t in ml:
            if nm.startswith("Hitstop_") and nm[8:] in HITSTOP_SECONDS:
                sec = HITSTOP_SECONDS[nm[8:]] + (0.04 if any(abs(pt - t) < 0.03 for pt in pay) else 0.0)
                out.append((shot.pre + shot.starts[i] + t, sec))
    out.sort()
    return out


def warp_time(u, holds):
    """Output time -> shot time with the holds inserted (inside a hold the shot time stands still)."""
    acc = 0.0
    for at, sec in holds:
        if u - acc < at:
            break
        if u - acc < at + sec:
            return at
        acc += sec
    return u - acc


def render_kit(kit_name, out_path, stills_dir=None, only=None):
    rk = json.load(open(VC.VFX))["kits"][kit_name]
    mk = json.load(open(MANIFEST))["kits"][kit_name]
    kd = next(k for k in json.load(open(DATA_V3)) if k["name"] == kit_name)
    segs, colours = kit_segments(kit_name, rk, mk, kd)
    if only:
        segs = [s for s in segs if s[0] in only]
    proc = None
    if out_path:
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s",
                                 "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                                 "-crf", os.environ.get("AK_CRF", "25"), "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                                 out_path], stdin=subprocess.PIPE)
    chapters = []
    tcur = 0.0
    fi = 0
    if not only:
        shot, plan, draw = title_card(kit_name, rk, kd, colours, mk)
        shot.shake_prev = 0.0
        n = int(shot.length * FPS)
        for f in range(n):
            frm = render_frame(shot, [], plan, f / FPS, fi, [draw])
            if proc:
                proc.stdin.write(frm.tobytes())
            fi += 1
        tcur += n / FPS
    for key, name, info, shot, dummies, strike in segs:
        shot.shake_prev = 0.0
        plan = CamPlan(shot, dummies, strike)
        lab = segment_labels(kit_name, rk["grade"], key if key != "AWAKEN" else "AWAKEN", name, info, rk["palette"],
                             rk["grade"] == "Outer God")
        chapters.append({"key": key, "name": name, "t": round(tcur, 2)})
        holds = hitstop_holds(shot) if dummies else []
        n = int((shot.length + sum(h for _, h in holds)) * FPS)
        stride = int(os.environ.get("AK_STRIDE", 1))
        t_prev = 0.0
        for f in range(n):
            t = warp_time(f / FPS, holds)       # v5: the contact hitstop holds everything still for a few frames
            for dm in dummies:
                dm.step(t, max(t - t_prev, 0.0))
            t_prev = t
            if stride > 1 and f % stride:
                fi += 1
                continue
            def fade(img, tt, f=f):
                if f < 4:
                    img *= (f + 1) / 5.0
            frm = render_frame(shot, dummies, plan, t, fi, [lab], fade)
            if proc:
                proc.stdin.write(frm.tobytes())
            if stills_dir and (f % int(os.environ.get("AK_STILL_EVERY", 6)) == 0):
                os.makedirs(stills_dir, exist_ok=True)
                cv2.imwrite(os.path.join(stills_dir, "%s_%03d.jpg" % (key, f)), frm, [cv2.IMWRITE_JPEG_QUALITY, 88])
            fi += 1
        tcur += n / FPS
    if proc:
        proc.stdin.close()
        proc.wait()
    return chapters, tcur


def _job(args):
    kit, out_dir, stills = args
    mk = json.load(open(MANIFEST))["kits"][kit]
    out = os.path.join(out_dir, mk["slug"] + "_Showcase.mp4")
    import time
    import traceback
    t0 = time.time()
    try:
        ch, dur = render_kit(kit, None if os.environ.get("AK_NOVIDEO") else out,
                             os.path.join(out_dir, "stills", mk["slug"]) if stills else None)
    except Exception:
        traceback.print_exc()
        return kit, mk["slug"], None, [], -1, time.time() - t0
    return kit, mk["slug"], out, ch, dur, time.time() - t0


def main():
    out_dir = sys.argv[1]
    kits = sys.argv[2:] or list(json.load(open(MANIFEST))["kits"].keys())
    os.makedirs(out_dir, exist_ok=True)
    jobs = int(os.environ.get("AK_JOBS", 4))
    stills = os.environ.get("AK_STILLS") == "1"
    res = []
    if jobs > 1 and len(kits) > 1:
        from multiprocessing import Pool
        with Pool(jobs) as pool:
            for r in pool.imap_unordered(_job, [(k, out_dir, stills) for k in kits]):
                print("[reel] %-28s %5.1fs video in %5.0fs" % (r[0], r[4], r[5]), flush=True)
                res.append(r)
    else:
        for k in kits:
            r = _job((k, out_dir, stills))
            print("[reel] %-28s %5.1fs video in %5.0fs" % (r[0], r[4], r[5]), flush=True)
            res.append(r)
    chapters = {}
    p = os.path.join(out_dir, "chapters.json")
    if os.path.exists(p):
        chapters = json.load(open(p))
    for kit, slug, out, ch, dur, _ in res:
        if out is None:
            print("[reel] FAILED", kit)
            continue
        chapters[kit] = {"slug": slug, "file": os.path.basename(out), "duration": round(dur, 2), "chapters": ch}
    json.dump(chapters, open(p, "w"), indent=1)


if __name__ == "__main__":
    main()
