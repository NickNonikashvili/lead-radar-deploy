#!/usr/bin/env python3
"""Grow a Mutant: the 2D "hook" logo, built as flat vector shapes.

The hooks, so the name reads at a glance on a game card:
  * GROW literally grows: each letter is bigger than the one before.
  * The O is a mutant eye that stares back at the player.
  * The M wears gold horns, like the mutants' Horns trait.
  * MUTANT is toxic slime green and drips.
  * Optional goo-splat plate behind everything, so it pops on any background.

Letters come from Luckiest Guy (blender/fonts, Apache License 2.0). Every shape is
built in shapely, written to SVG, and rasterised by the pre-installed Chromium.

Run with any Python that has fonttools, shapely and Pillow, plus Node with Playwright:
    python make_logo_2d.py            # writes ../marketing/Logo_2D*.png (incl. 1024 squares) and Logo_2D.svg
Set SAM_MARKETING_OUT to write somewhere else.
"""
import math
import os
import random
import subprocess
import tempfile

from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont
from PIL import Image
from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "fonts", "LuckiestGuy-Regular.ttf")
OUT = os.environ.get("SAM_MARKETING_OUT", os.path.join(HERE, "..", "marketing"))
NAVY = "#1C0F47"
ROUND = 1  # shapely join/cap style: round

# Palettes: face gradient stops (top -> bottom), side (extrusion) top/bottom, rims, face edge.
GOLD = dict(face=["#FFFBC2", "#FFE04A", "#FFA51F"], side=["#E0761A", "#A9410C"],
            dark="#F08A12", light="#FFFFFF", edge="#C8600F")
SLIME = dict(face=["#F6FF8A", "#A6F53C", "#3CC81F"], side=["#22963A", "#0F5E24"],
             dark="#2DAE22", light="#FDFFD2", edge="#17772B")
HORN = dict(face=["#FFFBE6", "#FFD866", "#F2A11C"], side=["#C77A14", "#8E4A0B"],
            dark="#E59A1C", light="#FFFFFF", edge="#A8620F")
BADGE = dict(face=["#FFFFFF", "#F1ECFF", "#D7CCFF"], side=["#9C86E8", "#6A50C8"],
             dark="#C3B4FA", light="#FFFFFF", edge="#8E78DE")
GRAPE = dict(face=["#D08BFF", "#9A3DFF", "#6A16E0"], side=["#4A0FA8", "#2E0878"],
             dark="#7A24EA", light="#F0DAFF", edge="#4D10B0")
PLATE = dict(face=["#7E3DF2", "#5A20D2", "#3E10A6"], side=["#2A0A78", "#1A0552"],
             dark="#3B0F9C", light="#B48CFF", edge="#2A0A78")


# ---------------------------------------------------------------- glyph geometry
class FlatPen(BasePen):
    """Flattens a glyph's curves into polygons."""

    def __init__(self, glyphset, steps=12):
        super().__init__(glyphset)
        self.contours, self.cur, self.steps = [], [], steps

    def _moveTo(self, p):
        self.cur = [p]

    def _lineTo(self, p):
        self.cur.append(p)

    def _curveToOne(self, p1, p2, p3):
        p0 = self.cur[-1]
        for i in range(1, self.steps + 1):
            t = i / self.steps
            m = 1 - t
            self.cur.append(tuple(m ** 3 * a + 3 * m * m * t * b + 3 * m * t * t * c + t ** 3 * d
                                  for a, b, c, d in zip(p0, p1, p2, p3)))

    def _qCurveToOne(self, p1, p2):
        p0 = self.cur[-1]
        for i in range(1, self.steps + 1):
            t = i / self.steps
            m = 1 - t
            self.cur.append(tuple(m * m * a + 2 * m * t * b + t * t * c for a, b, c in zip(p0, p1, p2)))

    def _closePath(self):
        if len(self.cur) > 2:
            self.contours.append(self.cur)
        self.cur = []

    _endPath = _closePath


