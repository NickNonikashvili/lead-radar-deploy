"""
Bake the AFTERSKY world heightfield + terrain maps (plain python3 + numpy + Pillow; no Blender).

    python3 _Source/scenes/map/gen_terrain.py [out_dir]

Writes into out_dir (default: the map build cache in the scratchpad):
  height.npy        float32 [rows=y south->north, cols=x west->east], TEX_STEP studs per sample
  albedo.png        sRGB base colour        (image top = north, so Blender 'Generated' coords map it 1:1)
  rough.png         roughness (L)
  mask.png          R = glass, G = snow, B = crater
  emit.png          emission colour (white-gold crater light), strength applied in the shader
  normal.png        object-space normal map from the full-res height
  water.png         water colour (depth tint + drifting ash), A = ash cover (roughness)
"""
import os, sys, time, math
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import world_data as W

OUT = sys.argv[1] if len(sys.argv) > 1 else \
    "/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/mapbuild"
os.makedirs(OUT, exist_ok=True)
t0 = time.time()

X0, X1, Y0, Y1 = W.DOMAIN
ST = float(os.environ.get('MAPSTEP', W.TEX_STEP))
NX, NY = int(round((X1 - X0) / ST)), int(round((Y1 - Y0) / ST))
xs = (X0 + (np.arange(NX) + 0.5) * ST).astype(np.float32)
ys = (Y0 + (np.arange(NY) + 0.5) * ST).astype(np.float32)
X, Y = np.meshgrid(xs, ys)          # [NY, NX]
print("grid", NX, NY)


# ---------------------------------------------------------------------------------------------
# noise
# ---------------------------------------------------------------------------------------------
def _perlin(x, y, seed):
    rng = np.random.RandomState(seed)
    perm = np.concatenate([rng.permutation(256)] * 2).astype(np.int32)
    ang = rng.uniform(0, 2 * np.pi, 256)
    gx, gy = np.cos(ang).astype(np.float32), np.sin(ang).astype(np.float32)
    xi, yi = np.floor(x).astype(np.int32), np.floor(y).astype(np.int32)
    xf, yf = (x - xi).astype(np.float32), (y - yi).astype(np.float32)
    xi &= 255
    yi &= 255
    u = xf * xf * xf * (xf * (xf * 6 - 15) + 10)
    v = yf * yf * yf * (yf * (yf * 6 - 15) + 10)

    def g(ix, iy, dx, dy):
        h = perm[perm[ix] + iy]
        return gx[h] * dx + gy[h] * dy
    n00 = g(xi, yi, xf, yf)
    n10 = g((xi + 1) & 255, yi, xf - 1, yf)
    n01 = g(xi, (yi + 1) & 255, xf, yf - 1)
    n11 = g((xi + 1) & 255, (yi + 1) & 255, xf - 1, yf - 1)
    a = n00 + u * (n10 - n00)
    b = n01 + u * (n11 - n01)
    return (a + v * (b - a)) * 1.41


def _resize(a, shape):
    im = Image.fromarray(a.astype(np.float32), mode="F")
    return np.asarray(im.resize((shape[1], shape[0]), Image.BICUBIC), dtype=np.float32)


