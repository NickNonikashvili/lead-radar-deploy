"""Cover montage of the v4 showcase reels: Animations/Spec/Powers_VFX_Samples.png (used by the design PDF and docs).

  python3 _Source/animation/authoring/v4/make_samples.py

A 3 x 4 grid of 640 x 360 frames, one move per cell. For each pick it scans that move's chapter of the kit's
Showcase reel and keeps the most vivid frame (colour x contrast, skipping white-outs), so the montage shows the
effect at its height rather than the wind-up. Needs the reels and Showcase_Chapters.json in Animations/Previews.
"""
import json
import os

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
PREV = os.path.join(ROOT, "Animations", "Previews")
MAN = os.path.join(ROOT, "Animations", "Spec", "Powers_Manifest.json")
CHAP = os.path.join(PREV, "Constellations", "Showcase_Chapters.json")
OUT = os.path.join(ROOT, "Animations", "Spec", "Powers_VFX_Samples.png")
CELL = (640, 360)
PICKS = [("Musashi", "F"), ("The Thunder Sovereign", "F"), ("The World Serpent", "F"),
         ("???", "F"), ("Tesla", "AWAKEN"), ("Hannibal", "AWAKEN"),
         ("Leonidas", "X"), ("The Snow Queen", "AWAKEN"), ("The Monkey King", "F"),
         ("The Big Bad Wolf", "V"), ("The Firebird", "F"), ("Medusa", "C")]


def score(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.float32)
    s, v = hsv[..., 1] / 255.0, hsv[..., 2] / 255.0
    if v.mean() > 0.86:                      # a white flash: vivid in numbers, empty to look at
        return -1.0
    return float((s * v).mean() * 0.6 + v.std() * 0.4)


def best_frame(path, t0, t1):
    cap = cv2.VideoCapture(path)
    best, best_s = None, -2.0
    t = t0 + 0.4
    while t < t1 - 0.2:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000.0)
        ok, img = cap.read()
        if ok:
            sc = score(img)
            if sc > best_s:
                best, best_s = img, sc
        t += 0.25
    cap.release()
    return best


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
        img = best_frame(os.path.join(PREV, e["folder"], c["file"]), t0, t1)
        cells.append(cv2.resize(img, CELL, interpolation=cv2.INTER_AREA))
        print(f"[samples] {kit:<24} {key:<7} {t0:6.2f}-{t1:6.2f} s")
    rows = [np.hstack(cells[r * 3:(r + 1) * 3]) for r in range(4)]
    cv2.imwrite(OUT, np.vstack(rows), [cv2.IMWRITE_PNG_COMPRESSION, 9])
    print("wrote", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