_FONT = TTFont(FONT)
_GS, _CMAP = _FONT.getGlyphSet(), _FONT.getBestCmap()
CAP_UNITS = _FONT["OS/2"].sCapHeight  # 1424 for Luckiest Guy


def glyph(ch, cap):
    """The letter as a shapely shape, cap height `cap` px, baseline at y=0, centred on x=0, y down."""
    pen = FlatPen(_GS)
    _GS[_CMAP[ord(ch)]].draw(pen)
    g = None
    for c in pen.contours:
        p = Polygon(c).buffer(0)
        g = p if g is None else g.symmetric_difference(p)
    s = cap / CAP_UNITS
    g = affinity.scale(g, s, -s, origin=(0, 0))
    x0, _, x1, _ = g.bounds
    return affinity.translate(g, -(x0 + x1) / 2, 0)


def polys(g):
    if g is None or g.is_empty:
        return []
    if isinstance(g, Polygon):
        return [g]
    out = []
    for p in getattr(g, "geoms", []):
        out += polys(p)
    return out


def clean(g, min_area=30):
    return unary_union([p for p in polys(g) if p.area > min_area])


def smooth(g, r):
    """Round off the corners and inside joins of a shape."""
    return g.buffer(r, join_style=ROUND).buffer(-2 * r, join_style=ROUND).buffer(r, join_style=ROUND)


def bottom_at(g, x):
    """Lowest point (largest y) of shape g along the vertical line at x."""
    hit = g.intersection(box(x - 1, -1e5, x + 1, 1e5))
    return hit.bounds[3] if not hit.is_empty else None


def top_at(g, x):
    hit = g.intersection(box(x - 1, -1e5, x + 1, 1e5))
    return hit.bounds[1] if not hit.is_empty else None


def drip(x, y, w, length):
    """A slime drip hanging from (x, y): a neck that ends in a round drop."""
    neck = Polygon([(x - w / 2, y - w * 0.6), (x + w / 2, y - w * 0.6),
                    (x + w * 0.38, y + length), (x - w * 0.38, y + length)])
    return unary_union([neck, Point(x, y + length).buffer(w * 0.62, 48)])


def with_drips(g, drips, fillet):
    """Union a letter with its drips, with smooth fillets where they meet."""
    if not drips:
        return g
    u = unary_union([g, *drips])
    zone = unary_union([d.buffer(fillet * 3) for d in drips])
    closed = u.buffer(fillet, join_style=ROUND).buffer(-fillet, join_style=ROUND)
    return unary_union([u, closed.intersection(zone)])


def horn(bx, by, cap, direction):
    """A curved horn whose base sits at (bx, by), curling outward (direction -1 = left, +1 = right)."""
    B = (bx, by)
    C = (bx - direction * 0.07 * cap, by - 0.32 * cap)
    T = (bx + direction * 0.25 * cap, by - 0.50 * cap)
    w0, n = 0.28 * cap, 40
    left, right = [], []
    for i in range(n + 1):
        t = i / n
        m = 1 - t
        px = m * m * B[0] + 2 * m * t * C[0] + t * t * T[0]
        py = m * m * B[1] + 2 * m * t * C[1] + t * t * T[1]
        dx = 2 * m * (C[0] - B[0]) + 2 * t * (T[0] - C[0])
        dy = 2 * m * (C[1] - B[1]) + 2 * t * (T[1] - C[1])
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        hw = max(w0 / 2 * (1 - t) ** 0.85, 0.012 * cap)
        left.append((px + nx * hw, py + ny * hw))
        right.append((px - nx * hw, py - ny * hw))
    shape = Polygon(left + right[::-1]).buffer(0)
    ridges = []
    for t in (0.28, 0.5):
        m = 1 - t
        px = m * m * B[0] + 2 * m * t * C[0] + t * t * T[0]
        py = m * m * B[1] + 2 * m * t * C[1] + t * t * T[1]
        hw = w0 / 2 * (1 - t) ** 0.85
        ridges.append(((px - hw * 0.8, py + hw * 0.15), (px, py - hw * 0.28), (px + hw * 0.8, py + hw * 0.15)))
    return shape, ridges


