"""
Caption the rendered preview frames, encode the mp4s and build the key-pose contact sheet.
    python3 r15_video.py FRAMES_DIR OUT_DIR [Plan ...]
FRAMES_DIR/<Plan>/f_####.png come from r15_render.py. Writes OUT_DIR/previews/<n>_<Plan>.mp4 and
OUT_DIR/previews/PlayerAnims_KeyPoses.png.
"""
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r15_anims as AN  # noqa: E402
import r15_timeline as TL  # noqa: E402

ORDER = ["Sword", "Pistol", "Fire", "Lightning", "Water", "Acid"]
FONT_DIR = "/usr/share/fonts/opentype/inter/"
ACCENT = {"Sword": "#BFF4FF", "Pistol": "#FFE08A", "Fire": AN.FIRE, "Lightning": AN.LIGHT, "Water": AN.WATER,
          "Acid": AN.ACID}
TITLE = {"Sword": "Sword", "Pistol": "Pistol", "Fire": "Fire essence", "Lightning": "Lightning essence",
         "Water": "Water essence", "Acid": "Acid essence"}


def font(size, bold=True):
    name = "Inter-Bold.otf" if bold else "Inter-Medium.otf"
    p = os.path.join(FONT_DIR, name)
    if not os.path.exists(p):
        p = os.path.join(FONT_DIR, "Inter-Regular.otf")
    return ImageFont.truetype(p, size)


def hexrgb(h, a=255):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) + (a,)


def text_shadow(d, xy, s, f, fill):
    x, y = xy
    d.text((x + 1, y + 2), s, font=f, fill=(10, 14, 24, 150))
    d.text((x, y), s, font=f, fill=fill)


def caption(im, tl, t, plan):
    W, H = im.size
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    acc = hexrgb(ACCENT[plan])
    # plan chip, top right
    f = font(15)
    s = TITLE[plan]
    tw = d.textlength(s, font=f)
    d.rounded_rectangle((W - tw - 48, 12, W - 12, 38), 13, fill=(16, 20, 32, 190))
    d.ellipse((W - tw - 38, 20, W - tw - 28, 30), fill=acc)
    d.text((W - tw - 22, 15), s, font=f, fill=(240, 244, 250, 255))
    # title + subtitle, top left
    title, sub = tl.caption(t)
    text_shadow(d, (16, 10), title, font(24), (255, 255, 255, 255))
    if sub:
        text_shadow(d, (17, 40), sub, font(14, False), (225, 232, 244, 255))
    # clip timeline: bar, marker ticks, playhead
    it = tl.items[tl.active(t)]
    a = it["a"]
    x0, x1, y = 16, W - 16, H - 18
    d.rounded_rectangle((x0, y - 3, x1, y + 3), 3, fill=(16, 20, 32, 150))
    span = a.length
    lt = tl.local(it, t)
    px = x0 + (x1 - x0) * min(1.0, lt / span)
    d.rounded_rectangle((x0, y - 3, px, y + 3), 3, fill=acc[:3] + (230,))
    fs = font(11)
    for n, mt in a.markers:
        mx = x0 + (x1 - x0) * mt / span
        d.rectangle((mx - 1, y - 8, mx + 1, y + 8), fill=(255, 255, 255, 230))
        d.text((mx + 3, y - 21), n, font=fs, fill=(240, 244, 250, 220))
    # marker flash pill
    fired = tl.markers(t)
    if fired:
        n = fired[-1]
        fb = font(18)
        tw = d.textlength(n, font=fb)
        col = acc if n in ("Release", "Hit") else (230, 236, 246, 255)
        d.rounded_rectangle((16, H - 66, 16 + tw + 22, H - 38), 14, fill=col[:3] + (235,))
        d.text((27, H - 64), n, font=fb, fill=(18, 22, 34, 255))
    return Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")


def encode(frames_dir, out_mp4, plan):
    tl = TL.Timeline(plan)
    tmp = tempfile.mkdtemp(prefix="r15cap_")
    n = 0
    for fr in range(tl.frames):
        p = os.path.join(frames_dir, "f_%04d.png" % fr)
        if not os.path.exists(p):
            break
        im = caption(Image.open(p), tl, fr / TL.FPS, plan)
        im.save(os.path.join(tmp, "c_%04d.png" % fr))
        n += 1
    if n < tl.frames:
        print("WARNING %s: only %d/%d frames" % (plan, n, tl.frames))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(TL.FPS), "-i", os.path.join(tmp, "c_%04d.png"),
           "-c:v", "libx264", "-preset", "slow", "-crf", "23", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
           out_mp4]
    subprocess.run(cmd, check=True)
    shutil.rmtree(tmp)
    print("wrote", out_mp4, n, "frames", "%.0f KB" % (os.path.getsize(out_mp4) / 1024))


