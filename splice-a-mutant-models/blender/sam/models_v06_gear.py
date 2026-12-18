"""v0.6: boss and island-monster gear. The Frozen Wild and Abyss Wild monsters and bosses are the normal mutant bodies
(recoloured) wearing these accessories, not new bodies.

Every piece is built for a 1x mutant (a body about 4-6 studs tall, head about 0.8 wide) and scaled with the boss.
Each piece's pivot is its ATTACH POINT (not its bottom-centre), so the code can put the pivot on the anchor and go:

    hats / crowns / helm   pivot = bottom-centre of the piece   -> top of the kit's Trait_Crown (HatAttachment)
    back pieces            pivot = where it touches the back     -> Trait_Spikes / Trait_Shell (BodyBackAttachment)
    shoulder plates        pivot = between the two plates        -> Trait_Armor top (NeckAttachment)
    patches (lie flat, face +Z = up/out)                         -> Trait_Armor / Trait_Glow (BodyBack/Front)
    angler lure            pivot = foot of the stalk             -> Trait_UnicornHorn base (FaceFrontAttachment)
    frost ring             pivot = centre, on the ground         -> the body's pivot (RootAttachment)

Front -Y (Roblox -Z), studs."""
import math
import random

from mathutils import Vector, Matrix

from .core import model, align, catmull
from . import w2kit as K
from .v06kit import _horn, _tilt, icicle, ribbon

CAT = "BossGear"


def _lite(b):
    b.max_bseg = 1


def _band(b, r, h, color, segs=12, z=0.0):
    b.cyl((0, 0, z), r, h, color, r2=r * 1.06, segs=segs, bevel=0.03)


# ===================================================================================================== ice set
@model("BossGear_Ice_FrostCrown", CAT, "Ice set, hat: a frosted band with seven ice spikes (tallest at the front) and "
                                       "a cyan gem. About 1.1 wide. Pivot bottom-centre -> top of Trait_Crown "
                                       "(HatAttachment).")
def ice_frost_crown(b):
    _lite(b)
    _band(b, 0.48, 0.2, "FrostDark")
    b.torus((0, 0, 0.2), 0.5, 0.04, "Ice", segs=14, rsegs=4)
    for k in range(7):
        a = math.radians(-90 + k * (360 / 7))
        d = Vector((math.cos(a), math.sin(a), 0))
        h = 0.75 if k == 0 else (0.55 if k in (1, 6) else 0.4)
        b.crystal(d * 0.44 + Vector((0, 0, 0.12)), 0.11, h, ("IceBlue", "Ice")[k % 2],
                  rot=align((d * 0.25 + Vector((0, 0, 1))).normalized()), sides=5, tip=0.45)
    b.ico((0, -0.52, 0.12), 0.08, "NeonCyan", subdiv=1, cls="neon")
    b.meta["render"] = dict(view=(0.5, -1.0, 0.45))


@model("BossGear_Ice_IcicleSpikes", CAT, "Ice set, back: a ridge of five ice spikes leaning back along the spine on a "
                                         "frosted strip. About 1.6 long. Pivot at the front foot of the strip -> "
                                         "Trait_Spikes (BodyBackAttachment); the ridge runs towards +Y (the tail).")
def ice_icicle_spikes(b):
    _lite(b)
    pts = [Vector((0, 0, 0)), Vector((0, 0.5, 0.05)), Vector((0, 1.0, 0.0)), Vector((0, 1.5, -0.15))]
    b.tube(pts, [0.16, 0.18, 0.16, 0.1], "FrostDark", sides=5, smooth=False)
    for k, (t, h) in enumerate(((0.1, 0.45), (0.45, 0.7), (0.8, 0.62), (1.12, 0.48), (1.4, 0.32))):
        p = Vector((0, t, 0.08 - 0.12 * max(0.0, t - 1.0)))
        b.crystal(p, 0.13, h, ("IceBlue", "Ice")[k % 2], rot=_tilt(90, 25), sides=5, tip=0.5)
    b.meta["render"] = dict(view=(1.0, -0.6, 0.35))


@model("BossGear_Ice_ShoulderPlates", CAT, "Ice set, shoulders: two rounded ice pauldrons with ridges and small "
                                           "spikes, joined by a thin frost strap. 1.9 wide. Pivot between the plates "
                                           "-> top of Trait_Armor (NeckAttachment).")
