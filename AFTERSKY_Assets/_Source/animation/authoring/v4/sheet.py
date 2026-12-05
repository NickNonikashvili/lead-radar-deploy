"""Contact sheets for v4 clips: frames of one clip side by side from a 3/4 camera, with a time ruler and markers.

  python3 sheet.py <folder-under-Animations/Data> <clip> [out_dir]      (AK_OUT picks the Animations root)

Used by check_kit.py --sheet. Red limbs = right, blue = left; amber ticks = hits; the figure's shadow shows height.
"""
import math
import os
import sys

os.environ.setdefault("AK_W", "300")
os.environ.setdefault("AK_H", "340")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))

import cv2  # noqa: E402
import numpy as np  # noqa: E402

import vfx_reel as VR  # noqa: E402

COLS = {}
for j in VR.ORDER:
    COLS[j] = tuple(VR.J[j][4])


def frame(clip, t, weapon, cam):
    fr = VR.Frame(cam)
    img = np.zeros((VR.H, VR.W, 3), np.float32)
    img[:] = (0.13, 0.14, 0.17)
    fr.img8 = np.clip(img * 255, 0, 255).astype(np.uint8)
    # floor grid
    for x in range(-12, 13, 3):
        p, _ = cam.proj(np.array([[x, 0, -12], [x, 0, 12]], float))
        cv2.line(fr.img8, tuple(int(v) for v in p[0]), tuple(int(v) for v in p[1]), (52, 50, 46), 1, cv2.LINE_AA)
    for z in range(-12, 13, 3):
        p, _ = cam.proj(np.array([[-12, 0, z], [12, 0, z]], float))
        cv2.line(fr.img8, tuple(int(v) for v in p[0]), tuple(int(v) for v in p[1]), (52, 50, 46), 1, cv2.LINE_AA)
    Wm = clip.pose(t)
    lt = Wm["LowerTorso"][:3, 3]
    ang = np.linspace(0, 2 * np.pi, 40)
    ring = np.stack([lt[0] + 1.5 * np.cos(ang), np.zeros_like(ang), lt[2] + 1.5 * np.sin(ang)], 1)
    sh, _ = cam.proj(ring)
    cv2.fillPoly(fr.img8, [np.round(sh).astype(np.int32).reshape(-1, 1, 2)], (20, 20, 24), cv2.LINE_AA)
    faces = []
    VR.figure_boxes(Wm, np.zeros(3), 0.0, 1.0, COLS, weapon, faces)
    VR.draw_faces(fr, faces)
    return fr.img8


def contact_sheet(folder, name, out_dir, weapon="none", max_frames=14, cols=7):
    clip = VR.VC.Clip(folder, name)
    L = clip.length
    n = int(min(max_frames, max(6, round(L / 0.16))))
    ts = [L * i / (n - 1) for i in range(n)]
    # always include every hit start
    for nm, tm in sorted(clip.marks.items(), key=lambda x: x[1]):
        pass
    rows = math.ceil(n / cols)
    W, H = VR.W, VR.H
    sheet = np.full((rows * (H + 22) + 30, cols * W, 3), 24, np.uint8)
    cv2.putText(sheet, f"{name}  {L:.2f}s", (8, 21), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (230, 230, 230), 1, cv2.LINE_AA)
    import json
    marks = json.load(open(os.path.join(VR.VC.DATA, folder, name + ".json")))["markers"]
    for i, t in enumerate(ts):
        r, c = divmod(i, cols)
        y0, x0 = 30 + r * (H + 22), c * W
        ry = float(clip.pose(t)["LowerTorso"][1, 3]) + 0.8          # follow the body up into the air
        cam = VR.Cam((9.0, 7.5 + max(0.0, ry) * 0.9, -13.0), (0.0, 2.6 + max(0.0, ry), 0.0))
        sheet[y0:y0 + H, x0:x0 + W] = frame(clip, t, weapon, cam)
        near = [m["name"] for m in marks if abs(m["t"] - t) <= L / (2 * (n - 1)) + 1e-6]
        hot = any(m["name"] == "HitStart" and m["t"] <= t + 1e-6 for m in marks) and any(
            a["name"] == "HitStart" and b["name"] == "HitEnd" and a["t"] - 0.03 <= t <= b["t"] + 0.03
            for a in marks for b in marks)
        col = (60, 170, 255) if hot else (200, 200, 200)
        lab = f"{t:.2f}s " + " ".join(x for x in near if x not in ("HitEnd",))[:34]
        cv2.putText(sheet, lab, (x0 + 4, y0 + H + 15), cv2.FONT_HERSHEY_SIMPLEX, 0.38, col, 1, cv2.LINE_AA)
        cv2.rectangle(sheet, (x0, y0), (x0 + W - 1, y0 + H - 1), (60, 60, 60), 1)
    os.makedirs(out_dir, exist_ok=True)
    p = os.path.join(out_dir, name + ".png")
    cv2.imwrite(p, sheet)
    return p


if __name__ == "__main__":
    print(contact_sheet(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else ".", "none"))
