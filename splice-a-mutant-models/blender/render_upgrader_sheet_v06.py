"""v0.6 Upgrader model sheet: hero view, labelled top and front views (part names code must know), and the props.

    python render_upgrader_sheet_v06.py --out SHEET.png --icons DIR_WITH_PREVIEW_PNGS --manifest MANIFEST.json
        [--concept CONCEPT.png] [--samples 24]
"""
import json
import os
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build  # noqa: E402


def args():
    a = sys.argv[1:]
    o = dict(out=None, icons=None, manifest=None, concept=None, samples=24)
    for i, k in enumerate(a):
        if k.startswith("--") and i + 1 < len(a):
            o[k[2:]] = a[i + 1]
    o["samples"] = int(o["samples"])
    return o


def centre(objs):
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return (mn + mx) / 2


def find(objs, prefix):
    return [o for o in objs if o.name.split("__")[0] == prefix or o.name.split(".")[0].split("__")[0] == prefix]


def shot(core, path, loc, target, res, ortho=None, lens=50):
    sc = bpy.context.scene
    cam = core._RIG["cam"]
    cam.data.type = "ORTHO" if ortho else "PERSP"
    if ortho:
        cam.data.ortho_scale = ortho
    cam.data.lens = lens
    cam.location = Vector(loc)
    d = Vector(target) - Vector(loc)
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    cam.data.clip_end = 400
    sc.render.resolution_x = res[0]
    sc.render.resolution_y = res[1]
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)


def project(p, res):
    sc = bpy.context.scene
    v = world_to_camera_view(sc, core_cam(), Vector(p))
    return (v.x * res[0], (1 - v.y) * res[1])


def core_cam():
    return bpy.context.scene.camera


def main():
    o = args()
    out = os.path.abspath(o["out"])
    tmp = os.path.join(os.path.dirname(out), "_sheet_tmp")
    os.makedirs(tmp, exist_ok=True)
    build.fresh_scene()
    core = build.load_modules(["v06_upgrader"])
    paths = core.save_palette_textures(os.path.join(tmp, "tex"))
    core.PALETTE_IMAGE_PATH = paths["Normal"]
    coll = core.ensure_collection("Sheet")
    b = core.Builder("Sim_Upgrader", coll)
    core.MODELS["Sim_Upgrader"]["fn"](b)
    objs = b.finalize()
    core.setup_render(res=900, samples=o["samples"])
    sc = bpy.context.scene
    sc.render.threads_mode = "FIXED"
    sc.render.threads = 2
    sc.render.film_transparent = True
    labels = {}

    # top view (orthographic), front of the machine at the bottom of the image
    res = (1000, 1000)
    shot(core, os.path.join(tmp, "top.png"), (0, 0, 60), (0, 0, 0), res, ortho=17.5)
    pts = []
    for i in range(10):
        st = find(objs, "Star%02d" % (i + 1))
        c = centre(st)
        d = Vector((c.x, c.y, 0)).normalized()
        pts.append(("Star%02d" % (i + 1), project(c, res), project(c + d * 1.15, res), (255, 214, 90)))
    for nm, col in (("Socket_Catalyst", (255, 120, 230)), ("Socket_RainbowSerum", (255, 255, 255)),
                    ("Socket_Essence", (255, 170, 80))):
        c = centre(find(objs, nm))
        d = Vector((c.x, c.y, 0)).normalized()
        pts.append((nm, project(c, res), project(c + d * 1.6, res), col))
    c = centre(find(objs, "PromptAnchor"))
    pts.append(("PromptAnchor", project(c, res), project(c + Vector((3.2, -0.9, 0)), res), (150, 235, 205)))
    c = centre(find(objs, "Sim_Upgrader_Chamber"))
    pts.append(("Sim_Upgrader_Chamber (mutant stands here)", project(c, res), project(c + Vector((0, 0.3, 0)), res),
                (150, 235, 205)))
    labels["top"] = pts

    # front view (slightly from above): screen, lock sign, prompt anchor
    res2 = (1000, 1000)
    shot(core, os.path.join(tmp, "front.png"), (0, -40, 9.5), (0, 0, 5.6), res2, lens=74)
    pts = []
    for nm, off, col in (("Sim_Upgrader_Screen", Vector((-6.2, 0, 0.9)), (150, 235, 205)),
                         ("Sim_Upgrader_LockSign", Vector((-6.0, 0, -1.4)), (150, 235, 205)),
                         ("PromptAnchor", Vector((4.6, 0, -1.5)), (150, 235, 205)),
                         ("Sim_Upgrader_Beacon", Vector((4.6, 0, 0.6)), (255, 214, 90)),
                         ("Star01", Vector((4.9, 0, -0.6)), (255, 214, 90))):
        c = centre(find(objs, nm))
        pts.append((nm, project(c, res2), project(c + off, res2), col))
    labels["front"] = pts

    # hero 3/4 view
    shot(core, os.path.join(tmp, "hero.png"), (17, -31, 17), (0, 0, 5.4), (1000, 1000), lens=66)
    compose(o, tmp, labels, out)


