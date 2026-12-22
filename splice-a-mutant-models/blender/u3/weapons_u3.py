"""Update 3: build the swords, pistols and props, export FBX, render icons and previews.

    python u3/weapons_u3.py --out ../Update_3/5_Weapons_and_Props [--modules u3_swords,u3_pistols,u3_props]
                            [--only A,B] [--no-render] [--samples 16] [--res 512]

Writes OUT/fbx/<Category>/<Model>.fbx, OUT/icons/Icon_<Model>.png (weapons: 3/4 view, blade up-right / barrel
pointing right, no ground), OUT/previews/<Model>.png (props, with a soft ground shadow), OUT/textures/ (palette)
and OUT/models_u3.json (size, tris, parts, markers) merged with what is already there."""
import json
import math
import os
import sys
import time

import bpy
from mathutils import Vector, Euler

HERE = os.path.dirname(os.path.abspath(__file__))
BL = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, BL)
import build  # noqa: E402


def args():
    a = sys.argv
    a = a[a.index("--") + 1:] if "--" in a else a[1:]
    o = dict(out=None, modules=["u3_swords", "u3_pistols", "u3_props"], only=None, render=True, samples=16, res=512)
    i = 0
    while i < len(a):
        k = a[i]
        if k == "--out":
            o["out"] = a[i + 1]; i += 1
        elif k == "--modules":
            o["modules"] = a[i + 1].split(","); i += 1
        elif k == "--only":
            o["only"] = a[i + 1].split(","); i += 1
        elif k == "--no-render":
            o["render"] = False
        elif k == "--samples":
            o["samples"] = int(a[i + 1]); i += 1
        elif k == "--res":
            o["res"] = int(a[i + 1]); i += 1
        i += 1
    return o


def main():
    o = args()
    out = os.path.abspath(o["out"])
    build.fresh_scene()
    core = build.load_modules(o["modules"])
    sc = bpy.context.scene
    paths = core.save_palette_textures(os.path.join(out, "textures"))
    core.PALETTE_IMAGE_PATH = paths["Normal"]
    if o["render"]:
        core.setup_render(res=o["res"], samples=o["samples"])
        sc.render.threads_mode = "FIXED"
        sc.render.threads = 1
    root = core.ensure_collection("U3")
    mpath = os.path.join(out, "models_u3.json")
    data = json.load(open(mpath)) if os.path.exists(mpath) else {}
    names = [n for n in core.ORDER if not o["only"] or n in o["only"]]
    x_off = 0.0
    for name in names:
        spec = core.MODELS[name]
        cat = spec["category"]
        coll = core.ensure_collection(name, root)
        b = core.Builder(name, coll)
        t = time.time()
        spec["fn"](b)
        all_objs = b.finalize()
        excl = set(b.meta.get("export_exclude_groups", []))
        objs = [ob for ob in all_objs if ob["sam_group"] not in excl]
        mn, mx = core.bbox(objs)
        parts = [dict(name=ob.name, cls=ob["sam_cls"], tris=core.tri_count(ob)) for ob in objs]
        real = [p for p in parts if "_Att_" not in p["name"]]
        entry = dict(category=cat, desc=spec["desc"], size_studs=[round(v, 2) for v in (mx - mn)],
                     tris=sum(p["tris"] for p in real), parts=parts, markers=b.meta.get("markers", {}),
                     names=b.meta.get("names", {}))
        entry["markers"] = {k: v for k, v in entry["markers"].items()}
        data[name] = entry
        core.export_fbx(objs, os.path.join(out, "fbx", cat, name + ".fbx"))
        if o["render"]:
            vis = [ob for ob in all_objs if "_Att_" not in ob.name and "_Slot" not in ob.name]
            for ob in all_objs:
                ob.hide_render = "_Att_" in ob.name or "_Slot" in ob.name
            g = core._RIG["ground"]
            if cat in ("Swords", "Pistols"):
                rx = -42 if cat == "Swords" else 8
                for ob in all_objs:
                    ob.rotation_euler = Euler((math.radians(rx), 0, 0))
                bpy.context.view_layer.update()
                g.hide_render = True
                view = (-1.0, -0.42, 0.32) if cat == "Swords" else (-1.0, -0.55, 0.3)
                core.render_objects(vis, os.path.join(out, "icons", "Icon_%s.png" % name), view=view, margin=1.0)
                for ob in all_objs:
                    ob.rotation_euler = Euler((0, 0, 0))
                g.hide_render = False
            else:
                view = b.meta.get("render", {}).get("view", (0.55, -1.0, 0.42))
                core.render_objects(vis, os.path.join(out, "previews", name + ".png"), view=view)
        # move it aside so the next model renders alone
        for ob in all_objs:
            ob.location.x += x_off + 100
        x_off += 20
        print("[%5.1fs] %-28s %-8s %5d tris %s" % (time.time() - t, name, cat, entry["tris"],
                                                   "x".join("%g" % v for v in entry["size_studs"])), flush=True)
        with open(mpath, "w") as f:
            json.dump(data, f, indent=1)


if __name__ == "__main__":
    main()
