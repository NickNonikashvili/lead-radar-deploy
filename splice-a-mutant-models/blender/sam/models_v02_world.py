"""v0.2 world pieces: Splice Lab island machines, travel / quest / island signs, the Feral Wilds
(area signs, boss arenas, Shore / Jungle / Crater decor) and the v0.2 game-pass icon props.

Conventions as everywhere else: 1 unit = 1 stud, Z up, the front faces -Y, the model stands on
z = 0 and is centred. Parts meant for a SurfaceGui are plain flat boxes in their own group
("<Model>_Sign", "_Timer", "_Board") so the GUI goes straight on their front side.
"""
import math
import os
import random

import bmesh
import bpy
from mathutils import Vector

from .core import model, align, catmull, rounded_rect_poly, star_poly, circle_poly
from .models_world import panel, cute_blob, helix
from .models_items import _text, _outlined_text, _badge, _pod, _sparkle, _crescent_poly, ICON_VIEW, BOLT
from .models_decor import flatten, blob_poly, flower_poly

LAB = "LabIsland"
WILDS = "Wilds"
DECOR = "Decor"
PASS = "PassIcons"

FONT_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fonts",
                         "TitanOne-Regular.ttf")

# rarity colours (Config.Rarities, matched to the palette)
RARITY_COLS = (("Common", "Grey"), ("Uncommon", "Green"), ("Rare", "Blue"), ("Epic", "Purple"),
               ("Legendary", "Gold"), ("Mythic", "HotPink"))


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------
def _titan():
    if os.path.exists(FONT_PATH):
        return bpy.data.fonts.load(FONT_PATH, check_existing=True)
    return None


def _tt(m, string, loc, size, depth, color, rot=(90, 0, 0), bevel=0.03, offset=0.0, res=3, cls="paint"):
    """Titan One text, low curve resolution (signs are seen from afar)."""
    cu = bpy.data.curves.new("txt", "FONT")
    cu.body = string
    cu.size = size
    cu.extrude = depth / 2
    cu.bevel_depth = bevel
    cu.bevel_resolution = 1 if bevel > 0 else 0
    cu.offset = offset
    cu.resolution_u = res
    cu.align_x = "CENTER"
    cu.align_y = "CENTER"
    f = _titan()
    if f:
        cu.font = f
    ob = bpy.data.objects.new("txt", cu)
    m.coll.objects.link(ob)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    bpy.data.objects.remove(ob)
    bpy.data.curves.remove(cu)
    bm = bmesh.new()
    bm.from_mesh(me)
    bpy.data.meshes.remove(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bm.normal_update()
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4],
                          quad_method="BEAUTY", ngon_method="EAR_CLIP")
    m._xf(bm, loc, rot)
    return m._emit(bm, color, cls, 1.0, smooth=False)


def _tt_outlined(m, string, loc, size, depth, color, outline, back=0.12, thick=0.06):
    x, y, z = loc
    _tt(m, string, (x, y, z), size, depth, color)
    _tt(m, string, (x, y + back, z), size, depth * 0.8, outline, bevel=0.0, offset=thick)


def ribbon(m, pts, widths, color, up=(0, 0, 1), thick=0.07, cls="paint"):
    """A thin leaf-like strip along pts (world space); widths per point. The flat side faces `up`."""
    pts = [Vector(p) for p in pts]
    n = len(pts)
    if not hasattr(widths, "__len__"):
        widths = [widths] * n
    bm = bmesh.new()
    rows = []
    for i, p in enumerate(pts):
        if i == 0:
            t = pts[1] - pts[0]
        elif i == n - 1:
            t = pts[-1] - pts[-2]
        else:
            t = pts[i + 1] - pts[i - 1]
        t.normalize()
        s = t.cross(Vector(up))
        if s.length < 1e-6:
            s = t.orthogonal()
        s.normalize()
        nrm = s.cross(t).normalized()
        w = max(widths[i], 0.02) / 2
        h = thick / 2
        rows.append([bm.verts.new(p + s * w + nrm * h), bm.verts.new(p - s * w + nrm * h),
                     bm.verts.new(p - s * w - nrm * h), bm.verts.new(p + s * w - nrm * h)])
    for a, b in zip(rows[:-1], rows[1:]):
        for k in range(4):
            k2 = (k + 1) % 4
            bm.faces.new((a[k], a[k2], b[k2], b[k]))
    bm.faces.new(rows[0][::-1])
    bm.faces.new(rows[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return m._emit(bm, color, cls, 1.0, smooth=True)


def leaf_widths(n, wmax, tip=0.03, base=0.25):
    out = []
    for i in range(n):
        t = i / (n - 1)
        out.append(max(tip, wmax * (base + (1 - base) * math.sin(math.pi * min(t * 1.08, 1.0)))
                       * (1 - t * 0.15)))
    out[-1] = tip
    return out


def arc_pts(start, direction, length, rise, droop, n=8):
    """Points from start outward along a horizontal direction, rising then drooping."""
    s = Vector(start)
    d = Vector((direction[0], direction[1], 0)).normalized()
    pts = []
    for i in range(n):
        t = i / (n - 1)
        pts.append(s + d * (length * t) + Vector((0, 0, rise * t - droop * t * t)))
    return pts


def pie_poly(r0, r1, a0, a1, n=10):
    """Annular sector in the XY plane (angles in degrees)."""
    out = [(math.cos(math.radians(a0 + (a1 - a0) * i / n)) * r1,
            math.sin(math.radians(a0 + (a1 - a0) * i / n)) * r1) for i in range(n + 1)]
    inner = [(math.cos(math.radians(a1 - (a1 - a0) * i / 3)) * r0,
              math.sin(math.radians(a1 - (a1 - a0) * i / 3)) * r0) for i in range(4)]
    return out + inner


def on_ellipsoid(c, r, theta, phi, push=0.0):
    """Point on an ellipsoid (r = (rx, ry, rz)); theta around Z, phi from the equator up."""
    d = Vector((math.cos(theta) * math.cos(phi), math.sin(theta) * math.cos(phi), math.sin(phi)))
    p = Vector((d.x * r[0], d.y * r[1], d.z * r[2]))
    n = Vector((d.x / r[0], d.y / r[1], d.z / r[2])).normalized()
    return Vector(c) + p + n * push


def screen_board(m, group, loc, w, h, frame="LabTeal", screen="Screen", depth=0.3):
    """Framed board; the inner flat face (own group) takes a SurfaceGui on Front."""
    x, y, z = loc
    m.extrude(rounded_rect_poly(w + 0.5, h + 0.5, 0.3), depth, frame, loc=(x, y, z), rot=(90, 0, 0),
              bevel=0.08, bseg=2)
    panel(m, group, (x, y - depth / 2 - 0.04, z), (w, 0.1, h), screen)


# ==========================================================================
# SPLICE LAB ISLAND
# ==========================================================================
@model("Lab_SpinWheel", LAB,
       "The Mutant Wheel (spin / gacha machine) for the Splice Lab plaza, ~10.1 wide x 6.1 deep x 13.4 tall; "
       "replaces World.buildLab's 'Spin' machine (Config.Islands.Lab, c + (-17, 0, 6), facing the plaza centre). "
       "Six equal segments in the rarity colours (Common grey, Uncommon green, Rare blue, Epic purple, "
       "Legendary gold, Mythic pink) - decorative, the real odds are on the Sign. "
       "Lab_SpinWheel_Wheel (+ its __Neon_Star bulb ring) = the wheel: hub at (0, -0.5, 6.5), symmetric about the "
       "hub so the MeshPart pivot IS the axle; weld the neon part to it and rotate about the part's LookVector axis "
       "(Blender Y). Lab_SpinWheel_Pointer = the flapper at the top (wobble it as segments pass). "
       "Lab_SpinWheel_Sign = flat screen on the console front (SurfaceGui on its front side: odds with luck applied, "
       "price, free-spin timer). Lab_SpinWheel_Button = big red button on the console (ProximityPrompt 'Spin').")
def lab_spin_wheel(m):
    G = "Lab_SpinWheel"
    HZ, R, WY = 6.5, 4.0, -0.1          # hub height, wheel radius, wheel back plane
    # platform
    m.extrude(rounded_rect_poly(9.0, 5.8, 1.3), 0.6, "LabWhite", loc=(0, -0.1, 0.3), bevel=0.2, bseg=2)
    m.extrude(rounded_rect_poly(9.2, 6.0, 1.35), 0.2, "LabTeal", loc=(0, -0.1, 0.3), bevel=0.06)
    for x in (-3.4, -1.7, 1.7, 3.4):
        m.sphere((x, -3.08, 0.3), 0.15, "Star", cls="neon", segs=10, rings=6)
    # column + axle behind the wheel
    m.box((0, 1.15, 0.6 + (HZ - 0.6) / 2), (1.7, 1.3, HZ - 0.6), "LabWhite", bevel=0.4)
    m.box((0, 1.15, 1.0), (2.3, 1.8, 0.8), "LabTeal", bevel=0.3)
    m.box((0, 1.15, HZ - 1.6), (1.9, 1.5, 0.35), "LabTeal", bevel=0.12)
    m.cyl((0, 0.55, HZ), 0.42, 0.7, "Steel", rot=(90, 0, 0), segs=20)
    # frame ring behind the wheel + bracket down to the column
    m.torus((0, 0.3, HZ), R + 0.75, 0.3, "LabTeal", rot=(90, 0, 0), segs=48, rsegs=10)
    m.box((0, 0.65, HZ - R - 0.6), (1.0, 0.9, 1.0), "LabTeal", bevel=0.25)
    for a in (35, 145):
        c = Vector((math.cos(math.radians(a)) * (R + 0.75), 0.3, HZ + math.sin(math.radians(a)) * (R + 0.75)))
        m.sphere(c, 0.42, "LabWhite", segs=14, rings=8)
    # marquee with SPIN on top of the frame
    mz = HZ + R + 1.85
    m.box((0, 0.3, HZ + R + 0.9), (0.8, 0.6, 0.6), "LabTeal", bevel=0.15)
    m.extrude(rounded_rect_poly(5.6, 2.0, 0.7), 0.4, "PurpleDark", loc=(0, 0.3, mz), rot=(90, 0, 0),
              bevel=0.1, bseg=2)
    m.extrude(rounded_rect_poly(5.1, 1.55, 0.55), 0.2, "Star", loc=(0, 0.06, mz), rot=(90, 0, 0), bevel=0.05)
    _tt_outlined(m, "SPIN", (0, -0.12, mz - 0.02), 1.25, 0.25, "HotPink", "PurpleDark", back=0.1, thick=0.05)
    for sx in (-1, 1):
        m.star((sx * 3.25, 0.15, mz + 0.55), 0.48, 0.2, "Yellow", rot=(90, 0, sx * -10))
        m.sphere((sx * 2.55, 0.05, mz - 1.0), 0.14, "HotPink", cls="neon", segs=10, rings=6)
    # ---------------- the wheel (one rigid group, symmetric about the hub) ----------------
    m.set_group(G + "_Wheel")
    m.cyl((0, WY, HZ), R + 0.05, 0.45, "LabWhite", rot=(90, 0, 0), segs=48, bevel=0.1)
    for k, (_, col) in enumerate(RARITY_COLS):
        a0 = 90 + 60 * k + 1.6
        a1 = 90 + 60 * (k + 1) - 1.6
        m.extrude(pie_poly(0.95, R - 0.22, a0, a1, 12), 0.14, col, loc=(0, WY - 0.5, HZ), rot=(90, 0, 0))
        am = math.radians((a0 + a1) / 2)
        c = (math.cos(am) * 2.6, WY - 0.6, HZ + math.sin(am) * 2.6)
        _sparkle(m, c, 0.42, "EyeWhite", rot=(90, 0, 0))
    m.torus((0, WY - 0.25, HZ), R, 0.3, "Gold", rot=(90, 0, 0), segs=48, rsegs=10)
    for k in range(18):
        a = 2 * math.pi * (k + 0.5) / 18
        m.sphere((math.cos(a) * R, WY - 0.52, HZ + math.sin(a) * R), 0.16, "Star", cls="neon", segs=10, rings=6)
    m.cyl((0, WY - 0.45, HZ), 0.95, 0.3, "Gold", rot=(90, 0, 0), segs=28, bevel=0.1)
    m.star((0, WY - 0.82, HZ), 0.62, 0.2, "Star", rot=(90, 0, 0), bevel=0.04)
    # pointer (flapper) at 12 o'clock
    m.set_group(G + "_Pointer")
    tip = [(0.0, -0.75), (0.55, 0.35), (0.42, 0.62), (0.0, 0.78), (-0.42, 0.62), (-0.55, 0.35)]
    m.extrude(tip, 0.35, "Red", loc=(0, WY - 0.75, HZ + R + 0.1), rot=(90, 0, 0), bevel=0.08, bseg=2)
    m.set_group(G)
    m.cyl((0, 0.3, HZ + R + 0.5), 0.17, 1.45, "Gold", rot=(90, 0, 0), segs=12)
    m.sphere((0, -1.15, HZ + R + 0.5), 0.22, "Gold", segs=10, rings=6)
    # console with the screen and the big button
    m.set_group(G)
    m.box((0, -2.05, 1.5), (3.6, 1.6, 1.8), "LabWhite", bevel=0.3)
    m.box((0, -2.05, 2.45), (3.8, 1.8, 0.2), "LabTeal", bevel=0.08)
    m.set_group(G + "_Sign")
    m.box((0, -2.9, 1.4), (3.0, 0.1, 1.15), "Screen", bevel=0.03, bseg=1)
    m.set_group(G + "_Button")
    m.cyl((0.9, -2.05, 2.55), 0.55, 0.18, "Steel", segs=20, bevel=0.05)
    m.lathe([(0.0, 2.72), (0.48, 2.72), (0.48, 2.86), (0.4, 3.02), (0.0, 3.08)], "Red", loc=(0.9, -2.05, 0), segs=20)
    m.set_group(G)
    m.sphere((-0.95, -2.05, 2.7), 0.2, "HotPink", cls="neon", segs=10, rings=6)
    m.sphere((-0.4, -2.05, 2.7), 0.2, "Cyan", cls="neon", segs=10, rings=6)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.35))


