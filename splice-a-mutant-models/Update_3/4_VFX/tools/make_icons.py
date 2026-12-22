"""Update 3 icons as SVG, rendered to 512 px transparent PNGs by render_icons.js (Playwright).

    python3 make_icons.py && node render_icons.js

Writes ../icons/abilities/Icon_<Essence>_<n>.png (20), ../icons/essences/Icon_Essence_<Essence>.png (4),
../icons/mastery/Icon_Mastery_<15|30|45|60>.png (4), ../icons/attacks/Icon_Attack_<Type>.png (12).
All shapes are drawn here (original). Glyphs are white with a dark outline so they read at 64 px on phones.
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))

ESS = {  # main, light, dark, bg-mid
    "Fire": ("#FF7A1A", "#FFD23F", "#3A1004", "#8A2A08"),
    "Lightning": ("#FFE83D", "#7FDBFF", "#12163A", "#2A3A8A"),
    "Water": ("#3DA9FF", "#BDF4FF", "#061C40", "#0F4C9A"),
    "Acid": ("#86FF3D", "#3FA81E", "#08260E", "#1E6A1A"),
}
OUTLINE = "#14121C"
SW = 11  # glyph outline width


def f(v):
    return ("%.1f" % v).rstrip("0").rstrip(".")


def pts_path(pts, close=True):
    s = "M " + " L ".join("%s %s" % (f(x), f(y)) for x, y in pts)
    return s + (" Z" if close else "")


def bez(p0, p1, p2, p3, n=24):
    out = []
    for i in range(n + 1):
        t = i / n
        a = (1 - t) ** 3
        b = 3 * (1 - t) ** 2 * t
        c = 3 * (1 - t) * t ** 2
        d = t ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def ribbon(points, w0, w1, round_end=True):
    """Tapered ribbon along points: width w0 at the start, w1 at the end -> closed path."""
    L, R = [], []
    n = len(points)
    for i, (x, y) in enumerate(points):
        a = points[max(0, i - 1)]
        b = points[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        w = (w0 + (w1 - w0) * i / (n - 1)) / 2
        L.append((x + nx * w, y + ny * w))
        R.append((x - nx * w, y - ny * w))
    return pts_path(L + R[::-1])


def glyph(d, fill="url(#gw)", extra=""):
    return '<path d="%s" fill="%s" stroke="%s" stroke-width="%d" stroke-linejoin="round" paint-order="stroke" %s/>' % (
        d, fill, OUTLINE, SW, extra)


def circ(cx, cy, r, fill="url(#gw)", sw=SW):
    return '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="%d" paint-order="stroke"/>' % (
        f(cx), f(cy), f(r), fill, OUTLINE, sw)


def flame_d(x, y, w, h):
    """Flame with a side lick, box (x, y, w, h)."""
    def P(u, v):
        return f(x + u / 200 * w), f(y + v / 260 * h)
    return ("M %s %s C %s %s, %s %s, %s %s C %s %s, %s %s, %s %s C %s %s, %s %s, %s %s C %s %s, %s %s, %s %s "
            "C %s %s, %s %s, %s %s C %s %s, %s %s, %s %s Z") % (
        *P(100, 0), *P(132, 52), *P(192, 92), *P(190, 160), *P(190, 222), *P(150, 260), *P(100, 260),
        *P(50, 260), *P(10, 222), *P(10, 160), *P(10, 118), *P(36, 92), *P(52, 66), *P(58, 98), *P(68, 112),
        *P(84, 118), *P(78, 80), *P(80, 40), *P(100, 0))


def flame_core_d(x, y, w, h):
    def P(u, v):
        return f(x + u / 200 * w), f(y + v / 260 * h)
    return "M %s %s C %s %s, %s %s, %s %s C %s %s, %s %s, %s %s C %s %s, %s %s, %s %s C %s %s, %s %s, %s %s Z" % (
        *P(100, 128), *P(120, 160), *P(142, 178), *P(140, 208), *P(138, 236), *P(120, 248), *P(100, 248),
        *P(78, 248), *P(60, 234), *P(62, 206), *P(64, 180), *P(86, 160), *P(100, 128))


def flame(x, y, w, h, core):
    return glyph(flame_d(x, y, w, h)) + '<path d="%s" fill="%s"/>' % (flame_core_d(x, y, w, h), core)


def fireball(cx, cy, r, tx, ty, core, licks=True):
    dx, dy = tx - cx, ty - cy
    ln = math.hypot(dx, dy)
    ux, uy = dx / ln, dy / ln
    px, py = -uy, ux
    a = (cx + px * r * 0.98, cy + py * r * 0.98)
    b = (cx - px * r * 0.98, cy - py * r * 0.98)
    m1 = (cx + ux * ln * 0.45 + px * r * 0.75, cy + uy * ln * 0.45 + py * r * 0.75)
    m2 = (cx + ux * ln * 0.45 - px * r * 0.75, cy + uy * ln * 0.45 - py * r * 0.75)
    d = "M %s %s Q %s %s, %s %s Q %s %s, %s %s Z" % (f(a[0]), f(a[1]), f(m1[0]), f(m1[1]), f(tx), f(ty),
                                                    f(m2[0]), f(m2[1]), f(b[0]), f(b[1]))
    s = glyph(d)
    if licks:
        for k in (-1, 1):
            q0 = (cx + px * r * 0.55 * k + ux * r * 0.7, cy + py * r * 0.55 * k + uy * r * 0.7)
            q1 = (cx + ux * ln * 0.72 + px * r * 0.62 * k, cy + uy * ln * 0.72 + py * r * 0.62 * k)
            s += glyph(ribbon(bez(q0, (q0[0] + ux * r * 0.4, q0[1] + uy * r * 0.4),
                                  (q1[0] - ux * r * 0.3, q1[1] - uy * r * 0.3), q1, 10), r * 0.42, 2))
    s += circ(cx, cy, r)
    s += '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (f(cx + ux * r * 0.1), f(cy + uy * r * 0.1), f(r * 0.55), core)
    s += '<circle cx="%s" cy="%s" r="%s" fill="#FFFFFF" opacity="0.9"/>' % (
        f(cx - ux * r * 0.35 - px * r * 0.25), f(cy - uy * r * 0.35 - py * r * 0.25), f(r * 0.16))
    return s


BOLT = [(300, 40), (150, 284), (238, 284), (196, 472), (372, 206), (278, 206), (334, 40)]


def bolt(sx=1.0, sy=1.0, ox=0.0, oy=0.0, rot=0.0, cx=256, cy=256, pts=BOLT, fill="url(#gw)"):
    out = []
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for x, y in pts:
        x, y = (x - 256) * sx, (y - 256) * sy
        x, y = x * c - y * s, x * s + y * c
        out.append((x + cx + ox, y + cy + oy))
    return glyph(pts_path(out), fill=fill)


def droplet_d(cx, cy, s, rot=0.0):
    base = [(256, 60), (300, 140, 360, 200, 360, 280), (360, 350, 312, 400, 256, 400), (200, 400, 152, 350, 152, 280),
            (152, 200, 212, 140, 256, 60)]
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))

    def T(x, y):
        x, y = (x - 256) * s, (y - 260) * s
        return f(x * c - y * sn + cx), f(x * sn + y * c + cy)
    d = "M %s %s" % T(*base[0])
    for seg in base[1:]:
        d += " C %s %s, %s %s, %s %s" % (*T(seg[0], seg[1]), *T(seg[2], seg[3]), *T(seg[4], seg[5]))
    return d + " Z"


def cloud_d(x, y, s):
    pts = [(120, 220), (70, 220, 70, 150, 120, 145), (125, 95, 190, 80, 215, 115), (240, 60, 330, 60, 345, 120),
           (400, 110, 430, 170, 400, 205), (395, 215, 385, 220, 370, 220)]

    def T(px, py):
        return f(x + (px - 256) * s), f(y + (py - 150) * s)
    d = "M %s %s" % T(*pts[0])
    for seg in pts[1:]:
        d += " C %s %s, %s %s, %s %s" % (*T(seg[0], seg[1]), *T(seg[2], seg[3]), *T(seg[4], seg[5]))
    return d + " Z"


def sparks(points, col, r=14):
    s = ""
    for x, y in points:
        s += '<path d="M %s %s L %s %s L %s %s L %s %s Z" fill="%s" stroke="%s" stroke-width="5" paint-order="stroke"/>' % (
            f(x), f(y - r * 1.6), f(x + r * 0.55), f(y), f(x), f(y + r * 1.6), f(x - r * 0.55), f(y), col, OUTLINE)
        s += '<path d="M %s %s L %s %s L %s %s L %s %s Z" fill="%s"/>' % (
            f(x - r * 1.6), f(y), f(x), f(y + r * 0.55), f(x + r * 1.6), f(y), f(x), f(y - r * 0.55), col)
    return s


def zig(p0, p1, n=6, amp=22, seed=1):
    import random
    rng = random.Random(seed)
    pts = [p0]
    for i in range(1, n):
        t = i / n
        x = p0[0] + (p1[0] - p0[0]) * t
        y = p0[1] + (p1[1] - p0[1]) * t
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        ln = math.hypot(dx, dy)
        nx, ny = -dy / ln, dx / ln
        a = amp * (1 if i % 2 else -1) * rng.uniform(0.6, 1.2)
        pts.append((x + nx * a, y + ny * a))
    pts.append(p1)
    return pts


def stroke_line(pts, w, col="#F4F7FF"):
    d = pts_path(pts, close=False)
    return ('<path d="%s" fill="none" stroke="%s" stroke-width="%d" stroke-linejoin="round" stroke-linecap="round"/>'
            '<path d="%s" fill="none" stroke="%s" stroke-width="%d" stroke-linejoin="round" stroke-linecap="round"/>') % (
        d, OUTLINE, w + SW * 2, d, col, w)


# ------------------------------------------------------------------ the 20 ability glyphs
def g_fire(n, C):
    main, light = C[0], C[1]
    if n == 1:  # Blaze Shot
        return fireball(300, 205, 92, 78, 410, light) + sparks([(410, 96), (120, 170)], light, 12)
    if n == 2:  # Flame Dash
        s = ""
        for k, y in enumerate((178, 256, 334)):
            s += glyph(ribbon(bez((205, y), (160, y - 8), (110, y + 10), (54, y - 6), 12), 46, 4))
        for ox in (0, 112):
            s += glyph(pts_path([(130 + ox, 118), (270 + ox, 256), (130 + ox, 394), (196 + ox, 394), (336 + ox, 256),
                                 (196 + ox, 118)]))
        s += '<path d="%s" fill="%s"/>' % (pts_path([(170, 150), (276, 256), (170, 362), (192, 362), (298, 256),
                                                       (192, 150)]), light)
        return s
    if n == 3:  # Fire Pillar
        s = '<ellipse cx="256" cy="412" rx="170" ry="40" fill="%s" stroke="%s" stroke-width="%d" paint-order="stroke"/>' % (
            main, OUTLINE, SW)
        s += flame(92, 300, 84, 116, light) + flame(336, 300, 84, 116, light)
        s += flame(160, 52, 192, 372, light)
        return s
    if n == 4:  # Blaze Barrage
        return (fireball(372, 142, 50, 120, 160, light) + fireball(322, 262, 56, 50, 282, light) +
                fireball(372, 382, 50, 120, 396, light))
    if n == 5:  # Inferno Meteor
        s = '<path d="M 40 430 L 472 430" stroke="%s" stroke-width="24" stroke-linecap="round"/>' % OUTLINE
        s += '<path d="M 40 430 L 472 430" stroke="%s" stroke-width="10" stroke-linecap="round"/>' % main
        s += fireball(304, 270, 112, 70, 60, light)
        for p in ([(250, 220), (290, 260), (275, 310)], [(320, 200), (350, 245)], [(330, 300), (368, 318)]):
            s += '<path d="%s" fill="none" stroke="%s" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>' % (
                pts_path(p, close=False), C[3])
        s += flame(400, 352, 58, 80, light) + flame(108, 360, 48, 70, light)
        return s


def g_lightning(n, C):
    main, light = C[0], C[1]
    if n == 1:  # Spark Bolt
        return bolt(0.95, 0.95) + sparks([(118, 132), (402, 340), (398, 116)], main, 16)
    if n == 2:  # Thunder Step
        arrow = [(60, 300), (238, 236), (226, 196), (456, 262), (270, 320), (284, 356)]
        s = ""
        for k, op in ((2, 0.35), (1, 0.6)):
            sh = [(x - 70 * k, y) for x, y in arrow]
            s += '<path d="%s" fill="%s" opacity="%s"/>' % (pts_path(sh), light, op)
        s += glyph(pts_path(arrow))
        return s + sparks([(430, 150), (380, 400)], main, 13)
    if n == 3:  # Chain Lightning
        nodes = [(108, 392), (210, 168), (326, 330), (418, 136)]
        s = ""
        for k in range(3):
            s += stroke_line(zig(nodes[k], nodes[k + 1], n=5, amp=24, seed=k + 3), 16)
        for k, (x, y) in enumerate(nodes):
            r = 44 - k * 5
            s += circ(x, y, r) + '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (f(x), f(y), f(r * 0.5), main)
        return s
    if n == 4:  # Storm Strike
        s = ""
        for x in (150, 256, 362):
            s += bolt(0.36, 0.5, cx=x, cy=340)
        s += glyph(cloud_d(256, 150, 1.12))
        s += '<path d="%s" fill="%s" opacity="0.55"/>' % (cloud_d(262, 166, 0.82), C[3])
        return s
    if n == 5:  # Storm Form
        s = '<circle cx="256" cy="268" r="182" fill="none" stroke="%s" stroke-width="12" stroke-dasharray="34 22"/>' % main
        for k in range(6):
            a = math.radians(-90 + k * 60 + 30)
            s += bolt(0.2, 0.26, cx=256 + 196 * math.cos(a), cy=268 + 196 * math.sin(a), rot=math.degrees(a) + 90)
        s += glyph("M 160 430 C 160 320, 196 250, 256 244 C 316 250, 352 320, 352 430 Z")
        s += circ(256, 168, 58)
        s += '<path d="M 226 162 L 250 172 L 226 178 Z M 286 162 L 262 172 L 286 178 Z" fill="%s" stroke="%s" stroke-width="4"/>' % (
            main, OUTLINE)
        s += bolt(0.28, 0.32, cx=256, cy=350, fill=main)
        return s


def g_water(n, C):
    main, light = C[0], C[1]
    if n == 1:  # Water Whip
        pts = bez((90, 430), (60, 250), (330, 380), (300, 220), 20) + bez((300, 220), (280, 110), (380, 70), (430, 110), 14)[1:]
        s = glyph(ribbon(pts, 58, 14))
        s += glyph(droplet_d(440, 150, 0.18, 30)) + glyph(droplet_d(388, 60, 0.13, -20))
        s += circ(90, 432, 30, fill=main)
        return s
    if n == 2:  # Tidal Push
        d = ("M 40 420 C 120 420, 150 330, 196 262 C 250 170, 344 128, 404 168 C 448 198, 434 262, 382 262 "
             "C 350 262, 338 228, 360 212 C 318 206, 300 262, 302 306 C 304 360, 352 396, 470 404 L 470 440 L 40 440 Z")
        s = glyph(d)
        s += '<path d="M 230 300 C 250 240, 300 200, 350 196" fill="none" stroke="%s" stroke-width="14" stroke-linecap="round"/>' % main
        for y, x0 in ((120, 50), (190, 34)):
            s += stroke_line([(x0, y), (x0 + 110, y)], 14)
        return s
    if n == 3:  # Ice Spikes
        s = '<path d="M 36 414 L 476 414" stroke="%s" stroke-width="26" stroke-linecap="round"/>' % OUTLINE
        s += '<path d="M 36 414 L 476 414" stroke="%s" stroke-width="12" stroke-linecap="round"/>' % main
        for x, h, w in ((118, 150, 44), (240, 236, 56), (378, 320, 66)):
            P = [(x - w, 414), (x - w * 0.9, 414 - h * 0.72), (x, 414 - h), (x + w * 0.9, 414 - h * 0.72), (x + w, 414)]
            s += glyph(pts_path(P))
            s += '<path d="%s" fill="%s" opacity="0.85"/>' % (pts_path([(x, 414 - h), (x + w * 0.9, 414 - h * 0.72),
                                                                         (x + w, 414), (x + 4, 414)]), light)
        return s
    if n == 4:  # Water Orbs
        s = ('<ellipse cx="256" cy="270" rx="196" ry="78" transform="rotate(-16 256 270)" fill="none" stroke="%s" '
             'stroke-width="24"/><ellipse cx="256" cy="270" rx="196" ry="78" transform="rotate(-16 256 270)" '
             'fill="none" stroke="%s" stroke-width="10"/>') % (OUTLINE, main)
        s += '<circle cx="256" cy="270" r="40" fill="%s" opacity="0.6"/>' % light
        for k, (x, y, r) in enumerate(((84, 330, 50), (300, 170, 56), (418, 230, 46))):
            s += circ(x, y, r) + '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (f(x + 6), f(y + 8), f(r * 0.55), main)
            s += '<circle cx="%s" cy="%s" r="%s" fill="#FFFFFF"/>' % (f(x - r * 0.35), f(y - r * 0.35), f(r * 0.18))
        return s
    if n == 5:  # Tsunami
        d = ("M 40 450 C 50 300, 140 136, 296 104 C 410 82, 476 168, 446 240 C 426 290, 354 292, 342 242 "
             "C 336 210, 360 190, 388 200 C 372 158, 302 156, 262 198 C 200 262, 190 366, 256 450 Z")
        s = glyph(d)
        s += '<path d="M 110 380 C 120 280, 180 200, 260 170" fill="none" stroke="%s" stroke-width="16" stroke-linecap="round"/>' % main
        for x, y, r in ((360, 300, 14), (400, 330, 10), (440, 290, 12), (300, 340, 9)):
            s += circ(x, y, r, sw=6)
        return s


def g_acid(n, C):
    main, dark = C[0], C[1]
    if n == 1:  # Acid Spit
        s = glyph("M 250 410 C 210 380, 270 360, 300 372 C 340 350, 420 360, 440 392 C 470 400, 460 440, 420 438 "
                  "C 380 452, 300 452, 262 440 C 230 440, 226 420, 250 410 Z")
        s += glyph(droplet_d(196, 200, 0.62, -42))
        s += '<path d="%s" fill="%s" opacity="0.9"/>' % (droplet_d(206, 214, 0.34, -42), main)
        s += glyph(droplet_d(96, 96, 0.16, -42)) + glyph(droplet_d(70, 148, 0.11, -42))
        for x, y, r in ((330, 398, 12), (392, 408, 9)):
            s += '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="6"/>' % (f(x), f(y), f(r), dark)
        return s
    if n == 2:  # Corrosion Cloud
        s = glyph(cloud_d(240, 170, 1.08))
        s += '<path d="%s" fill="%s" opacity="0.6"/>' % (cloud_d(246, 184, 0.78), main)
        for x in (150, 230):
            s += glyph(droplet_d(x, 330, 0.17))
        s += glyph("M 360 270 L 446 296 C 446 370, 420 420, 360 452 C 300 420, 274 370, 274 296 Z")
        s += '<path d="M 362 272 L 340 330 L 372 352 L 350 452" fill="none" stroke="%s" stroke-width="12" stroke-linejoin="round"/>' % OUTLINE
        return s
    if n == 3:  # Toxic Geyser
        s = glyph("M 60 440 C 120 410, 180 408, 210 420 L 302 420 C 332 408, 392 410, 452 440 Z")
        s += glyph("M 214 424 C 224 330, 196 230, 150 170 C 190 150, 220 120, 256 80 C 292 120, 322 150, 362 170 "
                   "C 316 230, 288 330, 298 424 Z")
        s += '<path d="M 256 410 C 262 320, 248 220, 236 160" fill="none" stroke="%s" stroke-width="16" stroke-linecap="round"/>' % main
        for x, y, sc in ((112, 112, 0.14), (400, 120, 0.16), (420, 230, 0.11), (92, 240, 0.12)):
            s += glyph(droplet_d(x, y, sc))
        return s
    if n == 4:  # Melt Beam
        s = glyph("M 110 196 L 470 210 L 470 268 L 110 282 Z")
        s += '<path d="M 120 226 L 470 232 L 470 246 L 120 252 Z" fill="%s"/>' % main
        s += circ(102, 239, 66) + '<circle cx="102" cy="239" r="34" fill="%s"/>' % main
        for x, sc in ((210, 0.15), (300, 0.19), (390, 0.13)):
            s += glyph("M %s 270 L %s 270 L %s 300 Z" % (x - 22, x + 22, x))
            s += glyph(droplet_d(x, 340 + sc * 120, sc))
        return s
    if n == 5:  # Acid Apocalypse
        s = glyph(cloud_d(256, 140, 1.2), fill=C[3])
        s += '<path d="%s" fill="#FFFFFF" opacity="0.25"/>' % cloud_d(240, 120, 0.7)
        for k, (x, y) in enumerate(((120, 300), (196, 360), (276, 300), (352, 362), (420, 296), (160, 432),
                                    (320, 438))):
            s += glyph(droplet_d(x, y, 0.15, 18))
        return s


GLYPHS = {"Fire": g_fire, "Lightning": g_lightning, "Water": g_water, "Acid": g_acid}
NAMES = {
    "Fire": ["Blaze Shot", "Flame Dash", "Fire Pillar", "Blaze Barrage", "Inferno Meteor"],
    "Lightning": ["Spark Bolt", "Thunder Step", "Chain Lightning", "Storm Strike", "Storm Form"],
    "Water": ["Water Whip", "Tidal Push", "Ice Spikes", "Water Orbs", "Tsunami"],
    "Acid": ["Acid Spit", "Corrosion Cloud", "Toxic Geyser", "Melt Beam", "Acid Apocalypse"],
}


def defs(C, id_suffix=""):
    main, light, dark, mid = C
    return ("<defs>"
            '<linearGradient id="gw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/>'
            '<stop offset="1" stop-color="%s"/></linearGradient>'
            '<radialGradient id="bg" cx="0.35" cy="0.28" r="0.95"><stop offset="0" stop-color="%s"/>'
            '<stop offset="0.55" stop-color="%s"/><stop offset="1" stop-color="%s"/></radialGradient>'
            '<filter id="glow" x="-30%%" y="-30%%" width="160%%" height="160%%"><feGaussianBlur stdDeviation="14"/></filter>'
            '<clipPath id="clip"><rect x="30" y="30" width="452" height="452" rx="98"/></clipPath>'
            '<clipPath id="clipc"><circle cx="256" cy="256" r="222"/></clipPath>'
            "</defs>") % (mix(light, "#FFFFFF", 0.55), main, mid, dark)


def mix(a, b, t):
    a = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(int(round(x + (y - x) * t)) for x, y in zip(a, b))


def frame_square(C):
    main, light, dark, mid = C
    return ('<rect x="22" y="22" width="468" height="468" rx="104" fill="%s"/>'
            '<rect x="22" y="22" width="468" height="468" rx="104" fill="url(#bg)" opacity="0.92"/>'
            '<path d="M 40 150 C 140 70, 330 46, 472 110 L 472 60 C 472 40, 460 30, 440 30 L 72 30 C 50 30, 40 40, 40 62 Z" '
            'fill="#FFFFFF" opacity="0.08"/>'
            '<rect x="22" y="22" width="468" height="468" rx="104" fill="none" stroke="%s" stroke-width="16"/>'
            '<rect x="34" y="34" width="444" height="444" rx="94" fill="none" stroke="%s" stroke-width="5" opacity="0.8"/>'
            ) % (dark, OUTLINE, light)


def frame_circle(main, light, dark, mid, ring="#FFC93D"):
    return ('<circle cx="256" cy="256" r="232" fill="%s"/>'
            '<circle cx="256" cy="256" r="232" fill="url(#bg)" opacity="0.92"/>'
            '<circle cx="256" cy="256" r="232" fill="none" stroke="%s" stroke-width="16"/>'
            '<circle cx="256" cy="256" r="218" fill="none" stroke="%s" stroke-width="8"/>') % (dark, OUTLINE, ring)


def glow_layer(inner, col):
    return '<g filter="url(#glow)" opacity="0.75"><g fill="%s" stroke="%s" stroke-width="30">%s</g></g>' % (
        col, col, inner.replace('fill="url(#gw)"', 'fill="%s"' % col))


def svg(body, ident):
    for k in ("gw", "bg", "glow", "mg", "clipc", "clip"):
        body = body.replace('id="%s"' % k, 'id="%s_%s"' % (k, ident)).replace("url(#%s)" % k, "url(#%s_%s)" % (k, ident))
    return '<svg id="%s" xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">%s</svg>' % (
        ident, body)


# ------------------------------------------------------------------ essences and mastery
def essence_icon(e):
    C = ESS[e]
    main, light, dark, mid = C
    if e == "Fire":
        g = flame(146, 92, 220, 300, light)
    elif e == "Lightning":
        g = bolt(0.84, 0.84)
    elif e == "Water":
        g = glyph(droplet_d(256, 250, 0.92))
        for yy in (288, 330):
            g += ('<path d="M 186 %d C 206 %d, 226 %d, 246 %d S 286 %d, 306 %d S 336 %d, 346 %d" fill="none" stroke="%s" '
                  'stroke-width="14" stroke-linecap="round"/>') % (yy, yy - 18, yy - 18, yy, yy + 18, yy, yy - 18, yy - 6, main)
        g += '<ellipse cx="216" cy="210" rx="22" ry="36" fill="#FFFFFF" opacity="0.9" transform="rotate(25 216 210)"/>'
    else:
        g = glyph(droplet_d(256, 250, 0.92))
        for x, y, r in ((230, 300, 26), (290, 250, 18), (250, 220, 12), (300, 320, 14)):
            g += '<circle cx="%d" cy="%d" r="%d" fill="%s" stroke="%s" stroke-width="5"/>' % (x, y, r, main, OUTLINE)
    body = defs(C) + frame_circle(*C) + glow_layer(g, main) + g
    return svg(body, "Icon_Essence_%s" % e)


TIERS = {15: ("X", "#C98A4E", "#7A4A1E", "#F2C79A"), 30: ("C", "#C9D3DE", "#6E7A88", "#FFFFFF"),
         45: ("V", "#FFC93D", "#A86A00", "#FFF1B0"), 60: ("F", "#FF4FD8", "#3A1A7A", "#7FDBFF")}


def mastery_icon(m):
    key, c1, c2, c3 = TIERS[m]
    grad = ('<linearGradient id="mg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="%s"/>'
            '<stop offset="0.5" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>') % (c3, c1, c2)
    if m == 60:
        grad = ('<linearGradient id="mg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7FDBFF"/>'
                '<stop offset="0.35" stop-color="#B04DFF"/><stop offset="0.7" stop-color="#FF4FD8"/>'
                '<stop offset="1" stop-color="#FFC93D"/></linearGradient>')
    hexp = []
    for k in range(6):
        a = math.radians(-90 + k * 60)
        hexp.append((256 + 208 * math.cos(a), 236 + 208 * math.sin(a)))
    body = "<defs>%s</defs>" % grad
    body += glyph(pts_path(hexp), fill="url(#mg)")
    inner = [(256 + (x - 256) * 0.8, 236 + (y - 236) * 0.8) for x, y in hexp]
    body += '<path d="%s" fill="%s" opacity="0.9"/>' % (pts_path(inner), "#1A1626")
    body += ('<text x="256" y="300" text-anchor="middle" font-family="Titan One" font-size="190" fill="url(#mg)" '
             'stroke="%s" stroke-width="12" paint-order="stroke">%s</text>') % (OUTLINE, key)
    # ribbon with the mastery number
    body += glyph("M 96 372 L 416 372 L 440 420 L 416 468 L 96 468 L 72 420 Z", fill="url(#mg)")
    body += ('<text x="256" y="446" text-anchor="middle" font-family="Titan One" font-size="70" fill="#FFFFFF" '
             'stroke="%s" stroke-width="10" paint-order="stroke">%d</text>') % (OUTLINE, m)
    return svg(body, "Icon_Mastery_%d" % m)


# ------------------------------------------------------------------ the 12 mutant attack types
ATK = {
    "Sword": "#C8D3E6", "Tongue": "#FF7B93", "Web": "#E8E8F0", "ClawBite": "#FF5B5B", "Strike": "#86FF3D",
    "Pincer": "#FF8B6A", "Dive": "#8FE3FF", "Ram": "#FFB020", "Electric": "#FFE83D", "Slam": "#E0A86A",
    "Spikes": "#E9E2CF", "Default": "#A9B3C1",
}


def g_attack(t, col):
    if t == "Sword":
        s = '<path d="M 96 380 C 150 200, 290 100, 430 96" fill="none" stroke="%s" stroke-width="26" stroke-linecap="round" opacity="0.85"/>' % col
        blade = '<g transform="translate(256 262) rotate(45)">'
        blade += glyph("M 0 -214 L 30 -170 L 30 54 L -30 54 L -30 -170 Z")
        blade += '<path d="M 0 -196 L 8 -170 L 8 40 L -2 40 Z" fill="%s"/>' % col
        blade += glyph("M -84 54 L 84 54 C 92 54, 92 82, 84 82 L -84 82 C -92 82, -92 54, -84 54 Z")
        blade += glyph("M -15 82 L 15 82 L 15 160 L -15 160 Z") + circ(0, 178, 24)
        return s + blade + "</g>"
    if t == "Tongue":
        s = glyph("M 60 180 C 60 110, 220 110, 230 190 L 230 300 C 220 380, 60 380, 60 310 C 110 300, 150 280, 150 245 "
                  "C 150 210, 110 192, 60 180 Z")
        pts = bez((150, 246), (260, 246), (320, 300), (380, 260), 16) + bez((380, 260), (440, 220), (420, 150), (370, 160), 12)[1:]
        s += glyph(ribbon(pts, 46, 26))
        s += circ(372, 162, 36, fill=col)
        s += '<circle cx="110" cy="170" r="16" fill="%s"/>' % OUTLINE
        return s
    if t == "Web":
        s = ""
        cx, cy = 90, 90
        for k in range(5):
            a = math.radians(5 + k * 20)
            s += stroke_line([(cx, cy), (cx + 380 * math.cos(a), cy + 380 * math.sin(a))], 10)
        for rr in (110, 200, 290):
            pts = [(cx + rr * math.cos(math.radians(5 + k * 20)) * (0.96 if k % 2 else 1),
                    cy + rr * math.sin(math.radians(5 + k * 20)) * (0.96 if k % 2 else 1)) for k in range(5)]
            s += stroke_line(pts, 8)
        s += circ(392, 392, 52, fill=col)
        return s
    if t == "ClawBite":
        s = ""
        for k, off in enumerate((-90, 0, 90)):
            pts = bez((150 + off, 90), (200 + off, 190), (250 + off, 300), (330 + off, 430), 16)
            s += glyph(ribbon(pts, 8, 52))
        return s.replace('fill="url(#gw)"', 'fill="url(#gw)"', 1)
    if t == "Strike":
        s = glyph("M 70 330 C 70 230, 170 170, 270 176 C 350 182, 410 220, 440 262 L 300 270 L 440 300 "
                  "C 410 350, 340 372, 270 368 C 170 364, 70 410, 70 330 Z")
        s += glyph("M 330 262 L 350 262 L 340 318 Z") + glyph("M 384 264 L 402 264 L 393 312 Z")
        s += '<circle cx="250" cy="230" r="22" fill="%s" stroke="%s" stroke-width="6"/>' % (col, OUTLINE)
        s += '<path d="%s" fill="%s" stroke="%s" stroke-width="8" paint-order="stroke"/>' % (droplet_d(390, 410, 0.17), col, OUTLINE)
        return s
    if t == "Pincer":
        s = glyph("M 170 330 L 70 446 L 118 486 L 226 372 Z")
        s += glyph("M 236 236 C 266 140, 376 104, 446 150 C 414 156, 384 172, 364 204 C 342 238, 304 258, 272 272 Z")
        s += glyph("M 282 306 C 334 296, 398 272, 428 224 C 446 268, 414 328, 300 350 Z")
        s += '<ellipse cx="214" cy="306" rx="100" ry="82" transform="rotate(-32 214 306)" fill="url(#gw)" stroke="%s" stroke-width="%d" paint-order="stroke"/>' % (OUTLINE, SW)
        for x, y in ((330, 214), (372, 190)):
            s += '<path d="M %d %d l 14 18 l -24 2 Z" fill="%s"/>' % (x, y, OUTLINE)
        for x, y in ((340, 306), (382, 286)):
            s += '<path d="M %d %d l 12 -18 l 10 20 Z" fill="%s"/>' % (x, y, OUTLINE)
        s += '<path d="M 170 270 C 190 240, 230 230, 260 236" fill="none" stroke="%s" stroke-width="12" stroke-linecap="round"/>' % col
        return s
    if t == "Dive":
        s = ""
        for x, y in ((170, 60), (256, 40), (342, 60)):
            s += stroke_line([(x, y), (x, y + 70)], 12)
        s += glyph("M 256 400 L 108 170 L 196 196 L 256 118 L 316 196 L 404 170 Z")
        s += ('<ellipse cx="256" cy="446" rx="150" ry="28" fill="none" stroke="%s" stroke-width="22"/>'
              '<ellipse cx="256" cy="446" rx="150" ry="28" fill="none" stroke="%s" stroke-width="10"/>') % (OUTLINE, col)
        return s
    if t == "Ram":
        s = ""
        for y in (200, 270, 340):
            s += stroke_line([(40, y), (130, y)], 14)
        s += glyph("M 180 340 C 170 250, 220 190, 300 190 C 380 190, 420 250, 410 340 C 380 400, 220 400, 180 340 Z")
        s += glyph("M 220 210 C 150 170, 150 90, 220 70 C 200 110, 220 150, 270 190 Z")
        s += glyph("M 370 210 C 440 170, 450 90, 390 60 C 404 110, 380 150, 330 190 Z")
        s += '<circle cx="265" cy="290" r="18" fill="%s"/><circle cx="345" cy="290" r="18" fill="%s"/>' % (OUTLINE, OUTLINE)
        return s
    if t == "Electric":
        s = glyph("M 100 250 C 100 120, 412 120, 412 250 C 360 270, 152 270, 100 250 Z")
        s += '<path d="M 140 236 C 160 170, 250 150, 300 160" fill="none" stroke="%s" stroke-width="14" stroke-linecap="round"/>' % col
        for k, x in enumerate((160, 256, 352)):
            s += stroke_line(zig((x, 270), (x + (k - 1) * 20, 450), n=5, amp=18, seed=k + 9), 14, col)
        return s
    if t == "Slam":
        s = glyph("M 196 60 L 316 60 L 316 210 L 380 210 L 256 340 L 132 210 L 196 210 Z")
        s += '<path d="M 40 410 L 472 410" stroke="%s" stroke-width="24" stroke-linecap="round"/>' % OUTLINE
        s += '<path d="M 40 410 L 472 410" stroke="%s" stroke-width="10" stroke-linecap="round"/>' % col
        for pts in ([(256, 410), (220, 450), (236, 480)], [(256, 410), (300, 452), (290, 480)]):
            s += '<path d="%s" fill="none" stroke="%s" stroke-width="10" stroke-linejoin="round"/>' % (pts_path(pts, False), OUTLINE)
        for sx in (-1, 1):
            s += '<path d="M %d 370 C %d 320, %d 300, %d 280" fill="none" stroke="%s" stroke-width="14" stroke-linecap="round"/>' % (
                256 + sx * 130, 256 + sx * 170, 256 + sx * 190, 256 + sx * 200, col)
        return s
    if t == "Spikes":
        s = ""
        for k, (y, a) in enumerate(((150, -14), (256, 0), (362, 14))):
            g = '<g transform="rotate(%d 256 %d)">' % (a, y)
            g += glyph("M 140 %d L 450 %d L 140 %d Z" % (y - 22, y, y + 22))
            g += '<path d="M 300 %d L 450 %d L 300 %d Z" fill="%s"/>' % (y - 10, y, y + 10, OUTLINE)
            g += stroke_line([(40, y), (110, y)], 10) + "</g>"
            s += g
        return s
    if t == "Default":
        s = glyph("M 300 180 L 326 236 L 390 214 L 352 268 L 410 300 L 344 310 L 352 374 L 306 324 L 262 370 "
                  "L 270 306 L 210 290 L 268 262 Z", fill=col)
        s += circ(170, 270, 110)
        s += '<circle cx="206" cy="240" r="18" fill="%s"/>' % OUTLINE
        for y in (180, 270, 360):
            s += stroke_line([(28, y), (52, y)], 10)
        return s


def attack_icon(t):
    col = ATK[t]
    C = (col, mix(col, "#FFFFFF", 0.4), "#14121C", "#2C2838")
    g = g_attack(t, col)
    body = defs((col, col, "#14121C", "#2C2838")) + frame_circle(col, col, "#1C1A26", "#2C2838", ring=col)
    body = body.replace('stop-color="%s"/><stop offset="0.55"' % col, 'stop-color="#3A3550"/><stop offset="0.55"')
    body += '<g clip-path="url(#clipc)">' + g + "</g>"
    del C
    return svg(body, "Icon_Attack_%s" % t)


def ability_icon(e, n):
    C = ESS[e]
    g = GLYPHS[e](n, C)
    body = defs(C) + frame_square(C) + '<g clip-path="url(#clip)">' + glow_layer(g, C[0]) + g + "</g>"
    return svg(body, "Icon_%s_%d" % (e, n))


def build():
    items = []
    for e in ESS:
        for n in range(1, 6):
            items.append(("abilities", ability_icon(e, n)))
    for e in ESS:
        items.append(("essences", essence_icon(e)))
    for m in TIERS:
        items.append(("mastery", mastery_icon(m)))
    for t in ATK:
        items.append(("attacks", attack_icon(t)))
    font = os.path.normpath(os.path.join(ROOT, "..", "..", "blender", "fonts", "TitanOne-Regular.ttf"))
    html = ['<!doctype html><html><head><meta charset="utf-8"><style>@font-face{font-family:"Titan One";src:url("file://%s")}'
            'body{margin:0;background:transparent} svg{display:block}</style></head><body>' % font]
    for folder, s in items:
        html.append('<div data-folder="%s">%s</div>' % (folder, s))
    html.append("</body></html>")
    p = os.path.join(HERE, "_icons.html")
    with open(p, "w") as fh:
        fh.write("\n".join(html))
    meta = {"abilities": {("%s_%d" % (e, n + 1)): NAMES[e][n] for e in NAMES for n in range(5)}}
    with open(os.path.join(HERE, "_icon_names.json"), "w") as fh:
        json.dump(meta, fh, indent=1)
    print("wrote", p, len(items), "icons")


if __name__ == "__main__":
    build()
