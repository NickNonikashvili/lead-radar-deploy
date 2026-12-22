"""
Grow a Mutant - build every model.

Command line (Blender installed):
    blender -b -P build.py -- [options]
or with the `bpy` Python module:
    python build.py [options]
or inside Blender: open this file in the Scripting workspace and press Run
(builds everything into a new scene called "SpliceAMutant" and exports FBX).

Options
    --only A,B,C        build only these models (names from the model list)
    --modules a,b       only these modules (mutants, lab, items, world, decor, building)
    --render            render a transparent 512px preview/icon per model
    --no-export         skip FBX export
    --blend PATH        save the resulting .blend
    --out DIR           output folder (default: ../ next to this script)
    --res N / --samples N   preview resolution (512) and Cycles samples (24)
    --list              print every model name and exit
    --manifest PATH     also write the manifest of the models built to PATH, rewritten after every model
                        (works with --only; the default manifest.json is written only by a full build)
"""
import importlib
import json
import math
import os
import sys
import time

import bpy

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else None
if not HERE or not os.path.exists(os.path.join(HERE, "sam")):
    try:  # running from Blender's text editor
        HERE = os.path.dirname(bpy.path.abspath(bpy.context.space_data.text.filepath))
    except Exception:
        pass
if HERE not in sys.path:
    sys.path.insert(0, HERE)

MODULES = ["mutants", "lab", "items", "world", "decor", "building", "v02_sim", "v02_world", "story", "luck", "v06_upgrader", "v06_frost", "v06_abyss", "v06_portals", "v06_gear", "v06_eggs", "u3_vfx", "u3_swords", "u3_pistols", "u3_props"]


def parse_args():
    argv = sys.argv
    argv = argv[argv.index("--") + 1:] if "--" in argv else (argv[1:] if not bpy.app.binary_path or
                                                              os.path.basename(argv[0]).endswith(".py") else [])
    opts = dict(only=None, modules=None, render=False, export=True, blend=None,
                out=os.path.normpath(os.path.join(HERE, "..")), list=False, res=512, samples=24, manifest=None)
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--only":
            opts["only"] = [x.strip() for x in argv[i + 1].split(",") if x.strip()]; i += 1
        elif a == "--modules":
            opts["modules"] = [x.strip() for x in argv[i + 1].split(",") if x.strip()]; i += 1
        elif a == "--render":
            opts["render"] = True
        elif a == "--no-export":
            opts["export"] = False
        elif a == "--blend":
            opts["blend"] = argv[i + 1]; i += 1
        elif a == "--out":
            opts["out"] = argv[i + 1]; i += 1
        elif a == "--res":
            opts["res"] = int(argv[i + 1]); i += 1
        elif a == "--samples":
            opts["samples"] = int(argv[i + 1]); i += 1
        elif a == "--list":
            opts["list"] = True
        elif a == "--manifest":
            opts["manifest"] = argv[i + 1]; i += 1
        i += 1
    return opts


def load_modules(names):
    from sam import core
    importlib.reload(core)
    core.clear_registry()
    mods = []
    for n in names:
        full = "sam.models_%s" % n
        if not os.path.exists(os.path.join(HERE, "sam", "models_%s.py" % n)):
            print("  (module %s not found, skipped)" % full)
            continue
        if full in sys.modules:
            m = importlib.reload(sys.modules[full])
        else:
            m = importlib.import_module(full)
        mods.append(m)
    return core


def fresh_scene():
    if bpy.app.background:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        sc = bpy.context.scene
    else:
        sc = bpy.data.scenes.new("SpliceAMutant")
        bpy.context.window.scene = sc
    sc.unit_settings.system = "METRIC"
    sc.unit_settings.scale_length = 1.0
    return sc