@model("Shop_DealerStall", LAB,
       "The Mutant Dealer booth (Config.Dealer: 4 slots, same stock on every server, new stock every hour), "
       "~19.2 wide x 7.2 deep x 11.3 tall. Goes next to the Specimen Shop in the Splice Lab plaza. "
       "Shop_DealerStall_Slot1..Slot4 = the velvet pedestal tops, left to right, top surface at z = 2.14, centres "
       "x = -5.7, -1.9, 1.9, 5.7, y = -0.4 (stand the stock mutants there, scale ~0.75; positions also in "
       "manifest meta 'slots'). Shop_DealerStall_Tag1..Tag4 = price tags on the pedestal fronts (SurfaceGui "
       "on the front side). Shop_DealerStall_Timer = screen strip under the sign (SurfaceGui on its front side: 'New stock "
       "in 23:10'). Shop_DealerStall_Sign = the DEALER sign board with the top-hat emblem.")
def shop_dealer_stall(m):
    G = "Shop_DealerStall"
    # deck
    m.box((0, 0.1, 0.2), (16.6, 6.8, 0.4), "WoodDark", bevel=0.12)
    for x in range(-7, 8, 2):
        m.box((x, -3.42, 0.2), (1.8, 0.08, 0.3), "Wood", bevel=0.02)
    # back wall with star lights
    m.box((0, 3.0, 3.9), (16.2, 0.5, 7.0), "VoidPurple", bevel=0.15)
    m.box((0, 2.72, 0.75), (16.2, 0.12, 0.7), "PurpleDark", bevel=0.05)
    m.box((0, 2.72, 7.2), (16.2, 0.14, 0.35), "Gold", bevel=0.05)
    rnd = random.Random(7)
    for _ in range(14):
        x, z = rnd.uniform(-7.4, 7.4), rnd.uniform(3.4, 6.1)
        m.star((x, 2.72, z), rnd.uniform(0.18, 0.32), 0.08, "Star", rot=(90, 0, rnd.uniform(-20, 20)), cls="neon")
    m.extrude(_crescent_poly(1.0, -0.45, 0.2, 0.85), 0.14, "GoldLight", loc=(6.3, 2.7, 5.4), rot=(90, 0, 0),
              scale=(0.75, 0.75, 1))
    # pedestals
    slots = []
    for i, x in enumerate((-5.7, -1.9, 1.9, 5.7)):
        y = -0.4
        m.cyl((x, y, 0.4), 1.15, 1.2, "OffWhite", r2=0.95, segs=24, bevel=0.08)
        m.torus((x, y, 0.62), 1.1, 0.12, "Gold", segs=24, rsegs=6)
        m.cyl((x, y, 1.6), 1.25, 0.32, "Gold", segs=24, bevel=0.1)
        m.set_group(G + "_Slot%d" % (i + 1))
        m.cyl((x, y, 1.92), 1.2, 0.22, "PurpleDark", segs=28, bevel=0.07)
        m.set_group(G + "_Tag%d" % (i + 1))
        m.box((x, y - 1.22, 1.05), (1.5, 0.1, 0.55), "Cream", bevel=0.04, bseg=1)
        m.set_group(G)
        for sx in (-1, 1):
            m.sphere((x + sx * 1.0, y - 0.62, 1.78), 0.13, "Star", cls="neon", segs=8, rings=5)
        slots.append([x, y, 2.14])
    m.meta["slots"] = slots
    # crystal ball on a little table (front left)
    m.cyl((-7.4, -2.5, 0.4), 0.25, 1.4, "WoodDark", segs=10)
    m.cyl((-7.4, -2.5, 1.8), 0.6, 0.14, "Wood", segs=16, bevel=0.04)
    m.cyl((-7.4, -2.5, 1.94), 0.36, 0.22, "Gold", r2=0.28, segs=16)
    m.sphere((-7.4, -2.5, 2.62), 0.55, "Crystal", cls="glass", alpha=0.45, segs=20, rings=12)
    m.sphere((-7.4, -2.5, 2.62), 0.22, "Violet", cls="neon", segs=10, rings=6)
    # twisted front posts
    for sx in (-1, 1):
        x = sx * 7.75
        m.cyl((x, -3.05, 0.4), 0.3, 6.3, "Gold", segs=14)
        pts = [(x + 0.31 * math.cos(a * 0.7854), -3.05 + 0.31 * math.sin(a * 0.7854), 0.5 + a * 0.16)
               for a in range(38)]
        m.tube(pts, 0.1, "PurpleDark", sides=5)
        m.sphere((x, -3.05, 6.75), 0.32, "Gold", segs=12, rings=8)
        # velvet drapes, tied back
        for k in range(3):
            dx = sx * (0.35 + k * 0.38)
            drape = catmull([(x + dx, -2.75 + k * 0.05, 6.4), (x + dx * 1.4, -2.7, 3.2),
                             (x + dx * 0.9, -2.75, 2.2), (x + dx * 1.3, -2.8, 0.45)], 4)
            nd = len(drape)
            m.tube(drape, [0.26 + 0.06 * math.sin(math.pi * i / (nd - 1)) for i in range(nd)], "VoidPurple",
                   sides=8)
        m.torus((x + sx * 0.6, -2.72, 2.4), 0.55, 0.09, "Gold", rot=(90, 0, 0), segs=16, rsegs=6,
                scale=(1, 1, 0.6))
    # canopy: stripes sloping down to the front, scalloped edge, star-light string
    for i in range(8):
        x = -7.0 + i * 2.0
        col = "PurpleDark" if i % 2 == 0 else "GoldLight"
        m.box((x, -0.1, 7.15), (2.0, 6.6, 0.25), col, rot=(9, 0, 0), bevel=0.06)
        half = [(math.cos(a) * 1.0, math.sin(a) * 0.6) for a in [math.pi + math.pi * k / 10 for k in range(11)]]
        m.extrude(half, 0.2, col, loc=(x, -3.34, 6.56), rot=(90, 0, 0))
    m.tube([(-8.05, -3.38, 6.56), (8.05, -3.38, 6.56)], 0.15, "Gold", sides=10)
    for k in range(9):
        x = -7.0 + k * 1.75
        m.sphere((x, -3.55, 5.92 + 0.12 * math.cos(k * 1.3)), 0.15, "Star" if k % 2 else "HotPink", cls="neon",
                 segs=8, rings=5)
    # sign with a top hat
    m.set_group(G + "_Sign")
    m.extrude(rounded_rect_poly(7.0, 2.3, 0.8), 0.32, "PurpleDark", loc=(0, -1.6, 9.0), rot=(90, 0, 0),
              bevel=0.08, bseg=2)
    m.extrude(rounded_rect_poly(6.45, 1.8, 0.6), 0.2, "VoidPurple", loc=(0, -1.8, 9.0), rot=(90, 0, 0),
              bevel=0.05)
    _tt(m, "DEALER", (0, -1.96, 9.0), 1.1, 0.24, "Gold", bevel=0.03)
    for sx in (-1, 1):
        m.star((sx * 3.85, -1.75, 9.55), 0.42, 0.18, "Star", rot=(90, 0, sx * -14))
    hb = Vector((2.4, -1.6, 10.2))
    m.cyl(hb, 0.95, 0.12, "Black", segs=24, bevel=0.04)
    m.cyl(hb + Vector((0, 0, 0.1)), 0.58, 1.0, "Black", r2=0.62, segs=24, bevel=0.08)
    m.cyl(hb + Vector((0, 0, 0.12)), 0.61, 0.26, "HotPink", segs=24)
    m.star(hb + Vector((0, -0.6, 0.25)), 0.22, 0.1, "Gold", rot=(90, 0, 0))
    m.set_group(G + "_Timer")
    m.box((0, -1.72, 7.45), (4.4, 0.1, 0.8), "Screen", bevel=0.03, bseg=1)
    m.set_group(G)
    m.box((0, -1.58, 7.45), (4.8, 0.2, 1.1), "Gold", bevel=0.06)
    for sx in (-1, 1):
        m.box((sx * 2.0, -1.4, 8.1), (0.25, 0.25, 1.1), "Gold", bevel=0.05)
    m.meta["render"] = dict(view=(0.45, -1.0, 0.3))


