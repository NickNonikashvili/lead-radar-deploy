"""
Turns one level's rendered frames into the preview video and its storyboard.

    python finish.py LEVEL [LEVEL ...]       (frames in out/final_<level>/, from reveal3d.py)
    python finish.py --reel                  joins the six videos into 0_All_Levels.mp4

Steps per level: the 2D card UI (overlay/render_overlay.js) -> the sound (make_sound3.py) -> composite + encode
(ffmpeg, 1280 x 720, H.264 CRF 23, AAC) -> a storyboard sheet with the beat times.
"""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
DELIV = os.path.dirname(HERE)   # Mutant_Reveal_v3/
VID = os.path.join(DELIV, "1_Preview_Videos")
SB = os.path.join(DELIV, "2_Storyboards")
NAMES = {"pop": "1_Pop_Uncommon", "shine": "2_Shine_Epic", "climb": "3_Climb_Mythic", "ascend": "4_Ascend_Celestial",
         "legend": "5_Legend_Eternal", "glitch": "6_Glitch_Tier12"}
TN = [None, "COMMON", "UNCOMMON", "RARE", "EPIC", "LEGENDARY", "MYTHIC", "CHROMATIC", "DIVINE", "CELESTIAL", "COSMIC",
      "ETERNAL", "?@$73.gndkx!"]
V = [None, "1", "10", "100", "1K", "10K", "100K", "1M", "10M", "100M", "10B", "1T", "1Qa"]
FONT = os.path.join(HERE, "Fredoka-Bold.ttf")
PY = sys.executable


def run(cmd):
    print("$", " ".join(cmd)[:160])
    subprocess.run(cmd, check=True)


def frame(level, i):
    """One finished frame (3D render scaled to 1280 x 720 + the 2D UI), as PIL RGB."""
    im = Image.open(os.path.join(HERE, "out", "final_" + level, "f_%04d.png" % i)).convert("RGBA")
    im = im.resize((1280, 720), Image.LANCZOS)
    ov = os.path.join(HERE, "out", "ov_" + level, "o_%04d.png" % i)
    if os.path.exists(ov):
        im.alpha_composite(Image.open(ov).convert("RGBA"))
    return im.convert("RGB")


def beats(T):
    out = [(0.35, "Open: 1 in 1 · COMMON"), (T["launch"] + 0.15, "LAUNCH")]
    hits = T["hits"]
    idx = list(range(len(hits)))
    if len(idx) > 6:
        keep = sorted(set([0, 1, 2] + [round(2 + (len(idx) - 3) * k / 3) for k in range(1, 4)]))
        idx = [i for i in keep if i < len(hits)]
    for i in idx:
        if T["strain"][i] >= 0.25:
            out.append((hits[i] - T["strain"][i] * 0.6, "Strain before gate %d" % (i + 1)))
        out.append((hits[i] + 0.1, "GATE %d → %s · 1 in %s" % (i + 1, TN[i + 2], V[i + 2])))
    out.append((T["arc"][0] + 0.55 * (T["arc"][1] - T["arc"][0]), "Arc to the summit"))
    out.append((T["arc"][1] + 0.6 * (T["lock"] - T["arc"][1]), "Roll toward 1 in %s" % T["X_text"]))
    out.append((T["lock"] + 0.05, "LOCK · 1 in %s" % T["X_text"]))
    out.append(((T["lock"] + T["burst"]) / 2 + 0.15, "Crack"))
    out.append((T["burst"] + 0.08, "BURST"))
    out.append((T["land"] + 0.03, "LAND"))
    out.append((T["card"] + 0.3, "Title slams in"))
    out.append((T["end"] - 0.05, "Card"))
    return sorted(out)


def storyboard(level):
    T = json.load(open(os.path.join(HERE, "out", "final_" + level, "timeline.json")))
    bs = beats(T)
    n = T["frames"]
    cols, tw, th, lab = 4, 480, 270, 34
    rows = (len(bs) + cols - 1) // cols
    head = 70
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * 12, head + rows * (th + lab + 12) + 12), (14, 10, 30))
    d = ImageDraw.Draw(sheet)
    f1, f2 = ImageFont.truetype(FONT, 30), ImageFont.truetype(FONT, 19)
    d.text((12, 16), "%s — %s, 1 in %s · %s · %.2f s" % (NAMES[level].split("_", 1)[1].replace("_", " "), T["name"],
                                                          T["X_text"], T["tier_name"], T["end"]), font=f1, fill=(255, 255, 255))
    for j, (t, label) in enumerate(bs):
        i = min(n - 1, max(0, int(round(t * 30))))
        im = frame(level, i).resize((tw, th), Image.LANCZOS)
        x = 12 + (j % cols) * (tw + 12)
        y = head + (j // cols) * (th + lab + 12)
        sheet.paste(im, (x, y))
        d.text((x + 2, y + th + 6), "%.2f s  %s" % (t, label), font=f2, fill=(230, 226, 255))
    os.makedirs(SB, exist_ok=True)
    p = os.path.join(SB, NAMES[level] + "_Storyboard.png")
    sheet.save(p, optimize=True)
    print("storyboard ->", p)


def level_video(level):
    tl = os.path.join(HERE, "out", "final_" + level, "timeline.json")
    T = json.load(open(tl))
    n = T["frames"]
    missing = [i for i in range(n) if not os.path.exists(os.path.join(HERE, "out", "final_" + level, "f_%04d.png" % i))]
    if missing:
        raise SystemExit("%s: %d frames missing (first %d)" % (level, len(missing), missing[0]))
    run(["node", os.path.join(HERE, "overlay", "render_overlay.js"), tl, os.path.join(HERE, "out", "ov_" + level)])
    wav = os.path.join(HERE, "out", "sound", level + ".wav")
    os.makedirs(os.path.dirname(wav), exist_ok=True)
    run([PY, os.path.join(HERE, "make_sound3.py"), tl, wav])
    os.makedirs(VID, exist_ok=True)
    out = os.path.join(VID, NAMES[level] + ".mp4")
    run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", os.path.join(HERE, "out", "final_" + level, "f_%04d.png"),
         "-framerate", "30", "-i", os.path.join(HERE, "out", "ov_" + level, "o_%04d.png"), "-i", wav,
         "-filter_complex", "[0:v]scale=1280:720:flags=lanczos[b];[b][1:v]overlay=0:0:format=auto,format=yuv420p[v]",
         "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "slow", "-crf", "23", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out])
    print("video ->", out)
    storyboard(level)


def reel():
    lst = os.path.join(HERE, "out", "reel.txt")
    with open(lst, "w") as f:
        for nm in NAMES.values():
            f.write("file '%s'\n" % os.path.join(VID, nm + ".mp4"))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart",
         os.path.join(VID, "0_All_Levels.mp4")])


if __name__ == "__main__":
    if sys.argv[1] == "--reel":
        reel()
    elif sys.argv[1] == "--board":
        for lv in sys.argv[2:]:
            storyboard(lv)
    else:
        for lv in sys.argv[1:]:
            level_video(lv)
