"""
Turn the preview frames into clips.
    python3 anim/make_videos.py FRAMES_DIR OUT_DIR [--fps 24]

FRAMES_DIR/<Body>/f_####.png (from preview.py) ->
    OUT_DIR/gif/Walk_<Body>.gif         looping GIF
    OUT_DIR/mp4/Walk_<Body>.mp4         H.264
    OUT_DIR/All_Walks.mp4               every body in one grid, in roster order, 3 loops of the preview
    OUT_DIR/All_Walks_Sheet.png         one still per body in the same grid, with names
Needs ffmpeg and Pillow.
"""
import glob
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

ORDER = ["Blob", "Beetle", "Rat", "Slug", "Scorpion", "Crab", "Axolotl", "Spider", "Frog", "Mantis", "Shark", "Bat",
         "Wolf", "Worm", "Yeti", "Kraken", "Griffin", "Hydra", "Kitsune", "Unicorn", "Dragon", "Reaper", "Golem",
         "Demon", "Angel", "Phoenix", "Moonmoth", "Starwhale", "Leviathan", "Sentinel", "Ouroboros", "Glitch"]


def font(size):
    for f in ("/usr/share/fonts/opentype/inter/Inter-Bold.otf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    src, out = args[0], args[1]
    fps = int(sys.argv[sys.argv.index("--fps") + 1]) if "--fps" in sys.argv else 24
    os.makedirs(os.path.join(out, "gif"), exist_ok=True)
    os.makedirs(os.path.join(out, "mp4"), exist_ok=True)
    bodies = [b for b in ORDER if glob.glob(os.path.join(src, b, "f_*.png"))]
    for b in bodies:
        pat = os.path.join(src, b, "f_%04d.png")
        gif = os.path.join(out, "gif", "Walk_%s.gif" % b)
        mp4 = os.path.join(out, "mp4", "Walk_%s.mp4" % b)
        run(["ffmpeg", "-y", "-framerate", str(fps), "-i", pat, "-vf",
             "scale=320:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=160[p];[b][p]paletteuse=dither=bayer:bayer_scale=4",
             "-loop", "0", gif])
        run(["ffmpeg", "-y", "-stream_loop", "2", "-framerate", str(fps), "-i", pat, "-c:v", "libx264", "-pix_fmt",
             "yuv420p", "-crf", "20", "-movflags", "+faststart", mp4])
        print("clip", b, flush=True)
    # grid: 8 x 4 tiles with names
    cols, tile = 8, 240
    rows = (len(bodies) + cols - 1) // cols
    frames = {b: sorted(glob.glob(os.path.join(src, b, "f_*.png"))) for b in bodies}
    n = max(len(v) for v in frames.values())
    gdir = os.path.join(out, "_grid")
    os.makedirs(gdir, exist_ok=True)
    fnt = font(17)
    for i in range(n * 3):
        sheet = Image.new("RGB", (cols * tile, rows * tile), (236, 238, 232))
        dr = ImageDraw.Draw(sheet)
        for j, b in enumerate(bodies):
            fl = frames[b]
            im = Image.open(fl[i % len(fl)]).convert("RGB").resize((tile, tile), Image.LANCZOS)
            x, y = (j % cols) * tile, (j // cols) * tile
            sheet.paste(im, (x, y))
            dr.text((x + 8, y + tile - 26), b, font=fnt, fill=(30, 30, 40))
        sheet.save(os.path.join(gdir, "g_%04d.png" % i))
        if i == 0:
            sheet.save(os.path.join(out, "All_Walks_Sheet.png"))
    run(["ffmpeg", "-y", "-framerate", str(fps), "-i", os.path.join(gdir, "g_%04d.png"), "-c:v", "libx264",
         "-pix_fmt", "yuv420p", "-crf", "21", "-movflags", "+faststart", os.path.join(out, "All_Walks.mp4")])
    for f in glob.glob(os.path.join(gdir, "*.png")):
        os.remove(f)
    os.rmdir(gdir)
    print("grid done", len(bodies), "bodies")


if __name__ == "__main__":
    main()
