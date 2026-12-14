"""
Rig check: every piece of a kit coloured by the bone it rides on, with the joints marked.
    python anim/seg_check.py OUT_DIR [Body,Body,...] [--traits]
Writes OUT_DIR/seg_<Body>.png (3/4 view + side view + legend) and OUT_DIR/rig_<Body>.txt.
"""
import colorsys
import math
import os
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
from rigbuild import build_rig  # noqa: E402

RES = 560


def bone_colors(names):
    out = {"Root": (0.35, 0.35, 0.35)}
    k = 0
    for n in names:
        if n == "Root":
            continue
        h = (k * 0.61803) % 1.0
        out[n] = colorsys.hsv_to_rgb(h, 0.75, 0.95)
        k += 1
    return out


def flat_mat(name, rgb):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs[0].default_value = (*rgb, 1)
    e.inputs[1].default_value = 1.0
    # a little shading so shapes read: mix with a diffuse
    d = nt.nodes.new("ShaderNodeBsdfDiffuse")
    d.inputs[0].default_value = (*rgb, 1)
    mix = nt.nodes.new("ShaderNodeAddShader")
    e.inputs[1].default_value = 0.35
    nt.links.new(e.outputs[0], mix.inputs[0])
    nt.links.new(d.outputs[0], mix.inputs[1])
    nt.links.new(mix.outputs[0], o.inputs[0])
    return m


def main():
    argv = [a for a in sys.argv[1:] if not a.startswith("--")]
    out = argv[0]
    only = argv[1].split(",") if len(argv) > 1 else None
    traits = "--traits" in sys.argv
    os.makedirs(out, exist_ok=True)
    from PIL import Image, ImageDraw
    C.fresh_scene()
    core, mm = C.load_mutants()
    sc = C.setup_cycles(RES, RES, samples=6, transparent=False)
    C.add_lights()
    sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.16, 0.17, 0.2, 1)
    sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.6
    for body in (only or C.body_order()):
        coll = bpy.data.collections.new(body)
        bpy.context.scene.collection.children.link(coll)
        rig = build_rig(core, mm, body, coll, traits=traits)
        with open(os.path.join(out, "rig_%s.txt" % body), "w") as fh:
            fh.write(rig.summary() + "\n")
        cols = bone_colors(["Root"] + list(rig.bones))
        mats = {n: flat_mat("M_" + n, c) for n, c in cols.items()}
        for ob in rig.b.parts:
            ob.data.materials.clear()
            ob.data.materials.append(mats[rig.prim_bone[ob.name]])
        balls = []
        mn, mx = C.bbox_all(rig.b.parts)
        ctr = (mn + mx) / 2
        span = max((mx - mn).x, (mx - mn).y, (mx - mn).z) * 1.15
        imgs = []
        for tag, look, up in (("q", (0.62, 0.62, -0.48), (0, 0, 1)), ("s", (-1, 0, 0), (0, 0, 1)),
                              ("t", (0, 0, -1), (0, -1, 0))):
            lk = Vector(look).normalized()
            cam = C.ortho_cam("cam_" + tag, ctr - lk * 30, lk, up, span)
            sc.camera = cam
            path = os.path.join(out, "_tmp_%s.png" % tag)
            sc.render.filepath = path
            bpy.ops.render.render(write_still=True)
            imgs.append(Image.open(path).convert("RGB"))
            bpy.data.objects.remove(cam, do_unlink=True)
        W = RES * 3
        sheet = Image.new("RGB", (W, RES + 120), (250, 250, 252))
        for i, im in enumerate(imgs):
            sheet.paste(im, (i * RES, 0))
        dr = ImageDraw.Draw(sheet)
        dr.text((8, 6), "%s  (%s)   3/4 front-left | side (front = left) | top (front = up)" % (body, rig.family),
                fill=(0, 0, 0))
        x, y = 8, RES + 6
        for n in ["Root"] + list(rig.bones):
            bn = rig.bones.get(n)
            cnt = len(bn.prims) if bn else sum(1 for v in rig.prim_bone.values() if v == "Root")
            c = tuple(int(255 * v) for v in cols[n])
            dr.rectangle((x, y, x + 12, y + 12), fill=c)
            dr.text((x + 16, y), "%s (%d)" % (n, cnt), fill=(0, 0, 0))
            x += 150
            if x > W - 150:
                x, y = 8, y + 18
        sheet.save(os.path.join(out, "seg_%s.png" % body))
        for o in balls:
            bpy.data.objects.remove(o, do_unlink=True)
        for ob in list(coll.objects):
            bpy.data.objects.remove(ob, do_unlink=True)
        print("seg", body, flush=True)


if __name__ == "__main__":
    main()
