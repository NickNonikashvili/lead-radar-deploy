"""v0.6: the new eggs. Frost Egg (Blizzard Peak stand), Abyss Egg (Coral Maze stand), Trench Egg (Glow Trench stand)
and the Helix Gift Egg (end of the tutorial). The Static Egg is `Abyss_StaticEgg` in models_v06_abyss.

Every egg is 1.8 wide and about 2.4 tall, the size of the egg spots on the v0.6 stands (`<Stand>_Egg1..3`).
Pivot at the bottom centre, front -Y (Roblox -Z), studs. No base: the egg sits in the stand's cradle."""
import math

from mathutils import Vector

from .core import model, catmull, align

CAT = "Eggs"
R, H = 0.9, 2.4


def _lite(b):
    b.max_bseg = 1


def _pt(th, ph, out=0.0):
    """Point on the egg surface. th: 0 at the bottom, pi at the top. ph: angle round Z (0 = +X, -90 = front)."""
    r = R * math.sin(th) * (1.0 + 0.09 * math.cos(th)) + out * math.sin(th)
    z = H / 2 * (1.0 - math.cos(th)) + out * -math.cos(th)
    p = math.radians(ph)
    return Vector((r * math.cos(p), r * math.sin(p), z))


def _shell(b, color, segs=20, n=14):
    prof = [(R * math.sin(math.pi * i / n) * (1.0 + 0.09 * math.cos(math.pi * i / n)),
             H / 2 * (1.0 - math.cos(math.pi * i / n))) for i in range(n + 1)]
    prof[0] = (0.0, 0.0)
    prof[-1] = (0.0, H)
    b.lathe(prof, color, segs=segs)


def _band(b, th, color, r=0.07, wave=0.0, waves=6, cls="paint", out=0.02, segs=36):
    pts = [_pt(th + wave * math.sin(math.radians(a) * waves), a, out) for a in range(0, 361, int(360 / segs))]
    b.tube(pts, r, color, sides=6, caps=False, cls=cls)


def _dot(b, th, ph, size, color, cls="paint", flat=0.45):
    p = _pt(th, ph, size * flat * 0.6)
    n = (_pt(th, ph, 1.0) - _pt(th, ph, 0.0)).normalized()
    b.sphere(p, (size, size, size * flat), color, rot=align(n), segs=10, rings=6, cls=cls)


@model("Egg_Frost", CAT, "Frost Egg (Blizzard Peak stand): pale ice egg with blue frost spots, a wavy neon-cyan "
                         "frost band and three ice crystals on top. 1.8 x 2.4.")
def frost_egg(b):
    _lite(b)
    _shell(b, "Ice")
    _band(b, 1.55, "NeonCyan", r=0.06, wave=0.16, waves=7, cls="neon")
    _band(b, 2.25, "IceBlue", r=0.08, wave=0.1, waves=5)
    for th, ph, s in ((0.85, -80, 0.22), (1.05, -125, 0.15), (0.7, -30, 0.16), (1.15, 20, 0.2), (0.8, 80, 0.17),
                      (1.0, 150, 0.21), (0.75, 210, 0.15), (2.0, -60, 0.14), (1.95, 60, 0.13), (2.05, 180, 0.14)):
        _dot(b, th, ph, s, "CrystalDark")
    top = Vector((0, 0, H - 0.08))
    for k, (lean, h, r) in enumerate(((0, 0.75, 0.15), (28, 0.5, 0.11), (-28, 0.55, 0.11))):
        a = math.radians(lean)
        rot = align((math.sin(a), -0.12 * abs(math.sin(a)), math.cos(a)))
        b.crystal(top + Vector((math.sin(a) * 0.18, 0, -0.05 * abs(math.sin(a)))), r, h, "Crystal", rot=rot, sides=6)
    b.meta["render"] = dict(view=(0.35, -1.0, 0.3))


@model("Egg_Abyss", CAT, "Abyss Egg (Coral Maze stand): deep blue egg with wavy teal bands, mint glow spots and a "
                         "small coral sprig on top. 1.8 x 2.4.")