@model("World_TravelPad", LAB,
       "Travel pad (disc radius 4.5, like World.travelPad) with a glowing ring, swirl chevrons, two hovering rings "
       "and a sign post behind it. ~9.3 wide x 10.3 deep x 7.9 tall; one per destination on every island "
       "(Lab: to Sim / Wilds; Sim: to Lab / Wilds; Wilds: to Lab / Sim). World_TravelPad_Pad (+ __Neon ring) = "
       "the pad top at z = 0.8 (put the ProximityPrompt 'Travel' here; tint the neon part per destination). "
       "World_TravelPad_Sign = destination board on the post (SurfaceGui on its front side: '-> Feral Wilds (Lv. 5+)'). "
       "World_TravelPad_Rings = two hovering neon rings (bob / spin them).")
def world_travel_pad(m):
    G = "World_TravelPad"
    m.cyl((0, 0, 0), 4.5, 0.55, "LabWhite", segs=48, bevel=0.18)
    m.torus((0, 0, 0.3), 4.5, 0.13, "LabTeal", segs=48, rsegs=6)
    for k in range(8):
        a = 2 * math.pi * k / 8
        m.sphere((math.cos(a) * 4.52, math.sin(a) * 4.52, 0.3), 0.16, "Star", cls="neon", segs=8, rings=5)
    m.set_group(G + "_Pad")
    m.cyl((0, 0, 0.5), 3.75, 0.3, "LabTealLight", segs=48, bevel=0.08)
    m.torus((0, 0, 0.8), 3.35, 0.13, "SlimeMint", cls="neon", segs=48, rsegs=6)
    chev = [(-0.45, 0.42), (0.1, 0.42), (0.55, 0.0), (0.1, -0.42), (-0.45, -0.42), (0.0, 0.0)]
    for k in range(8):
        a = 2 * math.pi * k / 8
        p = (math.cos(a) * 2.35, math.sin(a) * 2.35, 0.82)
        m.extrude(chev, 0.06, "LabTeal", loc=p, rot=(0, 0, math.degrees(a) + 90))
    m.star((0, 0, 0.83), 0.9, 0.08, "Star", cls="neon")
    m.set_group(G + "_Rings")
    m.torus((0, 0, 3.0), 2.9, 0.09, "SlimeMint", cls="neon", segs=40, rsegs=6)
    m.torus((0, 0, 4.6), 2.2, 0.08, "Cyan", cls="neon", segs=40, rsegs=6)
    # sign post behind the pad
    m.set_group(G)
    m.cyl((0, 5.0, 0), 0.6, 0.35, "LabTeal", segs=16, bevel=0.1)
    m.box((0, 5.0, 3.0), (0.5, 0.5, 5.6), "LabWhite", bevel=0.18)
    screen_board(m, G + "_Sign", (0, 4.85, 6.4), 5.2, 1.5, frame="LabTeal", screen="OffWhite", depth=0.35)
    m.sphere((0, 5.0, 7.55), 0.3, "SlimeMint", cls="neon", segs=12, rings=8)
    m.meta["render"] = dict(view=(0.4, -1.0, 0.6))


@model("World_QuestBoard", LAB,
       "Quest board (Blox Fruits style) for the Mutant Simulator and the Feral Wilds (World.questBoard), "
       "~9.7 wide x 3.3 deep x 9.3 tall: wooden notice board on two posts under a little roof, pinned notes, "
       "QUESTS header and a lantern. World_QuestBoard_Board = the clean cream poster in the middle, 4.6 x 3.4 "
       "(SurfaceGui on its front side, and the ProximityPrompt 'Quests'); the notes around it are decoration.")
def world_quest_board(m):
    G = "World_QuestBoard"
    for sx in (-1, 1):
        m.box((sx * 3.75, 0.1, 3.8), (0.7, 0.7, 7.6), "WoodDark", bevel=0.12)
        m.cyl((sx * 3.75, 0.1, 0), 0.6, 0.3, "StoneDark", segs=10, bevel=0.08)
        flatten(m.sphere((sx * 3.75, 0.05, 0.05), (0.9, 0.7, 0.3), "GrassDark", segs=12, rings=6), 0.0)
    m.box((0, 0.1, 3.9), (7.9, 0.45, 5.6), "Wood", bevel=0.14)
    m.box((0, -0.12, 3.9), (7.1, 0.12, 4.8), "Tan", bevel=0.04)
    m.set_group(G + "_Board")
    m.box((0, -0.24, 3.75), (4.6, 0.08, 3.4), "Cream", bevel=0.02, bseg=1)
    m.set_group(G)
    notes = [(-3.0, 5.3, "OffWhite", 8), (-2.95, 3.7, "Yellow", -6), (-3.0, 2.2, "Pink", 5),
             (3.0, 5.2, "Sky", -7), (3.0, 3.6, "OffWhite", 6), (2.95, 2.1, "LeafLight", -4)]
    for x, z, col, rz in notes:
        m.box((x, -0.22, z), (1.0, 0.05, 1.2), col, rot=(0, rz, 0), bevel=0.02, bseg=1)
        m.sphere((x, -0.3, z + 0.42), 0.1, "Red", segs=8, rings=5)
        for k in range(2):
            m.box((x, -0.255, z + 0.05 - k * 0.3), (0.6, 0.02, 0.06), "Grey", rot=(0, rz, 0), bevel=0.0)
    # header plank + roof
    m.box((0, -0.05, 7.15), (6.2, 0.4, 1.3), "WoodLight", bevel=0.12)
    _tt_outlined(m, "QUESTS", (0, -0.32, 7.13), 0.85, 0.22, "Yellow", "OrangeDark", back=0.1, thick=0.05)
    for sx in (-1, 1):
        m.box((sx * 2.25, 0.1, 8.25), (4.8, 2.3, 0.3), "Red" if sx < 0 else "RedDark", rot=(0, sx * 20, 0),
              bevel=0.1)
    m.tube([(-0.2, 0.1, 9.0), (0.2, 0.1, 9.0)], 0.22, "WoodDark", sides=8)
    m.cyl((0, -1.05, 9.0), 0.22, 0.95, "WoodDark", rot=(90, 0, 0), segs=8)
    m.sphere((0, 0.1, 9.05), 0.28, "Gold", segs=10, rings=6)
    # lantern on a bracket
    m.box((4.35, -0.35, 6.3), (0.9, 0.18, 0.18), "WoodDark", bevel=0.05)
    m.tube([(4.7, -0.35, 6.3), (4.7, -0.35, 5.9)], 0.04, "SteelDark", sides=6)
    m.cyl((4.7, -0.35, 5.0), 0.34, 0.12, "Charcoal", segs=12)
    m.cyl((4.7, -0.35, 5.12), 0.28, 0.6, "Star", cls="neon", segs=12)
    m.cyl((4.7, -0.35, 5.72), 0.36, 0.18, "Charcoal", r2=0.18, segs=12)
    # rolled scroll on the header
    m.cyl((-3.4, -0.35, 7.15), 0.28, 1.1, "Cream", rot=(0, 90, 0), segs=14)
    m.cyl((-3.4, -0.35, 7.15), 0.32, 0.1, "RedDark", rot=(0, 90, 0), segs=14)
    m.meta["render"] = dict(view=(0.4, -1.0, 0.25))