def sparkle(cx, cy, r):
    """A 4-point sparkle star."""
    pts = []
    for k in range(4):
        a = k * math.pi / 2
        tip = (cx + r * math.sin(a), cy - r * math.cos(a))
        nxt = (cx + r * math.sin(a + math.pi / 2), cy - r * math.cos(a + math.pi / 2))
        for i in range(12):
            t = i / 12
            m = 1 - t
            pts.append((m * m * tip[0] + 2 * m * t * cx + t * t * nxt[0],
                        m * m * tip[1] + 2 * m * t * cy + t * t * nxt[1]))
    return Polygon(pts).buffer(0)


# ---------------------------------------------------------------- SVG writer
def d_of(g):
    parts = []
    for p in polys(g.simplify(0.25)):
        for ring in [p.exterior, *p.interiors]:
            cs = list(ring.coords)[:-1]
            parts.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in cs) + "Z")
    return "".join(parts)


class SVG:
    def __init__(self):
        self.defs, self.body, self.n = [], [], 0

    def _id(self, p):
        self.n += 1
        return f"{p}{self.n}"

    def lin(self, stops, y0, y1, opacities=None):
        i = self._id("g")
        st = "".join(
            f'<stop offset="{k / (len(stops) - 1):.3f}" stop-color="{c}"'
            + (f' stop-opacity="{opacities[k]}"' if opacities else "") + "/>"
            for k, c in enumerate(stops))
        self.defs.append(f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="{y0:.1f}" '
                         f'x2="0" y2="{y1:.1f}">{st}</linearGradient>')
        return f"url(#{i})"

    def rad(self, stops, cx, cy, r, fx=None, fy=None):
        i = self._id("r")
        st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
        f = f' fx="{fx:.1f}" fy="{fy:.1f}"' if fx is not None else ""
        self.defs.append(f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{cx:.1f}" cy="{cy:.1f}" '
                         f'r="{r:.1f}"{f}>{st}</radialGradient>')
        return f"url(#{i})"

    def blur(self, sd):
        i = self._id("b")
        self.defs.append(f'<filter id="{i}" x="-20%" y="-20%" width="140%" height="140%">'
                         f'<feGaussianBlur stdDeviation="{sd}"/></filter>')
        return f"url(#{i})"

    def path(self, g, fill, opacity=1.0, extra=""):
        if g is None or g.is_empty:
            return
        op = f' opacity="{opacity}"' if opacity != 1 else ""
        self.body.append(f'<path d="{d_of(g)}" fill="{fill}" fill-rule="evenodd"{op} {extra}/>')

    def line(self, pts, color, width, opacity=1.0):
        d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        self.body.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" '
                         f'stroke-linecap="round" stroke-linejoin="round" opacity="{opacity}"/>')

    def curve(self, p0, p1, p2, color, width, opacity=1.0):
        self.body.append(f'<path d="M{p0[0]:.1f} {p0[1]:.1f}Q{p1[0]:.1f} {p1[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}" '
                         f'fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" '
                         f'opacity="{opacity}"/>')

    def doc(self, x0, y0, w, h, out_w):
        out_h = round(out_w * h / w)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{out_w}" height="{out_h}" '
                f'viewBox="{x0:.1f} {y0:.1f} {w:.1f} {h:.1f}"><defs>{"".join(self.defs)}</defs>'
                + "".join(self.body) + "</svg>"), out_h


def extrude(S, depth, step=2):
    return unary_union([affinity.translate(S, 0, dy) for dy in range(0, depth + 1, step)])


def outline(S, depth, ow):
    return extrude(S, depth).buffer(ow, join_style=ROUND)


