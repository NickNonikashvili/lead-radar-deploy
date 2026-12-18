"""v0.6: island portals. Each portal is ONE model that carries both of its looks as separately named parts, so the
code only toggles Transparency (no swapping models):

    <Name>__Locked...   the sealed look: a dark glass membrane, chains or an ice sheet and a lock
    <Name>__Open...     the open look: a glowing swirl disc (Neon)
    <Name>_Sign         a blank board for "Calm <Boss> to unlock" / "Enter <Island>" (SurfaceGui face, faces -Y)

Neon / glass parts keep the usual suffixes after the group name (e.g. Portal_ToFrozen__Open__Neon_NeonCyan,
Portal_ToFrozen__Locked__Glass_NavyDark_25). Front -Y (Roblox -Z), pivot bottom-centre, studs."""
import math
import random

from mathutils import Vector, Matrix

from .core import model, align
from . import w2kit as K
from .v06kit import _rock, _horn, _tilt, _shard, snowcap, icicle, ribbon

CAT = "Portals"
RC = 6.6        # ring centre height
RR = 5.3        # ring radius (to the tube centre)


def _lite(b):
    b.max_bseg = 1


def _base(b, top="Basalt", step="BasaltDark"):
    b.box((0, 0, 0.3), (15.5, 7.0, 0.6), step, bevel=0.25)
    b.box((0, 0, 0.75), (13.0, 5.6, 0.4), top, bevel=0.15)
    b.box((0, -3.9, 0.18), (7.0, 1.2, 0.36), top, bevel=0.12)


def _chain(b, p0, p1, color="SteelDark", link=0.75):
    p0, p1 = Vector(p0), Vector(p1)
    d = p1 - p0
    n = max(2, int(d.length / link))
    R = align(d.normalized())
    for k in range(n + 1):
        p = p0 + d * (k / n)
        roll = Matrix.Rotation(math.radians(90 * (k % 2)), 3, "Z")
        b.torus(p, link * 0.55, 0.1, color, rot=R @ roll @ Matrix.Rotation(math.radians(90), 3, "X"), segs=6, rsegs=4,
                scale=(1.0, 1.0, 1.0))


def _swirl(b, name, colors=("NeonCyan", "NeonWhite"), arms=4, core="NeonWhite"):
    """The open look: a glowing disc with spiral arms on both faces."""
    b.set_group(name + "__Open")
    c = Vector((0, 0, RC))
    b.cyl(c + Vector((0, 0.1, 0)), RR - 0.35, 0.2, colors[0], rot=(90, 0, 0), segs=32, cls="neon")
    for face in (-1, 1):
        for k in range(arms):
            pts = []
            for j in range(9):
                t = j / 8
                a = math.radians(k * 360 / arms + t * 300 * face)
                r = 0.6 + t * (RR - 1.2)
                pts.append(c + Vector((math.cos(a) * r, face * 0.16, math.sin(a) * r)))
            b.tube(pts, [0.08 + 0.18 * (1 - j / 8) * (j / 8) * 4 * 0.5 for j in range(9)], colors[1], sides=4,
                   cls="neon", smooth=False)
        b.sphere(c + Vector((0, face * 0.12, 0)), (1.0, 0.18, 1.0), core, cls="neon", segs=12, rings=6)
    b.set_group(b.name)


def _membrane(b, name, color="NavyDark", alpha=0.25):
    """The sealed look: a dark glass disc filling the ring."""
    b.set_group(name + "__Locked")
    b.cyl(Vector((0, 0.1, RC)), RR - 0.3, 0.26, color, rot=(90, 0, 0), segs=32, cls="glass", alpha=alpha)


def _padlock(b, c, body="SteelDark", shackle="Steel", r=1.0):
    c = Vector(c)
    b.box(c, (r * 1.6, r * 0.7, r * 1.3), body, bevel=0.15)
    b.torus(c + Vector((0, 0, r * 0.75)), r * 0.55, r * 0.14, shackle, rot=(90, 0, 0), segs=10, rsegs=4)
    b.cyl(c + Vector((0, -r * 0.36, -r * 0.1)), r * 0.16, 0.06, "Black", rot=(90, 0, 0), segs=8)


# ===================================================================================================== portals
@model("Portal_ToFrozen", CAT, "Portal to the Frozen Wild, at the end of the Storm rocks in the Feral Wilds: a ring "
                               "of dark storm rock on a stepped base, ice crystals growing over its top half, frost "
                               "on the steps and a blank sign on top. Locked (`__Locked`): a frozen ice sheet over a "
                               "dark membrane with an ice lock. Open (`__Open`): a cyan and white swirl. 16 x 7, about "
                               "15 tall.")
