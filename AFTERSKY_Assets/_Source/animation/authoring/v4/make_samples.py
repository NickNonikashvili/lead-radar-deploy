"""Cover montage of the v4 showcase reels: Animations/Spec/Powers_VFX_Samples.png (used by the design PDF and docs).

  python3 _Source/animation/authoring/v4/make_samples.py

A 3 x 4 grid of 640 x 360 frames, one move per cell. For each pick it scans that move's chapter of the kit's
Showcase reel and keeps the frame with the most colourful detail (saturation x edges, skipping white-outs), so the montage shows the
effect at its height rather than the wind-up. Needs the reels and Showcase_Chapters.json in Animations/Previews.
"""
import json
import os
import subprocess

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
PREV = os.path.join(ROOT, "Animations", "Previews")
MAN = os.path.join(ROOT, "Animations", "Spec", "Powers_Manifest.json")
CHAP = os.path.join(PREV, "Constellations", "Showcase_Chapters.json")
OUT = os.path.join(ROOT, "Animations", "Spec", "Powers_VFX_Samples.png")
CELL = (640, 360)
PICKS = [("Musashi", "F"), ("The Thunder Sovereign", "X"), ("The World Serpent", "F"),
         ("???", "F"), ("Tesla", "AWAKEN"), ("Hannibal", "AWAKEN"),
         ("Leonidas", "X"), ("The Snow Queen", "AWAKEN"), ("The Monkey King", "F"),
         ("The Big Bad Wolf", "V"), ("The Firebird", "F"), ("Medusa", "C")]


def score(img, mono=False):
    """Colourful detail (saturation x edges), minus blown-out flashes and flat floods of one colour. A monochrome
    kit (the ??? is black and white) scores brightness x edges instead."""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.float32)
    sat = (hsv[..., 2] / 255.0) ** 2 if mono else hsv[..., 1] * hsv[..., 2] / 65025.0
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
    edge = cv2.GaussianBlur(np.abs(cv2.Laplacian(g, cv2.CV_32F, ksize=3)), (0, 0), 3) / 40.0
    blown = (img.min(2) > 225).mean()
    return float((sat * np.clip(edge, 0, 1)).mean()) - 0.5 * blown - 0.004 * max(0.0, float(g.mean()) - 170)


def best_frame(path, t0, t1, fps=6.0, mono=False):
    """Decode the chapter window once (ffmpeg, 6 fps) and keep the highest-scoring frame."""
    t0 += 0.4
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.2f" % t0, "-t", "%.2f" % max(0.5, t1 - 0.2 - t0),
                          "-i", path, "-vf", "fps=%g" % fps, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                         capture_output=True, check=True).stdout
    frames = np.frombuffer(raw, np.uint8).reshape(-1, 480, 854, 3)
    return frames[int(np.argmax([score(f, mono) for f in frames]))]


def main():
    man = json.load(open(MAN))["kits"]
    chap = json.load(open(CHAP))
    cells = []
    for kit, key in PICKS:
        e, c = man[kit], chap[kit]
        ch = c["chapters"]
        i = next(n for n, x in enumerate(ch) if x["key"] == key)
        t0 = ch[i]["t"]
        t1 = ch[i + 1]["t"] if i + 1 < len(ch) else c["duration"]
        img = best_frame(os.path.join(PREV, e["folder"], c["file"]), t0, t1, mono=e["grade"] == "Outer God")
        cells.append(cv2.resize(img, CELL, interpolation=cv2.INTER_AREA))
        print(f"[samples] {kit:<24} {key:<7} {t0:6.2f}-{t1:6.2f} s")
    rows = [np.hstack(cells[r * 3:(r + 1) * 3]) for r in range(4)]
    cv2.imwrite(OUT, np.vstack(rows), [cv2.IMWRITE_PNG_COMPRESSION, 9])
    print("wrote", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