def ice_shoulder_plates(b):
    _lite(b)
    for sx in (-1, 1):
        c = Vector((sx * 0.72, 0, 0.0))
        b.sphere(c, (0.36, 0.42, 0.26), "IceBlue", rot=(0, sx * 20, 0), segs=10, rings=6, cut_below=-0.06)
        b.sphere(c + Vector((sx * 0.05, 0, 0.12)), (0.28, 0.34, 0.18), "Ice", rot=(0, sx * 20, 0), segs=10, rings=5)
        for k in range(3):
            p = c + Vector((sx * (0.05 + 0.08 * k), -0.18 + 0.18 * k, 0.22 - 0.03 * k))
            b.crystal(p, 0.06, 0.26 - 0.04 * k, "Ice", rot=_tilt(90 - sx * 90, 35), sides=4, tip=0.5)
    b.tube([Vector((-0.5, -0.1, 0.02)), Vector((0, -0.18, 0.06)), Vector((0.5, -0.1, 0.02))], 0.04, "FrostDark",
           sides=4, smooth=False)
    b.meta["render"] = dict(view=(0.4, -1.0, 0.6))


@model("BossGear_Ice_SnowCap", CAT, "Ice set, hat: a lumpy snow cap with a frosty brim and icicles hanging round it, "
                                    "and a little ice sprig on top. About 1.1 wide. Pivot bottom-centre -> top of "
                                    "Trait_Crown (HatAttachment).")
def ice_snow_cap(b):
    _lite(b)
    b.cyl((0, 0, 0), 0.55, 0.1, "FrostDark", r2=0.52, segs=12, bevel=0.03)
    b.sphere((0, 0, 0.08), (0.48, 0.46, 0.4), "Snow", segs=12, rings=7, cut_below=0.08)
    for k in range(4):
        a = math.radians(k * 90 + 30)
        b.sphere((math.cos(a) * 0.25, math.sin(a) * 0.25, 0.3), 0.16, ("Snow", "FrostLight")[k % 2], segs=8, rings=5)
    for k in range(8):
        a = math.radians(k * 45 + 10)
        icicle(b, (math.cos(a) * 0.5, math.sin(a) * 0.5, 0.02), 0.14 + 0.08 * (k % 2), 0.04, "Ice", sides=4)
    for k in range(3):
        a = math.radians(k * 120)
        b.crystal((0, 0, 0.44), 0.05, 0.28, "IceBlue", rot=_tilt(k * 120, 30), sides=4, tip=0.5)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.45))


@model("BossGear_Ice_FrostRing", CAT, "Ice set, ground aura: a glowing cyan ring with six small ice shards round it "
                                      "and a faint frost disc. 4.4 wide, flat. Pivot centre on the ground -> body "
                                      "pivot (RootAttachment). Spin it slowly on the client; still in Reduced Motion.")
def ice_frost_ring(b):
    _lite(b)
    b.cyl((0, 0, 0), 2.05, 0.03, "Crystal", segs=32, cls="glass", alpha=0.25)
    b.torus((0, 0, 0.05), 1.95, 0.05, "NeonCyan", cls="neon", segs=40, rsegs=4)
    b.torus((0, 0, 0.04), 1.55, 0.025, "NeonCyan", cls="neon", segs=32, rsegs=3)
    for k in range(6):
        a = math.radians(k * 60 + 15)
        p = Vector((math.cos(a) * 2.05, math.sin(a) * 2.05, 0))
        b.crystal(p, 0.12, 0.42 + 0.12 * (k % 2), ("IceBlue", "Ice")[k % 2], rot=_tilt(k * 60 + 15, 15), sides=4)
    b.meta["render"] = dict(view=(0.4, -1.0, 0.8))


# ===================================================================================================== abyss set
def _coral_twig(b, base, d, ln, r, col, tip):
    base = Vector(base)
    d = Vector(d).normalized()
    mid = base + d * ln * 0.55
    end = base + d * ln
    side = Vector((d.y, -d.x, 0)).normalized() if abs(d.z) < 0.99 else Vector((1, 0, 0))
    b.tube([base, mid, end], [r, r * 0.8, r * 0.6], col, sides=4, smooth=False)
    b.sphere(end, r * 0.95, tip, segs=6, rings=4)
    e2 = mid + (d + side * 0.8 + Vector((0, 0, 0.3))).normalized() * ln * 0.45
    b.tube([mid, e2], [r * 0.7, r * 0.5], col, sides=4, smooth=False)
    b.sphere(e2, r * 0.75, tip, segs=6, rings=4)