def compose(o, tmp, labels, out):
    from PIL import Image, ImageDraw, ImageFont
    fonts = os.path.join(HERE, "fonts")
    titan = os.path.join(fonts, "TitanOne-Regular.ttf")
    f_title = ImageFont.truetype(titan, 64)
    f_head = ImageFont.truetype(titan, 34)
    f_lab = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 19)
    f_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
    man = {e["name"]: e for e in json.load(open(o["manifest"]))}
    W, H = 3060, 2050
    img = Image.new("RGB", (W, H), (22, 34, 40))
    d = ImageDraw.Draw(img)
    d.text((40, 26), "Sim_Upgrader  ·  model sheet (v0.6)", font=f_title, fill=(255, 255, 255))
    u = man.get("Sim_Upgrader", {})
    sz = u.get("size") or u.get("dims")
    sub = "Replaces the Splicer · one shared machine on Glowshroom Grove (level 50) · %s tris" % format(u.get("tris", 0), ",")
    if sz:
        sub += " · %.1f x %.1f x %.1f studs (W x D x H)" % tuple(sz[:3])
    d.text((44, 108), sub, font=f_small, fill=(170, 200, 200))

    def panel(x, y, w, h, title):
        d.rounded_rectangle((x, y, x + w, y + h), 22, fill=(32, 48, 56))
        d.text((x + 22, y + 14), title, font=f_head, fill=(150, 235, 205))

    def paste(path, x, y, size):
        im = Image.open(path).convert("RGBA")
        im = im.resize(size, Image.LANCZOS)
        img.paste(im, (x, y), im)
        return im

    # hero
    panel(40, 160, 1000, 1080, "Hero view")
    paste(os.path.join(tmp, "hero.png"), 40, 230, (1000, 1000))
    # top view with labels
    for k, (x0, title, img_name) in enumerate(((1060, "Top view: star order and sockets", "top.png"),
                                               (2040, "Front view: SurfaceGui faces and prompt", "front.png"))):
        panel(x0, 160, 980, 1080, title)
        s = 900 / 1000.0
        ox, oy = x0 + 40, 240
        paste(os.path.join(tmp, img_name), ox, oy, (900, 900))
        for name, p, q, col in labels["top" if k == 0 else "front"]:
            px, py = ox + p[0] * s, oy + p[1] * s
            qx, qy = ox + q[0] * s, oy + q[1] * s
            d.line((px, py, qx, qy), fill=col, width=3)
            d.ellipse((px - 6, py - 6, px + 6, py + 6), fill=col)
            tw = d.textlength(name, font=f_lab)
            tx = qx - tw - 6 if qx < px - 2 else (qx - tw / 2 if abs(qx - px) <= 2 else qx + 6)
            tx = min(max(tx, x0 + 10), x0 + 980 - tw - 10)
            ty = qy - 12 if abs(qx - px) > 2 else (qy - 30 if qy < py else qy + 4)
            d.rounded_rectangle((tx - 5, ty - 3, tx + tw + 5, ty + 24), 6, fill=(16, 24, 28))
            d.text((tx, ty), name, font=f_lab, fill=col)
        note = ("Star01 is at the front; Star02-05 run up the left side, Star06 at the back, Star07-10 down the right "
                "(clockwise seen from above). Light Star01..StarN for N stars.") if k == 0 else (
               "Screen and LockSign are flat, vertical faces pointing to the front (-Z): put a SurfaceGui on Face=Front. "
               "PromptAnchor: Transparency 1, holds the ProximityPrompt.")
        y = 1150
        words, line = note.split(), ""
        for w_ in words:
            if d.textlength(line + " " + w_, font=f_small) > 900:
                d.text((x0 + 40, y), line.strip(), font=f_small, fill=(190, 205, 210))
                y += 26
                line = ""
            line += " " + w_
        d.text((x0 + 40, y), line.strip(), font=f_small, fill=(190, 205, 210))

    # props row
    props = [("Zone_GateBarrier", "per-player door membrane"), ("Sim_UpgradeStar", "result VFX star"),
             ("Sim_UpgraderBeam", "upgrade VFX beam")]
    x = 40
    y = 1270
    for name, what in props:
        panel(x, y, 700, 740, name)
        e = man.get(name, {})
        p = os.path.join(o["icons"], name + ".png")
        if os.path.exists(p):
            paste(p, x + 90, y + 70, (520, 520))
        info = "%s · %s tris" % (what, format(e.get("tris", 0), ","))
        sz = e.get("size") or e.get("dims")
        if sz:
            info2 = "%.2f x %.2f x %.2f studs" % tuple(sz[:3])
        else:
            info2 = ""
        d.text((x + 24, y + 600), info, font=f_small, fill=(220, 230, 230))
        d.text((x + 24, y + 632), info2, font=f_small, fill=(170, 190, 195))
        x += 720
    if o.get("concept") and os.path.exists(o["concept"]):
        panel(x, y, W - 40 - x, 740, "In the world (concept)")
        im = Image.open(o["concept"]).convert("RGB")
        w = W - 40 - x - 40
        h = int(w * im.size[1] / im.size[0])
        im = im.resize((w, h), Image.LANCZOS)
        img.paste(im, (x + 20, y + 80))
    img.save(out)
    print("sheet", out, img.size)


if __name__ == "__main__":
    main()
