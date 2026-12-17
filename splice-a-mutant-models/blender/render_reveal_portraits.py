"""
Grow a Mutant: hero portraits for the Mutant Reveal preview videos (Mutant_Reveal/).

One transparent portrait per reveal level, framed to the creature, three-quarter view, no ground shadow:

    ../Mutant_Reveal/tools/portraits/<Name>.png   (768 x 768)

    python render_reveal_portraits.py [--quick] [-- Name ...]   (names from CAST: render only those)
"""
import math
import os
import shutil
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import make_marketing as M  # noqa: E402
import make_banner_bright as B  # noqa: E402
from sam import core  # noqa: E402

OUT = os.path.join(HERE, "..", "Mutant_Reveal", "tools", "portraits")
CAST = [  # file name, body, traits, aura
    ("Blob", "Blob", [], "Normal"),
    ("Spider", "Spider", [], "Normal"),
    ("Wolf_Horns", "Wolf", ["Horns"], "Normal"),
    ("Dragon_Gold", "Dragon", ["Horns"], "Gold"),
    ("Kitsune_Rainbow", "Kitsune", ["Horns", "Wings"], "Rainbow"),
    ("Leviathan_Gold_Crown", "Leviathan", ["Crown"], "Gold"),
    ("Glitch_Shadow_Horns", "Glitch", ["Horns"], "Shadow"),
]


def portrait(body, traits, aura, path, px, samples, lens=55.0):
    M.clear_shot()
    objs = M.mutant(body, traits, aura, (0, 0, 0), 0, 1.0)
    bpy.context.view_layer.update()
    mn, mx = core.bbox(objs)
    c = (mn + mx) / 2
    radius = (mx - mn).length / 2
    fov = 2 * math.atan(18.0 / lens)
    d = radius / math.sin(fov / 2) * 0.98
    direction = M.Vector((0.45, -1.0, 0.32)).normalized()
    M.aim(M.RIG["cam"], tuple(c + direction * d), tuple(c), lens=lens)
    M.render(path, px, px, samples, shadow=False)
    M.clear_shot()


def main():
    quick = "--quick" in sys.argv
    os.makedirs(OUT, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    core.PALETTE_IMAGE_PATH = core.save_palette_textures(M.TMP)["Normal"]
    core.setup_render(res=512, samples=16)
    M.RIG = core._RIG
    bpy.context.scene.render.film_transparent = True
    M.COLL = core.ensure_collection("Marketing")
    B.sunny_lights()
    only = [a for a in sys.argv[sys.argv.index("--") + 1:] if not a.startswith("-")] if "--" in sys.argv else []
    for name, body, traits, aura in CAST:
        if only and name not in only:
            continue
        portrait(body, traits, aura, os.path.join(OUT, name + ".png"), 384 if quick else 768, 16 if quick else 96)
        print("wrote", name)
    shutil.rmtree(M.TMP, ignore_errors=True)


if __name__ == "__main__":
    main()