def abyss_egg(b):
    _lite(b)
    _shell(b, "Starwhale")
    _band(b, 1.05, "Teal", r=0.08, wave=0.12, waves=5)
    _band(b, 1.75, "Teal", r=0.07, wave=0.12, waves=5)
    for th, ph, s in ((1.4, -90, 0.13), (1.35, -40, 0.1), (1.45, -140, 0.1), (1.4, 10, 0.12), (1.38, 140, 0.11),
                      (0.65, -70, 0.09), (0.7, 50, 0.09), (2.15, -100, 0.08), (2.1, 30, 0.08)):
        _dot(b, th, ph, s, "NeonMint", cls="neon", flat=0.5)
    for th, ph in ((0.55, -110), (0.5, 170), (0.6, 30)):
        _dot(b, th, ph, 0.16, "StarwhaleLight", flat=0.35)
    base = Vector((0, 0, H - 0.1))
    for pts, r0 in (([(0, 0, 0), (0, 0, 0.35), (0.05, 0, 0.6)], 0.09),
                    ([(0, 0, 0.2), (0.2, -0.02, 0.38), (0.3, -0.04, 0.55)], 0.06),
                    ([(0, 0, 0.25), (-0.22, 0.02, 0.4), (-0.3, 0.03, 0.52)], 0.055)):
        path = catmull([base + Vector(p) for p in pts], 3)
        m = len(path) - 1
        b.tube(path, [r0 * (1 - 0.45 * i / m) for i in range(m + 1)], "CoralDark", sides=6)
        b.sphere(path[-1], r0 * 0.75, "Coral", segs=8, rings=5)
    b.meta["render"] = dict(view=(0.35, -1.0, 0.3))


@model("Egg_Trench", CAT, "Trench Egg (Glow Trench stand): near-black violet egg with glowing purple veins, blue "
                          "glow dots and a little angler-lure antenna with a mint bulb. 1.8 x 2.7 with the lure.")
def trench_egg(b):
    _lite(b)
    _shell(b, "NebulaDark")
    for k, ph0 in enumerate((-90, -18, 54, 126, 198)):
        pts = [_pt(0.35 + 2.4 * i / 10, ph0 + 22 * math.sin(i * 0.9 + k), 0.015) for i in range(11)]
        b.tube(pts, [0.035 + 0.025 * math.sin(math.pi * i / 10) for i in range(11)], "NeonPurple", sides=5,
               cls="neon")
    for th, ph, s in ((1.2, -55, 0.08), (1.6, -125, 0.07), (0.9, 15, 0.07), (1.8, 90, 0.07), (1.1, 160, 0.08),
                      (2.1, -10, 0.06), (0.7, -160, 0.07)):
        _dot(b, th, ph, s, "NeonBlue", cls="neon", flat=0.5)
    stalk = catmull([Vector(p) for p in ((0, 0.05, H - 0.06), (0, 0.0, H + 0.25), (0, -0.25, H + 0.42),
                                         (0, -0.45, H + 0.3))], 4)
    m = len(stalk) - 1
    b.tube(stalk, [0.06 - 0.03 * i / m for i in range(m + 1)], "Nebula", sides=6)
    b.sphere(stalk[-1] + Vector((0, 0, -0.08)), 0.12, "NeonMint", segs=10, rings=7, cls="neon")
    b.meta["render"] = dict(view=(0.35, -1.0, 0.3))


@model("Egg_HelixGift", CAT, "Helix Gift Egg (free at the end of the tutorial): lab-white egg wrapped in a pink and "
                             "blue DNA helix with rungs, with a gold gift bow on top. 1.8 x 2.7 with the bow.")
def helix_gift_egg(b):
    _lite(b)
    _shell(b, "LabWhite")
    n = 28
    s1 = [_pt(0.3 + 2.55 * i / n, -90 + 540 * i / n, 0.05) for i in range(n + 1)]
    s2 = [_pt(0.3 + 2.55 * i / n, 90 + 540 * i / n, 0.05) for i in range(n + 1)]
    b.tube(s1, 0.075, "DNAPink", sides=6)
    b.tube(s2, 0.075, "DNA", sides=6)
    for i in range(2, n - 1, 3):
        a, c = s1[i], s2[i]
        th = 0.3 + 2.55 * i / n
        mid1 = _pt(th, -90 + 540 * i / n + 60, 0.05)
        mid2 = _pt(th, -90 + 540 * i / n + 120, 0.05)
        b.tube([a, mid1, mid2, c], 0.035, "LabTealLight", sides=5)
    top = Vector((0, 0, H - 0.02))
    b.sphere(top + Vector((0, -0.02, 0.1)), (0.15, 0.13, 0.14), "GoldDark", segs=10, rings=6)
    for sx in (-1, 1):
        b.torus(top + Vector((sx * 0.3, 0.02, 0.2)), 0.22, 0.06, "Gold", rot=(90, sx * -28, 0), segs=16, rsegs=6,
                scale=(1.45, 0.62, 1.0))
        tail = catmull([top + Vector(p) for p in ((sx * 0.08, -0.05, 0.0), (sx * 0.25, -0.12, -0.15),
                                                  (sx * 0.32, -0.2, -0.38))], 3)
        b.tube(tail, [0.06 - 0.03 * i / (len(tail) - 1) for i in range(len(tail))], "GoldDark", sides=5, sy=0.45)
    b.meta["render"] = dict(view=(0.35, -1.0, 0.3))
