"""
Caption the frames from manim_preview.py clip and encode one small H.264 mp4.

    python3 u3/manim_video.py CLIP_DIR OUT.mp4

Top left: the animation's name (big) and its length / loop flag; top right: body, family, attack.
A marker (Hit, Release, Step, Land) shows as a short tag at the bottom when its time passes.
"""
import json
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

INK = (245, 247, 252)
DIM = (190, 198, 214)
ACC = (128, 255, 128)
TAG = {"Hit": (255, 92, 92), "Release": (255, 196, 64), "Step": (120, 200, 255), "Land": (200, 160, 255)}


def font(size, bold=True):
    for f in ("/usr/share/fonts/opentype/inter/Inter-Bold.otf" if bold else
              "/usr/share/fonts/opentype/inter/Inter-Regular.otf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def shadow_text(dr, xy, text, f, fill, anchor="la"):
    x, y = xy
    dr.text((x + 2, y + 2), text, font=f, fill=(0, 0, 0), anchor=anchor)
    dr.text((x, y), text, font=f, fill=fill, anchor=anchor)


def main():
    src, out = sys.argv[1], sys.argv[2]
    cap = json.load(open(os.path.join(src, "captions.json")))
    fps = cap["fps"]
    first = Image.open(os.path.join(src, "f_0000.png"))
    W, H = first.size
    s = H / 480.0
    f_big, f_mid, f_small = font(int(40 * s)), font(int(19 * s), False), font(int(18 * s))
    tmp = tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(out)))
    lengths = {}
    for c in cap["clips"]:
        lengths[c["name"]] = c
    n = 0
    for c in cap["clips"]:
        name = c["name"]
        for f in range(c["start"], c["end"] + 1):
            im = Image.open(os.path.join(src, "f_%04d.png" % f)).convert("RGB")
            dr = ImageDraw.Draw(im)
            shadow_text(dr, (int(20 * s), int(14 * s)), name, f_big, ACC)
            sub = "%.2f s%s" % (c["length"], "  loop" if c["loop"] else "")
            shadow_text(dr, (int(22 * s), int(62 * s)), sub, f_mid, DIM)
            shadow_text(dr, (W - int(20 * s), int(16 * s)), cap["body"], f_small, INK, anchor="ra")
            shadow_text(dr, (W - int(20 * s), int(40 * s)), "%s  -  %s  -  %s" % (
                cap["family"], cap["bodyType"], cap["attack"]), f_mid, DIM, anchor="ra")
            t = (f - c["start"]) / fps
            tt = (t % c["length"]) if c["loop"] else t
            x = int(20 * s)
            for mk in c["markers"]:
                if 0 <= tt - mk[1] < 0.22:
                    col = TAG.get(mk[0], INK)
                    label = mk[0]
                    w = dr.textlength(label, font=f_small) + int(20 * s)
                    dr.rounded_rectangle((x, H - int(46 * s), x + w, H - int(16 * s)), radius=int(8 * s), fill=col)
                    dr.text((x + int(10 * s), H - int(31 * s)), label, font=f_small, fill=(20, 20, 24), anchor="lm")
                    x += w + int(8 * s)
            im.save(os.path.join(tmp, "c_%04d.png" % n))
            n += 1
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i",
                    os.path.join(tmp, "c_%04d.png"), "-c:v", "libx264", "-preset", "slow", "-pix_fmt", "yuv420p",
                    "-crf", "27", "-movflags", "+faststart", out], check=True)
    for fn in os.listdir(tmp):
        os.remove(os.path.join(tmp, fn))
    os.rmdir(tmp)
    print(out, n, "frames", os.path.getsize(out) // 1024, "KB")


if __name__ == "__main__":
    main()