def key_time(a):
    dash = [t for n, t in a.markers if n == "DashEnd"]
    rel = [t for n, t in a.markers if n == "Release"]
    if dash and rel:
        return (rel[0] + dash[0]) / 2
    for want in ("Hit", "Release"):
        for n, t in a.markers:
            if n == want:
                return t + (1 / 30 if want == "Release" else 0)
    if a.loop:
        return a.length * 0.5
    for n, t in a.markers:
        if n == "End":
            return t
    return a.length * 0.6


def contact_sheet(frames_root, out_png):
    tiles = []
    for plan in ORDER:
        tl = TL.Timeline(plan)
        seen = set()
        for it in tl.items:
            a = it["a"]
            if a.name in seen or it.get("cap"):
                continue
            if a.name == "P_Essence_Hold" and plan != "Fire":
                continue
            seen.add(a.name)
            t = it["start"] + min(key_time(a), it["length"] - 1 / 30)
            fr = int(round(t * TL.FPS))
            p = os.path.join(frames_root, plan, "f_%04d.png" % fr)
            if not os.path.exists(p):
                continue
            label = a.name.replace("P_", "")
            sub = ""
            if a.ability:
                k = int(a.ability.split("_")[1])
                sub = "%s %s" % (AN.ABILITY_KEYS[k], AN.ABILITY_NAMES[a.ability])
            marker = "Hit" if any(m[0] == "Hit" for m in a.markers) else (
                "Release" if any(m[0] == "Release" for m in a.markers) else ("loop" if a.loop else "End"))
            tiles.append((Image.open(p), label, sub, marker, plan))
    cols = 7
    tw, th = 300, 250
    rows = (len(tiles) + cols - 1) // cols
    head = 64
    lab = 46
    sheet = Image.new("RGB", (cols * tw + 8 * (cols + 1), head + rows * (th + lab + 8) + 8), (233, 236, 242))
    d = ImageDraw.Draw(sheet)
    d.text((14, 12), "Grow a Mutant - Update 3 player animations (R15): key poses", font=font(24), fill=(20, 24, 36))
    d.text((14, 40), "Frame at the Hit / Release marker (middle of the loop for holds). Glow = placeholder effect.",
           font=font(14, False), fill=(70, 78, 96))
    for i, (im, label, sub, marker, plan) in enumerate(tiles):
        W, H = im.size
        crop = im.crop((W * 0.18, H * 0.02, W * 0.18 + W * 0.64, H * 0.02 + W * 0.64 * th / tw))
        crop = crop.resize((tw, th), Image.LANCZOS)
        x = 8 + (i % cols) * (tw + 8)
        y = head + (i // cols) * (th + lab + 8)
        sheet.paste(crop, (x, y))
        dd = ImageDraw.Draw(sheet)
        dd.rectangle((x, y + th, x + tw, y + th + lab), fill=(22, 27, 40))
        dd.rectangle((x, y + th, x + tw, y + th + 4), fill=hexrgb(ACCENT[plan])[:3])
        dd.text((x + 10, y + th + 7), label, font=font(16), fill=(255, 255, 255))
        dd.text((x + 10, y + th + 27), (sub + "   " if sub else "") + marker, font=font(12, False),
                fill=(200, 208, 224))
    sheet.save(out_png, optimize=True)
    print("wrote", out_png, sheet.size, len(tiles), "tiles")


def main():
    frames_root, out = sys.argv[1], sys.argv[2]
    plans = sys.argv[3:] or ORDER
    pv = os.path.join(out, "previews")
    os.makedirs(pv, exist_ok=True)
    for plan in plans:
        if plan == "sheet":
            continue
        encode(os.path.join(frames_root, plan), os.path.join(pv, "%d_%s.mp4" % (ORDER.index(plan) + 1, plan)), plan)
    if not sys.argv[3:] or "sheet" in sys.argv[3:]:
        contact_sheet(frames_root, os.path.join(pv, "PlayerAnims_KeyPoses.png"))


if __name__ == "__main__":
    main()
