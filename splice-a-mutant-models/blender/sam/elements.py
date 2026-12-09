"""Element symbols (Water, Fire, Acid, Lightning) shared by items, UI icons and mutant kits.

    emblem(m, element, loc, size=1.0, rot=None, lowpoly=False, badge=True)

builds a round badge (back disc + light face + the symbol) whose face points to -Y
(the model front) unless `rot` turns it. `size` is the badge radius in studs. With
badge=False only the symbol (plus its dark outline) is built, e.g. to print it on a
flask. lowpoly=True halves the segment counts (use it for the copies fitted to every
mutant kit). Default resolution is ~1.1-1.4k triangles per badge, lowpoly ~600.

Only imports from .core so any module can use it.
"""
import math
from mathutils import Euler, Vector

from .core import as_mat3, circle_poly

ELEMENTS = ("Water", "Fire", "Acid", "Lightning")

# palette names: (symbol, dark rim / outline, light badge face, highlight, liquid)
# matched to Config.Elements colours: Water (80,170,255) Fire (255,120,50)
# Acid (140,240,70) Lightning (255,230,80)
ELEMENT_COLORS = {
    "Water": ("Blue", "BlueDark", "Ice", "Sky", "Blue"),
    "Fire": ("Orange", "RedDark", "Peach", "Yellow", "OrangeDark"),
    "Acid": ("ToxicGreen", "ToxicDark", "FrogBelly", "Bubble", "ToxicDark"),
    "Lightning": ("Yellow", "GoldDark", "Cream", "Star", "Gold"),
}

_FACE = Euler((math.radians(90), 0, 0)).to_matrix()     # local XY plane -> XZ, local +Z -> -Y


# --------------------------------------------------------------------------
# 2D symbol outlines (unit size: they fit inside a circle of radius ~0.62)
# --------------------------------------------------------------------------
def teardrop_poly(n=28, m_pow=1.0, w=0.48, h=0.62, tilt=0.0, wobble=0.0):
    """Point at the top, round at the bottom. tilt bends the tip sideways."""
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        x = w * math.sin(t) * abs(math.sin(t / 2)) ** m_pow
        y = h * math.cos(t)
        x *= 1 + wobble * math.sin(3 * t)
        x += tilt * max(0.0, y / h) ** 2
        pts.append((x, y))           # the point is at the top (t = 0)
    return pts


def water_poly(n=28):
    return [(x, y - 0.02) for x, y in teardrop_poly(n, 1.0, 0.44, 0.58)]


def fire_poly(n=30):
    """Flame: teardrop with a flicker and a tip leaning right."""
    return teardrop_poly(n, 1.6, 0.5, 0.62, tilt=0.12, wobble=0.1)


def fire_inner_poly(n=22):
    return [(x * 0.55, y * 0.55 - 0.2) for x, y in teardrop_poly(n, 1.4, 0.5, 0.62, tilt=0.08)]


def acid_poly(n=40):
    """Goo drop: a dome on top, a wavy bottom edge with two long drips."""
    pts = []
    drips = ((-0.26, 0.3), (0.2, 0.2))   # (x, extra length)
    for i in range(n):
        a = 2 * math.pi * i / n
        x, y = 0.46 * math.cos(a), 0.34 * math.sin(a) + 0.08
        if y < 0.08:
            y = 0.08 - (0.08 - y) * 0.55          # flatter underside
            for dx, L in drips:
                k = max(0.0, 1 - abs(x - dx) / 0.15)
                y -= L * k * k * (3 - 2 * k)
        pts.append((x, y))
    return pts


def bolt_poly():
    return [(0.12, 0.66), (-0.36, -0.04), (-0.04, -0.04), (-0.16, -0.66), (0.36, 0.1), (0.04, 0.1)]


def _scaled(poly, s, dx=0.0, dy=0.0):
    return [(x * s + dx, y * s + dy) for x, y in poly]


# --------------------------------------------------------------------------
# emblem
# --------------------------------------------------------------------------
def emblem(m, element, loc, size=1.0, rot=None, lowpoly=False, badge=True, cls="paint"):
    """Round element badge facing -Y. Returns nothing; adds parts to the current group.

    cls: material class of the symbol itself ("paint" or "neon" for a glowing symbol)."""
    if element not in ELEMENT_COLORS:
        raise ValueError("unknown element %r" % element)
    col, dark, face, hi = ELEMENT_COLORS[element][:4]
    R = as_mat3(rot)
    E = R @ _FACE
    o = Vector(loc)
    s = size
    k = 2 if lowpoly else 1
    seg = 32 // k

    def at(u, v, d):
        """badge coords (u right, v up, d toward the viewer) -> world"""
        return o + R @ Vector((u * s, -d * s, v * s))

    def ext(poly, depth, color, d, bevel=0.0, c=None):
        m.extrude(_scaled(poly, s), depth * s, color, loc=at(0, 0, d), rot=E,
                  bevel=bevel * s, bseg=1, cls=c or "paint")

    if badge:
        ext(circle_poly(1.0, seg), 0.26, dark, 0.0, bevel=0.07)
        ext(circle_poly(0.84, seg), 0.1, face, 0.13)
        front = 0.18
    else:
        front = 0.0

    def symbol(poly, color=col, outline=True, depth=0.16, scale_out=1.14):
        if outline:
            ext(_scaled(poly, scale_out), depth * 0.7, dark, front + depth * 0.3)
        ext(poly, depth, color, front + depth * 0.62, c=cls)

    if element == "Water":
        symbol(water_poly(28 // k))
        # shine
        m.sphere(at(-0.14, -0.02, front + 0.17), (0.07 * s, 0.03 * s, 0.13 * s), hi,
                 rot=R, segs=10 // k + 2, rings=6 // k + 2)
    elif element == "Fire":
        symbol(fire_poly(30 // k))
        ext(fire_inner_poly(22 // k), 0.1, hi, front + 0.22, c=cls)
    elif element == "Acid":
        symbol(acid_poly(40 // k))
        for u, v, r in ((0.1, 0.56, 0.085), (0.3, 0.66, 0.06), (-0.12, 0.7, 0.05)):
            m.sphere(at(u, v, front + 0.12), r * s, hi, segs=10 // k + 2, rings=6 // k + 2)
        m.sphere(at(-0.15, 0.16, front + 0.17), (0.08 * s, 0.03 * s, 0.06 * s), "EyeWhite",
                 rot=R, segs=8, rings=4)
    elif element == "Lightning":
        symbol(bolt_poly(), scale_out=1.2)
    return None
