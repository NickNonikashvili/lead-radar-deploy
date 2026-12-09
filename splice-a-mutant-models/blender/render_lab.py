"""
Preview pictures of the lab (Plot_Lab), furnished the way the game uses it:

    ../previews/lab/Lab_Plan.png        straight-down plan, entrance at the top, labelled
    ../previews/lab/Lab_Furnished.png   3/4 view: Splicers on both pads, mutants roaming the zone
    ../previews/lab/Lab_MutantZone.png  closer view of the zone from behind

    python render_lab.py [--quick]

Reuses the helpers of make_marketing.py (needs Pillow and the Titan One font in blender/fonts).
"""
import math
import os
import shutil
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import make_marketing as mk  # noqa: E402
from sam import core  # noqa: E402
from sam import models_building as mb  # noqa: E402
from mathutils import Vector  # noqa: E402

from PIL import Image, ImageDraw, ImageFont  # noqa: E402

OUT = os.path.normpath(os.path.join(HERE, "..", "previews", "lab"))
S = mb.LAB_SCALE        # the lab and the Splicer are built at this size; positions below are in design units

# where the splicer sits on each pad: rotate it so its front faces the centre aisle
SPLICER_RZ = (90.0, -90.0)

ROAMERS = [  # body, traits (+ Element_<E>), aura, x, y, rz   (zone: x -24..24, y -10..30 design units); v0.2
    ("Blob", ["Horns", "Element_Water"], "Normal", -4.0, 0.0, 20),
    ("Frog", ["ExtraEyes", "Element_Lightning"], "Gold", 7.0, 2.0, -40),
    ("Slug", ["Glow"], "Rainbow", -13.0, 5.0, 60),
    ("Slug", ["Fungus", "Element_Acid"], "Normal", 15.0, 8.0, -120),
    ("Crab", ["Spikes", "Element_Fire"], "Diamond", -18.0, 14.0, 150),
    ("Bat", ["Horns"], "Normal", 2.0, 11.0, 200),
    ("Worm", ["Crystal", "Element_Water"], "Normal", 13.0, 18.0, -160),
    ("Bat", ["Void", "Element_Fire"], "Shadow", -8.0, 19.0, 110),
    ("Frog", ["Wings"], "Normal", 18.0, 25.0, -150),
    ("Blob", ["Crystal", "Element_Acid"], "Cosmic", -16.0, 24.5, 160),
    ("Worm", ["Slime"], "Normal", 1.0, 25.0, 180),
    ("Crab", ["Tail", "Element_Lightning"], "Normal", -17.0, -4.0, 30),
]

PODS = (("Frog", ["Wings"], "Gold"), ("Bat", [], "Normal"),          # pad 1: two parents
        ("Worm", ["Glow"], "Normal"), ("Crab", ["Horns"], "Diamond"))  # pad 2


def local_to_world(pad, rz, p):
    """A point given in Lab_Splicer space to world space for the splicer standing on a pad."""
    a = math.radians(rz)
    x, y, z = p
    x, y, z = x * S, y * S, z * S
    return (pad[0] * S + x * math.cos(a) - y * math.sin(a), pad[1] * S + x * math.sin(a) + y * math.cos(a),
            (mb.FLOOR + 0.6) * S + z)


def furnish():
    mk.prop("Plot_Lab", (0, 0, 0))
    pad_top = (mb.FLOOR + 0.6) * S
    for k, pad in enumerate(mb.PADS):
        rz = SPLICER_RZ[k]
        mk.prop("Lab_Splicer", (pad[0] * S, pad[1] * S, pad_top), rz)
        for j, px in enumerate((-5.2, 5.2)):
            body, traits, aura = PODS[2 * k + j]
            loc = local_to_world(pad, rz, (px, 0, 1.9))
            mk.mutant(body, traits, aura, loc, rz, 0.76 * S)
    for body, traits, aura, x, y, rz in ROAMERS:     # mutants keep their size; only the building shrinks
        mk.mutant(body, traits, aura, (x * S, y * S, mb.FLOOR * S), rz, 1.0)


