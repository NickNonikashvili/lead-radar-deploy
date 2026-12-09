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

# where the splicer sits on each pad: rotate it so its front faces the centre aisle
SPLICER_RZ = (90.0, -90.0)

ROAMERS = [  # body, traits, aura, x, y, rz
    ("Blob", ["Horns", "Wings"], "Normal", -4.0, -12.0, 20),
    ("Frog", ["ExtraEyes"], "Toxic", 9.0, -8.0, -40),
    ("Axolotl", ["Glow"], "Rainbow", -15.0, -4.0, 60),
    ("Slug", ["Fungus"], "Normal", 20.0, 2.0, -120),
    ("Crab", ["Spikes"], "Gold", -24.0, 12.0, 150),
    ("Yeti", ["Horns"], "Normal", 2.0, 8.0, 200),
    ("Kitsune", ["Crown"], "Normal", 17.0, 25.0, -160),
    ("Bat", ["Halo"], "Normal", -10.0, 24.0, 110),
    ("Griffin", [], "Normal", 23.0, 34.0, -150),
    ("Kraken", ["Crystal"], "Cosmic", -20.0, 36.0, 160),
    ("Worm", ["Slime"], "Normal", 0.0, 38.0, 180),
    ("Dragon", ["Flame"], "Normal", -12.0, -16.0, 30),
]

PODS = (("Dragon", ["Crown"], "Gold"), ("Unicorn", [], "Normal"),     # pad 1: two parents
        ("Demon", ["DemonHorns"], "Normal"), ("Angel", ["Cloud"], "Normal"))  # pad 2


def local_to_world(pad, rz, p):
    """A point given in Lab_Splicer space to world space for the splicer standing on a pad."""
    a = math.radians(rz)
    x, y, z = p
    return (pad[0] + x * math.cos(a) - y * math.sin(a), pad[1] + x * math.sin(a) + y * math.cos(a),
            mb.FLOOR + 0.6 + z)


def furnish():
    mk.prop("Plot_Lab", (0, 0, 0))
    pad_top = mb.FLOOR + 0.6
    for k, pad in enumerate(mb.PADS):
        rz = SPLICER_RZ[k]
        mk.prop("Lab_Splicer", (pad[0], pad[1], pad_top), rz)
        for j, px in enumerate((-5.2, 5.2)):
            body, traits, aura = PODS[2 * k + j]
            loc = local_to_world(pad, rz, (px, 0, 1.9))
            mk.mutant(body, traits, aura, loc, rz, 0.76)
    for body, traits, aura, x, y, rz in ROAMERS:
        mk.mutant(body, traits, aura, (x, y, mb.FLOOR), rz, 1.0)


def plan(w, h, samples):
    cam = mk.RIG["cam"]
    ortho = 118.0
    cy = -3.4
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

    def tag(text, wx, wy, font, fill="#FFFFFF", stroke="#2A1450", sw=None):
        sw = sw or max(3, font.size // 7)
        d.text(px(wx, wy), text, font=font, fill=fill, anchor="mm", stroke_width=sw, stroke_fill=stroke)

    tag("ENTRANCE", 0, -53.0, mid, "#FFE36A")
    p1, p2 = mb.PADS
    tag("SPLICER", p1[0], p1[1] + 7.6, mid, "#9CF3FF")
    tag("SPLICER 2", p2[0], p2[1] + 7.6, mid, "#9CF3FF")
    tag("(Extra Splicer pass)", p2[0], p2[1] + 11.4, small, "#FFFFFF")
    tag("gate", 0, mb.YD - 3.2, small, "#FFFFFF")
    tag("spawn", 0, -13.0, small, "#FFFFFF")
    tag("MUTANT ZONE", 0, 12.0, big, "#C8FF6A")
    tag("mutants walk around freely", 0, 18.0, small, "#FFFFFF")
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

    plan(int(1100 * f), int(1700 * f), s).save(os.path.join(OUT, "Lab_Plan.png"), optimize=True)
    print("wrote Lab_Plan.png")
    hero("furnished.png", int(1920 * f), int(1200 * f), s,
         (-62, -118, 74), (6, -13, 1), 45).save(os.path.join(OUT, "Lab_Furnished.png"), optimize=True)
    print("wrote Lab_Furnished.png")
    hero("zone.png", int(1920 * f), int(1080 * f), s,
         (34, 78, 34), (-2, 4, 0), 34).save(os.path.join(OUT, "Lab_MutantZone.png"), optimize=True)
    print("wrote Lab_MutantZone.png")
    shutil.rmtree(mk.TMP, ignore_errors=True)


if __name__ == "__main__":
    main()