def portal_to_frozen(b):
    _lite(b)
    name = b.name
    rnd = random.Random(61)
    _base(b, top="Basalt", step="BasaltDark")
    snowcap(b, (-5.0, -1.5, 0.95), 1.2, h=0.25, seed=1, n=2)
    snowcap(b, (5.4, 1.4, 0.95), 1.0, h=0.25, seed=2, n=1)
    c = Vector((0, 0, RC))
    b.torus(c, RR + 0.4, 0.95, "Basalt", rot=(90, 0, 0), segs=24, rsegs=6, smooth=False)
    for k in range(12):                             # rough rock blocks round the ring
        a = math.radians(k * 30 + 15)
        p = c + Vector((math.cos(a) * (RR + 0.5), 0, math.sin(a) * (RR + 0.5)))
        b.box(p, (1.7, 2.3, 1.5), ("BasaltDark", "Basalt")[k % 2], rot=Matrix.Rotation(-a, 3, "Y"), bevel=0.25)
    for k in range(7):                              # ice crystals over the top half
        a = math.radians(25 + k * 22)
        d = Vector((math.cos(a), 0, math.sin(a)))
        p = c + d * (RR + 1.1)
        b.crystal(p, rnd.uniform(0.5, 0.8), rnd.uniform(1.8, 3.4), ("IceBlue", "Ice")[k % 2], rot=align(d +
                  Vector((0, rnd.uniform(-0.3, 0.3), 0))), sides=5, tip=0.4)
    for sx in (-1, 1):                              # feet
        _rock(b, (sx * 5.6, 0, 1.6), (1.9, 2.0, 1.4), "BasaltDark", seed=62 + sx, floor=0.9)
        b.crystal((sx * 6.6, -1.2, 0.9), 0.5, 2.6, "IceBlue", rot=_tilt(90 - sx * 90, 20), sides=5)
    K.board(b, (0, -0.4, RC + RR + 2.15), 7.0, 1.8, trim="BasaltDark", depth=0.4, group=name + "_Sign",
            face="NavyDark")
    # locked: dark membrane, ice sheet, ice lock
    _membrane(b, name, "NavyDark", alpha=0.25)
    b.cyl(Vector((0, -0.12, RC)), RR - 0.3, 0.18, "Ice", rot=(90, 0, 0), segs=24, cls="glass", alpha=0.55)
    for k in range(6):
        a = math.radians(k * 60 + 10)
        p0 = c + Vector((0, -0.25, 0))
        p1 = c + Vector((math.cos(a) * (RR - 0.6), -0.25, math.sin(a) * (RR - 0.6)))
        K.beam(b, p0, p1, 0.12, "Frost", d=0.08, bevel=0.03)
    for k in range(5):
        a = math.radians(-40 + k * 20 - 90)
        icicle(b, c + Vector((math.cos(a + math.pi) * 0, -0.3, RR - 0.6)) + Vector(((k - 2) * 1.2, 0, 0)),
               0.9 + 0.4 * (k % 2), 0.2, "Ice")
    b.crystal(c + Vector((0, -0.4, -1.3)), 1.0, 2.6, "IceBlue", sides=6, tip=0.35)
    b.crystal(c + Vector((-0.9, -0.35, -1.2)), 0.6, 1.8, "Ice", rot=_tilt(180, 22), sides=5)
    b.crystal(c + Vector((0.9, -0.35, -1.2)), 0.6, 1.8, "Ice", rot=_tilt(0, 22), sides=5)
    b.set_group(b.name)
    _swirl(b, name, ("NeonCyan", "NeonWhite"))
    b.meta["render"] = dict(view=(0.35, -1.0, 0.2))


@model("Portal_ToAbyss", CAT, "Portal to the Abyss Wild, at the end of Blizzard Peak: a ring of blue-grey sea rock "
                              "crusted with barnacles and coral, framed by two curved whale-bone ribs, on a frosty "
                              "base, with a blank sign on top. Locked (`__Locked`): a dark deep-water membrane held by "
                              "two crossed chains and a rusty lock. Open (`__Open`): a teal, mint and blue swirl. "
                              "16 x 7, about 15 tall.")