def piece(svg, S, pal, depth, top, bot, gloss=True):
    """One chunky cartoon shape: extruded side, gradient face, light and dark rims, glossy shine."""
    h = bot - top
    E = extrude(S, depth)
    svg.path(E, svg.lin(pal["side"], top + h * 0.4, bot + depth))
    svg.path(S, svg.lin(pal["face"], top, bot), extra=f'stroke="{pal["edge"]}" stroke-width="3"')
    k = max(5, h * 0.045)
    svg.path(clean(S.difference(affinity.translate(S, 0, -k))), pal["dark"], 0.9)
    svg.path(clean(S.difference(affinity.translate(S, 0, k * 0.8))), pal["light"], 0.8)
    if gloss:
        g = S.buffer(-0.075 * h).intersection(box(-1e6, top - 1e3, 1e6, top + 0.40 * h))
        g = clean(smooth(g, 0.025 * h), 80)
        if not g.is_empty:
            svg.path(g, svg.lin(["#FFFFFF", "#FFFFFF"], top, top + 0.42 * h, [0.62, 0.0]))


# ---------------------------------------------------------------- the logo
class Part:
    def __init__(self, shape, pal, depth, top, bot, kind="letter"):
        self.shape, self.pal, self.depth, self.top, self.bot, self.kind = shape, pal, depth, top, bot, kind
        self.extras = []


def place(g, cx, base, rot, pivot_up):
    g = affinity.translate(g, cx, base)
    return affinity.rotate(g, rot, origin=(cx, base - pivot_up))


def build(rng):
    """All the parts, in canvas coordinates (y down)."""
    parts = {"mutant": [], "grow": []}

    # MUTANT: big slime letters on a gentle arch, each tilted outward, with drips and horns.
    cap = 440
    word = "MUTANT"
    rots = [-9, -4.5, -1.5, 2, 5, 9.5]
    lift = [34, 10, -2, -4, 8, 30]
    sizes = [1.0, 0.98, 1.02, 0.99, 1.0, 1.03]
    drips = {0: [(0.2, 70)], 1: [(0.2, 105)], 3: [(0.80, 58)], 4: [(0.24, 95)], 5: [(0.55, 70)]}
    gap = -0.035 * cap
    shapes = [glyph(ch, cap * s) for ch, s in zip(word, sizes)]
    widths = [g.bounds[2] - g.bounds[0] for g in shapes]
    x = -(sum(widths) + gap * (len(word) - 1)) / 2
    base = 0.0
    for i, (ch, g, w) in enumerate(zip(word, shapes, widths)):
        c = cap * sizes[i]
        dr = []
        for fx, ln in drips.get(i, []):
            px = g.bounds[0] + fx * w
            py = bottom_at(g, px)
            if py is not None:
                dr.append(drip(px, py - 6, 0.12 * cap, ln))
        local = with_drips(g, dr, 0.035 * cap)
        cx = x + w / 2
        S = place(local, cx, base + lift[i], rots[i], c / 2)
        top = base + lift[i] - c
        p = Part(S, SLIME, 30, top, base + lift[i])
        if ch == "M":  # gold horns on the M's two shoulders
            for fx, direction in ((0.2, -1), (0.8, 1)):
                hx = g.bounds[0] + fx * w
                hy = top_at(g, hx) + 0.13 * cap
                hs, ridges = horn(hx, hy, cap, direction)
                hs = place(hs, cx, base + lift[i], rots[i], c / 2)
                ridges = [[place(Point(*q), cx, base + lift[i], rots[i], c / 2).coords[0] for q in r]
                          for r in ridges]
                hp = Part(hs, HORN, 18, hs.bounds[1], hs.bounds[3], "horn")
                hp.extras = ridges
                parts["mutant"].append(hp)
        parts["mutant"].append(p)
        x += w + gap

    m_top = min(p.top for p in parts["mutant"] if p.kind == "letter")

    # GROW: each letter bigger than the last; the O is an eye.
    gcaps = [200, 258, 318, 385]
    grots = [-10, -5, 0, 6]
    ggap = -0.02 * 300
    gbase = m_top - 8  # sits on top of MUTANT, outlines touching
    gshapes = []
    for ch, gc in zip("GROW", gcaps):
        if ch == "O":
            R = gc * 0.53
            ring = Point(0, -gc / 2).buffer(R, 96).difference(Point(0, -gc / 2).buffer(R * 0.63, 96))
            gshapes.append(ring)
        else:
            gshapes.append(glyph(ch, gc))
    gw = [g.bounds[2] - g.bounds[0] for g in gshapes]
    badge_r = 100
    total = sum(gw) + ggap * 3 + badge_r * 2 + 10
    x = -total / 2 + 95  # leaves room for the M's horns
    eye = None
    for ch, g, w, gc, r in zip("GROW", gshapes, gw, gcaps, grots):
        cx = x + w / 2
        S = place(g, cx, gbase, r, gc / 2)
        parts["grow"].append(Part(S, GOLD, 24, gbase - gc, gbase))
        if ch == "O":
            eye = (cx, gbase - gc / 2, gc * 0.53 * 0.63)
        x += w + ggap
    # the little "A", on a round badge tucked beside the W
    bx, by = x + badge_r + 4, gbase - badge_r * 0.95
    disc = Point(bx, by).buffer(badge_r, 96)
    parts["grow"].append(Part(disc, BADGE, 16, by - badge_r, by + badge_r, "badge"))
    a = place(glyph("A", badge_r * 1.12), bx, by + badge_r * 0.56, -8, badge_r * 0.56)
    parts["grow"].append(Part(a, GRAPE, 0, by - badge_r * 0.56, by + badge_r * 0.56, "badge_a"))
    return parts, eye