@model("World_IslandSign", LAB,
       "Big welcome sign for an island arrival point (one per island: 'SPLICE LAB', 'MUTANT SIMULATOR', "
       "'FERAL WILDS'), ~15.8 wide x 3.1 deep x 11.9 tall: two lab pillars with glowing tops, a framed board, a DNA "
       "ornament and flower beds. World_IslandSign_Sign = the flat cream board, 11 x 3, centre z = 6.6 "
       "(SurfaceGui on its front side for the island name and its level range).")
def world_island_sign(m):
    G = "World_IslandSign"
    for sx in (-1, 1):
        x = sx * 6.4
        m.extrude(flower_poly(1.6, 5, 30), 0.4, "GrassDark", loc=(x, 0, 0.2), bevel=0.1)
        m.box((x, 0, 4.5), (1.4, 1.4, 9.0), "LabWhite", bevel=0.35)
        m.box((x, 0, 0.6), (1.9, 1.9, 1.2), "LabTeal", bevel=0.3)
        m.box((x, 0, 8.7), (1.8, 1.8, 0.5), "LabTeal", bevel=0.15)
        m.sphere((x, 0, 9.55), 0.62, "SlimeMint", cls="neon", segs=16, rings=10)
        for k, col in enumerate(("Pink", "Yellow", "Violet", "Sky")):
            a = math.radians(-60 + k * 40)
            p = (x + math.cos(a) * 1.25, math.sin(a) * 1.25 - 0.2, 0.62)
            m.cyl((p[0], p[1], 0.35), 0.05, 0.3, "Leaf", segs=6)
            m.extrude(flower_poly(0.32, 5, 20), 0.1, col, loc=p)
            m.sphere((p[0], p[1], 0.7), 0.1, "Yellow", segs=8, rings=5)
    # board between the pillars
    m.extrude(rounded_rect_poly(12.0, 3.9, 0.7), 0.45, "LabTeal", loc=(0, 0.05, 6.6), rot=(90, 0, 0),
              bevel=0.12, bseg=2)
    m.set_group(G + "_Sign")
    m.box((0, -0.24, 6.6), (11.0, 0.1, 3.0), "Cream", bevel=0.03, bseg=1)
    m.set_group(G)
    for x in (-5.6, 5.6):
        for z in (5.25, 7.95):
            m.sphere((x, -0.22, z), 0.13, "LabWhite", segs=8, rings=5)
    # ornament on top
    m.lathe([(0.0, 8.5), (1.2, 8.5), (1.05, 8.75), (0.0, 8.8)], "LabWhite", segs=24)
    helix(m, (0, 0, 8.8), (0, 0, 11.2), 0.42, 1.3, 0.11, rungs=5, steps=28)
    m.star((0, 0, 11.45), 0.45, 0.18, "Star", rot=(90, 0, 0))
    for sx in (-1, 1):
        m.star((sx * 3.0, -0.05, 9.0), 0.38, 0.16, "Yellow", rot=(90, 0, sx * -15))
    m.meta["render"] = dict(view=(0.35, -1.0, 0.25))


@model("Shop_StoreStall", LAB,
       "The Robux Store booth for the Lucky Plaza (east end of the Splice Lab island), ~15.8 wide x 7.2 deep x "
       "13.6 tall: blue-and-white awning, a big faceted gem on the STORE sign, and three counter displays: a gift "
       "box (game passes), a potion (boosts) and a mini wheel (spins). Opens the Store panel. "
       "Shop_StoreStall_Sign = the STORE sign board. Shop_StoreStall_Screen = the screen on the back wall "
       "(SurfaceGui on its front side: today's featured deal). Shop_StoreStall_Tag1..Tag3 = labels in front of the "
       "three displays, left to right (SurfaceGui on its front side: 'Passes', 'Boosts', 'Spins'). "
       "Shop_StoreStall_Counter = the counter top (put the ProximityPrompt 'Store' here).")
def shop_store_stall(m):
    G = "Shop_StoreStall"
    W = 13.0
    # deck and counter
    m.box((0, 0.1, 0.2), (15.0, 6.6, 0.4), "WoodDark", bevel=0.12)
    for x in range(-7, 8, 2):
        m.box((x, -3.22, 0.2), (1.8, 0.08, 0.3), "Wood", bevel=0.02)
    m.box((0, -0.7, 1.95), (W, 3.0, 3.1), "Blue", bevel=0.2)
    for x in (-4.3, 0.0, 4.3):
        m.box((x, -2.22, 1.9), (3.7, 0.2, 2.2), "Sky", bevel=0.12)
    for x in (-4.3, 4.3):
        m.star((x, -2.36, 1.9), 0.6, 0.14, "Yellow", rot=(90, 0, 0))
    # gem emblem on the middle panel
    gem = [(0, 0.95), (0.7, 0.45), (0.45, -0.7), (-0.45, -0.7), (-0.7, 0.45)]
    m.extrude(gem, 0.16, "Cyan", loc=(0, -2.36, 1.85), rot=(90, 0, 0), bevel=0.04)
    m.set_group(G + "_Counter")
    m.box((0, -0.75, 3.7), (W + 0.6, 3.6, 0.42), "Cream", bevel=0.16)
    m.set_group(G)
    # three displays on the counter
    for i, x in enumerate((-4.3, 0.0, 4.3)):
        m.cyl((x, -0.9, 3.9), 1.05, 0.3, "Gold", segs=24, bevel=0.08)
        m.torus((x, -0.9, 4.2), 1.0, 0.08, "GoldLight", segs=24, rsegs=5)
        m.set_group(G + "_Tag%d" % (i + 1))
        m.box((x, -2.62, 3.45), (2.0, 0.1, 0.55), "OffWhite", bevel=0.04, bseg=1)
        m.set_group(G)
    # 1: gift box (passes)
    m.box((-4.3, -0.9, 4.95), (1.6, 1.6, 1.4), "HotPink", bevel=0.12)
    m.box((-4.3, -0.9, 4.95), (0.32, 1.66, 1.46), "Gold", bevel=0.05)
    m.box((-4.3, -0.9, 4.95), (1.66, 0.32, 1.46), "Gold", bevel=0.05)
    for sx in (-1, 1):
        m.torus((-4.3 + sx * 0.38, -0.9, 5.88), 0.36, 0.1, "Gold", rot=(90, 0, sx * 25), segs=16, rsegs=6)
    m.sphere((-4.3, -0.9, 5.78), 0.16, "GoldLight", segs=10, rings=6)
    # 2: boost potion
    m.lathe([(0, 4.2), (0.55, 4.22), (0.92, 4.6), (0.98, 5.1), (0.8, 5.55), (0.36, 5.8), (0.3, 6.25),
             (0.0, 6.25)], "Purple", loc=(0, -0.9, 0), segs=24)
    m.sphere((0, -1.55, 5.05), (0.38, 0.12, 0.3), "Violet", segs=12, rings=6)
    m.cyl((0, -0.9, 6.2), 0.34, 0.42, "Wood", segs=12, bevel=0.06)
    m.extrude(star_poly(0.36, 0.16, 5), 0.1, "Star", loc=(0, -1.86, 5.0), rot=(90, 0, 0))
    _sparkle(m, (0.9, -1.1, 6.3), 0.2)
    # 3: mini spin wheel
    for k, (_, col) in enumerate(RARITY_COLS):
        a0, a1 = 60 * k + 1, 60 * (k + 1) - 1
        m.extrude(pie_poly(0.12, 1.0, a0, a1, 8), 0.16, col, loc=(4.3, -0.9, 5.45), rot=(90, 0, 0))
    m.torus((4.3, -0.9, 5.45), 1.05, 0.09, "Gold", rot=(90, 0, 0), segs=28, rsegs=6)
    m.cyl((4.3, -0.82, 5.45), 0.2, 0.3, "Gold", rot=(90, 0, 0), segs=12)
    m.box((4.3, -0.75, 4.32), (0.7, 0.5, 0.3), "Gold", bevel=0.08)
    m.cone((4.3, -1.08, 6.58), 0.18, 0.4, "Red", rot=(180, 0, 0), segs=10)
    # posts: candy-striped fronts, plain backs
    for sx in (-1, 1):
        x = sx * 6.75
        m.cyl((x, -2.4, 3.9), 0.3, 4.15, "EyeWhite", segs=16)
        pts = [(x + 0.31 * math.cos(a * 0.7854), -2.4 + 0.31 * math.sin(a * 0.7854), 4.0 + a * 0.125)
               for a in range(34)]
        m.tube(pts, 0.09, "Blue", sides=5)
        m.cyl((x, 2.3, 0.4), 0.3, 8.8, "BlueDark", segs=16)
    # back wall with shelves of little gifts and the featured-deal screen
    m.box((0, 2.5, 4.6), (13.8, 0.4, 8.4), "Sky", bevel=0.14)
    m.box((0, 2.28, 0.75), (13.8, 0.12, 0.7), "BlueDark", bevel=0.05)
    m.box((0, 2.24, 6.2), (8.0, 0.3, 3.4), "Gold", bevel=0.12)
    m.set_group(G + "_Screen")
    m.box((0, 2.06, 6.2), (7.3, 0.1, 2.75), "Screen", bevel=0.03, bseg=1)
    m.set_group(G)
    rnd = random.Random(11)
    cols = ("HotPink", "Lime", "Yellow", "Violet", "Orange", "Cyan")
    for sx in (-1, 1):
        for z in (4.6, 6.6):
            m.box((sx * 5.6, 2.05, z), (2.4, 0.6, 0.14), "WoodLight", bevel=0.04, bseg=1)
            for j in range(2):
                c = cols[rnd.randrange(len(cols))]
                s = rnd.uniform(0.5, 0.7)
                bx = sx * 5.6 - 0.55 + j * 1.1
                m.box((bx, 2.0, z + 0.07 + s / 2), (s, s, s), c, bevel=0.06)
                m.box((bx, 2.0, z + 0.07 + s / 2), (0.12, s + 0.03, s + 0.03), "EyeWhite", bevel=0.02, bseg=1)
    # awning (blue and white stripes, tilted down to the front) with a scalloped edge and bulbs
    for i in range(7):
        x = -6.0 + i * 2.0
        col = "Blue" if i % 2 == 0 else "EyeWhite"
        m.box((x, -0.6, 8.55), (2.0, 6.0, 0.25), col, rot=(14, 0, 0), bevel=0.06)
        half = [(math.cos(a) * 1.0, math.sin(a) * 0.62) for a in [math.pi + math.pi * k / 12 for k in range(13)]]
        m.extrude(half, 0.2, col, loc=(x, -3.48, 7.83), rot=(90, 0, 0))
    m.tube([(-7.05, -3.5, 7.82), (7.05, -3.5, 7.82)], 0.17, "Gold", sides=12)
    for k in range(8):
        x = -6.1 + k * 1.74
        m.sphere((x, -3.65, 7.18 + 0.1 * math.cos(k * 1.4)), 0.15, "Star" if k % 2 else "Cyan", cls="neon",
                 segs=8, rings=5)
    # STORE sign with a big faceted gem on top
    m.set_group(G + "_Sign")
    m.extrude(rounded_rect_poly(6.6, 2.6, 0.7), 0.32, "BlueDark", loc=(0, -1.2, 10.25), rot=(90, 0, 0),
              bevel=0.08, bseg=2)
    m.extrude(rounded_rect_poly(6.05, 2.1, 0.55), 0.2, "Cream", loc=(0, -1.4, 10.25), rot=(90, 0, 0),
              bevel=0.05, bseg=2)
    _text(m, "STORE", (0, -1.56, 10.25), 1.15, 0.28, "Blue", bevel=0.03)
    m.set_group(G)
    for sx in (-1, 1):
        m.star((sx * 3.75, -1.35, 10.95), 0.45, 0.18, "Yellow", rot=(90, 0, sx * -12))
        m.box((sx * 2.2, -1.1, 8.75), (0.28, 0.28, 0.75), "Gold", bevel=0.06)
    m.cyl((0, -1.1, 11.55), 0.9, 0.3, "Gold", segs=20, bevel=0.08)
    m.lathe([(0.0, 11.85), (0.95, 12.75), (1.25, 13.15), (0.85, 13.55), (0.0, 13.6)], "Cyan",
            loc=(0, -1.1, 0), segs=8, smooth=False)
    _sparkle(m, (1.45, -1.5, 13.3), 0.28)
    _sparkle(m, (-1.3, -1.5, 12.4), 0.2)
    m.meta["render"] = dict(view=(0.5, -1.0, 0.3))