@model("BossGear_Abyss_CoralCrown", CAT, "Abyss set, hat: a rough coral band with branching rose and coral twigs and "
                                         "three small pearls. About 1.2 wide. Pivot bottom-centre -> top of "
                                         "Trait_Crown (HatAttachment).")
def abyss_coral_crown(b):
    _lite(b)
    _band(b, 0.46, 0.18, "CoralDark")
    for k in range(6):
        a = math.radians(-90 + k * 60)
        d = Vector((math.cos(a), math.sin(a), 0))
        _coral_twig(b, d * 0.44 + Vector((0, 0, 0.12)), d * 0.35 + Vector((0, 0, 1)), 0.5 if k == 0 else 0.38,
                    0.06, ("Rose", "Coral")[k % 2], ("RoseLight", "Peach")[k % 2])
    for k, a in enumerate((-90, 30, 150)):
        aa = math.radians(a)
        b.sphere((math.cos(aa) * 0.5, math.sin(aa) * 0.5, 0.1), 0.07, "OffWhite", segs=8, rings=5)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.45))


@model("BossGear_Abyss_ShellArmour", CAT, "Abyss set, back: three overlapping ridged shell plates (like a big "
                                          "scallop shell) over the back. About 1.6 x 1.4. Pivot at the front edge on "
                                          "the back -> Trait_Shell (BodyBackAttachment); plates run towards +Y.")
def abyss_shell_armour(b):
    _lite(b)
    for k, (y, s, col) in enumerate(((0.15, 1.0, "Lilac"), (0.6, 0.9, "Plum"), (1.0, 0.75, "Lilac"))):
        c = Vector((0, y, 0.02 - 0.06 * k))
        ax, ay, az = 0.62 * s, 0.4 * s, 0.32 * s
        b.sphere(c, (ax, ay, az), col, segs=12, rings=6, cut_below=c.z)
        for j in range(5):                          # ridges running front to back over the dome
            x = (-0.6 + 0.3 * j) * ax
            pts = []
            for t in range(6):
                y = (-0.85 + 0.34 * t) * ay
                q = 1.0 - (x / ax) ** 2 - (y / ay) ** 2
                if q > 0.02:
                    pts.append(c + Vector((x, y, az * math.sqrt(q) + 0.01)))
            if len(pts) >= 2:
                b.tube(pts, 0.035 * s, "LilacLight", sides=4, smooth=False)
    b.meta["render"] = dict(view=(0.8, -0.8, 0.5))


@model("BossGear_Abyss_AnglerLure", CAT, "Abyss set, head: an angler-fish lure, a thin curved stalk that arcs up "
                                         "and forward and hangs a glowing bulb in front of the face. About 1.5 tall. "
                                         "Pivot at the foot of the stalk -> base of Trait_UnicornHorn "
                                         "(FaceFrontAttachment). The bulb is its own group so it can pulse "
                                         "(slowly, no flashing).")
def abyss_angler_lure(b):
    _lite(b)
    pts = [Vector((0, 0, 0)), Vector((0, 0.05, 0.6)), Vector((0, -0.25, 1.2)), Vector((0, -0.75, 1.42)),
           Vector((0, -1.12, 1.2)), Vector((0, -1.2, 0.98))]
    b.tube(catmull(pts, 3), 0.045, "Nudi", sides=5, smooth=False)
    b.cyl((0, 0, -0.02), 0.12, 0.1, "NudiDark", r2=0.07, segs=8)
    b.set_group("BossGear_Abyss_AnglerLure_Bulb")
    b.sphere((0, -1.2, 0.82), 0.2, "NeonCyan", cls="neon", segs=10, rings=7)
    b.sphere((0, -1.2, 0.82), 0.27, "Water", cls="glass", alpha=0.3, segs=10, rings=7)
    b.set_group(b.name)
    b.meta["render"] = dict(view=(1.0, -0.5, 0.2))


@model("BossGear_Abyss_BarnaclePatch", CAT, "Abyss set, patch: a cluster of barnacles of different sizes on a thin "
                                            "rock crust, lying flat and facing up (+Z). About 1 wide. Pivot centre -> "
                                            "Trait_Armor (shoulders / back), rotate to face out.")
