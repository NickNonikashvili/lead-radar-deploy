"""
Pure-numpy denoiser for the map render (this Blender build ships without OIDN).

Edge-avoiding a-trous wavelet filter (SVGF-style) applied to *demodulated* illumination: the colour/albedo is
divided out first, the smooth lighting is filtered with weights from the normal and depth passes and from the
pre-blurred luminance (so shadow edges and silhouettes stay crisp), then the albedo is multiplied back.

    atrous(img, normal, depth, iters=4, sigma_n=64.0, sigma_z=..., sigma_l=...) -> filtered img
All arrays float32, HxWxC (depth HxW).
"""
import numpy as np

_K = np.array([1 / 16, 1 / 4, 3 / 8, 1 / 4, 1 / 16], np.float32)


def _shift(a, dy, dx):
    """a shifted by (dy, dx) with edge clamping (same shape)."""
    h, w = a.shape[:2]
    ys = np.clip(np.arange(h) + dy, 0, h - 1)
    xs = np.clip(np.arange(w) + dx, 0, w - 1)
    return a[ys][:, xs]


def _lum(a):
    return a[..., 0] * 0.2126 + a[..., 1] * 0.7152 + a[..., 2] * 0.0722


def _box(a, r):
    if r < 1:
        return a
    out = a
    for ax in (0, 1):
        pad = [(r + 1, r) if i == ax else (0, 0) for i in range(out.ndim)]
        c = np.cumsum(np.pad(out, pad, mode="edge"), axis=ax, dtype=np.float64)
        sl_hi = [slice(None)] * out.ndim
        sl_lo = [slice(None)] * out.ndim
        sl_hi[ax] = slice(2 * r + 1, None)
        sl_lo[ax] = slice(None, -2 * r - 1)
        out = ((c[tuple(sl_hi)] - c[tuple(sl_lo)]) / (2 * r + 1)).astype(np.float32)
    return out


def atrous(img, normal, depth, iters=4, sigma_n=48.0, sigma_z=0.02, sigma_l=4.0, rows=None):
    """Filter img (HxWx3). normal HxWx3 (unit), depth HxW. Processed in row bands to bound memory."""
    h = img.shape[0]
    band = rows or h
    if band < h:
        pad = 2 * (2 ** iters)
        out = np.empty_like(img)
        for y0 in range(0, h, band):
            a, b = max(0, y0 - pad), min(h, y0 + band + pad)
            res = atrous(img[a:b], normal[a:b], depth[a:b], iters, sigma_n, sigma_z, sigma_l)
            out[y0:min(h, y0 + band)] = res[y0 - a:y0 - a + min(band, h - y0)]
        return out
    c = img.astype(np.float32)
    zs = depth.astype(np.float32)
    zscale = max(float(np.percentile(zs, 95) - np.percentile(zs, 5)), 1e-3)
    for it in range(iters):
        step = 2 ** it
        lum = _box(_lum(c), 1)
        lstd = np.sqrt(np.maximum(_box(lum * lum, 2) - _box(lum, 2) ** 2, 0)) + 1e-4
        acc = np.zeros_like(c)
        wsum = np.zeros(c.shape[:2], np.float32)
        for j, ky in enumerate(_K):
            for i, kx in enumerate(_K):
                dy, dx = (j - 2) * step, (i - 2) * step
                cq = _shift(c, dy, dx) if (dy or dx) else c
                nq = _shift(normal, dy, dx) if (dy or dx) else normal
                zq = _shift(zs, dy, dx) if (dy or dx) else zs
                lq = _shift(lum, dy, dx) if (dy or dx) else lum
                wn = np.maximum(np.sum(normal * nq, -1), 0) ** sigma_n
                wz = np.exp(-np.abs(zs - zq) / (sigma_z * zscale * step + 1e-6))
                wl = np.exp(-np.abs(lum - lq) / (sigma_l * lstd))
                wgt = (ky * kx) * wn * wz * wl
                acc += cq * wgt[..., None]
                wsum += wgt
        c = acc / np.maximum(wsum, 1e-8)[..., None]
    return c


if __name__ == "__main__":
    rng = np.random.RandomState(0)
    h, w = 120, 200
    yy, xx = np.mgrid[0:h, 0:w]
    clean = np.where(xx < 100, 0.2, 0.8).astype(np.float32)[..., None].repeat(3, -1)
    noisy = clean * (1 + rng.normal(0, 0.4, clean.shape).astype(np.float32))
    nrm = np.zeros((h, w, 3), np.float32); nrm[..., 2] = 1
    nrm[:, 100:] = [0, 0.6, 0.8]
    d = atrous(noisy, nrm, np.zeros((h, w), np.float32), rows=50)
    print("err before %.3f after %.3f, edge kept: %.2f / %.2f" % (np.abs(noisy - clean).mean(), np.abs(d - clean).mean(),
                                                                 d[:, 97].mean(), d[:, 103].mean()))