@model("Plaza_MarketArch", LAB,
       "Entrance arch over the street at each short end of the Splice Lab island, ~36.8 wide x 4.7 deep x 20.7 "
       "tall, opening 29 studs wide and 9.8 clear under the flags: two lab pillars topped with glowing goo orbs, "
       "rarity-coloured "
       "bunting, a DNA ornament on top. One model, two texts: 'MUTANT MARKET' (west end) and 'LUCKY PLAZA' (east "
       "end). Plaza_MarketArch_Sign = the cream board on the front, 22.6 x 3.4, centre z = 15.4 (SurfaceGui on its "
       "front side); Plaza_MarketArch_SignBack = the same board on the back (SurfaceGui on its back side), so the "
       "name reads from both directions.")
def plaza_market_arch(m):
    G = "Plaza_MarketArch"
    X = 16.0
    for sx in (-1, 1):
        x = sx * X
        m.extrude(flower_poly(2.4, 6, 30), 0.4, "GrassDark", loc=(x, 0, 0.2), bevel=0.1)
        m.box((x, 0, 0.75), (3.6, 3.6, 1.5), "LabTeal", bevel=0.35)
        m.cyl((x, 0, 1.5), 1.25, 11.4, "LabWhite", segs=24)
        for z in (3.4, 6.6, 9.8):
            m.torus((x, 0, z), 1.3, 0.2, "LabTeal", segs=24, rsegs=6)
        m.cyl((x, 0, 12.9), 1.7, 0.6, "LabTeal", segs=24, bevel=0.15)
        m.sphere((x, 0, 14.8), 1.35, "GlassTint", cls="glass", alpha=0.45, segs=20, rings=12)
        m.sphere((x, 0, 14.6), 0.95, "SlimeMint", cls="neon", segs=16, rings=10)
        m.torus((x, 0, 13.55), 1.25, 0.14, "Gold", segs=24, rsegs=6)
        for k, col in enumerate(("Pink", "Yellow", "Violet", "Sky", "Pink", "Yellow")):
            a = math.radians(30 + k * 60)
            p = (x + math.cos(a) * 2.05, math.sin(a) * 2.05, 0.62)
            m.cyl((p[0], p[1], 0.35), 0.05, 0.3, "Leaf", segs=6)
            m.extrude(flower_poly(0.32, 5, 20), 0.1, col, loc=p)
            m.sphere((p[0], p[1], 0.7), 0.1, "Yellow", segs=8, rings=5)
    # beam between the pillars, behind the board
    m.box((0, 0.35, 13.1), (2 * X - 2.0, 1.0, 0.9), "LabTeal", bevel=0.3)
    # board (front and back faces take the name)
    m.extrude(rounded_rect_poly(24.2, 4.8, 1.0), 0.7, "LabTeal", loc=(0, 0, 15.4), rot=(90, 0, 0),
              bevel=0.15, bseg=2)
    m.set_group(G + "_Sign")
    m.box((0, -0.4, 15.4), (22.6, 0.1, 3.4), "Cream", bevel=0.03, bseg=1)
    m.set_group(G + "_SignBack")
    m.box((0, 0.4, 15.4), (22.6, 0.1, 3.4), "Cream", bevel=0.03, bseg=1)
    m.set_group(G)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.sphere((sx * 11.6, sy * 0.38, 15.4), 0.16, "LabWhite", segs=8, rings=5)
        m.star((sx * 11.0, -0.1, 18.1), 0.6, 0.22, "Yellow", rot=(90, 0, sx * -15))
    # DNA ornament on top
    m.lathe([(0.0, 17.75), (1.3, 17.75), (1.15, 18.0), (0.0, 18.05)], "LabWhite", segs=24)
    helix(m, (0, 0, 18.05), (0, 0, 20.0), 0.42, 1.1, 0.11, rungs=4, steps=24)
    m.star((0, 0, 20.25), 0.45, 0.18, "Star", rot=(90, 0, 0))
    # bunting under the beam: a sagging string with rarity-coloured flags
    n = 15
    pts = []
    for i in range(n + 1):
        t = i / n
        x = -X + 1.4 + (2 * X - 2.8) * t
        pts.append((x, -0.25, 12.3 - 1.4 * math.sin(math.pi * t)))
    m.tube(pts, 0.05, "OffWhite", sides=6)
    flag_cols = ("Red", "Orange", "Yellow", "Green", "Blue", "Purple", "HotPink")
    for i in range(1, n):
        x, y, z = pts[i]
        m.extrude([(-0.55, 0.0), (0.55, 0.0), (0.0, -1.1)], 0.06, flag_cols[i % len(flag_cols)],
                  loc=(x, y - 0.06, z), rot=(90, 0, 0))
    m.meta["render"] = dict(view=(0.35, -1.0, 0.22))


# ==========================================================================
# FERAL WILDS
# ==========================================================================
@model("Wilds_AreaSign", WILDS,
       "Rustic area signpost for the Feral Wilds areas (Config.Areas: 'Shore · Lv. 1–10', 'Jungle · Lv. 10–25', "
       "'Crater · Lv. 25–40'); stand one at the edge of each area facing the path from the Lab. ~6.7 wide x 1.2 "
       "deep x 5.9 tall. Wilds_AreaSign_Sign = the plank board, 5.6 x 2.0, centre z = 4.2 (SurfaceGui "
       "on its front side).")
def wilds_area_sign(m):
    G = "Wilds_AreaSign"
    for sx, tilt in ((-1, -3), (1, 4)):
        m.cyl((sx * 2.7, 0, 0), 0.3, 5.6, "WoodDark", rot=(0, tilt, 0), segs=10)
        m.cone((sx * 2.7 + math.sin(math.radians(tilt)) * 5.6, 0, 5.55), 0.3, 0.35, "WoodDark", segs=10)
        flatten(m.sphere((sx * 2.7, 0, 0.05), (0.7, 0.6, 0.35), "GrassDark", segs=10, rings=6), 0.0)
    m.box((0, 0.05, 4.2), (6.3, 0.35, 2.5), "Wood", bevel=0.14)
    m.set_group(G + "_Sign")
    m.box((0, -0.17, 4.2), (5.6, 0.1, 2.0), "WoodLight", bevel=0.03, bseg=1)
    m.set_group(G)
    for sx in (-1, 1):
        m.torus((sx * 2.7, 0.05, 4.95), 0.4, 0.07, "Tan", rot=(90, 0, 0), segs=12, rsegs=5)
        m.torus((sx * 2.7, 0.05, 3.45), 0.4, 0.07, "Tan", rot=(90, 0, 0), segs=12, rsegs=5)
    # leaves sprouting from the top corners
    for sx in (-1, 1):
        for k in range(3):
            a = math.radians(90 + sx * (25 + k * 30))
            d = (math.cos(a), 0.15 * (k - 1))
            ribbon(m, arc_pts((sx * 2.9, 0.15, 5.4), d, 1.3, 0.7, 0.5, 6), leaf_widths(6, 0.45),
                   "Leaf" if k % 2 else "LeafLight", thick=0.05)
    m.meta["render"] = dict(view=(0.35, -1.0, 0.25))


