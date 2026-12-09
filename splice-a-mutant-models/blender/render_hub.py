"""
3D overview of the Splice Lab island as World_Layout.md lays it out: a small rectangle, one street,
6 labs (3 on each long side, entrances facing the street) and the shops at both short ends.

    ../previews/lab/Lab_Island_Overview.png

    python render_hub.py [--quick]

Positions and facing come from make_design_maps.py (the same numbers as roblox/v02/WorldProps.lua).
Roblox (x, z) is drawn at Blender (x, -z); the island top is Blender z = 0.
"""
import math
import os
import random
import shutil
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import make_marketing as mk  # noqa: E402
import make_design_maps as dm  # noqa: E402
from sam import core  # noqa: E402
from sam import models_building as mb  # noqa: E402
from sam import models_world, models_decor, models_v02_world  # noqa: E402,F401  (register the props)
from mathutils import Vector  # noqa: E402

from PIL import Image, ImageDraw, ImageFont  # noqa: E402

OUT = os.path.normpath(os.path.join(HERE, "..", "previews", "lab"))
S = mb.LAB_SCALE
SPLICER_RZ = (90.0, -90.0)     # as in render_lab.py: each Splicer faces the lab's middle aisle

# a few mutants in each lab's zone (lab 6 is a free lab: nobody there yet)
ZONE_MUTANTS = [
    [("Blob", ["Horns", "Element_Water"], "Normal"), ("Frog", ["Wings"], "Gold"), ("Slug", ["Glow"], "Normal")],
    [("Crab", ["Spikes", "Element_Fire"], "Diamond"), ("Worm", ["Crystal"], "Normal"), ("Bat", [], "Normal"),
     ("Blob", ["Slime"], "Normal")],
    [("Bat", ["Void", "Element_Fire"], "Shadow"), ("Frog", ["ExtraEyes"], "Normal")],
    [("Slug", ["Fungus", "Element_Acid"], "Normal"), ("Blob", ["Crystal"], "Cosmic"), ("Crab", ["Tail"], "Normal")],
    [("Worm", ["Slime", "Element_Water"], "Rainbow"), ("Frog", ["Horns"], "Normal"), ("Bat", ["Wings"], "Gold"),
     ("Slug", [], "Normal"), ("Blob", ["Glow"], "Normal")],
    [],
]


def bl(x, z):
    return (x, -z)


def yaw_to(px, pz, fx, fz):
    """Blender rotation (degrees) that turns a model's front (-Y) from (px, pz) towards (fx, fz)."""
    dx, dy = fx - px, -(fz - pz)
    return math.degrees(math.atan2(dx, -dy))


def rot(a_deg, p):
    a = math.radians(a_deg)
    return (p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a))


def slab(name, cx, cz, sx, sz, top, thick, color, rough=0.6):
    me = bpy.data.meshes.new(name)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bm.to_mesh(me)
    bm.free()
    ob.scale = (sx, sz, thick)
    x, y = bl(cx, cz)
    ob.location = (x, y, top - thick / 2)
    me.materials.append(mk.flat_material(name, color, rough))
    mk.SCENE.append(ob)
    return ob


def place_prop(name, x, z, fx, fz, ground=0.0):
    """Stand a model with its footprint centre on (x, z), front towards (fx, fz). Returns (objs, origin, rz)."""
    objs = mk.build(name)
    mn, mx = core.bbox(objs)
    c = ((mn.x + mx.x) / 2, (mn.y + mx.y) / 2)
    rz = yaw_to(x, z, fx, fz)
    o = rot(rz, c)
    bx, by = bl(x, z)
    origin = (bx - o[0], by - o[1], ground - mn.z)
    mk.place(objs, origin, rz)
    return objs, origin, rz


def furnish_lab(i, origin, rz):
    pad_top = (mb.FLOOR + 0.6) * S
    for k, pad in enumerate(mb.PADS):
        p = rot(rz, (pad[0] * S, pad[1] * S))
        mk.prop("Lab_Splicer", (origin[0] + p[0], origin[1] + p[1], origin[2] + pad_top), rz + SPLICER_RZ[k])
    rnd = random.Random(40 + i)
    taken = []
    for body, traits, aura in ZONE_MUTANTS[i]:
        for _ in range(30):     # a free spot on the lawn (design units), not too close to another mutant
            q = (rnd.uniform(-18, 18), rnd.uniform(-4, 25))
            if all((q[0] - t[0]) ** 2 + (q[1] - t[1]) ** 2 > 64 for t in taken):
                break
        taken.append(q)
        p = rot(rz, (q[0] * S, q[1] * S))
        mk.mutant(body, traits, aura, (origin[0] + p[0], origin[1] + p[1], origin[2] + mb.FLOOR * S),
                  rz + rnd.uniform(-180, 180), 1.0)


