"""
Grow a Mutant: the game icon in the bright style of the new banners. The Dragon, big and close, wings
spread, under a blue sky with sun rays; a tiny Dragon looks up at it from the grass. The text version
carries the bright logo across the bottom.

    ../marketing/GameIcon_Bright_1024.png     1024 x 1024  with the logo
    ../marketing/GameIcon_Bright.png           512 x 512   with the logo
    ../marketing/GameIcon_Bright_NoText.png    512 x 512   without the logo

    python make_icon_bright.py [--quick]

Needs ../marketing/Logo_Bright.png (make_banner_bright.py).
"""
import os
import shutil
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import make_marketing as M  # noqa: E402
import make_banner_bright as B  # noqa: E402
import make_banners_more as MB  # noqa: E402
from make_marketing import fit  # noqa: E402
from sam import core  # noqa: E402

from PIL import Image  # noqa: E402

OUT = M.OUT
ICON_CAM = ((0.3, -9.8, 0.7), (0.0, 0.0, 2.75), 62)
ICON_CAST = [  # body, traits, aura, location, turn, scale
    ("Dragon", [], "Normal", (0.0, 0.0, 0), -12, 1.0),
    ("Dragon", [], "Normal", (-1.55, -1.2, 0), 40, 0.22),    # the tiny one at its feet, looking up
]


def render_icon_cast(px, samples):
    M.clear_shot()
    for body, traits, aura, loc, rz, s in ICON_CAST:
        M.mutant(body, traits, aura, loc, rz, s)
    M.aim(M.RIG["cam"], *ICON_CAM[:2], lens=ICON_CAM[2])
    img = M.render(os.path.join(M.TMP, "icon.png"), px, px, samples, shadow=True)
    M.clear_shot()
    return img


def compose_icon(cast, logo, with_text, W=1024):
    H = W
    horizon = 0.84
    if cast.width != W:
        cast = cast.resize((W, H), Image.LANCZOS)
    bg = MB.sky(W, H, [(0.0, "#1565F2"), (0.42, "#3FA4FF"), (horizon, "#B9EEFF"), (1.0, "#B9EEFF")])
    hx, hy = W * 0.5, H * 0.3                          # behind the Dragon's head
    MB.rays(bg, hx, hy, ["#FFFFFF"], n=16, alpha=46, reach=0.9)
    MB.glow(bg, hx, hy, W * 0.36, H * 0.3, "#FFFBE0", 150)
    for x, y, cw, ch, seed, a in ((0.12, 0.12, 0.26, 0.08, 1, 210), (0.9, 0.2, 0.24, 0.07, 2, 200)):
        MB.cloud(bg, W * x, H * y, W * cw, H * ch, seed, alpha=a)
    for x, y, cw, ch, seed in ((0.08, 0.77, 0.5, 0.2, 11), (0.92, 0.75, 0.5, 0.22, 13), (0.5, 0.8, 0.5, 0.14, 12)):
        MB.cloud(bg, W * x, H * y, W * cw, H * ch, seed)
    B.meadow(bg, horizon)
    B.grass(bg, horizon, [(0.12, 0.88, 0.78, 0.95)], seed=21)
    MB.creatures(bg, cast, max(4, W // 200))
    B.sparkles(bg, [(W * 0.1, H * 0.3, H * 0.04), (W * 0.9, H * 0.42, H * 0.035), (W * 0.82, H * 0.08, H * 0.028),
                    (W * 0.2, H * 0.55, H * 0.024)])
    if with_text:
        lg = fit(logo, W * 0.94, H * 0.36)
        MB.add(bg, MB.place_layer(W, H, lg, W * 0.5, H * 0.995 - lg.height / 2), (H // 90, H // 70, 130))
    return bg.convert("RGB")


def main():
    quick = "--quick" in sys.argv
    bpy.ops.wm.read_factory_settings(use_empty=True)
    core.PALETTE_IMAGE_PATH = core.save_palette_textures(M.TMP)["Normal"]
    core.setup_render(res=512, samples=16)
    M.RIG = core._RIG
    bpy.context.scene.render.film_transparent = True
    M.COLL = core.ensure_collection("Marketing")
    B.sunny_lights()
    logo = Image.open(os.path.join(HERE, "..", "marketing", "Logo_Bright.png")).convert("RGBA")
    cast = render_icon_cast(512 if quick else 1024, 16 if quick else 128)
    sfx = "_quick" if quick else ""
    text = compose_icon(cast, logo, True)
    text.save(os.path.join(OUT, "GameIcon_Bright_1024%s.png" % sfx), optimize=True)
    text.resize((512, 512), Image.LANCZOS).save(os.path.join(OUT, "GameIcon_Bright%s.png" % sfx), optimize=True)
    plain = compose_icon(cast, logo, False)
    plain.resize((512, 512), Image.LANCZOS).save(os.path.join(OUT, "GameIcon_Bright_NoText%s.png" % sfx),
                                                optimize=True)
    print("wrote GameIcon_Bright*")
    shutil.rmtree(M.TMP, ignore_errors=True)


if __name__ == "__main__":
    main()