@model("Wilds_BossAltar_BigGoo", WILDS,
       "Boss arena marker for Big Goo (Config.Bosses.BigGoo: Shore, Lv. 12, every 6 min, lives 4 min), radius ~14 "
       "(~30 wide x 31 deep x 6.7 tall): a ring of goo puddles, six slimy stone pillars and a countdown board at the "
       "back. Wilds_BossAltar_BigGoo_Spawn = the bubbling centre disc (radius 4, top z = 0.22): the boss spawns "
       "here. Wilds_BossAltar_BigGoo_Timer = board behind the arena (SurfaceGui on its front side: 'Big Goo in 2:41' / "
       "'BOSS FIGHT!'). Floor parts are thin (<= 0.25) so players and the boss walk over them; CanCollide off "
       "except pillars.")
def wilds_boss_big_goo(m):
    G = "Wilds_BossAltar_BigGoo"
    R = 12.6
    m.extrude(circle_poly(R - 1.2, 56), 0.08, "SlimeMintDark", loc=(0, 0, 0.04))
    for k in range(14):
        a = 2 * math.pi * k / 14
        m.extrude(blob_poly(2.3, 18, seed=k, wob=0.18), 0.14, "SlimeGreen" if k % 2 else "Bubble",
                  loc=(math.cos(a) * R, math.sin(a) * R, 0.07), rot=(0, 0, math.degrees(a)), bevel=0.05)
    for k in range(6):
        a = 2 * math.pi * (k + 0.5) / 6
        x, y = math.cos(a) * (R + 0.6), math.sin(a) * (R + 0.6)
        h = 4.4 + (k % 2) * 1.0
        m.cyl((x, y, 0), 1.25, 0.6, "StoneDark", segs=12, bevel=0.15)
        m.cyl((x, y, 0.5), 0.85, h, "Stone", r2=0.75, segs=12, bevel=0.1)
        cap = m.sphere((x, y, h + 0.55), (1.15, 1.15, 0.55), "SlimeGreen", segs=16, rings=8)
        flatten(cap, h + 0.25)
        for j in range(3):
            b = a + math.radians(-60 + j * 60)
            p0 = Vector((x + math.cos(b) * 0.85, y + math.sin(b) * 0.85, h + 0.35))
            L = (1.2, 2.0, 0.9)[j]
            m.tube([p0, p0 + Vector((0, 0, -L * 0.6)), p0 + Vector((0, 0, -L))], [0.2, 0.16, 0.12], "SlimeGreen",
                   sides=8)
            m.sphere(p0 + Vector((0, 0, -L - 0.08)), 0.19, "SlimeGreen", segs=10, rings=6)
        m.sphere((x, y, h + 1.0), 0.3, "Biomass", cls="neon", segs=10, rings=6)
    m.set_group(G + "_Spawn")
    m.cyl((0, 0, 0), 4.0, 0.22, "SlimeGreen", segs=40, bevel=0.06)
    m.set_group(G)
    m.torus((0, 0, 0.2), 4.0, 0.12, "Biomass", cls="neon", segs=40, rsegs=6)
    for x, y, r in ((1.2, -0.8, 0.45), (-1.5, 0.6, 0.35), (0.3, 1.7, 0.3), (-0.4, -2.2, 0.25), (2.4, 1.2, 0.28)):
        m.sphere((x, y, 0.22 + r * 0.4), r, "SlimeMintLight", cls="glass", alpha=0.55, segs=12, rings=8,
                 cut_below=0.22)
    # countdown board behind the arena
    for sx in (-1, 1):
        m.box((sx * 3.0, R + 2.6, 2.4), (0.6, 0.6, 4.8), "StoneDark", bevel=0.15)
        m.sphere((sx * 3.0, R + 2.6, 5.05), 0.5, "SlimeGreen", segs=12, rings=8)
    screen_board(m, G + "_Timer", (0, R + 2.6, 4.0), 5.2, 1.8, frame="SlimeMintDark", depth=0.35)
    m.meta["render"] = dict(view=(0.35, -1.0, 0.9), margin=1.0)


@model("Wilds_BossAltar_Abomination", WILDS,
       "Boss arena for The Abomination (Config.Bosses.Abomination: Crater, Lv. 40, every 12 min, lives 5 min), "
       "radius ~16 (~34 wide x 36 deep x 6.8 tall): a cracked stone ring with glowing purple runes, spiky rock "
       "clusters and a countdown board at the back. Wilds_BossAltar_Abomination_Spawn = centre disc (radius "
       "4.5, top z = 0.25). Wilds_BossAltar_Abomination_Timer = board behind the arena (SurfaceGui on its front side). "
       "Runes and cracks are Neon (pulse them while the boss is up).")
def wilds_boss_abomination(m):
    G = "Wilds_BossAltar_Abomination"
    R = 14.2
    m.extrude(circle_poly(R - 1.6, 56), 0.1, "StoneDark", loc=(0, 0, 0.05))
    rnd = random.Random(40)
    runes = [circle_poly(0.38, 12), star_poly(0.45, 0.2, 5), [(0, 0.45), (0.42, -0.3), (-0.42, -0.3)],
             [(x * 0.5, y * 0.5) for x, y in BOLT], star_poly(0.45, 0.12, 4)]
    for k in range(16):
        a0, a1 = 360 * k / 16 + 1.4, 360 * (k + 1) / 16 - 1.4
        h = 0.45 + rnd.uniform(0, 0.25)
        m.extrude(pie_poly(R - 1.5, R + 1.4, a0, a1, 4), h, "Stone" if k % 2 else "StoneDark",
                  loc=(0, 0, h / 2), bevel=0.08)
        am = math.radians((a0 + a1) / 2)
        m.extrude(runes[k % len(runes)], 0.06, "Violet", cls="neon",
                  loc=(math.cos(am) * R, math.sin(am) * R, h + 0.01), rot=(0, 0, math.degrees(am) - 90))
    # glowing cracks running from the ring towards the middle
    for k in range(6):
        a = 2 * math.pi * k / 6 + 0.3
        pts = []
        for j in range(6):
            r = R - 1.6 - j * 1.5
            jit = rnd.uniform(-0.12, 0.12)
            pts.append((math.cos(a + jit) * r, math.sin(a + jit) * r, 0.1))
        m.tube(pts, 0.1, "Purple", cls="neon", sides=5)
    # spiky rock clusters
    for k in range(8):
        a = 2 * math.pi * (k + 0.5) / 8
        c = Vector((math.cos(a) * (R + 3.0), math.sin(a) * (R + 3.0), 0))
        out = Vector((math.cos(a), math.sin(a), 0))
        flatten(m.ico(c, (1.3, 1.1, 0.8), "StoneDark", rot=(0, 0, math.degrees(a)), subdiv=1))
        for j in range(3):
            side = Vector((-out.y, out.x, 0)) * (j - 1) * 0.7
            h = (3.2, 4.4, 2.6)[j]
            d = (out * 0.35 + Vector((0, 0, 1))).normalized()
            m.cone(c + side, 0.55, h, "Charcoal", rot=align(d), segs=6, sharp=30)
        m.sphere(c + Vector((0, 0, 0.9)) + out * 0.2, 0.22, "Violet", cls="neon", segs=8, rings=5)
    m.set_group(G + "_Spawn")
    m.cyl((0, 0, 0), 4.5, 0.25, "PurpleDark", segs=40, bevel=0.06)
    m.set_group(G)
    m.torus((0, 0, 0.24), 4.5, 0.13, "Violet", cls="neon", segs=40, rsegs=6)
    m.star((0, 0, 0.27), 2.0, 0.06, "Violet", cls="neon", n=6)
    # countdown board
    for sx in (-1, 1):
        flatten(m.ico((sx * 3.2, R + 4.2, 1.0), (0.9, 0.9, 1.3), "StoneDark", subdiv=1))
        m.box((sx * 3.2, R + 4.2, 3.0), (0.7, 0.7, 4.4), "Charcoal", bevel=0.15)
        m.cone((sx * 3.2, R + 4.2, 5.2), 0.55, 1.4, "Charcoal", segs=6, sharp=30)
    screen_board(m, G + "_Timer", (0, R + 4.2, 4.0), 5.4, 1.8, frame="PurpleDark", depth=0.35)
    m.meta["render"] = dict(view=(0.35, -1.0, 0.9), margin=1.0)


# ---------------- Shore ----------------
@model("Decor_PalmTree", DECOR, "Shore palm tree (~9 studs tall, ~8 wide): curved ringed trunk, eight drooping fronds, coconuts, "
       "on a little sand mound. Feral Wilds Shore (and any beach).")