def plan(w, h, samples):
    cam = mk.RIG["cam"]
    ortho = 84.0 * S
    cy = -3.6 * S
    cam.location = (0, cy, 80)
    cam.rotation_euler = (0, 0, math.pi)      # image up = world -Y (entrance at the top)
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = ortho
    cam.data.clip_end = 500
    img = mk.render(os.path.join(mk.TMP, "plan.png"), w, h, samples)

    ppu = max(w, h) / ortho

    def px(wx, wy):
        return (w / 2 + (0 - wx) * ppu, h / 2 + (wy - cy) * ppu)

    bg = Image.new("RGBA", img.size, mk.hexc("#EAF6F2"))
    bg.alpha_composite(img)
    lab = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lab)
    big = ImageFont.truetype(mk.FONT_PATH, int(w * 0.050))
    mid = ImageFont.truetype(mk.FONT_PATH, int(w * 0.034))
    small = ImageFont.truetype(mk.FONT_PATH, int(w * 0.024))

    def tag(text, wx, wy, font, fill="#FFFFFF", stroke="#2A1450", sw=None):   # wx, wy in design units
        sw = sw or max(3, font.size // 7)
        d.text(px(wx * S, wy * S), text, font=font, fill=fill, anchor="mm", stroke_width=sw, stroke_fill=stroke)

    tag("ENTRANCE", 0, mb.Y0 - mb.T - 4.6, mid, "#FFE36A")
    p1, p2 = mb.PADS
    tag("SPLICER", p1[0], p1[1] + 6.4, mid, "#9CF3FF")
    tag("SPLICER 2", p2[0], p2[1] + 6.4, mid, "#9CF3FF")
    tag("(Triple Splicer pass)", p2[0], p2[1] + 9.2, small, "#FFFFFF")
    tag("gate", 0, mb.YD - 2.4, small, "#FFFFFF")
    tag("spawn", mb.SPAWN[0], mb.SPAWN[1] + 4.2, small, "#FFFFFF")
    tag("MUTANT ZONE", 0, 14.5, big, "#C8FF6A")
    tag("mutants walk around freely", 0, 18.5, small, "#FFFFFF")
    bg.alpha_composite(mk.drop_shadow(lab, (0, 5), 5, 90))
    bg.alpha_composite(lab)
    return bg.convert("RGB")


def hero(path, w, h, samples, loc, target, lens):
    mk.aim(mk.RIG["cam"], loc, target, lens=lens)
    img = mk.render(os.path.join(mk.TMP, os.path.basename(path)), w, h, samples)
    bg = Image.new("RGBA", img.size, mk.hexc("#BFEFFF"))
    bg.alpha_composite(img)
    return bg.convert("RGB")


def main():
    quick = "--quick" in sys.argv
    bpy.ops.wm.read_factory_settings(use_empty=True)
    core.PALETTE_IMAGE_PATH = core.save_palette_textures(mk.TMP)["Normal"]
    core.setup_render(res=512, samples=16)
    mk.RIG = core._RIG
    bpy.context.scene.render.film_transparent = True
    mk.COLL = core.ensure_collection("LabPreview")
    os.makedirs(OUT, exist_ok=True)

    mk.clear_shot()
    furnish()
    s = 16 if quick else 64
    f = 0.5 if quick else 1.0

    plan(int(1200 * f), int(1600 * f), s).save(os.path.join(OUT, "Lab_Plan.png"), optimize=True)
    print("wrote Lab_Plan.png")
    hero("furnished.png", int(1920 * f), int(1200 * f), s,
         (-44 * S, -80 * S, 52 * S), (4 * S, -7 * S, 1), 45).save(os.path.join(OUT, "Lab_Furnished.png"), optimize=True)
    print("wrote Lab_Furnished.png")
    hero("zone.png", int(1920 * f), int(1080 * f), s,
         (28 * S, 64 * S, 30 * S), (-1 * S, 8 * S, 0), 34).save(os.path.join(OUT, "Lab_MutantZone.png"), optimize=True)
    print("wrote Lab_MutantZone.png")
    shutil.rmtree(mk.TMP, ignore_errors=True)


if __name__ == "__main__":
    main()