def portal_to_abyss(b):
    _lite(b)
    name = b.name
    rnd = random.Random(71)
    _base(b, top="FrostDark", step="Basalt")
    snowcap(b, (-5.2, 1.4, 0.95), 1.1, h=0.25, seed=4, n=2)
    c = Vector((0, 0, RC))
    b.torus(c, RR + 0.4, 0.95, "Shark", rot=(90, 0, 0), segs=24, rsegs=6, smooth=False)
    for k in range(12):
        a = math.radians(k * 30 + 15)
        p = c + Vector((math.cos(a) * (RR + 0.5), 0, math.sin(a) * (RR + 0.5)))
        b.box(p, (1.7, 2.3, 1.5), ("SharkDark", "Shark")[k % 2], rot=Matrix.Rotation(-a, 3, "Y"), bevel=0.25)
        if k % 3 == 0:
            for j in range(3):
                q = p + Vector((rnd.uniform(-0.5, 0.5), -1.15, rnd.uniform(-0.5, 0.5)))
                b.cyl(q, 0.18, 0.2, "OffWhite", r2=0.08, rot=(90, 0, 0), segs=6, smooth=False)
    for k, (a, col, tip) in enumerate(((60, "Coral", "Peach"), (115, "Rose", "RoseLight"), (150, "Coral", "Peach"))):
        aa = math.radians(a)
        d = Vector((math.cos(aa), 0, math.sin(aa)))
        p = c + d * (RR + 1.2)
        for j in range(3):
            q = p + Vector((rnd.uniform(-0.4, 0.4), rnd.uniform(-0.4, 0.4), 0))
            e = q + (d + Vector((rnd.uniform(-0.5, 0.5), 0, rnd.uniform(-0.2, 0.5)))).normalized() * rnd.uniform(1.0,
                                                                                                                  1.8)
            b.tube([q, e], [0.22, 0.14], col, sides=5, smooth=False)
            b.sphere(e, 0.2, tip, segs=6, rings=4)
    for sx in (-1, 1):                              # whale-bone ribs
        _horn(b, [(sx * 6.6, 0.6, 0.9), (sx * 8.0, 0.4, 5.0), (sx * 7.4, 0.2, 10.0), (sx * 4.2, 0.0, 13.6),
                  (sx * 1.6, -0.2, 14.2)], 0.65, 0.15, "Bone", sides=7)
        _rock(b, (sx * 5.6, 0, 1.6), (1.9, 2.0, 1.4), "SharkDark", seed=72 + sx, floor=0.9)
    K.board(b, (0, -0.4, RC + RR + 2.15), 7.0, 1.8, trim="SharkDark", depth=0.4, group=name + "_Sign",
            face="NavyDark")
    # locked: dark membrane, crossed chains, rusty lock
    _membrane(b, name, "Abyss", alpha=0.2)
    b.set_group(name + "__Locked")
    r = RR - 0.2
    for a in (45, 135):
        aa = math.radians(a)
        d = Vector((math.cos(aa), 0, math.sin(aa)))
        _chain(b, c - d * r + Vector((0, -0.45, 0)), c + d * r + Vector((0, -0.45, 0)), "SteelDark", link=0.8)
    _padlock(b, c + Vector((0, -0.75, -0.2)), body="Rust", shackle="BrassDark", r=1.0)
    b.set_group(b.name)
    _swirl(b, name, ("NeonCyan", "NeonMint"), core="NeonBlue")
    b.meta["render"] = dict(view=(0.35, -1.0, 0.2))


@model("Portal_Return", CAT, "Return portal (generic, one per island: back to the last island and back to base): a "
                             "plain ring of pale carved stone with eight glowing rune studs on a stepped base, with a "
                             "blank sign on top. Locked (`__Locked`): a dark membrane and two crossed chains with a "
                             "steel lock. Open (`__Open`): a white and cyan swirl. 16 x 7, about 15 tall.")
def portal_return(b):
    _lite(b)
    name = b.name
    _base(b, top="Slab", step="SlabDark")
    c = Vector((0, 0, RC))
    b.torus(c, RR + 0.4, 0.95, "Slab", rot=(90, 0, 0), segs=24, rsegs=6, smooth=False)
    for k in range(8):
        a = math.radians(k * 45 + 22.5)
        p = c + Vector((math.cos(a) * (RR + 0.45), 0, math.sin(a) * (RR + 0.45)))
        b.box(p, (1.6, 2.3, 1.7), "SlabDark", rot=Matrix.Rotation(-a, 3, "Y"), bevel=0.25)
        b.ico(p + Vector((0, -1.2, 0)), 0.32, "NeonWhite", subdiv=1, cls="neon")
    b.box((0, 0, RC + RR + 1.1), (2.4, 2.5, 1.4), "SlabDark", bevel=0.25)       # keystone
    for sx in (-1, 1):
        b.box((sx * 5.6, 0, 1.6), (2.8, 2.8, 1.6), "SlabDark", bevel=0.3)
        b.box((sx * 5.6, 0, 2.55), (2.4, 2.4, 0.4), "Slab", bevel=0.12)
    K.board(b, (0, -0.4, RC + RR + 2.35), 7.0, 1.8, trim="SlabDark", depth=0.4, group=name + "_Sign",
            face="NavyDark")
    _membrane(b, name, "NavyDark", alpha=0.25)
    b.set_group(name + "__Locked")
    r = RR - 0.2
    for a in (45, 135):
        aa = math.radians(a)
        d = Vector((math.cos(aa), 0, math.sin(aa)))
        _chain(b, c - d * r + Vector((0, -0.45, 0)), c + d * r + Vector((0, -0.45, 0)), "SteelDark", link=0.8)
    _padlock(b, c + Vector((0, -0.75, -0.2)), body="SteelDark", shackle="Steel", r=1.0)
    b.set_group(b.name)
    _swirl(b, name, ("NeonCyan", "NeonWhite"))
    b.meta["render"] = dict(view=(0.35, -1.0, 0.2))
