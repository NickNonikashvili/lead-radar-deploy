"""Loading-screen mockups + the Roblox package (normal python3 + Pillow).
    python3 _Source/scenes/loading/make_loading_assets.py
Writes UI/LoadingScreen/Mockups/*.png and UI/LoadingScreen/AFTERSKY_LoadingScreen.rbxmx
"""
import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

D = "/workspace/lead-radar-deploy/AFTERSKY_Assets/UI/LoadingScreen"
FONTS = "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source/scenes/map/fonts/"
OUT = os.path.join(D, "Mockups")
os.makedirs(OUT, exist_ok=True)
BONE, DIM, WG, INK = (232, 226, 212), (170, 164, 152), (255, 241, 193), (8, 9, 12)


def f_italic(size):
    f = ImageFont.truetype(FONTS + "CormorantGaramond-Italic[wght].ttf", size)
    try:
        f.set_variation_by_axes([500])
    except Exception:
        pass
    return f


def f_ui(size, bold=True):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/" + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), size)


def tracked(d, x, y, text, font, fill, track=3, anchor_center=False):
    w = sum(d.textlength(c, font=font) for c in text) + track * (len(text) - 1)
    if anchor_center:
        x = x - w / 2
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + track
    return w


def fit_cover(im, w, h, zoom=1.08):
    r = max(w / im.width, h / im.height) * zoom
    im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def shade(im):
    w, h = im.size
    g = Image.new("L", (w, h), 0)
    px = g.load()
    for y in range(h):
        t = y / h
        v = 0.55 * max(0, (0.3 - t) / 0.3) + 0.88 * max(0, (t - 0.62) / 0.38)
        for x in range(0, w, 4):
            s = x / w
            hv = 0.45 * max(0, (0.22 - s) / 0.22) + 0.45 * max(0, (s - 0.78) / 0.22)
            a = int(255 * min(1, v + hv * (1 - v)))
            for k in range(4):
                if x + k < w:
                    px[x + k, y] = a
    black = Image.new("RGB", (w, h), INK)
    return Image.composite(black, im, g)


