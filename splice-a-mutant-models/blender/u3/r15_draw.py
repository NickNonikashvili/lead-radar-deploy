"""
Boxes for the R15 dummy and the placeholder weapons, plus a fast flat-shaded PIL renderer used to check poses
(the final previews are rendered in Blender by r15_render.py from the same boxes).
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import r15_rig as R

COL = {
    "Head": (236, 214, 180), "UpperTorso": (52, 152, 160), "LowerTorso": (40, 116, 124),
    "UpperArm": (52, 152, 160), "LowerArm": (226, 205, 172), "Hand": (236, 214, 180),
    "UpperLeg": (58, 66, 92), "LowerLeg": (58, 66, 92), "Foot": (34, 38, 52),
}
STEEL, HILT, GUARD, GUN, GUNDARK = (210, 220, 232), (88, 58, 40), (205, 170, 70), (70, 76, 90), (40, 44, 54)

SWORD_BOXES = [  # in RightHand space relative to the grip point: (centre, size, colour)
    ((0, 0, 0.12), (0.16, 0.16, 0.75), HILT),
    ((0, 0, 0.52), (0.24, 0.24, 0.14), GUARD),
    ((0, 0, -0.3), (0.14, 0.78, 0.14), GUARD),
    ((0, 0, -1.95), (0.07, 0.32, 3.3), STEEL),
]
SWORD_TIP = np.array([0, 0, -3.6])
PISTOL_BOXES = [
    ((0, -0.42, -0.24), (0.2, 1.0, 0.28), GUN),
    ((0, -0.02, 0.06), (0.18, 0.26, 0.5), GUNDARK),
    ((0, -0.2, 0.0), (0.06, 0.16, 0.2), GUNDARK),
]
PISTOL_MUZZLE = np.array([0, -0.95, -0.24])


def part_colour(name):
    for k, c in COL.items():
        if name.endswith(k):
            return c
    return (200, 200, 200)


def boxes(pose, weapon=None, hide_root=True):
    """List of (R, centre, size, colour, tag) in Roblox space."""
    W = R.fk(pose)
    out = []
    for name, (Rm, c) in W.items():
        if name == "HumanoidRootPart" and hide_root:
            continue
        size = np.array(R.PARTS[name][1], float)
        if name == "Head":
            size = np.array([1.1, 1.1, 1.1])
        out.append((Rm, c, size * 0.98, part_colour(name), name))
    # face plate on the head so the facing reads
    Rh, ch = W["Head"]
    out.append((Rh, ch + Rh @ np.array([0, 0.05, -0.56]), np.array([0.78, 0.36, 0.04]), (30, 34, 46), "Face"))
    if weapon:
        Rh, ch = W["RightHand"]
        if weapon == "sword":
            g = ch + Rh @ R.SWORD_GRIP_POS
            for c, s, col in SWORD_BOXES:
                out.append((Rh, g + Rh @ np.array(c, float), np.array(s, float), col, "Sword"))
        elif weapon == "pistol":
            g = ch + Rh @ R.PISTOL_GRIP_POS
            for c, s, col in PISTOL_BOXES:
                out.append((Rh, g + Rh @ np.array(c, float), np.array(s, float), col, "Pistol"))
    return out


def weapon_point(pose, weapon):
    W = R.fk(pose)
    Rh, ch = W["RightHand"]
    if weapon == "sword":
        return ch + Rh @ (R.SWORD_GRIP_POS + SWORD_TIP)
    return ch + Rh @ (R.PISTOL_GRIP_POS + PISTOL_MUZZLE)


def hand_point(pose, side="Right"):
    W = R.fk(pose)
    Rh, ch = W[side + "Hand"]
    return ch + Rh @ np.array([0, -0.1, 0])


CORN = np.array([[x, y, z] for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)])
FACES = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]


class Cam:
    def __init__(self, eye=(6.0, 4.2, -9.0), look=(0, 2.6, -0.6), scale=46, w=360, h=360, cy=None):
        self.eye, self.look = np.array(eye, float), np.array(look, float)
        f = R.unit(self.look - self.eye)
        r = R.unit(np.cross(f, [0, 1, 0]))
        u = np.cross(r, f)
        self.f, self.r, self.u = f, r, u
        self.scale, self.w, self.h = scale, w, h
        self.cy = cy if cy is not None else h * 0.58

    def proj(self, p):
        d = np.asarray(p, float) - self.look
        return (self.w / 2 + self.scale * np.dot(d, self.r), self.cy - self.scale * np.dot(d, self.u),
                float(np.dot(d, self.f)))


LIGHT = R.unit(np.array([0.45, 0.8, -0.35]))


def draw(pose, cam, weapon=None, glow=None, label=None, img=None):
    if img is None:
        img = Image.new("RGB", (cam.w, cam.h), (232, 236, 240))
    d = ImageDraw.Draw(img)
    # ground grid (1 stud)
    for i in range(-6, 7):
        for a, b in (((i, 0, -6), (i, 0, 6)), ((-6, 0, i), (6, 0, i))):
            pa, pb = cam.proj(a), cam.proj(b)
            d.line([pa[:2], pb[:2]], fill=(205, 210, 216), width=1)
    polys = []
    for Rm, c, s, col, tag in boxes(pose, weapon):
        pts = c + (CORN * s) @ Rm.T
        for fc in FACES:
            q = pts[list(fc)]
            n = R.unit(np.cross(q[1] - q[0], q[2] - q[0]))
            if np.dot(n, cam.f) > 0:   # facing away
                n = -n
            if np.dot(n, -cam.f) <= 0:
                continue
            shade = 0.55 + 0.45 * max(0.0, float(np.dot(n, LIGHT)))
            pc = [cam.proj(p) for p in q]
            depth = float(np.mean([p[2] for p in pc]))
            polys.append((depth, [(p[0], p[1]) for p in pc], tuple(int(min(255, v * shade)) for v in col)))
    polys.sort(key=lambda x: -x[0])
    for _, pts, col in polys:
        d.polygon(pts, fill=col, outline=(30, 34, 40))
    if glow is not None:
        p, colour, rad = glow
        x, y, _ = cam.proj(p)
        rr = rad * cam.scale
        d.ellipse([x - rr, y - rr, x + rr, y + rr], outline=colour, width=4)
    if label:
        d.text((6, 4), label, fill=(20, 20, 30), font=font(13))
    return img


_FONTS = {}


def font(size):
    if size not in _FONTS:
        for f in ("/usr/share/fonts/opentype/inter/Inter-Bold.otf",
                  "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
            try:
                _FONTS[size] = ImageFont.truetype(f, size)
                break
            except OSError:
                continue
        else:
            _FONTS[size] = ImageFont.load_default()
    return _FONTS[size]
