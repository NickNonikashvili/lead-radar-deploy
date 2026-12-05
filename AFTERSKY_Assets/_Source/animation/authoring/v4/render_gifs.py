"""Per-kit animated sheet of the v4 constellation powers: Z X C V F, the M1 string and the Awakening side by side.

  python3 _Source/animation/authoring/v4/render_gifs.py [--jobs 2] [--only Musashi,Tesla]

Writes Animations/Previews/Constellations/<Grade>/<Slug>/<Slug>_Abilities.gif: a 4 x 2 grid, every cell playing one
move (the M1 cell plays the whole string) from a 3/4 camera that rises with the body, labelled with the move's name,
all looping together. numpy + OpenCV + ffmpeg (no Blender; the same rig as v4/sheet.py and the showcase reels).
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from multiprocessing import Pool

os.environ["AK_W"], os.environ["AK_H"] = "250", "270"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
ROOT = os.environ.get("AK_OUT", os.path.abspath(os.path.join(HERE, "..", "..", "..", "..")))
os.environ["AK_OUT"] = ROOT

import cv2  # noqa: E402
import numpy as np  # noqa: E402

PREV = os.path.join(ROOT, "Animations", "Previews")
MANIFEST = os.path.join(ROOT, "Animations", "Spec", "Powers_Manifest.json")
FPS = 8
PAUSE = 0.6
COLS = 4
TITLE_H, LABEL_H = 30, 22


def short(s, n):
    return s if len(s) <= n else s[: n - 2].rstrip(" ,;:'-") + ".."


def render_kit(kit_and_entry):
    kit, e = kit_and_entry
    import sheet as SH
    VR = SH.VR
    W, H = VR.W, VR.H
    weapon = e["weapon"]
    cells = []
    for key in ("Z", "X", "C", "V", "F"):
        mv = e["moves"][key]
        cells.append((f"{key}  {short(mv['name'], 24)}", [VR.VC.Clip(e["folder"], mv["tap"])]))
    m1 = e["moves"]["M1"]
    cells.append((f"M1  {m1['hits']}-hit string", [VR.VC.Clip(e["folder"], n) for n in m1["clips"]]))
    aw = e["moves"]["Awaken"]
    cells.append((f"AWK  {short(aw['name'], 22)}", [VR.VC.Clip(e["folder"], aw["tap"])]))
    period = max(sum(c.length for c in seq) for _, seq in cells) + PAUSE
    n = int(round(period * FPS))
    rows = (len(cells) + COLS - 1) // COLS
    grade = "??? (Outer God)" if e["grade"] == "Outer God" else e["grade"]
    title = f"{kit}  -  {grade} {e.get('type') or ''}  -  {'bare-handed' if weapon == 'none' else weapon}"
    tmp = tempfile.mkdtemp(prefix="v4gif_")
    try:
        for f in range(n):
            t = f / FPS
            img = np.full((TITLE_H + rows * (H + LABEL_H), COLS * W, 3), 22, np.uint8)
            cv2.putText(img, title, (8, 21), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (235, 228, 214), 1, cv2.LINE_AA)
            for i, (label, seq) in enumerate(cells):
                r, c = divmod(i, COLS)
                x0, y0 = c * W, TITLE_H + r * (H + LABEL_H)
                tt, clip = t, seq[-1]
                for cl in seq:                         # the string plays clip after clip; then holds the last frame
                    if tt <= cl.length:
                        clip = cl
                        break
                    tt -= cl.length
                tt = min(tt, clip.length)
                ry = float(clip.pose(tt)["LowerTorso"][1, 3]) + 0.8
                cam = VR.Cam((9.0, 7.5 + max(0.0, ry) * 0.9, -13.0), (0.0, 2.6 + max(0.0, ry), 0.0))
                img[y0 + LABEL_H:y0 + LABEL_H + H, x0:x0 + W] = SH.frame(clip, tt, weapon, cam)
                cv2.putText(img, label, (x0 + 6, y0 + 16), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (225, 225, 225), 1,
                            cv2.LINE_AA)
                bar = int((W - 2) * min(1.0, t / max(sum(cl.length for cl in seq), 1e-3)))
                cv2.line(img, (x0 + 1, y0 + LABEL_H - 2), (x0 + 1 + bar, y0 + LABEL_H - 2), (90, 170, 240), 2)
                cv2.rectangle(img, (x0, y0), (x0 + W - 1, y0 + LABEL_H + H - 1), (58, 58, 62), 1)
            cv2.imwrite(os.path.join(tmp, "f_%04d.png" % f), img)
        out_dir = os.path.join(PREV, e["folder"])
        os.makedirs(out_dir, exist_ok=True)
        out = os.path.join(out_dir, e["slug"] + "_Abilities.gif")
        vf = (f"fps={FPS},scale=840:-1:flags=area,split[a][b];[a]palettegen=max_colors=40:stats_mode=diff[p];"
              f"[b][p]paletteuse=dither=none:diff_mode=rectangle")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(tmp, "f_%04d.png"),
                        "-vf", vf, "-loop", "0", out], check=True)
        return kit, out, n
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    jobs = int(sys.argv[sys.argv.index("--jobs") + 1]) if "--jobs" in sys.argv else 2
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None
    man = json.load(open(MANIFEST))["kits"]
    work = [(k, e) for k, e in man.items() if not only or k in only or e["slug"] in only]
    with Pool(jobs) as pool:
        for kit, out, n in pool.imap_unordered(render_kit, work):
            print(f"[gif] {kit:<28} {n} frames  {os.path.getsize(out) / 1e6:.1f} MB", flush=True)


if __name__ == "__main__":
    main()