def abyss_barnacle_patch(b):
    _lite(b)
    rnd = random.Random(5)
    b.extrude([(math.cos(a) * r, math.sin(a) * r * 0.8) for a, r in
               [(math.radians(i * 36), 0.5 + 0.08 * math.sin(i * 2.3)) for i in range(10)]], 0.06, "SharkDark",
              loc=(0, 0, 0.03))
    for k in range(9):
        a = rnd.uniform(0, 2 * math.pi)
        rr = rnd.uniform(0.0, 0.38)
        s = rnd.uniform(0.07, 0.13)
        p = (math.cos(a) * rr, math.sin(a) * rr * 0.8, 0.05)
        b.cyl(p, s, s * 1.1, ("OffWhite", "Cream", "BoneDark")[k % 3], r2=s * 0.45, segs=6, smooth=False)
    b.meta["render"] = dict(view=(0.4, -1.0, 0.9))


@model("BossGear_Abyss_KelpDrape", CAT, "Abyss set, back: a rope of kelp laid over the back with long kelp ribbons "
                                        "hanging down both sides and float bulbs. About 1.8 wide. Pivot at the top "
                                        "middle -> BodyBackAttachment.")
def abyss_kelp_drape(b):
    _lite(b)
    b.tube([Vector((-0.6, 0.1, -0.15)), Vector((-0.3, 0.05, 0.0)), Vector((0.3, 0.05, 0.0)),
            Vector((0.6, 0.1, -0.15))], 0.06, "FrondDark", sides=5, smooth=False)
    for k, x in enumerate((-0.55, -0.3, 0.3, 0.55)):
        sx = 1 if x > 0 else -1
        pts = [(x, 0.1, -0.1), (x + sx * 0.25, 0.15 + 0.05 * k, -0.45), (x + sx * 0.2, 0.1, -0.85),
               (x + sx * 0.32, 0.18, -1.2)]
        ribbon(b, pts, 0.11, ("Frond", "Moss")[k % 2], thick=0.025, cls="paint", n=2)
        b.sphere((x + sx * 0.25, 0.08, -0.5), 0.05, "MossLight", segs=6, rings=4)
    b.meta["render"] = dict(view=(0.3, -1.0, 0.2))


@model("BossGear_Abyss_BubbleHelm", CAT, "Abyss set, head: a round glass bubble helmet with a brass collar and two "
                                         "bolts. 2.1 wide. Pivot bottom-centre (the collar) -> the head's neck, i.e. "
                                         "the bottom of the head (scale it so the head fits inside).")
def abyss_bubble_helm(b):
    _lite(b)
    b.cyl((0, 0, 0), 0.85, 0.18, "Brass", r2=0.8, segs=16, bevel=0.04)
    b.torus((0, 0, 0.18), 0.8, 0.05, "BrassDark", segs=16, rsegs=4)
    for sx in (-1, 1):
        b.cyl((sx * 0.8, 0, 0.09), 0.06, 0.1, "BrassDark", rot=(0, sx * 90, 0), segs=6)
    b.sphere((0, 0, 1.02), 1.02, "Water", cls="glass", alpha=0.22, segs=18, rings=11, cut_below=0.15)
    b.sphere((-0.45, -0.6, 1.4), (0.18, 0.06, 0.28), "NeonWhite", rot=(0, -25, 0), cls="neon", segs=8, rings=5)
    b.meta["render"] = dict(view=(0.5, -1.0, 0.3))


@model("BossGear_Abyss_GlowSpots", CAT, "Abyss set, patch: nine soft glowing spots (mint and cyan) on a gently "
                                        "curved patch, like deep-sea markings, facing up (+Z). About 1.4 wide. Pivot "
                                        "centre -> Trait_Glow (sides and back). Pulse slowly, never flash.")
def abyss_glow_spots(b):
    _lite(b)
    rnd = random.Random(9)
    R = 2.4
    for k in range(9):
        a = rnd.uniform(0, 2 * math.pi)
        rr = 0.62 * math.sqrt((k + 0.5) / 9)
        x, y = math.cos(a + k * 2.4) * rr, math.sin(a + k * 2.4) * rr * 0.8
        z = R - math.sqrt(max(0.0, R * R - x * x - y * y))
        n = Vector((x, y, -(R - z))).normalized() * -1
        s = 0.06 + 0.05 * (k % 3) / 2
        b.sphere((x, y, z * 0.3), (s, s, s * 0.35), ("NeonMint", "NeonCyan")[k % 2], rot=align(n), cls="neon",
                 segs=8, rings=4)
    b.meta["render"] = dict(view=(0.3, -1.0, 0.9))