def noise(wavelength, seed):
    """One Perlin octave over the whole grid, wavelength in studs, ~[-1, 1]. Coarse octaves are upsampled."""
    step = max(ST, wavelength / 12.0)
    k = max(1, int(step // ST))
    if k == 1:
        return _perlin(X / wavelength, Y / wavelength, seed)
    sx, sy = xs[::k], ys[::k]
    sX, sY = np.meshgrid(sx, sy)
    n = _perlin(sX / wavelength, sY / wavelength, seed)
    return _resize(n, X.shape)


def fbm(wavelength, octaves=4, seed=0, gain=0.5, lac=2.0):
    tot, amp, norm, wl = np.zeros_like(X), 1.0, 0.0, wavelength
    for o in range(octaves):
        tot += amp * noise(wl, seed * 31 + o * 7 + 1)
        norm += amp
        amp *= gain
        wl /= lac
    return tot / norm


def ridged(wavelength, octaves=5, seed=0, gain=0.55):
    tot, amp, norm, wl = np.zeros_like(X), 1.0, 0.0, wavelength
    prev = np.ones_like(X)
    for o in range(octaves):
        n = 1.0 - np.abs(noise(wl, seed * 17 + o * 5 + 3))
        n = n * n
        tot += amp * n * prev
        prev = np.clip(n * 1.6, 0, 1)
        norm += amp
        amp *= gain
        wl /= 2.0
    return tot / norm


def ss(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0.0, 1.0)
    return t * t * (3 - 2 * t)


def smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0.0, 1.0)
    return b + (a - b) * h - k * h * (1.0 - h)


def smax(a, b, k):
    return -smin(-a, -b, k)


def seg_dist(px, py, a, b):
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    t = np.clip(((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy), 0, 1)
    return np.hypot(px - (ax + t * dx), py - (ay + t * dy)), t


def poly_dist(px, py, pts):
    """Distance to a polyline + arc parameter (0..1) of the closest point."""
    lens = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    tot = sum(lens)
    best = np.full(px.shape, 1e9, np.float32)
    par = np.zeros(px.shape, np.float32)
    acc = 0.0
    for i in range(len(pts) - 1):
        d, t = seg_dist(px, py, pts[i], pts[i + 1])
        m = d < best
        best = np.where(m, d, best)
        par = np.where(m, (acc + t * lens[i]) / tot, par)
        acc += lens[i]
    return best, par


def blur(a, r):
    """Separable box blur (3 passes ~ gaussian), r in samples."""
    if r < 1:
        return a
    out = a.astype(np.float32)
    for _ in range(3):
        for ax in (0, 1):
            c = np.cumsum(np.pad(out, [(r + 1, r) if i == ax else (0, 0) for i in range(2)], mode="edge"),
                          axis=ax, dtype=np.float64)
            if ax == 0:
                out = ((c[2 * r + 1:] - c[:-2 * r - 1]) / (2 * r + 1)).astype(np.float32)
            else:
                out = ((c[:, 2 * r + 1:] - c[:, :-2 * r - 1]) / (2 * r + 1)).astype(np.float32)
    return out


def worley_edges(cx, cy, half, cell, seed):
    """Distance-to-cell-edge (F2-F1) Worley pattern on a sub-window; returns (window slices, field)."""
    ix0 = max(0, int((cx - half - X0) / ST)); ix1 = min(NX, int((cx + half - X0) / ST))
    iy0 = max(0, int((cy - half - Y0) / ST)); iy1 = min(NY, int((cy + half - Y0) / ST))
    sx, sy = X[iy0:iy1, ix0:ix1] / cell, Y[iy0:iy1, ix0:ix1] / cell
    rng = np.random.RandomState(seed)
    jit = rng.uniform(0, 1, (512, 512, 2)).astype(np.float32)
    bx, by = np.floor(sx).astype(np.int32), np.floor(sy).astype(np.int32)
    f1 = np.full(sx.shape, 9.0, np.float32)
    f2 = np.full(sx.shape, 9.0, np.float32)
    for oy in (-1, 0, 1):
        for ox in (-1, 0, 1):
            cxx, cyy = bx + ox, by + oy
            j = jit[cyy % 512, cxx % 512]
            d = np.hypot(cxx + j[..., 0] - sx, cyy + j[..., 1] - sy)
            f2 = np.where(d < f1, f1, np.minimum(f2, d))
            f1 = np.minimum(f1, d)
    return (slice(iy0, iy1), slice(ix0, ix1)), (f2 - f1)


# ---------------------------------------------------------------------------------------------
# HEIGHT
# ---------------------------------------------------------------------------------------------
print("height ...")
n_big = fbm(3400, 3, 1)
n_mid = fbm(800, 3, 2)
n_small = fbm(170, 3, 3)
H = 62 + 38 * n_big + 15 * n_mid + 4 * n_small + 46 * (ridged(1900, 4, 50) - 0.45)

# star scars: small old impact craters scattered across the wilds
scars = np.zeros_like(X)
_rng = np.random.RandomState(77)
for _k in range(90):
    cx_, cy_, r_ = _rng.uniform(-7500, 8500), _rng.uniform(-4500, 9800), _rng.uniform(25, 130)
    if math.hypot(cx_, cy_ - 7500) < 3000 or math.hypot(cx_, cy_) < 700 or (abs(cx_) < 1100 and -3300 < cy_ < -400):
        continue
    sl = (slice(max(0, int((cy_ - 3 * r_ - Y0) / ST)), int((cy_ + 3 * r_ - Y0) / ST) + 1),
          slice(max(0, int((cx_ - 3 * r_ - X0) / ST)), int((cx_ + 3 * r_ - X0) / ST) + 1))
    rr = np.hypot(X[sl] - cx_, Y[sl] - cy_) / r_
    H[sl] += np.where(rr < 1, -0.3 * r_ * (1 - rr * rr), 0) + 0.1 * r_ * np.exp(-((rr - 1) / 0.25) ** 2)
    scars[sl] = np.maximum(scars[sl], np.exp(-((rr - 1.05) / 0.55) ** 2) * (rr < 3))
del rr

# southern ash downs, eastern hills, northern rim
south = ss(-2700, -4600, Y)
H += south * (170 + 150 * ridged(1500, 4, 4))
east = ss(6900, 9600, X)
H += east * (140 + 120 * fbm(1300, 3, 5))
north = ss(9000, 10600, Y)
nr = ridged(1800, 5, 6)
H += north * (180 + 380 * nr) * (0.6 + 0.4 * ss(800, 4000, np.abs(X))) * (1 + 0.6 * ss(-2500, -6000, X))
del south, east, nr

# Glasslands plateau with mirrored dunes and star-impact craters
gx, gy = (X - 4900) / 3100, (Y - 6350) / 2500
g_e = np.sqrt(gx * gx + gy * gy) + 0.55 * fbm(2200, 4, 7)
glass = ss(1.12, 0.82, g_e)
a = math.radians(32)
u = (X * math.cos(a) + Y * math.sin(a)) / 230.0 + 2.2 * fbm(1400, 3, 8)
dune = 30 * (1 - np.abs(np.sin(np.pi * u))) ** 1.7
u2 = (X * math.cos(a + 1.2) + Y * math.sin(a + 1.2)) / 120.0 + 1.5 * fbm(700, 2, 9)
dune += 9 * (1 - np.abs(np.sin(np.pi * u2))) ** 2
H += glass * (135 + 18 * fbm(2200, 2, 10) + dune - 12)
impact_rim = np.zeros_like(X)
for (ix, iy, ir) in W.IMPACTS:
    rr = np.hypot(X - ix, Y - iy) / ir
    H += glass * np.where(rr < 1, -0.28 * ir * (1 - rr * rr), 0) + glass * 0.09 * ir * np.exp(-((rr - 1) / 0.22) ** 2)
    impact_rim = np.maximum(impact_rim, np.exp(-((rr - 1.0) / 0.5) ** 2) * (rr < 2.4) + (rr < 1) * 0.7)
del gx, gy, g_e, dune, u2, rr
dune_phase = (1 - np.abs(np.sin(np.pi * u))).astype(np.float16)
del u

# Rootwild: rolling, damp ground (the canopy itself is instanced in Blender)
rx, ry = (X - 4400) / 2600, (Y - 700) / 2650
r_e = np.sqrt(rx * rx + ry * ry) + 0.45 * fbm(2400, 3, 11) + 0.22 * fbm(700, 3, 64)
rootwild = ss(1.08, 0.80, r_e)
_fn = 700 * fbm(1400, 3, 51)
forest = np.maximum(rootwild, ss(5900, 7000, X + _fn) * ss(3700, 2500, Y + _fn) * ss(-4300, -3000, Y - _fn))
del _fn
H = H * (1 - 0.35 * rootwild) + rootwild * (22 + 22 * fbm(650, 3, 12))
del rx, ry, r_e

# Frostbound Reach massif (rotated ellipse) + its observatory peak + the pass
fx, fy = X - (-5000), Y - 7000
ca, sa = math.cos(math.radians(-45)), math.sin(math.radians(-45))
fu, fv = (fx * ca + fy * sa) / 4200, (-fx * sa + fy * ca) / 2300
f_e = np.sqrt(fu * fu + fv * fv) + 0.45 * fbm(2000, 4, 13)
fmask = ss(1.15, 0.55, f_e)
fmask = np.maximum(fmask, north * ss(-3000, -6000, X + 600 * n_big))
rm = ridged(2300, 6, 14)
M = fmask ** 1.15 * (220 + 1150 * rm)
obs = W.LANDMARKS["observatory"]["pos"]
del fx, fy, fu, fv, f_e, rm
H = smax(H, H + M, 30)
del M
H = np.where(H > 1100, 1100 + (H - 1100) * 0.28, H)
# high glen (thunder glen) and the inner valley where the sky-ship lies
for (cx, cy, rr_, z_) in [(-5650, 5950, 520, 610), (-4350, 6650, 650, 760)]:
    d = np.hypot(X - cx, Y - cy)
    w_ = ss(rr_ * 1.9, rr_ * 0.6, d + 160 * n_mid)
    H = H + ((z_ + (H - z_) * 0.25) - H) * w_ * (H > z_)
# the pass: a narrow notch climbing from the south-east to the saddle at 520, then into the Reach
ppts = [(-2150, 4350), (-3050, 5150), (-3950, 6050)]
dpass, tpass = poly_dist(X, Y, ppts)
dpass = np.abs(dpass + 260 * fbm(900, 3, 59))
zpass = np.interp(tpass, [0, 0.5, 1.0], [240, 520, 640])
H = smin(H, zpass + np.maximum(dpass - 80, 0) * 1.9 + 6 * n_small, 25)
del dpass, tpass, zpass
dob = np.hypot(X - obs[0], Y - obs[1])
_cand = np.where(dob < 400, H, -1e9)
_ip = np.unravel_index(np.argmax(_cand), H.shape)
PEAK = (float(xs[_ip[1]]), float(ys[_ip[0]]))
dpk = np.hypot(X - PEAK[0], Y - PEAK[1])
H += (1650 - H[_ip]) * np.exp(-(dpk / 1300) ** 2)
del _cand, dpk
print("observatory summit at", PEAK)
del dob

# The Wound
wc = W.WOUND
wr = np.hypot(X - wc["centre"][0], Y - wc["centre"][1]) + 110 * fbm(700, 3, 15)
Hrim0 = 95.0
apron = np.clip((wc["apron_r"] - wr) / (wc["apron_r"] - wc["rim_r"]), 0, 1) ** 2.3 * (wc["rim_z"] - Hrim0)
H_out = H + apron
t = np.clip((wr - wc["floor_r"]) / (wc["rim_r"] - wc["floor_r"]), 0, 1)
H_in = wc["floor_z"] + (wc["rim_z"] - wc["floor_z"]) * t ** 1.55 + 22 * n_small + 30 * n_mid * (1 - t)
H_in = np.where(wr < wc["pit_r"] * 1.5,
                H_in + (wc["pit_z"] - H_in) * ss(wc["pit_r"] * 1.5, wc["pit_r"] * 0.85, wr), H_in)
H = np.where(wr < wc["rim_r"], H_in, H_out)
H = np.where(np.abs(wr - wc["rim_r"]) < 40, blur(H, 3), H)
del apron, H_out, t, H_in

# Kindle ridge (steep south face toward the Graveyard, gentle north side)
rp = [(p[0], p[1]) for p in W.RIDGE]
dr, tr = poly_dist(X, Y, rp)
seglen = np.cumsum([0] + [math.hypot(rp[i + 1][0] - rp[i][0], rp[i + 1][1] - rp[i][1]) for i in range(len(rp) - 1)])
crest = np.interp(tr, seglen / seglen[-1], [p[2] for p in W.RIDGE])
# side: south of the line -> narrower profile
south_side = Y < np.interp(X, [p[0] for p in rp], [p[1] for p in rp])
wid = np.where(south_side, 330.0, 900.0)
ridge = crest * np.exp(-(dr / wid) ** 2) + 10 * n_mid - (1 - ss(2600, 1500, dr)) * 4000
H = smax(H, ridge, 40)
del dr, tr, crest, south_side, wid, ridge
rk = np.hypot(X, Y)
H = H + (120 + 3 * n_small - H) * ss(400, 230, rk)
del rk

# Graveyard of Trucks valley (closed to the south by the ash downs)
xv = 90 * np.sin(Y / 1000.0)
vy = ss(-420, -800, Y) * ss(-3900, -3300, Y)
_wf = np.clip(np.sin(np.pi * np.clip((Y + 3600) / 3300, 0, 1)), 0.05, 1) ** 0.6
dxv = np.abs(X - xv) / np.maximum(_wf, 0.35)
del _wf
floor = 20 + 0.0025 * (Y + 600) * -1 * 0 + 5 * n_mid + 2 * n_small
V = floor + 240 * ss(360, 1350, dxv) ** 1.25 + 25 * n_mid * ss(360, 1350, dxv) + np.maximum(dxv - 1350, 0) * 0.6
H = H + 150 * np.exp(-(X / 2400) ** 2) * ss(-700, -1500, Y) * ss(-4600, -3600, Y)   # flanking hills
H = np.where(vy > 0, smin(H, V + (1 - vy) * 600, 40), H)
gyd = (ss(1050, 420, dxv + 220 * fbm(600, 3, 52)) * vy).astype(np.float16)
del xv, floor, V

# Drowned coast low plain + broadcast hill + lighthouse point
coast_y = [-7000, -5000, -3600, -2600, -1500, -500, 500, 1600, 3000, 4500, 6500, 9000, 12500]
coast_x = [-3000, -5600, -7050, -7350, -7480, -7580, -7480, -7650, -7450, -7850, -8300, -8200, -8000]
cxl = np.interp(Y, coast_y, coast_x)
dco = X - cxl + 520 * fbm(2600, 4, 16) + 130 * fbm(320, 2, 17)
_isl = fbm(1100, 4, 60)
dco = np.maximum(dco, np.where(dco > -2600, (_isl - 0.40) * 5000 - 200, -1e4))
del _isl
hd, _ = seg_dist(X, Y, (-7000, -2050), (-7850, -2480))
dco += 620 * np.exp(-(hd / 240) ** 2)
_bn = 450 * fbm(1300, 3, 53)
lowband = ss(-4200, -2700, Y + _bn) * ss(1500, 400, Y + _bn)
del _bn
lowz = 1.5 + 8 * fbm(650, 3, 18) + 4 * n_small
H = H + (lowz - H) * ss(3300, 1500, dco + 650 * fbm(1100, 3, 54)) * lowband
bc = W.LANDMARKS["broadcast"]["pos"]
dbc = np.hypot(X - bc[0], Y - bc[1])
_hr = np.hypot((X - bc[0]) * 0.8, (Y - bc[1]) * 1.25) + 260 * fbm(900, 3, 56)
_hill = np.exp(-(_hr / 820) ** 2) * (0.72 + 0.5 * ridged(700, 4, 57))
_ib = (int((bc[1] - Y0) / ST), int((bc[0] - X0) / ST))
H = H + _hill * (265 - H[_ib]) / max(float(_hill[_ib]), 0.2)
del dbc, _hr, _hill
lh = W.LANDMARKS["lighthouse"]["pos"]
H += 42 * np.exp(-(np.hypot(X - lh[0], Y - lh[1]) / 330) ** 2)
del cxl, hd, lowz

# Old Babel's drowned bay and its channel to the sea
bx, by = W.BAY["centre"]
be = np.sqrt(((X - bx) / W.BAY["radii"][0]) ** 2 + ((Y - by) / W.BAY["radii"][1]) ** 2) + 0.65 * fbm(1300, 4, 19)
Tb = W.BAY["floor"] + 70 * ss(0.55, 1.07, be) + np.maximum(be - 1.07, 0) * 500 + 6 * n_small
H = smin(H, Tb, 35)
(ca0, ca1, cw) = W.CHANNEL
cw = cw * 1.0
dch, tch = seg_dist(X, Y, ca0, ca1)
dch = np.abs(dch + 900 * fbm(2400, 3, 20) + 150 * fbm(500, 2, 21))
Tc = -32 + 60 * ss(0.30 * cw, 0.62 * cw, dch) + np.maximum(dch - 0.62 * cw, 0) * 0.7
H = smin(H, Tc, 30)
babel_shore = ss(1.45, 1.0, be)
del be, Tb, dch, tch, Tc

# The Ash Sea
land = ss(-420, 160, dco)
seafloor = -55 - 160 * ss(0, -3000, dco) + 15 * n_mid
H = seafloor + (H - seafloor) * land
fmask = fmask.astype(np.float16)
del land, seafloor, north

H = H.astype(np.float32)
for _nm in ("glass", "forest", "rootwild", "impact_rim", "scars", "wr", "dco", "dxv", "vy", "lowband", "babel_shore",
            "n_big", "n_mid", "n_small"):
    globals()[_nm] = globals()[_nm].astype(np.float16)
np.save(os.path.join(OUT, "height.npy"), H)
im_ = np.unravel_index(np.argmax(H), H.shape)
_far = np.where(np.hypot(X - obs[0], Y - obs[1]) > 1500, H, -1e9)
print("highest away from the observatory: %.0f" % _far.max()); del _far
print("height done %.1fs  min %.0f max %.0f at x=%.0f y=%.0f" % (time.time() - t0, H.min(), H.max(), xs[im_[1]], ys[im_[0]]))


def at(x, y):
    i, j = int((y - Y0) / ST), int((x - X0) / ST)
    return float(H[i, j])


for k, v in W.LANDMARKS.items():
    print("  %-12s z=%.0f" % (k, at(*v["pos"])))

# ---------------------------------------------------------------------------------------------
# NORMALS / SLOPE / CAVITY
# ---------------------------------------------------------------------------------------------
dzdx = np.gradient(H, ST, axis=1)
dzdy = np.gradient(H, ST, axis=0)
nz = 1.0 / np.sqrt(dzdx * dzdx + dzdy * dzdy + 1)
nxv, nyv = -dzdx * nz, -dzdy * nz
slope = 1.0 - nz                                # 0 flat .. 1 vertical
cav = H - blur(H, 12)                           # + on crests, - in hollows
cav = np.clip(cav / 40.0, -1, 1)

# ---------------------------------------------------------------------------------------------
# ALBEDO / ROUGHNESS / MASKS / EMISSION
# ---------------------------------------------------------------------------------------------
print("maps ...")


def hexc(h):
    return np.array([int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)], np.float32)


def lerp(a, b, t):
    t = t[..., None] if np.ndim(t) == 2 else t
    return a + (b - a) * t


c1, c2 = fbm(2600, 3, 21), fbm(380, 3, 22)
cn = np.clip(0.5 + 0.55 * c1 + 0.35 * c2, 0, 1)
alb = lerp(hexc("47443f"), hexc("7d776e"), cn)
rust = ss(0.35, 0.6, fbm(900, 3, 23)) * 0.45
alb = lerp(alb, hexc("6a4b38"), rust)
# wind-blown ash drifts (pale streaks, WSW-ENE) and dark basalt patches
_dr = _resize(_perlin(np.meshgrid(xs[::4], ys[::4])[0] / 3200.0, np.meshgrid(xs[::4], ys[::4])[1] / 700.0, 62), X.shape)
alb = lerp(alb, hexc("8f897f"), ss(0.25, 0.7, _dr + 0.4 * c2) * 0.35)
alb = lerp(alb, hexc("35322f"), ss(0.3, 0.65, fbm(1400, 4, 63)) * 0.4)
del _dr
rough = np.full(X.shape, 0.92, np.float32)

# Rootwild floor (mostly hidden under the canopy)
alb = lerp(alb, hexc("2c3027"), forest * 0.9)
# Graveyard floor: rust dirt
alb = lerp(alb, hexc("5c4a3a"), gyd.astype(np.float32) * 0.45 * ss(-0.4, 0.2, fbm(300, 3, 61)))
# coast plain mud + wet edge
coastal = ss(2900, 1900, dco) * lowband
alb = lerp(alb, hexc("3f3a32"), coastal * 0.8)
wet = ss(10, 0, H) * (H > -1)
alb = lerp(alb, hexc("2a2824"), wet * 0.6)
rough = rough - wet * 0.35
# beaches (ash sand) along the open sea
beach = ss(14, 2, H) * ss(-1, 2, H) * ss(-600, 300, dco) * ss(700, 0, dco)
alb = lerp(alb, hexc("74706a"), beach * 0.4)
# Old Babel shores: concrete city floor with a street grid
grid = ((np.abs(((X + 20) % 110) - 55) < 6) | (np.abs(((Y + 40) % 110) - 55) < 6)).astype(np.float32)
bsn = babel_shore * ss(-0.2, 0.3, fbm(500, 3, 55))
alb = lerp(alb, hexc("57575a"), bsn * 0.5)
alb = lerp(alb, hexc("3a3b3f"), bsn * grid * 0.18)
# coast suburbs street grid (streets every 90 studs, some flooded)
cgrid = ((np.abs(((X + 30) % 90) - 45) < 5) | (np.abs(((Y + 10) % 90) - 45) < 5)).astype(np.float32)
alb = lerp(alb, hexc("30302f"), coastal * cgrid * 0.55)

# Highways (broken)
for hw in W.HIGHWAYS:
    dh, th = poly_dist(X, Y, hw["pts"])
    keep = np.ones_like(dh)
    for (g0, g1) in hw["gaps"]:
        keep *= 1 - ((th > g0) & (th < g1))
    road = ss(22, 14, dh) * keep
    alb = lerp(alb, hexc("26272a"), road * 0.85 * (1 - forest * 0.9))
    alb = lerp(alb, hexc("8a8478"), (ss(4, 0, np.abs(dh - 18)) * keep * 0.25 * (1 - forest)))

# star scars: pale fused rims
alb = lerp(alb, hexc("9c968a"), np.clip(scars, 0, 1) * 0.45 * (1 - forest))
rough = rough - np.clip(scars, 0, 1) * 0.3

# Glasslands: pale fused glass, darker swirls, bright impact splashes
gn = np.clip(0.5 + 0.6 * fbm(900, 4, 24), 0, 1)
galb = lerp(hexc("8e8b82"), hexc("d9d4c6"), gn)
galb = lerp(galb, hexc("6f6d68"), ss(0.2, 0.75, dune_phase.astype(np.float32) ** 6) * 0.35)
galb = lerp(galb, hexc("ece7da"), np.clip(impact_rim, 0, 1) * 0.6)
alb = lerp(alb, galb, glass)
rough = rough + (0.10 + 0.08 * gn - rough) * glass

# Frostbound and the northern rim: rock by slope, snow by height
rock = np.clip(0.5 + 0.7 * fbm(600, 4, 25), 0, 1)
ralb = lerp(hexc("3d3935"), hexc("726b63"), rock)
mount = ss(260, 520, H) * (1 - glass) * (1 - (wr < 2600))
alb = lerp(alb, ralb, mount)
snowline = 620 + 200 * fbm(1300, 4, 26) - 70 * cav + (1 - fmask.astype(np.float32)) * 650
snow = ss(snowline - 90, snowline + 60, H) * ss(0.42, 0.22, slope + 0.12 * fbm(200, 2, 58)) * (1 - glass)
snow = np.maximum(snow, ss(snowline + 250, snowline + 450, H) * ss(0.75, 0.5, slope))
frost = ss(snowline - 260, snowline - 90, H) * ss(0.25, 0.1, slope) * 0.55 * (1 - glass) * ss(3600, 4600, Y)
snow = np.clip(np.maximum(snow, frost * ss(0.3, 0.7, fbm(250, 2, 27) + 0.5)), 0, 1)
alb = lerp(alb, hexc("dde3e8"), snow)
rough = rough + (0.62 - rough) * snow

# The Wound: scorched rim, radial ejecta rays of star-fused glass, dark crater with glowing fissures
rays = np.zeros_like(X)
_wy = slice(max(0, int((wc["centre"][1] - 4000 - Y0) / ST)), min(NY, int((wc["centre"][1] + 4000 - Y0) / ST)))
_wx = slice(max(0, int((wc["centre"][0] - 4000 - X0) / ST)), min(NX, int((wc["centre"][0] + 4000 - X0) / ST)))
ang = np.arctan2(Y[_wy, _wx] - wc["centre"][1], X[_wy, _wx] - wc["centre"][0])
wrw = wr[_wy, _wx].astype(np.float32)
rw = np.zeros_like(ang)
rng = np.random.RandomState(5)
for k in range(46):
    a0 = rng.uniform(-np.pi, np.pi)
    wdt = rng.uniform(0.012, 0.05)
    ln = rng.uniform(1800, 3900)
    da = (ang - a0 + np.pi) % (2 * np.pi) - np.pi
    rw = np.maximum(rw, np.exp(-(da / wdt) ** 2) * ss(ln, wc["rim_r"], wrw) * rng.uniform(0.4, 1.0))
rays[_wy, _wx] = rw
del ang, rw, da
rays *= ss(wc["rim_r"] - 50, wc["rim_r"] + 150, wr) * (0.6 + 0.4 * ss(-0.3, 0.4, fbm(300, 2, 28)))
alb = lerp(alb, hexc("1f1c1a"), ss(wc["rim_r"] + 500, wc["rim_r"] - 100, wr) * 0.75)
alb = lerp(alb, hexc("b4ada0"), np.clip(rays, 0, 1) * 0.65)
rough = rough - np.clip(rays, 0, 1) * 0.45
crater = ss(wc["rim_r"] + 30, wc["rim_r"] - 120, wr).astype(np.float32)
alb = lerp(alb, hexc("191614"), crater)

emit = np.zeros(X.shape + (3,), np.float32)
(sly, slx), edges = worley_edges(0, 7500, 1300, 95.0, 30)
(_, _), edges2 = worley_edges(0, 7500, 1300, 260.0, 31)
win_r = wr[sly, slx]
fiss = ss(0.10, 0.0, edges) * 0.7 + ss(0.06, 0.0, edges2) * 1.0
fiss *= ss(wc["rim_r"] - 80, wc["floor_r"] * 0.9, win_r)
glowfloor = ss(wc["floor_r"] + 250, wc["pit_r"], win_r) * 0.35 + ss(wc["pit_r"] * 1.7, wc["pit_r"] * 0.9, win_r) * 1.3
inten = np.clip(fiss * (0.55 + 0.45 * ss(wc["rim_r"], 200, win_r)) + glowfloor, 0, 3)
emit[sly, slx] = hexc("fff1c1")[None, None, :] * (inten[..., None] / 3.0)
# faint white-gold seep along the ejecta rays just outside the rim
seep = np.clip(rays, 0, 1) * ss(wc["rim_r"] + 900, wc["rim_r"], wr) * 0.05
emit += hexc("fff1c1")[None, None, :] * seep[..., None]
emit = np.clip(emit, 0, 1)

# hillshade-ish cavity accent (keeps the map legible in shadow)
alb = alb * (1.0 + 0.10 * cav[..., None])

# sea floor (under water, mostly unseen) dark
alb = lerp(alb, hexc("1c2022"), ss(0, -15, H))
alb = np.clip(alb, 0, 1)
rough = np.clip(rough, 0.04, 1.0)

mask = np.stack([glass, snow, crater], -1)
# coarse region masks for instancing in Blender (every 5th texel)
np.savez_compressed(os.path.join(OUT, "masks.npz"), step=ST * 5,
                    forest=forest[::5, ::5].astype(np.float16), glass=glass[::5, ::5].astype(np.float16),
                    coastal=coastal[::5, ::5].astype(np.float16), babel=babel_shore[::5, ::5].astype(np.float16),
                    frost=fmask[::5, ::5].astype(np.float16), graveyard=gyd[::5, ::5].astype(np.float16),
                    snow=snow[::5, ::5].astype(np.float16), slope=slope[::5, ::5].astype(np.float16))

# WATER: depth tint + drifting ash
depth = np.clip(-H, 0, 400)
wcol = lerp(hexc("57564f"), hexc("363c3f"), ss(2, 40, depth))
wcol = lerp(wcol, hexc("252b2e"), ss(60, 260, depth))
# ash drift: long streaks drifting along the coast
cX, cY = np.meshgrid(xs[::4], ys[::4])
_w1 = _perlin(cX / 5000.0, cY / 5000.0, 42) * 1.2
_w2 = _perlin(cX / 3000.0 + 7, cY / 3000.0, 43) * 2.0
ash = _resize(_perlin((cX * 0.85 + cY * 0.53) / 2600.0 + _w1, (-cX * 0.53 + cY * 0.85) / 520.0 + _w2, 40), X.shape)
ash = ash + 0.5 * fbm(300, 3, 41)
ashc = ss(0.25, 0.75, ash) * (0.35 + 0.65 * ss(0, -2500, dco))
wcol = lerp(wcol, hexc("6d6a64"), ashc * 0.42)
wcol = np.clip(wcol, 0, 1)


# ---------------------------------------------------------------------------------------------
# save (image top = north)
# ---------------------------------------------------------------------------------------------
def save_rgb(a, name, srgb=True):
    a = np.flipud(np.clip(a, 0, 1))
    if srgb:
        a = np.where(a <= 0.0031308, a * 12.92, 1.055 * np.power(a, 1 / 2.4) - 0.055)   # linear-ish -> sRGB
    Image.fromarray((a * 255 + 0.5).astype(np.uint8)).save(os.path.join(OUT, name), optimize=False)


def save_raw(a, name):
    a = np.flipud(np.clip(a, 0, 1))
    mode = "L" if a.ndim == 2 else None
    Image.fromarray((a * 255 + 0.5).astype(np.uint8), mode).save(os.path.join(OUT, name))


# colours above were authored as sRGB hex -> they are already display values; save them directly
save_raw(alb, "albedo.png")
save_raw(rough, "rough.png")
save_raw(mask, "mask.png")
save_raw(emit, "emit.png")
save_raw(np.stack([nxv * 0.5 + 0.5, nyv * 0.5 + 0.5, nz * 0.5 + 0.5], -1), "normal.png")
save_raw(np.concatenate([wcol, ashc[..., None]], -1), "water.png")
# a small preview for eyeballing
pv = Image.open(os.path.join(OUT, "albedo.png")).resize((NX // 6, NY // 6))
pv.save(os.path.join(OUT, "albedo_preview.png"))
hp = np.flipud(np.clip((H + 200) / 1900, 0, 1))
Image.fromarray((hp * 255).astype(np.uint8)).resize((NX // 6, NY // 6)).save(os.path.join(OUT, "height_preview.png"))
print("done %.1fs" % (time.time() - t0))
import resource; print("peak RSS MB", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024)
