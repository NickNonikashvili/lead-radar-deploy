"""Turns the asset preview renders (solid grey studio background) into transparent 256px inventory icons.
Output: UI/Kit/ItemIcons/<Category>/<Name>.png. Left/right pairs (gloves, boots) are merged into one icon."""
import os, sys, glob
import numpy as np
from PIL import Image

ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/"
SRC = ROOT + "_Previews/"
DST = ROOT + "UI/Kit/ItemIcons/"
SIZE = 256


def key(path):
    im = np.asarray(Image.open(path).convert("RGB")).astype(np.float32)
    h, w, _ = im.shape
    bg = np.median(np.concatenate([im[0, :], im[-1, :], im[:, 0], im[:, -1]]), axis=0)
    d = np.abs(im - bg).max(axis=2)
    near = d < 10.0
    reg = np.zeros_like(near)
    reg[0, :] = near[0, :]; reg[-1, :] = near[-1, :]; reg[:, 0] = near[:, 0]; reg[:, -1] = near[:, -1]
    for _ in range(2000):
        g = reg.copy()
        g[1:, :] |= reg[:-1, :]; g[:-1, :] |= reg[1:, :]; g[:, 1:] |= reg[:, :-1]; g[:, :-1] |= reg[:, 1:]
        g &= near
        if (g == reg).all():
            break
        reg = g
    soft = np.clip((d - 6.0) / 40.0, 0, 1) ** 1.6
    a = np.where(reg, soft, 1.0)
    # 1px feather of the hard boundary
    a2 = a.copy()
    a2[1:-1, 1:-1] = (a[1:-1, 1:-1] * 4 + a[:-2, 1:-1] + a[2:, 1:-1] + a[1:-1, :-2] + a[1:-1, 2:]) / 8
    a = np.maximum(np.where(reg, a2, a), soft * 0)
    aa = np.maximum(a, 1e-3)[..., None]
    col = np.clip((im - (1 - a[..., None]) * bg) / aa, 0, 255)
    out = np.dstack([col, a * 255]).astype(np.uint8)
    img = Image.fromarray(out, "RGBA")
    bb = img.getchannel("A").point(lambda v: 255 if v > 10 else 0).getbbox()
    return img.crop(bb) if bb else img


def square(img, pad=0.07):
    w, h = img.size
    s = int(max(w, h) * (1 + 2 * pad))
    c = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    c.paste(img, ((s - w) // 2, (s - h) // 2), img)
    return c.resize((SIZE, SIZE), Image.LANCZOS)


def main():
    cats = ["Weapons", "Wearables", "Accessories", "Items"]
    files = []
    for c in cats:
        files += sorted(glob.glob(SRC + c + "/**/*.png", recursive=True))
    done = 0
    seen = set()
    for f in files:
        rel = os.path.relpath(f, SRC)
        name = os.path.splitext(os.path.basename(f))[0]
        sub = os.path.dirname(rel)
        if name.endswith("_R") and os.path.exists(f[:-6] + "_L.png"):
            continue
        if name.endswith("_L") and os.path.exists(f[:-6] + "_R.png"):
            l = key(f); r = key(f[:-6] + "_R.png")
            w = l.width + r.width + 8; h = max(l.height, r.height)
            pair = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            pair.paste(l, (0, h - l.height), l); pair.paste(r, (l.width + 8, h - r.height), r)
            img = pair; name = name[:-2]
        else:
            img = key(f)
        os.makedirs(DST + sub, exist_ok=True)
        square(img).save(DST + sub + "/" + name + ".png", optimize=True)
        done += 1
    print("icons:", done)




def key_glow(path):
    """Additive key for emissive art (glowing lines on the studio background)."""
    im = np.asarray(Image.open(path).convert("RGB")).astype(np.float32)
    bg = np.median(np.concatenate([im[0, :], im[-1, :], im[:, 0], im[:, -1]]), axis=0)
    diff = np.clip(im - bg, 0, 255)
    a = np.clip(diff.max(axis=2) / (255 - bg.max()) * 1.1, 0, 1) ** 1.2
    col = np.clip(bg + diff / np.maximum(a, 1e-3)[..., None], 0, 255)
    out = np.dstack([col, a * 255]).astype(np.uint8)
    img = Image.fromarray(out, "RGBA")
    bb = img.getchannel("A").point(lambda v: 255 if v > 6 else 0).getbbox()
    return img.crop(bb) if bb else img


def constellations():
    """Star-map icons for the Constellations menu. The ??? map is left out on purpose (see README)."""
    out = ROOT + "UI/Kit/Constellations/"
    os.makedirs(out, exist_ok=True)
    n = 0
    for f in sorted(glob.glob(SRC + "Constellations/Living_Sky/*.png")):
        name = os.path.splitext(os.path.basename(f))[0]
        if name == "Unknown":
            continue
        square(key_glow(f), pad=0.04).save(out + name + ".png", optimize=True)
        n += 1
    print("constellation maps:", n)


if __name__ == "__main__":
    if "--constellations" in sys.argv:
        constellations()
    else:
        main()
        constellations()
