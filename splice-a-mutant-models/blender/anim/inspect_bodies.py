"""
Rig authoring sheets: for each body, orthographic side / top / front views with a stud grid
(labels in Blender body coordinates) so the joints can be placed by eye.

    python anim/inspect_bodies.py OUT_DIR [Body,Body,...]
"""
import json
import math
import os
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

VIEW = 520


def ortho_cam(name, loc, look, up, scale):
    cam = bpy.data.cameras.new(name)
    cam.type = "ORTHO"
    cam.ortho_scale = scale
    cam.clip_end = 200
    ob = bpy.data.objects.new(name, cam)
    bpy.context.scene.collection.objects.link(ob)
    ob.location = loc
    look, up = Vector(look).normalized(), Vector(up).normalized()
    right = look.cross(up)
    from mathutils import Matrix
    M = Matrix((right, up, -look)).transposed()      # columns = camera X, Y, Z
    ob.rotation_euler = M.to_euler()
    return ob


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    out = argv[0]
    only = argv[1].split(",") if len(argv) > 1 else None
    os.makedirs(out, exist_ok=True)
    C.fresh_scene()
    core, mm = C.load_mutants()
    C.setup_cycles(VIEW, VIEW, samples=6)
    C.add_lights()
    info = {}
    for body in (only or C.body_order()):
        coll = bpy.data.collections.new(body)
        bpy.context.scene.collection.children.link(coll)
        b, ctx = C.build_kit(core, mm, body, coll, traits=False)
        objs = b.finalize()
        mn, mx = C.bbox_all(objs)
        c = (mn + mx) / 2
        span = max((mx - mn).x, (mx - mn).y, (mx - mn).z) * 1.12 + 0.4
        views = dict(
            side=dict(loc=(c.x + 40, c.y, c.z), look=(-1, 0, 0), up=(0, 0, 1), h=("y", 1), v=("z", 1)),
            top=dict(loc=(c.x, c.y, c.z + 40), look=(0, 0, -1), up=(0, -1, 0), h=("x", -1), v=("y", -1)),
            front=dict(loc=(c.x, c.y - 40, c.z), look=(0, 1, 0), up=(0, 0, 1), h=("x", 1), v=("z", 1)),
        )
        rec = dict(center=list(c), span=span, mn=list(mn), mx=list(mx),
                   head_c=list(ctx.head_c) if ctx.head_c is not None else None, head_r=ctx.head_r,
                   tail=[list(map(float, ctx.tail[0])), list(map(float, ctx.tail[1]))] if ctx.tail else None,
                   wings=[list(map(float, ctx.wings[0])), list(map(float, ctx.wings[1]))] if ctx.wings else None,
                   foot=list(ctx.foot) if ctx.foot else None, waist_z=ctx.waist_z)
        for vn, v in views.items():
            cam = ortho_cam("cam_" + vn, v["loc"], v["look"], v["up"], span)
            bpy.context.scene.camera = cam
            bpy.context.scene.render.filepath = os.path.join(out, "%s_%s.png" % (body, vn))
            bpy.ops.render.render(write_still=True)
            bpy.data.objects.remove(cam, do_unlink=True)
        info[body] = rec
        for o in list(coll.objects):
            bpy.data.objects.remove(o, do_unlink=True)
        print("sheet", body, "span %.2f" % span, flush=True)
    with open(os.path.join(out, "info.json"), "w") as f:
        json.dump(info, f, indent=1)


main()
