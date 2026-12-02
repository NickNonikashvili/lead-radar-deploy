"""Cut the race portraits out of their studio backgrounds with OpenCV GrabCut (rectangle init + soft matte).
Writes Redesign_v3/Art/Races/cutout/<Race>.png (transparent) for the UI."""
import glob, os
import cv2
import numpy as np
from PIL import Image, ImageFilter

R = "/workspace/lead-radar-deploy/AFTERSKY_Assets/Redesign_v3/Art/Races/"
os.makedirs(R + "cutout", exist_ok=True)
for f in sorted(glob.glob(R + "*.png")):
    img = cv2.imread(f)
    h, w = img.shape[:2]
    small = cv2.resize(img, (w // 2, h // 2))
    mask = np.zeros(small.shape[:2], np.uint8)
    rect = (int(small.shape[1] * 0.04), int(small.shape[0] * 0.01), int(small.shape[1] * 0.92), int(small.shape[0] * 0.98))
    bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(small, mask, rect, bgd, fgd, 6, cv2.GC_INIT_WITH_RECT)
    fg = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(fg)
    if n > 1:
        keep = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        fg = np.where(lab == keep, 255, 0).astype(np.uint8)
    # refinement: estimate the studio background behind the character (inpaint the foreground away) and drop
    # low-saturation pixels that match it (gaps between bow and body, under capes)
    bg_est = cv2.inpaint(small, cv2.dilate(fg, np.ones((15, 15), np.uint8)), 9, cv2.INPAINT_TELEA)
    bg_est = cv2.GaussianBlur(bg_est, (0, 0), 6)
    diff = np.sqrt(((small.astype(np.float32) - bg_est.astype(np.float32)) ** 2).sum(-1))
    sat = small.max(-1).astype(np.int16) - small.min(-1).astype(np.int16)
    near_bg = ((diff < 22) & (sat < 22)).astype(np.uint8)
    nb_lab_n, nb_lab = cv2.connectedComponents(near_bg)
    sizes = np.bincount(nb_lab.ravel())
    big = np.isin(nb_lab, np.where(sizes > 400)[0]) & (nb_lab > 0)   # only sizeable flat patches, not specular highlights
    fg[big] = 0
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(fg)
    if n > 1:
        keep = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        fg = np.where(lab == keep, 255, 0).astype(np.uint8)
    fg = cv2.resize(fg, (w, h), interpolation=cv2.INTER_LINEAR)
    alpha = Image.fromarray(fg).filter(ImageFilter.GaussianBlur(1.4))
    out = Image.open(f).convert("RGBA")
    out.putalpha(alpha)
    bbox = alpha.point(lambda v: 255 if v > 20 else 0).getbbox()
    out.crop(bbox).save(R + "cutout/" + os.path.basename(f))
    print(os.path.basename(f), "kept %.0f%%" % (100 * (fg > 127).mean()))