def screen(W, H, state, progress=0.62, status="COUNTING THE FALLEN STARS", lore="Everyone remembers the light.", verb="WAKE"):
    k = min(W / 1920, H / 1080)
    art = Image.open(os.path.join(D, "Loading_KeyArt.png")).convert("RGB")
    im = shade(fit_cover(art, W, H)).convert("RGBA")
    d = ImageDraw.Draw(im)
    # logo + tagline
    logo = Image.open(os.path.join(D, "Loading_Logo.png")).convert("RGBA")
    lw = int(900 * k)
    logo = logo.resize((lw, int(lw * logo.height / logo.width)), Image.LANCZOS)
    ty = int(H * 0.13)
    im.alpha_composite(logo, ((W - lw) // 2, ty))
    tf = f_italic(int(34 * k))
    tag = "The stars fell. You woke up. Remember them."
    d.text((W / 2 - d.textlength(tag, font=tf) / 2, ty + int(238 * k)), tag, font=tf, fill=BONE)
    # the Count
    cf = f_ui(int(17 * k), False)
    ct = "✦  1,284  stars remembered"
    d.text((W - int(40 * k) - d.textlength(ct, font=cf), int(34 * k)), ct, font=cf, fill=DIM)
    bw = int(640 * k)
    bx = (W - bw) // 2
    by = H - int(150 * k) - int(70 * k)
    if state == "loading":
        sf = f_ui(int(15 * k))
        tracked(d, W / 2, by, status + "  …", sf, BONE, int(3 * k), True)
        pf = f_ui(int(13 * k), False)
        p = f"{int(progress * 100)}%"
        d.text((bx + bw - d.textlength(p, font=pf), by + 2), p, font=pf, fill=DIM)
        yy = by + int(40 * k)
        d.rectangle((bx, yy, bx + bw, yy + max(1, int(2 * k))), fill=(70, 68, 64))
        fx = bx + int(bw * progress)
        for i in range(fx - bx):
            a = 0.4 + 0.6 * (i / max(1, fx - bx))
            c = tuple(int(INK[j] + (WG[j] - INK[j]) * a) for j in range(3))
            d.line((bx + i, yy, bx + i, yy + max(1, int(2 * k))), fill=c)
        st = Image.open(os.path.join(D, "Loading_Star.png")).convert("RGBA").resize((int(38 * k), int(38 * k)), Image.LANCZOS)
        im.alpha_composite(st, (fx - st.width // 2, yy - st.height // 2 + 1))
    else:
        pf = f_ui(int(20 * k))
        y = H - int(150 * k) - int(44 * k) - int(40 * k)
        pre = "TAP" if state == "touch" else "PRESS ANY KEY"
        w1 = sum(d.textlength(c, font=pf) for c in pre) + int(3 * k) * (len(pre) - 1)
        post = "TO " + verb
        w2 = sum(d.textlength(c, font=pf) for c in post) + int(3 * k) * (len(post) - 1)
        gap = int(14 * k)
        x0 = W / 2 - (w1 + gap + w2) / 2
        tracked(d, x0, y, pre, pf, BONE, int(3 * k))
        tracked(d, x0 + w1 + gap, y, post, pf, WG, int(3 * k))
    lf = f_italic(int(27 * k))
    d.text((W / 2 - d.textlength(lore, font=lf) / 2, H - int(58 * k) - int(30 * k)), lore, font=lf, fill=DIM)
    return im.convert("RGB")


def storyboard():
    W, H = 2400, 760
    pw, ph = 560, 315
    sb = Image.new("RGB", (W, H), (14, 14, 17))
    d = ImageDraw.Draw(sb)
    d.text((40, 30), "AFTERSKY  ·  JOIN SEQUENCE", font=f_ui(30), fill=BONE)
    a = screen(1920, 1080, "loading").resize((pw, ph))
    b = screen(1920, 1080, "ready").resize((pw, ph))
    c = Image.new("RGB", (pw, ph), (0, 0, 0))
    cd = ImageDraw.Draw(c)
    for i, x in enumerate((pw / 2 - 40, pw / 2 + 40)):
        cd.text((x - 18, ph / 2 - 30), "♥", font=f_ui(46, False), fill=(120, 30, 30) if i == 0 else (70, 20, 20))
    lit = "/workspace/lead-radar-deploy/AFTERSKY_Assets/Location_Designs/01_Graveyard_of_Trucks/01_Graveyard_of_Trucks_B.png"
    e = fit_cover(Image.open(lit).convert("RGB"), pw, ph, 1.0) if os.path.exists(lit) else Image.new("RGB", (pw, ph), (30, 30, 34))
    panels = [(a, "1  Joining: key art, wordmark, progress star, status and lore lines, the Count"),
              (b, "2  Loaded: PRESS ANY KEY / TAP / [A] TO WAKE (\"continue\" for returning players)"),
              (c, "3  BLACK. A heartbeat... another. Then the truck horn, long and low (GDD opening)"),
              (e, "4  The world fades in over 3 s: the Stray wakes in the cab. HUD starts on LoadingDone")]
    for i, (p, cap) in enumerate(panels):
        x = 40 + i * (pw + 26)
        sb.paste(p, (x, 110))
        d.rectangle((x, 110, x + pw - 1, 110 + ph - 1), outline=(60, 58, 56), width=2)
        words, line, yy = cap.split(), "", 110 + ph + 18
        fnt = f_ui(17, False)
        for w_ in words:
            t = (line + " " + w_).strip()
            if d.textlength(t, font=fnt) > pw:
                d.text((x, yy), line, font=fnt, fill=BONE)
                yy += 24
                line = w_
            else:
                line = t
        d.text((x, yy), line, font=fnt, fill=BONE)
        if i < 3:
            d.text((x + pw + 4, 110 + ph / 2 - 16), "→", font=f_ui(26), fill=(255, 179, 71))
    return sb


screen(1920, 1080, "loading").save(os.path.join(OUT, "Loading_PC_Progress.png"))
screen(1920, 1080, "ready").save(os.path.join(OUT, "Loading_PC_Ready.png"))
screen(2400, 1080, "touch", lore="There's a town over the ridge. Follow the only light.").save(os.path.join(OUT, "Loading_Mobile_Ready.png"))
screen(1920, 1080, "ready", verb="CONTINUE", lore="Somewhere, right now, a star is falling.").save(os.path.join(OUT, "Loading_PC_Returning.png"))
storyboard().save(os.path.join(OUT, "Loading_Join_Sequence.png"))

# ---- Roblox package: LocalScript (ReplicatedFirst) with LoadingConfig as a child ModuleScript
src = open(os.path.join(D, "AfterskyLoading.client.lua")).read()
cfg = open(os.path.join(D, "LoadingConfig.lua")).read()
assert "]]>" not in src and "]]>" not in cfg
xml = f"""<roblox xmlns:xmime="http://www.w3.org/2005/05/xmlmime" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="http://www.roblox.com/roblox.xsd" version="4">
<Item class="LocalScript" referent="RBX_AFTERSKY_LOADING">
<Properties><string name="Name">AfterskyLoading</string><bool name="Disabled">false</bool><ProtectedString name="Source"><![CDATA[{src}]]></ProtectedString></Properties>
<Item class="ModuleScript" referent="RBX_AFTERSKY_LOADING_CFG">
<Properties><string name="Name">LoadingConfig</string><ProtectedString name="Source"><![CDATA[{cfg}]]></ProtectedString></Properties>
</Item>
</Item>
</roblox>
"""
open(os.path.join(D, "AFTERSKY_LoadingScreen.rbxmx"), "w").write(xml)
print("mockups + rbxmx written")