def main():
    opts = parse_args()
    t0 = time.time()
    fresh_scene()
    core = load_modules(opts["modules"] or MODULES)
    names = [n for n in core.ORDER if (not opts["only"] or n in opts["only"])]
    mm = sys.modules.get("sam.models_mutants")
    if mm is not None and getattr(mm, "LOAD_ERRORS", None) and not opts["only"]:
        raise SystemExit("refusing a full build: these modules failed to load: %s" % ", ".join(mm.LOAD_ERRORS))
    if opts["list"]:
        for n in core.ORDER:
            s = core.MODELS[n]
            print("%-28s %-12s %s" % (n, s["category"], s["desc"]))
        return
    out = opts["out"]
    tex_dir = os.path.join(out, "textures")
    paths = core.save_palette_textures(tex_dir)
    core.PALETTE_IMAGE_PATH = paths["Normal"]
    if opts["render"]:
        core.setup_render(res=opts["res"], samples=opts["samples"])

    root = core.ensure_collection("SpliceAMutant")
    cat_rows = {}
    manifest = []
    for name in names:
        spec = core.MODELS[name]
        cat = spec["category"]
        ccoll = core.ensure_collection(cat, root)
        mcoll = core.ensure_collection(name, ccoll)
        b = core.Builder(name, mcoll)
        if cat.startswith("W2_"):
            b.max_bseg = 1
        t = time.time()
        spec["fn"](b)
        all_objs = b.finalize()
        excl = set(b.meta.get("export_exclude_groups", []))
        objs = [o for o in all_objs if o["sam_group"] not in excl]
        for o in all_objs:
            if o["sam_group"] in excl:   # reference geometry: shown in previews only
                o.name = "%s__ref" % name
                o.hide_viewport = True
        mn, mx = core.bbox(objs)
        parts = [dict(name=o.name, cls=o["sam_cls"], tris=core.tri_count(o)) for o in objs]
        total = sum(p["tris"] for p in parts)
        dims = [round(x, 2) for x in (mx - mn)]
        entry = dict(name=name, category=cat, desc=spec["desc"], dims=dims, tris=total, parts=parts,
                     meta=b.meta)
        manifest.append(entry)
        if opts["manifest"]:
            with open(opts["manifest"], "w") as f:
                json.dump(manifest, f, indent=1)
        warn = " !!! >10k tris in one part" if any(p["tris"] > 10000 for p in parts) else ""
        if warn and os.environ.get("SAM_PARTS"):
            print("    parts:", ", ".join("%s=%d" % (p["name"], p["tris"]) for p in parts))
        print("[%5.1fs] %-26s %-10s %5d tris  %s studs  %d parts%s" % (
            time.time() - t, name, cat, total, "x".join("%g" % d for d in dims), len(parts), warn))
        if opts["export"]:
            core.export_fbx(objs, os.path.join(out, "fbx", cat, name + ".fbx"))
        if opts["render"]:
            core.render_objects(all_objs, os.path.join(out, "previews", "icons", name + ".png"),
                                **b.meta.get("render", {}))
        # free generic names (Body, Trait_*, Aura_*) so the next kit exports them cleanly
        # (the stand-alone Trait_X / Aura_X models use the same names as the kit parts)
        for o in all_objs:
            if not o.name.startswith(name) or cat in ("MutantBodies", "MutantTraits", "MutantAuras"):
                o.name = "%s.%s" % (name, o.name)
                o.data.name = o.name
        # lay the model out in a grid, one row per category
        row = cat_rows.setdefault(cat, dict(x=0.0, y=len(cat_rows) * -60.0))
        w = (mx.x - mn.x)
        for o in all_objs:
            o.location.x += row["x"] - mn.x
            o.location.y += row["y"]
        row["x"] += w + 6.0
    if opts["blend"]:
        for img in bpy.data.images:     # keep the palette inside the .blend
            if img.name.startswith("Palette_") and not img.packed_file:
                img.pack()
        for name in ("SAM_PreviewCam", "SAM_Sun", "SAM_Fill", "SAM_ShadowCatcher"):
            ob = bpy.data.objects.get(name)
            if ob:
                bpy.data.objects.remove(ob)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(opts["blend"]), compress=True)
    if not opts["only"]:
        with open(os.path.join(out, "manifest.json"), "w") as f:
            json.dump(manifest, f, indent=1)
    print("Built %d models in %.1fs" % (len(names), time.time() - t0))
    return manifest


if __name__ == "__main__":
    main()