def draw_eye(svg, cx, cy, r):
    """A mutant eye in the O: slit pupil, toxic iris, half-closed lid, looking at the player."""
    disc = Point(cx, cy).buffer(r + 2, 96)
    svg.path(disc, svg.rad([(0, "#FFFFFF"), (0.7, "#F4F6FF"), (1, "#B9C4F5")], cx, cy - r * 0.15, r * 1.05))
    ic, ir = (cx + r * 0.03, cy + r * 0.10), r * 0.58
    iris = Point(*ic).buffer(ir, 96).intersection(disc)
    svg.path(iris, svg.rad([(0, "#FFF38A"), (0.35, "#C6FF4A"), (0.62, "#FF4FD8"), (1, "#7A16D6")],
                           ic[0], ic[1], ir))
    svg.body.append(f'<circle cx="{ic[0]:.1f}" cy="{ic[1]:.1f}" r="{ir:.1f}" fill="none" stroke="{NAVY}" '
                    f'stroke-width="7"/>')
    pupil = affinity.scale(Point(*ic).buffer(1, 64), ir * 0.2, ir * 0.66)
    svg.path(pupil, NAVY)
    svg.path(Point(ic[0] - ir * 0.36, ic[1] + ir * 0.05).buffer(ir * 0.2, 48), "#FFFFFF")
    svg.path(Point(ic[0] + ir * 0.3, ic[1] + ir * 0.42).buffer(ir * 0.09, 32), "#FFFFFF")
    # upper lid, slanted for a cheeky look, with a soft shadow on the eyeball
    a, b = (cx - r * 1.2, cy - r * 0.36), (cx + r * 1.2, cy - r * 0.74)
    half = Polygon([a, b, (b[0], cy - r * 2), (a[0], cy - r * 2)])
    lid = disc.intersection(half)
    svg.path(clean(disc.intersection(affinity.translate(lid, 0, r * 0.16)).difference(lid)), NAVY, 0.22)
    svg.path(lid, svg.lin(["#FFE873", "#FFB528"], cy - r, cy - r * 0.1))
    chord = LineString([a, b]).intersection(disc)
    if not chord.is_empty:
        svg.line(list(chord.coords), NAVY, 9)
    svg.body.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r + 1:.1f}" fill="none" stroke="{NAVY}" '
                    f'stroke-width="9"/>')