def decor_palm_tree(m):
    m.extrude(blob_poly(1.7, 24, seed=2, wob=0.1), 0.3, "Sand", loc=(0, 0, 0.15), bevel=0.1)
    path = catmull([(0, 0, 0), (0.35, 0, 2.5), (1.1, 0, 5.2), (2.0, 0, 7.6), (2.5, 0, 8.6)], 5)
    n = len(path)
    m.tube(path, [0.62 - 0.3 * i / (n - 1) for i in range(n)], "Tan", sides=12)
    for i in range(2, n - 1, 2):
        r = 0.66 - 0.3 * i / (n - 1)
        d = (path[i + 1] - path[i - 1]).normalized()
        m.torus(path[i], r, 0.09, "Brown", rot=align(d), segs=14, rsegs=5)
    top = Vector(path[-1]) + Vector((0, 0, 0.15))
    for k in range(8):
        a = 2 * math.pi * k / 8 + 0.2
        L = 3.6 + (k % 3) * 0.4
        ribbon(m, arc_pts(top, (math.cos(a), math.sin(a)), L, 1.0, 2.6, 9), leaf_widths(9, 1.05, base=0.35),
               "Leaf" if k % 2 else "LeafDark", thick=0.08)
    for d in ((0.35, -0.3), (-0.4, -0.2), (0.05, 0.42)):
        m.sphere(top + Vector((d[0], d[1], -0.45)), 0.34, "Brown", segs=12, rings=8)
    m.meta["render"] = dict(view=(0.4, -1.0, 0.35))


@model("Decor_BeachShells", DECOR, "Shore ground decor (~3.7 x 3.0): sand patch with a scallop shell, a spiral conch, "
       "two starfish and pebbles.")
def decor_beach_shells(m):
    m.extrude(blob_poly(1.5, 24, seed=5, wob=0.12, sx=1.15), 0.08, "Sand", loc=(0, 0, 0.04))
    # scallop: fan of ridges
    c = Vector((-0.6, 0.1, 0.08))
    fan = [(0, 0)] + [(math.cos(math.radians(a)) * 0.7, math.sin(math.radians(a)) * 0.7) for a in range(20, 161, 10)]
    m.extrude(fan, 0.18, "Peach", loc=c + Vector((0, 0, 0.1)), rot=(-20, 0, 0), bevel=0.06)
    for a in range(30, 160, 22):
        d = Vector((math.cos(math.radians(a)), math.sin(math.radians(a)), 0))
        p0 = c + Vector((0, 0, 0.2))
        m.tube([p0, p0 + Matrix_rot_x(-20, d * 0.62)], 0.045, "Coral", sides=5)
    # conch: stacked shrinking rings
    cc = Vector((0.75, 0.35, 0.08))
    for i in range(5):
        t = i / 4
        m.sphere(cc + Vector((0.1 * t, 0.05 * t, 0.12 + 0.18 * t)), (0.42 - 0.3 * t, 0.36 - 0.26 * t, 0.2),
                 "Cream" if i % 2 else "WormLight", segs=12, rings=6)
    m.cone(cc + Vector((0.12, 0.06, 0.8)), 0.1, 0.25, "Cream", segs=8)
    # starfish
    for (x, y, s, col, rz) in ((0.4, -0.55, 0.42, "Coral", 10), (-0.15, -0.75, 0.3, "Orange", -25)):
        m.extrude(star_poly(s, s * 0.42, 5), 0.12, col, loc=(x, y, 0.15), rot=(0, 0, rz), bevel=0.05)
        m.sphere((x, y, 0.22), s * 0.12, "Cream", segs=8, rings=5)
    for x, y, r in ((1.2, -0.3, 0.14), (1.05, -0.6, 0.1), (-1.25, -0.45, 0.12)):
        m.sphere((x, y, 0.1), (r, r, r * 0.6), "StoneDark", segs=8, rings=5)
    m.meta["render"] = dict(view=(0.35, -1.0, 0.9))


def Matrix_rot_x(deg, v):
    a = math.radians(deg)
    return Vector((v.x, v.y * math.cos(a) - v.z * math.sin(a), v.y * math.sin(a) + v.z * math.cos(a)))


# ---------------- Jungle ----------------
@model("Decor_JungleTree", DECOR, "Jungle tree (~16 studs tall, ~13 wide): thick trunk with buttress roots, layered leaf canopy, big "
       "drooping leaves and hanging vines. Feral Wilds Jungle.")
def decor_jungle_tree(m):
    m.lathe([(1.7, 0.0), (1.25, 0.5), (1.05, 2.0), (0.95, 8.0), (0.85, 11.0), (0.0, 11.2)], "WoodDark", segs=14)
    for k in range(5):
        a = 2 * math.pi * k / 5 + 0.4
        d = Vector((math.cos(a), math.sin(a), 0))
        root = catmull([d * 0.6 + Vector((0, 0, 2.2)), d * 1.4 + Vector((0, 0, 0.9)), d * 2.1 + Vector((0, 0, 0.1))], 3)
        m.tube(root, [0.45 - 0.27 * i / (len(root) - 1) for i in range(len(root))], "WoodDark", sides=8)
    canopy = [((0, 0, 12.4), (4.4, 4.2, 3.0), "LeafDark"), ((-3.0, 0.8, 11.4), (2.9, 2.8, 2.3), "Leaf"),
              ((3.1, 0.4, 11.5), (3.0, 2.8, 2.3), "Leaf"), ((0.4, -2.6, 11.2), (2.8, 2.4, 2.1), "LeafDark"),
              ((0.5, 2.6, 11.3), (2.7, 2.3, 2.0), "Leaf"), ((0.4, 0.2, 14.6), (2.9, 2.7, 2.0), "LeafLight")]
    for c, r, col in canopy:
        m.sphere(c, r, col, segs=16, rings=10)
    for k in range(7):
        a = 2 * math.pi * k / 7
        ribbon(m, arc_pts((math.cos(a) * 3.4, math.sin(a) * 3.4, 10.7), (math.cos(a), math.sin(a)), 3.4, 0.6, 2.6, 8),
               leaf_widths(8, 1.6, base=0.3), "Leaf" if k % 2 else "GrassDark", thick=0.08)
    for k in range(4):
        a = 2 * math.pi * k / 4 + 0.7
        p = Vector((math.cos(a) * 3.6, math.sin(a) * 3.6, 10.2))
        L = 3.5 + k * 0.8
        pts = [p + Vector((0.15 * math.sin(i), 0.15 * math.cos(i), -L * i / 6)) for i in range(7)]
        m.tube(pts, 0.08, "LeafDark", sides=5)
        for i in (2, 4, 6):
            m.sphere(pts[i] + Vector((0.12, 0, 0)), (0.22, 0.08, 0.14), "LeafLight", segs=8, rings=5)
    m.meta["render"] = dict(view=(0.4, -1.0, 0.3))


@model("Decor_Fern", DECOR, "Jungle fern (~1.8 studs tall, ~5 wide): nine arching fronds from a small mound.")
def decor_fern(m):
    flatten(m.sphere((0, 0, 0), (0.6, 0.6, 0.35), "DirtDark", segs=12, rings=6), 0.0)
    for k in range(9):
        a = 2 * math.pi * k / 9 + 0.3
        L = 2.1 + (k % 3) * 0.35
        ribbon(m, arc_pts((0, 0, 0.25), (math.cos(a), math.sin(a)), L, 5.0, 4.2, 9), leaf_widths(9, 0.7, base=0.4),
               ("Leaf", "LeafDark", "GrassDark")[k % 3], thick=0.06)
    m.meta["render"] = dict(view=(0.35, -1.0, 0.45))


# ---------------- Crater ----------------
@model("Decor_VolcanicRock", DECOR, "Crater boulder (~4.6 x 3.2 x 2.8): dark faceted rock with glowing orange cracks "
       "(Neon) and a small rock beside it. Feral Wilds Crater.")
def decor_volcanic_rock(m):
    c, r = (0, 0.1, 1.25), (2.0, 1.6, 1.55)
    flatten(m.ico(c, r, "Charcoal", subdiv=2))
    flatten(m.ico((2.0, -0.7, 0.45), (0.9, 0.75, 0.7), "DarkGrey", rot=(-8, 10, 40), subdiv=1))
    cracks = [[(-0.55, 0.75), (-0.42, 0.5), (-0.6, 0.3), (-0.4, 0.05), (-0.52, -0.2), (-0.36, -0.45)],
              [(-0.42, 0.5), (-0.2, 0.42), (-0.05, 0.55)],
              [(-0.4, 0.05), (-0.75, -0.05), (-0.9, 0.12)],
              [(-1.35, 0.55), (-1.2, 0.3), (-1.38, 0.1), (-1.22, -0.2)],
              [(-1.9, 0.35), (-2.1, 0.15), (-1.95, -0.1)]]
    for cr in cracks:
        pts = [on_ellipsoid(c, (r[0] * 0.985, r[1] * 0.985, r[2] * 0.985), th, ph, push=0.0) for th, ph in cr]
        m.tube(pts, 0.07, "OrangeDark", cls="neon", sides=5)
    m.meta["render"] = dict(view=(0.35, -1.0, 0.35))


@model("Decor_LavaPool", DECOR, "Crater lava pool (~7.9 x 6.5, 0.8 tall): glowing lava (Neon) inside a rim of dark rocks, "
       "with two lava bubbles. Damage-free decor; make it CanCollide off.")
def decor_lava_pool(m):
    m.extrude(blob_poly(2.6, 30, seed=11, wob=0.12, sx=1.2), 0.12, "OrangeDark", cls="neon", loc=(0, 0, 0.06))
    m.extrude(blob_poly(1.4, 20, seed=3, wob=0.15, sx=1.2), 0.04, "Orange", cls="neon", loc=(-0.3, 0.2, 0.14))
    rnd = random.Random(9)
    for k in range(13):
        a = 2 * math.pi * k / 13
        rr = 2.85 + rnd.uniform(-0.15, 0.2)
        s = rnd.uniform(0.45, 0.75)
        flatten(m.ico((math.cos(a) * rr * 1.2, math.sin(a) * rr, s * 0.45), (s, s * 0.85, s * 0.7),
                      "Charcoal" if k % 3 else "DarkGrey", rot=(0, 0, rnd.uniform(0, 90)), subdiv=1))
    for x, y, r in ((0.8, -0.4, 0.38), (-1.1, 0.7, 0.26)):
        m.sphere((x, y, 0.1), r, "Yellow", cls="neon", segs=12, rings=8, cut_below=0.1)
    m.meta["render"] = dict(view=(0.35, -1.0, 0.9))


