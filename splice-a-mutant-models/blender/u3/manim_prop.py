"""
Prop_Sentinel_Blade: the energy blade the Sentinel holds in its right gauntlet for its Sword attacks.

    python u3/manim_prop.py OUT_DIR

OUT_DIR/Prop_Sentinel_Blade.fbx   grip at the origin (marker cube "Grip"), blade pointing forward = -Z in Roblox
                                  (the house weapon rule; -Y in Blender), glowing edge down, 3.3 studs grip to tip
OUT_DIR/Prop_Sentinel_Blade.png   preview (transparent)
"""
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "anim"))
import common as C  # noqa: E402

YZ = Matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0)))      # polygon (y, z) in Blender, extruded along X


def build(core, coll, marker=True):
    b = core.Builder("Prop_Sentinel_Blade", coll)
    b.set_group("Prop_Sentinel_Blade")
    Cc, D, L = "Titan", "TitanDark", "TitanLight"
    # grip (along -Y), pommel behind the hand, guard in front of it
    b.cyl((0, 0.14, 0), 0.075, 0.48, "VoidBlack", rot=(90, 0, 0), segs=10)
    b.sphere((0, 0.17, 0), 0.1, D, segs=12, rings=8)
    b.box((0, -0.28, 0), (0.18, 0.16, 0.62), D, bevel=0.04)
    b.box((0, -0.3, 0), (0.24, 0.1, 0.3), Cc, bevel=0.03)
    b.sphere((0, -0.3, 0.0), 0.07, "NeonCyan", segs=10, rings=6, cls="neon")
    # blade: an armoured spine with a glowing edge, pointing forward
    spine = [(-0.36, 0.1), (-2.7, 0.06), (-3.3, -0.06), (-2.85, -0.12), (-0.36, -0.14)]
    b.extrude(spine, 0.09, Cc, rot=YZ, bevel=0.025)
    plate = [(-0.4, 0.13), (-1.6, 0.11), (-1.7, 0.05), (-0.4, 0.05)]
    b.extrude(plate, 0.13, D, rot=YZ, bevel=0.02)
    edge = [(-0.42, -0.13), (-2.85, -0.11), (-3.32, -0.06), (-2.9, -0.2), (-0.42, -0.22)]
    b.extrude(edge, 0.05, "NeonCyan", rot=YZ, cls="neon")
    for y in (-0.8, -1.3, -1.8, -2.3):
        b.box((0, y, 0.0), (0.1, 0.06, 0.05), "NeonCyan", bevel=0.0, cls="neon")
    if marker:
        # tiny marker cube at the grip, like the kits' Rig_ markers: weld to this, then make it invisible
        b.set_group("Grip")
        b.box((0, 0, 0), (0.1, 0.1, 0.1), "TitanDark", bevel=0.0)
    return b.finalize()


def main():
    out = sys.argv[-1]
    C.fresh_scene()
    from sam import core
    tex = core.save_palette_textures(os.path.join("/tmp", "sam_anim_tex"))
    core.PALETTE_IMAGE_PATH = tex["Normal"]
    coll = bpy.data.collections.new("Prop")
    bpy.context.scene.collection.children.link(coll)
    objs = build(core, coll)
    core.export_fbx(objs, os.path.join(out, "Prop_Sentinel_Blade.fbx"))
    sc = C.setup_cycles(512, 512, samples=24, transparent=True)
    sc.render.threads_mode = "FIXED"
    sc.render.threads = 1
    C.add_lights()
    mn, mx = C.bbox_all(objs)
    ctr = (mn + mx) / 2
    look = Vector((0.85, 0.35, -0.4)).normalized()
    cam = C.ortho_cam("Cam", ctr - look * 20, look, (0, 0, 1), 3.9)
    sc.camera = cam
    sc.render.filepath = os.path.join(out, "Prop_Sentinel_Blade.png")
    bpy.ops.render.render(write_still=True)
    print("prop done", [o.name for o in objs])


if __name__ == "__main__":
    main()