def bubbles(svg, part, rng, n):
    S, h = part.shape, part.bot - part.top
    inner = S.buffer(-0.09 * h)
    placed = 0
    for _ in range(200):
        if placed >= n or inner.is_empty:
            break
        x0, y0, x1, y1 = inner.bounds
        x, y = rng.uniform(x0, x1), rng.uniform(part.top + 0.45 * h, part.bot)
        r = rng.uniform(0.035, 0.06) * h
        c = Point(x, y).buffer(r, 32)
        if inner.contains(c):
            svg.path(c, "#E9FF9A", 0.55)
            svg.path(Point(x - r * 0.35, y - r * 0.35).buffer(r * 0.3, 16), "#FFFFFF", 0.9)
            placed += 1


def splat(silhouette, rng):
    """A goo-splat plate around the whole wordmark."""
    p0 = silhouette.buffer(100, join_style=ROUND).buffer(-42, join_style=ROUND)  # one piece, gaps bridged
    blobs = [p0]
    for poly in polys(p0):
        ring, d = poly.exterior, 0.0
        while d < ring.length:
            pt = ring.interpolate(d)
            blobs.append(Point(pt.x, pt.y).buffer(rng.uniform(34, 70), 48))
            d += rng.uniform(95, 150)
    p = unary_union(blobs)
    p = p.buffer(26, join_style=ROUND).buffer(-26, join_style=ROUND)
    p = Polygon(max(polys(p), key=lambda q: q.area).exterior)
    x0, y0, x1, y1 = p.bounds
    drips_ = []
    for fx, ln in ((0.18, 80), (0.31, 45), (0.57, 110), (0.72, 60), (0.86, 90)):
        x = x0 + fx * (x1 - x0)
        y = bottom_at(p, x)
        if y is not None:
            drips_.append(drip(x, y - 8, 46, ln))
    p = with_drips(p, drips_, 22)
    drops = []
    for _ in range(9):
        pt = p.exterior.interpolate(rng.uniform(0, p.exterior.length))
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        vx, vy = pt.x - cx, pt.y - cy
        ln = math.hypot(vx, vy) or 1
        off = rng.uniform(45, 85)
        drops.append(Point(pt.x + vx / ln * off, pt.y + vy / ln * off * 0.7).buffer(rng.uniform(10, 22), 32))
    drops = [q for q in drops if not q.buffer(16).intersects(p)]
    return p, drops


