"""
Grow a Mutant: turntables of the Mutant Reveal preview mutants, so they spin, sway and land on the
reveal instead of sitting there as one still picture.

72 frames per mutant (5 degrees apart), transparent, no ground shadow, one fixed camera, all cropped to the
same box so the frames line up:

    ../Mutant_Reveal/tools/turntables/<Name>/t_00.png ... t_71.png

Frame i shows the mutant turned i * 5 degrees. Frame 67 (-25 degrees) is the three-quarter "hero" view.

    python render_reveal_turntables.py [--quick] [-- Name ...]
"""
import math
import os
import shutil
import sys

import bpy
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import make_marketing as M  # noqa: E402
import make_banner_bright as B  # noqa: E402
from sam import core  # noqa: E402
from render_reveal_portraits import CAST  # noqa: E402

OUT = os.path.join(HERE, "..", "Mutant_Reveal", "tools", "turntables")
FRAMES = 72


def turntable(name, body, traits, aura, px, samples, frames, lens=55.0):
    M.clear_shot()
    objs = M.mutant(body, traits, aura, (0, 0, 0), 0, 1.0)

    def turn(deg):
        for ob in objs:
            ob.rotation_euler = (0, 0, math.radians(deg))
        bpy.context.view_layer.update()

    # one camera for every frame: frame the union of the bounding boxes all the way round
    lo, hi = None, None
    for k in range(8):
        turn(k * 45)
        mn, mx = core.bbox(objs)
        lo = mn if lo is None else M.Vector((min(lo.x, mn.x), min(lo.y, mn.y), min(lo.z, mn.z)))
        hi = mx if hi is None else M.Vector((max(hi.x, mx.x), max(hi.y, mx.y), max(hi.z, mx.z)))
    c = (lo + hi) / 2
    radius = (hi - lo).length / 2
    fov = 2 * math.atan(18.0 / lens)
    d = radius / math.sin(fov / 2) * 0.92
    direction = M.Vector((0.0, -1.0, 0.3)).normalized()
    M.aim(M.RIG["cam"], tuple(c + direction * d), tuple(c), lens=lens)

    folder = os.path.join(OUT, name)
    shutil.rmtree(folder, ignore_errors=True)
    os.makedirs(folder)
    for i in frames:
        turn(i * 360.0 / FRAMES)
        M.render(os.path.join(folder, "t_%02d.png" % i), px, px, samples, shadow=False)
    M.clear_shot()
    # crop every frame to the same box (the union of what is drawn) plus a little room
    paths = [os.path.join(folder, "t_%02d.png" % i) for i in frames]
    ims = [Image.open(p).convert("RGBA") for p in paths]
    box = None
    for im in ims:
        b = im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox()
        if b:
            box = b if box is None else (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
    pad = round(max(box[2] - box[0], box[3] - box[1]) * 0.03)
    box = (max(0, box[0] - pad), max(0, box[1] - pad), min(px, box[2] + pad), min(px, box[3] + pad))
    for im, p in zip(ims, paths):
        im.crop(box).save(p, optimize=True)
    print("wrote", name, len(paths), "frames", box)


def main():
    quick = "--quick" in sys.argv
    only = [a for a in sys.argv[sys.argv.index("--") + 1:] if not a.startswith("-")] if "--" in sys.argv else []
    bpy.ops.wm.read_factory_settings(use_empty=True)
    core.PALETTE_IMAGE_PATH = core.save_palette_textures(M.TMP)["Normal"]
    core.setup_render(res=512, samples=16)
    M.RIG = core._RIG
    bpy.context.scene.render.film_transparent = True
    bpy.context.scene.render.use_persistent_data = True  # keep the scene between frames: much faster
    M.COLL = core.ensure_collection("Marketing")
    B.sunny_lights()
    frames = [66, 67, 68] if quick else list(range(FRAMES))
    for name, body, traits, aura in CAST:
        if only and name not in only:
            continue
        turntable(name, body, traits, aura, 448, 8 if quick else 20, frames)
    shutil.rmtree(M.TMP, ignore_errors=True)


if __name__ == "__main__":
    main()
