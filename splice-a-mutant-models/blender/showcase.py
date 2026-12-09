"""
Render example mutants from the kits (body + chosen traits + aura, with the
aura's palette texture applied) - handy for checking fit and for marketing.

    python showcase.py [--out DIR] [--bodies Blob,Crab] [--combos all|demo|mythic|debug] [--res 512]
"""
import os
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from sam import core  # noqa: E402
from sam import models_mutants as mm  # noqa: E402

COMBOS_CHECK = [
    ("A", ["Horns", "Wings", "Tail", "Glow"], "Gold"),
    ("B", ["ExtraEyes", "Spikes", "Fungus", "Crystal"], "Toxic"),
    ("C", ["Void", "Slime", "Pumpkin"], "Void"),
    ("D", ["Frostbite", "Cosmic"], "Cosmic"),
    ("E", [], "Rainbow"),
]
COMBOS_MYTHIC = [
    ("M1", ["Halo", "AngelWings", "Cloud"], "Gold"),
    ("M2", ["DemonHorns", "DevilTail", "Flame"], "Void"),
    ("M3", ["UnicornHorn", "Mane", "Crown"], "Rainbow"),
    ("M4", ["DragonWings", "FoxTails", "Tentacles"], "Toxic"),
]
COMBOS_DEBUG = [("F", ["Frostbite"], "Normal"), ("G", ["Cosmic"], "Normal")]
COMBOS_DEMO = {
    "Blob": (["Horns", "Glow"], "Normal"),
    "Slug": (["Fungus", "Tail"], "Gold"),
    "Crab": (["Crystal", "Spikes"], "Normal"),
    "Frog": (["Wings", "ExtraEyes"], "Rainbow"),
    "Bat": (["Void", "Horns"], "Void"),
    "Worm": (["Cosmic", "Glow", "Wings"], "Cosmic"),
    "Axolotl": (["Pumpkin", "Slime"], "Toxic"),
}


def args():
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    o = dict(out=os.path.normpath(os.path.join(HERE, "..", "previews", "showcase")), bodies=mm.BODY_ORDER,
             combos="demo", res=512)
    i = 0
    while i < len(a):
        if a[i] == "--out":
            o["out"] = a[i + 1]; i += 1
        elif a[i] == "--bodies":
            o["bodies"] = a[i + 1].split(","); i += 1
        elif a[i] == "--combos":
            o["combos"] = a[i + 1]; i += 1
        elif a[i] == "--res":
            o["res"] = int(a[i + 1]); i += 1
        i += 1
    return o


def set_palette(aura, frame=1):
    mat = bpy.data.materials.get("SAM_Palette")
    if not mat:
        return
    tex = [n for n in mat.node_tree.nodes if n.type == "TEX_IMAGE"][0]
    name = "Rainbow%d" % frame if aura == "Rainbow" else aura
    img = bpy.data.images.get("Palette_" + name)
    if img is None:
        img = bpy.data.images.load(os.path.join(TEX, "Palette_%s.png" % name))
        img.name = "Palette_" + name
    tex.image = img


def main():
    global TEX
    o = args()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    TEX = os.path.join(o["out"], "_tex")
    core.PALETTE_IMAGE_PATH = core.save_palette_textures(TEX)["Normal"]
    core.setup_render(res=o["res"], samples=28)
    coll = core.ensure_collection("Showcase")
    for body in o["bodies"]:
        b = core.Builder("Kit_" + body, coll)
        core.MODELS["Kit_" + body]["fn"](b)
        objs = b.finalize()
        combos = (COMBOS_CHECK if o["combos"] == "all" else COMBOS_DEBUG if o["combos"] == "debug"
                  else COMBOS_MYTHIC if o["combos"] == "mythic"
                  else [("", ) + COMBOS_DEMO.get(body, (["Horns"], "Normal"))])
        for tag, traits, aura in combos:
            traits = mm.visible_traits(traits)  # one trait per slot, like the game
            keep = {"Body"} | {"Trait_" + t for t in traits} | ({"Aura_" + aura} if aura != "Normal" else set())
            vis = [ob for ob in objs if ob["sam_group"] in keep]
            for ob in objs:
                ob.hide_render = ob not in vis
            set_palette(aura)
            fn = "%s%s.png" % (body, ("_" + tag) if tag else "")
            core.render_objects(vis, os.path.join(o["out"], fn), view=(0.62, -1.0, 0.42))
            print("rendered", fn, traits, aura)
        for ob in objs:
            bpy.data.objects.remove(ob)
        set_palette("Normal")
    if o["combos"] == "demo":
        # banners from every demo render in the folder: GDD bodies, then the mythic pack
        for names, fn in (([b for b in mm.BODY_ORDER if b not in mm.EXTRA_BODIES], "showcase.png"),
                          ([b for b in mm.BODY_ORDER if b in mm.EXTRA_BODIES], "showcase_mythic.png")):
            files = [os.path.join(o["out"], b + ".png") for b in names]
            files = [f for f in files if os.path.exists(f)]
            if files:
                strip(files, os.path.join(o["out"], fn))


def strip(files, out):
    """Side-by-side banner of the demo mutants (needs Pillow; skipped otherwise)."""
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return
    cell = 300
    W, H = cell * len(files), cell
    im = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(196 + 50 * t), int(226 + 26 * t), 255, 255))
    for i, f in enumerate(files):
        if os.path.exists(f):
            im.alpha_composite(Image.open(f).convert("RGBA").resize((cell, cell), Image.LANCZOS), (i * cell, 0))
    im.convert("RGB").save(out, optimize=True)


if __name__ == "__main__":
    main()