def compose(with_plate, rng_seed=7):
    rng = random.Random(rng_seed)
    parts, eye = build(rng)
    svg = SVG()
    OW = 17

    mut, grow = parts["mutant"], parts["grow"]
    out_m = unary_union([outline(p.shape, p.depth, OW) for p in mut])
    out_g = unary_union([outline(p.shape, p.depth, OW) for p in grow if p.kind != "badge_a"])
    sil = unary_union([out_m, out_g])

    stars = [(sil.bounds[0] + 40, mut[0].top - 120, 58), (sil.bounds[2] - 120, grow[-1].top - 70, 50),
             (sil.bounds[2] - 30, mut[-1].top + 110, 34), (grow[0].shape.bounds[0] - 70, grow[0].top + 30, 30)]
    star_shapes = [sparkle(*s) for s in stars]
    if with_plate:
        plate, drops = splat(sil, rng)
        everything = unary_union([plate.buffer(16), *[d.buffer(12) for d in drops]])
        svg.path(affinity.translate(everything, 0, 26), NAVY, 0.35, f'filter="{svg.blur(10)}"')
        po = outline(plate, 22, 16)
        svg.path(po, NAVY)
        for dq in drops:
            svg.path(outline(dq, 8, 10), NAVY)
        pt, pb = plate.bounds[1], plate.bounds[3]
        piece(svg, plate, PLATE, 22, pt, pb, gloss=False)
        for dq in drops:
            piece(svg, dq, PLATE, 8, dq.bounds[1], dq.bounds[3], gloss=False)
        # a few lighter goo spots on the plate
        for _ in range(40):
            x = rng.uniform(plate.bounds[0], plate.bounds[2])
            y = rng.uniform(pt, pb)
            r = rng.uniform(10, 26)
            c = Point(x, y).buffer(r, 32)
            if plate.buffer(-20).contains(c) and not c.intersects(sil):
                svg.path(c, "#8F5BFF", 0.55)
                svg.path(Point(x - r * 0.3, y - r * 0.3).buffer(r * 0.28, 16), "#D9C6FF", 0.8)
        # a soft inner glow so the letters lift off the plate
        svg.path(sil.buffer(30), "#B98CFF", 0.25, f'filter="{svg.blur(22)}"')
    else:
        svg.path(affinity.translate(sil, 0, 22), NAVY, 0.35, f'filter="{svg.blur(9)}"')

    # MUTANT
    svg.path(out_m, NAVY)
    for p in mut:
        piece(svg, p.shape, p.pal, p.depth, p.top, p.bot)
        for r in p.extras:
            svg.line(r, p.pal["edge"], 7, 0.85)
    for p in mut:
        if p.kind == "letter":
            bubbles(svg, p, rng, 2)

    # GROW (in front), casting a soft shadow down onto MUTANT
    svg.path(affinity.translate(out_g, 0, 18).intersection(out_m), NAVY, 0.45, f'filter="{svg.blur(7)}"')
    svg.path(out_g, NAVY)
    for p in grow:
        if p.kind == "badge_a":
            svg.path(p.shape.buffer(9, join_style=ROUND), NAVY)
            piece(svg, p.shape, p.pal, 0, p.top, p.bot, gloss=False)
            continue
        piece(svg, p.shape, p.pal, p.depth, p.top, p.bot, gloss=p.kind != "badge")
    draw_eye(svg, *eye)

    # sparkles
    for s in star_shapes:
        svg.path(s.buffer(8, join_style=ROUND), NAVY)
        svg.path(s, "#FFFFFF")
        svg.path(s.buffer(-0.2 * (s.bounds[2] - s.bounds[0]) / 2), "#FFF6B0", 0.8)

    allb = sil if not with_plate else unary_union([plate.buffer(16), sil])
    x0, y0, x1, y1 = allb.bounds
    m = 50
    return svg, (x0 - m, y0 - m, x1 - x0 + 2 * m, y1 - y0 + 2 * m + 40)


RENDER_JS = r"""
const { chromium } = require('playwright');
const [html, png, w, h] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 1 });
  await p.goto('file://' + html);
  await p.screenshot({ path: png, omitBackground: true, clip: { x: 0, y: 0, width: +w, height: +h } });
  await b.close();
})();
"""


def rasterise(svg_text, w, h, png):
    with tempfile.TemporaryDirectory() as td:
        html = os.path.join(td, "logo.html")
        js = os.path.join(td, "render.js")
        with open(html, "w") as f:
            f.write('<!DOCTYPE html><html><body style="margin:0;background:transparent">' + svg_text + "</body></html>")
        with open(js, "w") as f:
            f.write(RENDER_JS)
        subprocess.run(["node", js, html, png, str(w), str(h)], check=True)


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, plate in (("Logo_2D", True), ("Logo_2D_NoPlate", False)):
        svg, (x0, y0, w, h) = compose(plate)
        text, out_h = svg.doc(x0, y0, w, h, 2400)
        if plate:
            with open(os.path.join(OUT, name + ".svg"), "w") as f:
                f.write(text)
        png = os.path.join(OUT, name + ".png")
        rasterise(text, 2400, out_h, png)
        im = Image.open(png)
        im.resize((1200, round(1200 * im.height / im.width)), Image.LANCZOS).save(
            os.path.join(OUT, name + "_1200.png"))
        square(im, 1024).save(os.path.join(OUT, name + "_Square_1024.png"))
        print("wrote", png, im.size, "and a 1024x1024 square copy")


def square(im, size, margin=0.04):
    """The logo centred on a transparent square, for Roblox uploads (they fit images into 1024x1024)."""
    im = im.convert("RGBA")
    im = im.crop(im.getchannel("A").getbbox())
    inner = size * (1 - 2 * margin)
    s = inner / max(im.size)
    logo = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.alpha_composite(logo, ((size - logo.width) // 2, (size - logo.height) // 2))
    return out


if __name__ == "__main__":
    main()