# ===================================================================================================== finals
@model("BossGear_Final_BlizzardWyrmCrown", CAT, "FINAL boss crown, The Blizzard Wyrm: a tall jagged ice crown with "
                                                "nine spikes, a big glowing cyan heart crystal at the front, a "
                                                "snowflake emblem and two ice horns sweeping back. About 1.8 wide, "
                                                "1.6 tall. Pivot bottom-centre -> top of Trait_Crown (HatAttachment).")
def final_wyrm_crown(b):
    _lite(b)
    b.cyl((0, 0, 0), 0.62, 0.28, "FrostDark", r2=0.66, segs=14, bevel=0.04)
    b.torus((0, 0, 0.28), 0.66, 0.05, "IceBlue", segs=16, rsegs=4)
    b.torus((0, 0, 0.03), 0.62, 0.05, "IceBlue", segs=16, rsegs=4)
    for k in range(9):
        a = math.radians(-90 + k * 40)
        d = Vector((math.cos(a), math.sin(a), 0))
        f = 0.5 + 0.5 * math.cos(math.radians(k * 40))        # tallest at the front
        h = 0.45 + 0.75 * f
        b.crystal(d * 0.58 + Vector((0, 0, 0.2)), 0.14, h, ("IceBlue", "Ice", "Crystal")[k % 3],
                  rot=align((d * 0.3 + Vector((0, 0, 1))).normalized()), sides=5, tip=0.45)
    b.crystal((0, -0.62, 0.15), 0.17, 0.75, "NeonCyan", rot=align(Vector((0, -0.25, 1)).normalized()), sides=6,
              tip=0.4, cls="neon")
    c = Vector((0, -0.7, 0.14))                       # snowflake emblem
    for k in range(6):
        a = math.radians(90 + k * 60)
        K.beam(b, c, c + Vector((math.cos(a) * 0.17, 0, math.sin(a) * 0.17)), 0.04, "Ice", d=0.04, bevel=0.01)
    for sx in (-1, 1):                                # horns sweeping back
        _horn(b, [(sx * 0.5, 0.2, 0.2), (sx * 0.85, 0.45, 0.55), (sx * 0.95, 0.95, 0.85), (sx * 0.75, 1.35, 1.0)],
              0.12, 0.02, "Ice", sides=5)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.4))


@model("BossGear_Final_AbyssSovereignCrown", CAT, "FINAL boss crown, The Abyss Sovereign: a tall crown of rose and "
                                                  "coral spires on a brass-and-shell band, strings of pearls, a big "
                                                  "glowing pearl at the front framed by a scallop shell. About 1.9 "
                                                  "wide, 1.7 tall. Pivot bottom-centre -> top of Trait_Crown "
                                                  "(HatAttachment).")
def final_sovereign_crown(b):
    _lite(b)
    b.cyl((0, 0, 0), 0.64, 0.3, "BrassDark", r2=0.68, segs=14, bevel=0.04)
    b.torus((0, 0, 0.3), 0.68, 0.05, "Brass", segs=16, rsegs=4)
    for k in range(12):                               # pearl string round the band
        a = math.radians(k * 30)
        b.sphere((math.cos(a) * 0.68, math.sin(a) * 0.68, 0.12), 0.06, "OffWhite", segs=6, rings=4)
    for k in range(7):
        a = math.radians(-90 + k * (360 / 7))
        d = Vector((math.cos(a), math.sin(a), 0))
        f = 0.5 + 0.5 * math.cos(math.radians(k * 360 / 7))
        ln = 0.55 + 0.75 * f
        _coral_twig(b, d * 0.58 + Vector((0, 0, 0.25)), d * 0.25 + Vector((0, 0, 1)), ln, 0.08,
                    ("Rose", "Coral", "HotPink")[k % 3], ("RoseLight", "Peach", "Pink")[k % 3])
    # front: scallop shell with the big glowing pearl
    poly = [(0.0, 0.0)] + [(math.cos(math.radians(a)) * 0.42, math.sin(math.radians(a)) * 0.42)
                           for a in range(15, 170, 20)]
    b.extrude(poly, 0.07, "Peach", loc=(0, -0.7, 0.18), rot=(90, 0, 0), bevel=0.02)
    b.sphere((0, -0.8, 0.38), 0.16, "NeonWhite", cls="neon", segs=10, rings=7)
    for sx in (-1, 1):                                # pearl drops at the sides
        for j in range(3):
            b.sphere((sx * 0.7, -0.2, 0.05 - j * 0.12), 0.05, "OffWhite", segs=6, rings=4)
    b.meta["render"] = dict(view=(0.55, -1.0, 0.4))