@model("Decor_SmokingVent", DECOR, "Crater steam vent (~3 wide, ~5.5 tall): rocky cone with a glowing mouth (Neon) "
       "and puffs of smoke. Add a Smoke/ParticleEmitter at the mouth (top z ~1.6) for motion.")
def decor_smoking_vent(m):
    m.lathe([(1.3, 0.0), (1.15, 0.4), (0.8, 1.2), (0.55, 1.55), (0.42, 1.6), (0.0, 1.45)], "Charcoal", segs=12,
            sharp=40)
    m.cyl((0, 0, 1.38), 0.42, 0.18, "Orange", cls="neon", segs=12)
    for k in range(4):
        a = 2 * math.pi * k / 4 + 0.5
        flatten(m.ico((math.cos(a) * 1.25, math.sin(a) * 1.25, 0.25), (0.42, 0.38, 0.32), "DarkGrey", subdiv=1))
    for z, x, r, col in ((2.2, 0.0, 0.55, "Grey"), (3.0, 0.3, 0.7, "LightGrey"), (3.9, -0.1, 0.8, "LightGrey"),
                         (4.8, 0.35, 0.7, "OffWhite")):
        m.sphere((x, 0, z), r, col, segs=14, rings=8)
        m.sphere((x + r * 0.6, 0.1, z - 0.15), r * 0.65, col, segs=12, rings=6)
    m.meta["render"] = dict(view=(0.35, -1.0, 0.3))


# ==========================================================================
# v0.2 GAME-PASS ICON PROPS (render them for the Roblox pass images)
# ==========================================================================
@model("Icon_TripleSplicer", PASS, "Game-pass icon prop: Triple Splicer (Config.Passes ExtraSplicer, 199 R$: run 3 "
       "splices at once) - three splice pods + x3 badge.")
def icon_triple_splicer(m):
    m.box((0, 0, 0.25), (5.4, 1.7, 0.5), "LabWhite", bevel=0.2)
    m.box((0, -0.86, 0.25), (5.0, 0.06, 0.12), "LabTeal", bevel=0.02)
    for x, col in ((-1.75, "HotPink"), (0.0, "Cyan"), (1.75, "Lime")):
        _pod(m, x, col)
    m.tube(catmull([(-1.75, 0, 2.0), (-0.88, 0, 2.5), (0, 0, 2.1), (0.88, 0, 2.5), (1.75, 0, 2.0)], 6), 0.11,
           "Steel", sides=10)
    for x in (-0.88, 0.88):
        m.sphere((x, 0, 2.48), 0.18, "Biomass", cls="neon", segs=12, rings=8)
    _badge(m, (2.35, -1.05, 2.4), 0.72, "Red", "x3")
    m.meta["render"] = ICON_VIEW


@model("Icon_AutoTarget", PASS, "Game-pass icon prop: Auto Target (Config.Passes AutoTarget, 349 R$: pets pick their own "
       "targets) - red crosshair with a paw print.")
def icon_auto_target(m):
    m.cyl((0, 0, 0), 1.2, 0.3, "LabTeal", segs=28, bevel=0.1)
    m.cyl((0, 0, 0.3), 0.2, 0.75, "Steel", segs=12)
    c = Vector((0, 0, 2.2))
    m.torus(c, 1.35, 0.17, "Red", rot=(90, 0, 0), segs=40, rsegs=10)
    m.torus(c, 0.82, 0.08, "RedDark", rot=(90, 0, 0), segs=32, rsegs=6)
    for a in (0, 90, 180, 270):
        d = Vector((math.cos(math.radians(a)), 0, math.sin(math.radians(a))))
        m.box(c + d * 1.42, (0.7 if abs(d.x) > 0.5 else 0.2, 0.2, 0.2 if abs(d.x) > 0.5 else 0.7), "Red", bevel=0.06)
    # paw print in the middle
    m.extrude(circle_poly(0.36, 20, sx=1.15, sy=0.95), 0.16, "HotPink", loc=c + Vector((0, -0.05, -0.18)),
              rot=(90, 0, 0), bevel=0.05)
    for x, z in ((-0.42, 0.18), (-0.15, 0.42), (0.15, 0.42), (0.42, 0.18)):
        m.extrude(circle_poly(0.13, 14, sy=1.2), 0.14, "HotPink", loc=c + Vector((x, -0.05, z)), rot=(90, 0, 0),
                  bevel=0.04)
    _sparkle(m, (1.45, -0.2, 3.45), 0.25)
    _sparkle(m, (-1.5, -0.2, 3.2), 0.18)
    m.meta["render"] = ICON_VIEW


@model("Icon_ExtraEquip", PASS, "Game-pass icon prop: +1 Equip Slot (Config.Passes ExtraEquip, 249 R$) - happy mutant "
       "with a collar and tag + '+1'.")
def icon_extra_equip(m):
    cute_blob(m, (-0.55, 0.1, 0), 0.95, "Lilac", "LilacDark", "LilacLight")
    m.torus((-0.55, 0.1, 0.5), 1.36, 0.11, "Red", segs=32, rsegs=8)
    m.cyl((-0.55, -1.32, 0.3), 0.22, 0.08, "Gold", rot=(90, 0, 0), segs=16, bevel=0.03)
    _outlined_text(m, "+1", (1.3, -1.0, 0.85), 1.3, 0.42, "Green", "GreenDark")
    m.meta["render"] = ICON_VIEW


@model("Icon_ExtraZoneSlots", PASS, "Game-pass icon prop: +4 Zone Slots (Config.Passes ExtraTanks, 199 R$: four more "
       "earning slots in the lab's Mutant Zone; replaces the old +12 tanks icon) - grass patch, white fence, happy "
       "mutant + '+4'.")
def icon_extra_zone_slots(m):
    m.extrude(rounded_rect_poly(4.2, 2.6, 0.9), 0.3, "Grass", loc=(-0.3, 0.2, 0.15), bevel=0.1)
    for i in range(6):
        x = -2.0 + i * 0.68
        m.box((x, 1.05, 1.0), (0.36, 0.16, 1.4), "LabWhite", bevel=0.06)
        m.cone((x, 1.05, 1.7), 0.26, 0.3, "LabWhite", segs=4, rot=(0, 0, 45), sharp=30)
    for z in (0.75, 1.3):
        m.box((-0.3, 1.14, z), (4.0, 0.1, 0.16), "LabTeal", bevel=0.04)
    cute_blob(m, (-0.6, -0.1, 0.3), 0.7, "SlimeMint", "SlimeMintDark", "SlimeMintLight")
    for x, y, col in ((0.9, -0.6, "Pink"), (-2.0, -0.5, "Yellow"), (0.6, 0.6, "Violet")):
        m.extrude(flower_poly(0.2, 5, 16), 0.08, col, loc=(x, y, 0.42))
        m.sphere((x, y, 0.48), 0.06, "Yellow", segs=6, rings=4)
    _outlined_text(m, "+4", (1.45, -1.1, 0.9), 1.25, 0.42, "Green", "GreenDark")
    m.meta["render"] = ICON_VIEW


@model("Icon_2xCoins", PASS, "Game-pass icon prop: 2x Coins (Config.Passes DoubleCoins, 399 R$) - two chunky gold "
       "coins + '2X'.")
def icon_2x_coins(m):
    for (x, y, z, rz, s) in ((-0.15, 0.55, 1.15, 25, 0.9), (-0.7, 0.0, 1.3, -10, 1.0)):
        r = 1.25 * s
        c = Vector((x, y, z))
        rot = (90, 0, rz)
        fwd = Vector((math.sin(math.radians(rz)), -math.cos(math.radians(rz)), 0))
        m.cyl(c - fwd * 0.2 * s, r, 0.4 * s, "Gold", rot=rot, segs=36, bevel=0.1)
        m.torus(c + fwd * 0.21 * s, r * 0.86, 0.07 * s, "GoldDark", rot=rot, segs=36, rsegs=6)
        m.star(c + fwd * 0.24 * s, r * 0.5, 0.1 * s, "GoldLight", rot=rot, bevel=0.03)
    _outlined_text(m, "2X", (1.1, -1.0, 0.75), 1.3, 0.42, "Yellow", "OrangeDark")
    m.meta["render"] = ICON_VIEW


@model("Icon_2xXP", PASS, "Game-pass icon prop: 2x XP (Config.Passes DoubleXP, 299 R$) - chunky blue XP star + '2X'.")
def icon_2x_xp(m):
    c = (-0.55, 0.1, 1.2)
    m.star(c, 1.5, 0.55, "Blue", rot=(90, 0, 0), bevel=0.14, bseg=2)
    m.star((c[0], c[1] - 0.3, c[2]), 1.1, 0.12, "Sky", rot=(90, 0, 0), bevel=0.04)
    _text(m, "XP", (c[0], c[1] - 0.42, c[2] - 0.08), 0.78, 0.18, "BlueDark", bevel=0.02)
    _sparkle(m, (-1.9, -0.2, 2.7), 0.22)
    _outlined_text(m, "2X", (1.15, -1.0, 0.75), 1.3, 0.42, "Yellow", "OrangeDark")
    m.meta["render"] = ICON_VIEW
