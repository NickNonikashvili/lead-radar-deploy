"""Grow a Mutant v0.6 - LOD comparison sheet.

Re-imports the exported FBX files (Body_<X>.fbx = the full kit's base body, LOD1_<X>.fbx, LOD2_<X>.fbx),
renders each one on its own from the same camera, and lays them out as a labelled sheet.

    python render_lod_sheet_v06.py --lods DIR --out SHEET.png --bodies Wolf,Blob,... [--views front,low,back]
         [--res 360] [--samples 16]

Run with the Blender (bpy) python.
"""
import json
import os
import sys

import bpy  # noqa: F401  (must come before bmesh / mathutils users)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sam import core  # noqa: E402

REPO = os.path.dirname(HERE)
VIEWS = {"front": (0.55, -1.0, 0.45), "side": (1.0, -0.05, 0.25), "low": (0.8, -0.7, -0.08),
         "back": (-0.6, 1.0, 0.45), "top": (0.3, -0.5, 1.2)}


def args():
    a = sys.argv[1:]
    o = dict(lods=None, out=None, bodies="Wolf,Blob,Kraken,Shardback", views="front", res=360, samples=16, groups=1)
    i = 0
    while i < len(a):
        k = a[i].lstrip("-")
        o[k] = a[i + 1]
        i += 2
    o["bodies"] = [b for b in o["bodies"].split(",") if b]
    o["views"] = [v for v in o["views"].split(",") if v]
    o["res"] = int(o["res"])
    o["samples"] = int(o["samples"])
    return o


def import_fbx(path):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path, axis_forward="-Z", axis_up="Y")
    new = [o for o in bpy.data.objects if o not in before]
    for o in new:
        if o.type != "MESH":
            continue
        for slot in o.material_slots:
            m = slot.material
            if not m or not m.use_nodes:
                continue
            for n in m.node_tree.nodes:
                if n.type == "TEX_IMAGE":
                    n.interpolation = "Closest"
            # neon parts of the full body glow, like in game
            if "__Neon_" in o.name:
                b = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
                tex = next((n for n in m.node_tree.nodes if n.type == "TEX_IMAGE"), None)
                if b and tex:
                    m.node_tree.links.new(tex.outputs["Color"], b.inputs["Emission Color"])
                    b.inputs["Emission Strength"].default_value = 1.2
    return [o for o in new if o.type == "MESH"]


def tris(objs):
    n = 0
    for o in objs:
        o.data.calc_loop_triangles()
        n += len(o.data.loop_triangles)
    return n


def main():
    o = args()
    lods = os.path.abspath(o["lods"])
    stats = {s["body"]: s for s in json.load(open(os.path.join(lods, "lod_stats.json")))}
    tmp = os.path.join(os.path.dirname(os.path.abspath(o["out"])), "_sheet_cells")
    os.makedirs(tmp, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    core.setup_render(res=o["res"], samples=o["samples"])
    bpy.context.scene.render.threads_mode = "FIXED"
    bpy.context.scene.render.threads = 2
    cells = []
    for body in o["bodies"]:
        sets = [("kit", import_fbx(os.path.join(REPO, "fbx", "MutantBodies", "Body_%s.fbx" % body))),
                ("lod1", import_fbx(os.path.join(lods, "fbx", "LOD1_%s.fbx" % body))),
                ("lod2", import_fbx(os.path.join(lods, "fbx", "LOD2_%s.fbx" % body)))]
        allobj = [x for _, objs in sets for x in objs]
        for view in o["views"]:
            row = []
            for kind, objs in sets:
                for x in allobj:
                    x.hide_render = x not in objs
                p = os.path.join(tmp, "%s_%s_%s.png" % (body, view, kind))
                # the LODs keep the body's bounding box, so each cell framed on itself stays at the same scale
                core.render_objects(objs, p, view=VIEWS[view])
                row.append(dict(path=p, kind=kind, tris=tris(objs), parts=len(objs)))
            cells.append(dict(body=body, view=view, row=row, stats=stats.get(body, {})))
        for x in allobj:
            bpy.data.objects.remove(x)
        bpy.context.view_layer.update()
    compose(cells, o["out"], o["res"], int(o["groups"]))


def compose(cells, out, res, groups=1):
    from PIL import Image, ImageDraw, ImageFont
    font_dir = os.path.join(HERE, "fonts")
    titan = os.path.join(font_dir, "TitanOne-Regular.ttf")
    title = ImageFont.truetype(titan, 50)
    big = ImageFont.truetype(titan, 25)
    head = ImageFont.truetype(titan, 24)
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
    lab_w, head_h, foot_h, pad, gap = 170, 150, 58, 12, 34
    rows = (len(cells) + groups - 1) // groups
    gw = lab_w + 3 * (res + pad)
    W = pad + groups * gw + (groups - 1) * gap + pad
    H = head_h + rows * (res + foot_h + pad) + 40
    img = Image.new("RGB", (W, H), (24, 30, 38))
    d = ImageDraw.Draw(img)
    d.text((pad + 8, 18), "Mutant LODs: full kit vs LOD1 vs LOD2", font=title, fill=(255, 255, 255))
    heads = [("FULL KIT", "rigged + animated · under 120 studs"), ("LOD1", "1 static MeshPart · 120-300 studs"),
             ("LOD2", "1 MeshPart · far / crowded servers")]
    for g in range(groups):
        gx = pad + g * (gw + gap)
        for i, (h1, h2) in enumerate(heads):
            x = gx + lab_w + i * (res + pad)
            d.text((x + 6, 92), h1, font=head, fill=(150, 235, 205))
            d.text((x + 6, 122), h2, font=small, fill=(170, 180, 195))
    for n, c in enumerate(cells):
        g, r = n // rows, n % rows
        gx = pad + g * (gw + gap)
        y = head_h + r * (res + foot_h + pad)
        s = c["stats"]
        d.text((gx + 4, y + 10), c["body"], font=big, fill=(255, 255, 255))
        if c["view"] != "front":
            d.text((gx + 4, y + 44), "view: %s" % c["view"], font=small, fill=(170, 180, 195))
        if s:
            d.text((gx + 4, y + 70), "LOD1 %s%% of tris" % s.get("lod1_pct", "?"), font=small, fill=(255, 214, 90))
            if s.get("kit_base_parts"):
                d.text((gx + 4, y + 92), "%d parts -> 1" % s["kit_base_parts"], font=small, fill=(255, 214, 90))
        for i, cell in enumerate(c["row"]):
            x = gx + lab_w + i * (res + pad)
            d.rounded_rectangle((x, y, x + res, y + res + foot_h - 6), 14, fill=(40, 50, 62))
            im = Image.open(cell["path"]).convert("RGBA")
            img.paste(im, (x, y), im)
            if cell["kind"] == "kit":
                parts = s.get("kit_base_parts", cell["parts"])
                txt = "%d parts · %s tris" % (parts, format(s.get("body_tris", cell["tris"]), ","))
            else:
                txt = "1 part · %s tris" % format(cell["tris"], ",")
            d.text((x + 12, y + res + 12), txt, font=big, fill=(255, 255, 255))
    d.text((pad + 8, H - 32), "Same size, pivot (bottom centre) and facing (-Z) as the kit. LOD meshes use one shared "
           "palette texture (MutantPalette.png). Kit tris = base body only (no traits / aura / mutation parts).",
           font=small, fill=(140, 150, 165))
    img.save(out)
    print("sheet", out, img.size)


if __name__ == "__main__":
    main()