def decor():
    pts = []
    for sx in (-1, 1):
        for sz in (-1, 1):
            pts += [("Decor_LampPost", sx * 22.25, sz * 17.5), ("Decor_LampPost", sx * 92.0, sz * 28.0),
                    ("Decor_TreeRound", sx * 80.0, sz * 52.0), ("Decor_TreeRound", sx * 92.0, sz * 66.0),
                    ("Decor_TreeRound", sx * 72.0, sz * 68.0), ("Decor_Bench", sx * 84.0, sz * 38.0),
                    ("Decor_Bush", sx * 22.25, sz * 40.0), ("Decor_Bush", sx * 22.25, sz * 62.0),
                    ("Decor_Bush", sx * 66.5, sz * 50.0)]
            for lx in dm.LAB_XS:
                for dx in (-12.0, 12.0):
                    pts.append(("Decor_Flowers", lx + dx, sz * 18.5))
    for name, x, z in pts:
        face = (x, 0.0) if name == "Decor_Bench" else (x + 1.0, z + 3.0)
        place_prop(name, x, z, face[0], face[1])


def scene():
    hx, hz = dm.LAB_HALF
    slab("Sea", 0, 0, 1600, 1600, -4.0, 1.0, "#5CC4E8", rough=0.15)
    slab("Sand", 0, 0, 2 * hx, 2 * hz, 0.0, 8.0, "#F4DFA6")
    slab("Grass", 0, 0, 2 * (hx - dm.GRASS_IN), 2 * (hz - dm.GRASS_IN), 0.03, 1.0, "#7FD35B")
    for name, c, size, col in dm.FLOORS:
        slab(name, c[0], c[1], size[0], size[1], 0.08, 0.5, "#%02X%02X%02X" % col)
    labs = []
    for isl, what, model_, pos, note in dm.PLACEMENTS:
        if isl != "Lab":
            continue
        fx, fz = dm.face_point(isl, what, model_, pos)
        objs, origin, rz = place_prop(model_, pos[0], pos[1], fx, fz, 0.08)
        if model_ == "Plot_Lab":
            labs.append((origin, rz))
    for i, (origin, rz) in enumerate(labs):
        furnish_lab(i, origin, rz)
    decor()


def labels(img, cam):
    sc = bpy.context.scene
    w, h = img.size
    d = ImageDraw.Draw(img)
    big = ImageFont.truetype(mk.FONT_PATH, int(w * 0.03))
    small = ImageFont.truetype(mk.FONT_PATH, int(w * 0.019))
    tags = [("MUTANT MARKET", -82, 0, 26, big, "#FFE36A"), ("LUCKY PLAZA", 82, 0, 26, big, "#FFE36A"),
            ("SPAWN", 0, 0, 6, small, "#FFFFFF")]
    for i, (x, z, side) in enumerate(dm.LABS):
        tags.append(("Lab %d" % (i + 1), x, z + side * 20.0, 16, small, "#FFFFFF"))
    for text, x, z, up, font, fill in tags:
        bx, by = bl(x, z)
        v = world_to_camera_view(sc, cam, Vector((bx, by, up)))
        d.text((v.x * w, (1 - v.y) * h), text, font=font, fill=fill, anchor="mm",
               stroke_width=max(3, font.size // 7), stroke_fill="#2A1450")
    note = ImageFont.truetype(mk.FONT_PATH, int(w * 0.016))
    d.text((w - 24, h - 20), "212 x 168 studs  -  spawn to the furthest shop: about 5 seconds", font=note,
           fill="#FFFFFF", anchor="rs", stroke_width=3, stroke_fill="#2A1450")
    return img


def main():
    quick = "--quick" in sys.argv
    bpy.ops.wm.read_factory_settings(use_empty=True)
    core.PALETTE_IMAGE_PATH = core.save_palette_textures(mk.TMP)["Normal"]
    core.setup_render(res=512, samples=16)
    mk.RIG = core._RIG
    sc = bpy.context.scene
    sc.render.film_transparent = False
    mk.COLL = core.ensure_collection("HubPreview")
    os.makedirs(OUT, exist_ok=True)
    mk.clear_shot()
    scene()
    cam = mk.RIG["cam"]
    mk.aim(cam, (88.0, -205.0, 128.0), (2.0, 4.0, -6.0), lens=31)
    cam.data.clip_end = 3000
    f = 0.5 if quick else 1.0
    w, h = int(1920 * f), int(1080 * f)
    img = mk.render(os.path.join(mk.TMP, "hub.png"), w, h, 16 if quick else 64, shadow=False)
    out = labels(img.convert("RGB"), cam)
    out.save(os.path.join(OUT, "Lab_Island_Overview.png"), optimize=True)
    print("wrote Lab_Island_Overview.png", out.size)
    shutil.rmtree(mk.TMP, ignore_errors=True)


if __name__ == "__main__":
    main()
