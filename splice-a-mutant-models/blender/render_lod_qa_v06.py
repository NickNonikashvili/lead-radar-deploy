"""Grow a Mutant v0.6 - all-bodies LOD check: the full body next to its LOD1 and LOD2 for every body, small.

    python render_lod_qa_v06.py --lods DIR --out PNG [--res 150] [--samples 6] [--cols 4]
"""
import json
import os
import sys

import bpy  # noqa: F401

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sam import core  # noqa: E402
import render_lod_sheet_v06 as S  # noqa: E402


def main():
    a = sys.argv[1:]
    o = dict(lods=None, out=None, res="150", samples="6", cols="4")
    for i, k in enumerate(a):
        if k.startswith("--") and i + 1 < len(a):
            o[k[2:]] = a[i + 1]
    res, cols = int(o["res"]), int(o["cols"])
    lods = os.path.abspath(o["lods"])
    stats = json.load(open(os.path.join(lods, "lod_stats.json")))
    tmp = os.path.join(os.path.dirname(os.path.abspath(o["out"])), "_qa_cells")
    os.makedirs(tmp, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    core.setup_render(res=res, samples=int(o["samples"]))
    bpy.context.scene.render.threads_mode = "FIXED"
    bpy.context.scene.render.threads = 2
    cells = []
    for row in stats:
        body = row["body"]
        sets = [("kit", S.import_fbx(os.path.join(S.REPO, "fbx", "MutantBodies", "Body_%s.fbx" % body))),
                ("lod1", S.import_fbx(os.path.join(lods, "fbx", "LOD1_%s.fbx" % body))),
                ("lod2", S.import_fbx(os.path.join(lods, "fbx", "LOD2_%s.fbx" % body)))]
        allobj = [x for _, objs in sets for x in objs]
        paths = []
        for kind, objs in sets:
            for x in allobj:
                x.hide_render = x not in objs
            p = os.path.join(tmp, "%s_%s.png" % (body, kind))
            core.render_objects(objs, p, view=S.VIEWS["front"])
            paths.append(p)
        cells.append((row, paths))
        for x in allobj:
            bpy.data.objects.remove(x)
        bpy.context.view_layer.update()
    compose(cells, o["out"], res, cols)


def compose(cells, out, res, cols):
    from PIL import Image, ImageDraw, ImageFont
    titan = os.path.join(HERE, "fonts", "TitanOne-Regular.ttf")
    f_title = ImageFont.truetype(titan, 40)
    f_name = ImageFont.truetype(titan, 20)
    f_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
    cw, ch, pad = 3 * res + 16, res + 46, 10
    rows = (len(cells) + cols - 1) // cols
    W = pad + cols * (cw + pad)
    H = 70 + rows * (ch + pad) + pad
    img = Image.new("RGB", (W, H), (24, 30, 38))
    d = ImageDraw.Draw(img)
    d.text((pad + 6, 14), "All 64 bodies: body | LOD1 | LOD2", font=f_title, fill=(255, 255, 255))
    for n, (row, paths) in enumerate(cells):
        x = pad + (n % cols) * (cw + pad)
        y = 70 + (n // cols) * (ch + pad)
        d.rounded_rectangle((x, y, x + cw, y + ch), 10, fill=(38, 48, 60))
        for i, p in enumerate(paths):
            im = Image.open(p).convert("RGBA")
            img.paste(im, (x + 4 + i * (res + 4), y + 4), im)
        d.text((x + 8, y + res + 8), row["body"], font=f_name, fill=(255, 255, 255))
        txt = "%s tris  ->  %s  ->  %s" % (format(row["body_tris"], ","), format(row["lod1_tris"], ","), row["lod2_tris"])
        d.text((x + cw - 8 - d.textlength(txt, font=f_small), y + res + 14), txt, font=f_small, fill=(255, 214, 90))
    img.save(out)
    print("qa", out, img.size)


if __name__ == "__main__":
    main()
