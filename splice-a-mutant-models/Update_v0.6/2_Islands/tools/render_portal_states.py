"""Render each portal twice for the model sheet: only the `__Locked` parts, then only the `__Open` parts.

    nice -n 5 <blender-python> tools/render_portal_states.py OUTDIR      -> OUTDIR/Portal_X__Locked.png, __Open.png
"""
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
BLENDER = os.path.normpath(os.path.join(TOOLS, "..", "..", "..", "blender"))
sys.path.insert(0, BLENDER)

import bpy      # noqa: E402
import build    # noqa: E402


def main():
    out = os.path.abspath(sys.argv[-1])
    os.makedirs(out, exist_ok=True)
    build.fresh_scene()
    core = build.load_modules(["v06_portals"])
    paths = core.save_palette_textures(os.path.join(out, "_tex"))
    core.PALETTE_IMAGE_PATH = paths["Normal"]
    core.setup_render(res=512, samples=24)
    sc = bpy.context.scene
    sc.render.threads_mode = "FIXED"
    sc.render.threads = 2
    root = core.ensure_collection("Portals")
    for name in core.ORDER:
        b = core.Builder(name, core.ensure_collection(name, root))
        core.MODELS[name]["fn"](b)
        objs = b.finalize()
        for state, other in (("Locked", "__Open"), ("Open", "__Locked")):
            keep = [o for o in objs if other not in o.name]
            core.render_objects(keep, os.path.join(out, "%s__%s.png" % (name, state)), **b.meta.get("render", {}))
        for o in objs:
            o.hide_render = True
    import shutil
    shutil.rmtree(os.path.join(out, "_tex"), ignore_errors=True)


if __name__ == "__main__":
    main()
