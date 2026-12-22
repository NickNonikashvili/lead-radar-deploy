"""Labelled preview sheets for the VFX folder.

    python3 sheets.py textures|telegraphs|hazards|icons|meshes|all
"""
import glob
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
PREV = os.path.join(ROOT, "previews")
FONTS = os.path.normpath(os.path.join(ROOT, "..", "..", "blender", "fonts"))
NUNITO = os.path.normpath(os.path.join(ROOT, "..", "..", "Update_v0.6", "4_UI", "html", "fonts", "Nunito.ttf"))
os.makedirs(PREV, exist_ok=True)

BG = (18, 20, 28)


def font(size, title=False):
    p = os.path.join(FONTS, "TitanOne-Regular.ttf") if title else NUNITO
    try:
        f = ImageFont.truetype(p, size)
        if not title:
            try:
                f.set_variation_by_axes([800])
            except Exception:
                pass
        return f
    except Exception:
        return ImageFont.load_default()


def checker(w, h, s=16, a=(34, 37, 48), b=(26, 28, 38)):
    yy, xx = np.mgrid[0:h, 0:w]
    m = ((xx // s + yy // s) % 2).astype(bool)
    out = np.zeros((h, w, 3), np.uint8)
    out[m] = a
    out[~m] = b
    return Image.fromarray(out, "RGB")


def tint(im, rgb):
    a = np.asarray(im.convert("RGBA")).astype(np.float32) / 255
    a[..., :3] *= np.array(rgb, np.float32) / 255
    return Image.fromarray((a * 255).astype(np.uint8), "RGBA")


def fit(im, w, h):
    s = min(w / im.width, h / im.height)
    return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)


def sheet(items, title, path, cols=6, cell=(300, 300), label_h=46, bg="checker", subtitle=None):
    """items: list of (PIL image RGBA, label, sublabel)."""
    cw, ch = cell
    rows = (len(items) + cols - 1) // cols
    head = 96 if subtitle else 70
    W, H = cols * cw + 20, head + rows * (ch + label_h) + 20
    out = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(out)
    d.text((W // 2, 16), title, font=font(40, True), fill=(220, 255, 120), anchor="mt")
    if subtitle:
        d.text((W // 2, 64), subtitle, font=font(20), fill=(190, 196, 214), anchor="mt")
    for i, (im, lab, sub) in enumerate(items):
        r, c = divmod(i, cols)
        x0, y0 = 10 + c * cw, head + r * (ch + label_h)
        tile = checker(cw - 10, ch - 10) if bg == "checker" else Image.new("RGB", (cw - 10, ch - 10), bg)
        out.paste(tile, (x0 + 5, y0 + 5))
        f = fit(im, cw - 26, ch - 26)
        out.paste(f, (x0 + (cw - f.width) // 2, y0 + (ch - f.height) // 2), f)
        d.text((x0 + cw // 2, y0 + ch + 2), lab, font=font(19), fill=(240, 240, 248), anchor="mt")
        if sub:
            d.text((x0 + cw // 2, y0 + ch + 24), sub, font=font(15), fill=(150, 156, 176), anchor="mt")
    out.save(path, optimize=True)
    print("wrote", path, out.size)


TINTS = {
    "VFX_Fire_4x4": None, "VFX_TongueBeam": None, "VFX_IceShard": None, "VFX_GroundCrack": None,
    "VFX_FireMask_4x4": (134, 255, 61), "VFX_Electric_4x4": (255, 232, 61), "VFX_BoltBeam_A": (127, 219, 255),
    "VFX_BoltBeam_B": (255, 232, 61), "VFX_WaterSplash_4x4": (61, 169, 255), "VFX_WaterTrailBeam": (61, 169, 255),
    "VFX_AcidBubble_4x4": (134, 255, 61), "VFX_PoisonCloud_4x4": (110, 200, 60), "VFX_FrostMist_4x4": (189, 244, 255),
    "VFX_Dissolve_4x4": (178, 77, 255), "VFX_Spark": (255, 210, 63), "VFX_GroundCrackGlow": (255, 122, 26),
    "VFX_SummonCircle": (255, 59, 59), "VFX_Shockwave": (255, 255, 255), "VFX_EnergyBeam": (134, 255, 61),
    "VFX_Mote": (189, 244, 255), "VFX_SlimeSplat": (134, 255, 61),
}


def textures_sheet():
    files = sorted(glob.glob(os.path.join(ROOT, "textures", "*.png")))
    single, flip, beams = [], [], []
    for p in files:
        n = os.path.splitext(os.path.basename(p))[0]
        im = Image.open(p).convert("RGBA")
        t = TINTS.get(n, (255, 255, 255))
        shown = tint(im, t) if t else im
        sub = "%dx%d%s" % (im.width, im.height, "" if t is None else " (tinted)" if t != (255, 255, 255) else "")
        if "Beam" in n:
            beams.append((shown, n, sub))
        elif "_4x4" in n or "_8x8" in n:
            flip.append((shown, n, sub))
        else:
            single.append((shown, n, sub))
    sheet(single, "VFX TEXTURES - SPRITES AND DECALS", os.path.join(PREV, "Sheet_Textures.png"), cols=6,
          subtitle="white textures shown with a sample tint; the game sets the colour with Color")
    sheet(flip, "VFX FLIPBOOKS (Grid4x4, left to right, top to bottom)", os.path.join(PREV, "Sheet_Flipbooks.png"),
          cols=4, cell=(420, 420))
    sheet(beams, "BEAM TEXTURES (X runs along the beam)", os.path.join(PREV, "Sheet_Beams.png"), cols=2,
          cell=(760, 200))


def folder_sheet(folder, title, outname, cols=6, cell=(300, 300), subtitle=None, bg="checker", pattern="*.png"):
    files = sorted(glob.glob(os.path.join(ROOT, folder, pattern)))
    items = []
    for p in files:
        im = Image.open(p).convert("RGBA")
        n = os.path.splitext(os.path.basename(p))[0]
        items.append((im, n, "%dx%d" % (im.width, im.height)))
    sheet(items, title, os.path.join(PREV, outname), cols=cols, cell=cell, subtitle=subtitle, bg=bg)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("textures", "all"):
        textures_sheet()
    if what in ("telegraphs", "all"):
        folder_sheet("telegraphs", "BOSS TELEGRAPH DECALS", "Sheet_Telegraphs.png", cols=8, cell=(240, 260),
                     subtitle="red = default; CB = colour-blind safe (yellow-white stripes). Fill = the part that grows")
    if what in ("hazards", "all"):
        folder_sheet("hazards", "HAZARD POOLS AND FLOORS", "Sheet_Hazards.png", cols=4, cell=(320, 320))


def icons_sheets():
    import json as _j
    names = _j.load(open(os.path.join(HERE, "_icon_names.json")))["abilities"]
    items = []
    for e in ("Fire", "Lightning", "Water", "Acid"):
        for n in range(1, 6):
            im = Image.open(os.path.join(ROOT, "icons", "abilities", "Icon_%s_%d.png" % (e, n))).convert("RGBA")
            items.append((im, names["%s_%d" % (e, n)], "Icon_%s_%d  (%s)" % (e, n, "ZXCVF"[n - 1])))
    sheet(items, "ESSENCE ABILITY ICONS", os.path.join(PREV, "Sheet_Icons_Abilities.png"), cols=5, cell=(260, 260),
          bg=(28, 30, 40), subtitle="key in brackets; the game shows the key and cooldown on top of the icon")
    # phone-size check: every icon at 64 px and 48 px
    allp = sorted(glob.glob(os.path.join(ROOT, "icons", "*", "*.png")))
    W = 20 + 13 * 74
    rows = (len(allp) + 12) // 13
    out = Image.new("RGB", (W, 70 + rows * 140), BG)
    d = ImageDraw.Draw(out)
    d.text((W // 2, 14), "PHONE SIZE CHECK (64 px and 40 px)", font=font(32, True), fill=(220, 255, 120), anchor="mt")
    for i, p in enumerate(allp):
        r, c = divmod(i, 13)
        im = Image.open(p).convert("RGBA")
        a = im.resize((64, 64), Image.LANCZOS)
        b = im.resize((40, 40), Image.LANCZOS)
        x0, y0 = 14 + c * 74, 64 + r * 140
        out.paste(a, (x0, y0), a)
        out.paste(b, (x0 + 12, y0 + 74), b)
    out.save(os.path.join(PREV, "Sheet_Icons_PhoneSize.png"))
    items = []
    for sub in ("essences", "mastery", "attacks"):
        for p in sorted(glob.glob(os.path.join(ROOT, "icons", sub, "*.png"))):
            n = os.path.splitext(os.path.basename(p))[0]
            items.append((Image.open(p).convert("RGBA"), n.replace("Icon_", ""), sub))
    sheet(items, "ESSENCE, MASTERY AND ATTACK TYPE ICONS", os.path.join(PREV, "Sheet_Icons_Other.png"), cols=6,
          cell=(240, 240), bg=(28, 30, 40))


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] in ("icons", "all"):
    icons_sheets()


MESH_INFO = {
    "Proj_Fireball": "398 tris, 0.9 x 1.6", "Proj_Meteor": "1318 tris, 5.5 across", "Proj_IceSpike": "124 tris, 2.6 long",
    "Proj_AcidOrb": "796 tris, 1.0 x 1.7", "Proj_WaterOrb": "844 tris, 1.3 across", "Proj_Spike": "148 tris, 1.5 long",
    "Proj_WebBall": "1296 tris, 1.3 across", "WeakPoint_Feral": "862 tris, 2.6 x 1.9 tall",
    "WeakPoint_Frozen": "294 tris, 2.4 x 3.0 tall", "WeakPoint_Abyss": "1004 tris, 2.4 x 2.5 tall",
    "Aura_Enrage": "500 tris, 10 across (ForceField)", "Orb_Fire": "1024 tris, 1.4", "Orb_Lightning": "972 tris, 1.4",
    "Orb_Water": "1200 tris, 1.4", "Orb_Acid": "1840 tris, 1.4"}


def meshes_sheet():
    order = [n for n in MESH_INFO]
    items = []
    for n in order:
        p = os.path.join(PREV, "meshes", n + ".png")
        if os.path.exists(p):
            items.append((Image.open(p).convert("RGBA"), n, MESH_INFO[n] + " studs"))
    sheet(items, "VFX MESHES (FBX)", os.path.join(PREV, "Sheet_Meshes.png"), cols=5, cell=(300, 300),
          bg=(28, 30, 40), subtitle="projectiles fly toward -Z in Roblox; weak points stand on their base with the glow up")


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] in ("meshes", "all"):
    meshes_sheet()
