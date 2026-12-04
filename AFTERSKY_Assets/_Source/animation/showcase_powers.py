"""Animated showcases of the v3 constellation power animations.

  Bases: a 5x5 grid, every figure playing one of the 25 base types on loop.
    xvfb-run -a blender -b --factory-startup --python _Source/animation/showcase_powers.py -- <frames_dir> [fps]
  Kits: per constellation, its real Z X C V F, M1 string and Awakening clips side by side, labelled.
    ... showcase_powers.py -- --kits <frames_root> [fps] [chunk] [nchunks]   (writes <frames_root>/<Kit>/f_*.png)
  Kits with effects: same, but figures only (transparent background, roomier cells) plus layout.json with the
  camera and every cell's clips; _Source/animation/vfx_composite.py then draws floor, particles and glow.
    ... showcase_powers.py -- --fxkits <frames_root> [fps] [chunk] [nchunks]

Writes f_0000.png ... ; turn them into a GIF / MP4 with ImageMagick or ffmpeg (see README section 6).
Reuses the figure, prop and easing code of preview_anim.py (same rig, same look).
"""
import math
import os
import sys
import json

import bpy
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "preview_anim.py")).read()
_src = _src[: _src.rindex("main()")]                     # load the helpers without running preview_anim's main
PA = {"__file__": os.path.join(HERE, "preview_anim.py"), "__name__": "preview_anim"}
exec(compile(_src, "preview_anim.py", "exec"), PA)
PA["FIG_ROT"] = Matrix.Rotation(math.radians(62), 4, 'Z')   # more side-on than the filmstrips: strikes cross the screen

DATA = PA["DATA"]
BASE = os.path.join(DATA, "Constellations", "_Base")
CELLS = [
    ("PALM_BLAST", ["Base_PALM_BLAST"]), ("TWIN_BEAM", ["Base_TWIN_BEAM"]), ("HURL_OVERHEAD", ["Base_HURL_OVERHEAD"]),
    ("SWEEP_ARC", ["Base_SWEEP_ARC"]), ("RISING_LAUNCH", ["Base_RISING_LAUNCH"]),
    ("LUNGE_DASH", ["Base_LUNGE_DASH"]), ("LEAP_SLAM", ["Base_LEAP_SLAM"]), ("GROUND_POUND", ["Base_GROUND_POUND"]),
    ("CYCLONE_SPIN", ["Base_CYCLONE_SPIN"]), ("GRAB_HAUL", ["Base_GRAB_HAUL"]),
    ("POWER_SURGE", ["Base_POWER_SURGE"]), ("SKY_CALL", ["Base_SKY_CALL"]), ("EARTH_RAISE", ["Base_EARTH_RAISE"]),
    ("PLANT_SIGIL", ["Base_PLANT_SIGIL"]), ("COUNTER_GUARD", ["Base_COUNTER_GUARD"]),
    ("FLASH_STEP", ["Base_FLASH_STEP"]), ("TRANSFORM_BURST", ["Base_TRANSFORM_BURST"]), ("WAR_CRY", ["Base_WAR_CRY"]),
    ("SUMMON_COMMAND", ["Base_SUMMON_COMMAND"]), ("MOUNT_CHARGE", ["Base_MOUNT_CHARGE"]),
    ("ULT_ASCEND", ["Base_ULT_ASCEND"]), ("ULT_GROUND", ["Base_ULT_GROUND"]), ("AWAKEN", ["Base_Awaken"]),
    ("M1_STRIKE", ["Base_M1_STRIKE_M1_%d" % i for i in range(1, 6)]),
    ("M1_WEAPON", ["Base_M1_WEAPON_M1_%d" % i for i in range(1, 6)]),
]
COLS, CW, CH = 5, 7.2, 9.0
FX = [False]          # --fxkits: transparent figures-only frames + layout.json for the VFX compositor
PAUSE = 0.35          # seconds of idle between loops
PERIOD = [3.0]


def load(names, folder=BASE):
    out = []
    for n in names:
        a = json.load(open(os.path.join(folder, n + ".json")))
        out.append((a, PA["tracks"](a), float(a["length"])))
    return out


def at(seq, t, period):
    """Which clip of the sequence plays at global time t, and its local time. Every cell plays once per period,
    then holds its last (idle) pose, so the whole grid loops seamlessly."""
    total = sum(L for _, _, L in seq)
    k = max(1, int(period // (total + PAUSE)))   # short clips play several times per period (still seamless)
    t = t % (period / k)
    for a, tr, L in seq:
        if t <= L:
            return a, tr, t
        t -= L
    a, tr, L = seq[-1]
    return a, tr, L


def frame(cells, t, out, cols=COLS, title=None, stagger=True, numbered=True, layout=None):
    COLS = cols
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scn = bpy.context.scene
    rows = math.ceil(len(cells) / COLS)
    for i, (label, seq) in enumerate(cells):
        cx, cy = i % COLS, i // COLS
        off = Vector((-cx * CW, 0, (rows - 1 - cy) * CH))
        shift = PERIOD[0] * (i * 7 % len(cells)) / len(cells) if stagger else 0.0
        a, tr, lt = at(seq, t + shift, PERIOD[0])
        W = PA["pose_matrices"](tr, lt)
        for j in PA["ORDER"]:
            _, _, c, s, col = PA["J"][j]
            PA["_box"](j, c, s, W[j], off, col)
        PA["_box"]("nose", (0, 1.55, -0.65), (0.25, 0.25, 0.25), W["Head"], off, (0.95, 0.7, 0.2))
        for hand, c, s, col in PA["PROPS"].get(a.get("weapon", "none"), []):
            PA["_box"]("prop", c, s, W[hand], off, col)
        PA["_text"](("%d %s" % (i + 1, label)) if numbered else label, off + Vector((0, 1.5, -3.9)),
                    0.5 if numbered else 0.44, (1, 0.9, 0.7))
        if layout is not None:
            layout["cells"].append({"label": label, "off": list(off), "clips": [a["name"] for a, _, _ in seq],
                                    "lengths": [L for _, _, L in seq],
                                    "shift": PERIOD[0] * (i * 7 % len(cells)) / len(cells) if stagger else 0.0})
        if FX[0]:
            continue
        me = bpy.data.meshes.new("floor")
        me.from_pydata([(2.6, -2.2, -3.02), (-2.6, -2.2, -3.02), (-2.6, 1.6, -3.02), (2.6, 1.6, -3.02)], [], [(0, 3, 2, 1)])
        fl = bpy.data.objects.new("floor", me)
        fl.location = off
        fl.color = (0.16, 0.16, 0.18, 1)
        scn.collection.objects.link(fl)
    cam_d = bpy.data.cameras.new("cam")
    cam_d.type = 'ORTHO'
    width = COLS * CW
    height = rows * CH + (1.6 if title else 0.0)
    cam_d.ortho_scale = max(width, height) + 0.6
    cam = bpy.data.objects.new("cam", cam_d)
    scn.collection.objects.link(cam)
    centre = Vector((-(COLS - 1) * CW / 2, 0, (rows - 1) * CH / 2 + 0.4 + (0.8 if title else 0.0)))
    if title:
        PA["_text"](title, Vector((-(COLS - 1) * CW / 2, 1.5, (rows - 1) * CH + 5.4)), 0.62, (1, 1, 1))
    d = Vector((0.0, 1.0, 0.22)).normalized()
    cam.location = centre + d * 80
    cam.rotation_euler = (centre - cam.location).to_track_quat('-Z', 'Y').to_euler()
    scn.camera = cam
    scn.render.engine = 'BLENDER_WORKBENCH'
    sh = scn.display.shading
    sh.light = 'STUDIO'
    sh.color_type = 'OBJECT'
    sh.show_object_outline = True
    if scn.world is None:
        scn.world = bpy.data.worlds.new("w")
    scn.world.color = (0.03, 0.03, 0.035)
    px = 24 if FX[0] else 26
    scn.render.resolution_x = int(width * px)
    scn.render.resolution_y = int(height * px)
    if height > width:
        cam_d.sensor_fit = 'VERTICAL'
        cam_d.ortho_scale = height + 0.6
    scn.view_settings.view_transform = 'Standard'
    if FX[0]:
        scn.render.film_transparent = True
        scn.render.image_settings.color_mode = 'RGBA'
    if layout is not None:
        bpy.context.view_layer.update()
        layout.update({"cam_matrix": [list(r) for r in cam.matrix_world], "ortho_scale": cam_d.ortho_scale,
                       "sensor_fit": cam_d.sensor_fit, "res": [scn.render.resolution_x, scn.render.resolution_y],
                       "cw": CW, "ch": CH, "cols": COLS, "rows": rows, "pause": PAUSE, "period": PERIOD[0],
                       "fig_rot_deg": 62.0})
    scn.render.filepath = out
    bpy.ops.render.render(write_still=True)


def short(s, n=26):
    return s if len(s) <= n else s[: n - 2].rstrip(" ,;:'-") + ".."


def kits_main(argv, fx=False):
    global CW, CH
    if fx:
        FX[0] = True
        CW, CH = 9.6, 10.0
    root = argv[0]
    fps = float(argv[1]) if len(argv) > 1 else 12.0
    chunk = int(argv[2]) if len(argv) > 2 else 0
    nchunks = int(argv[3]) if len(argv) > 3 else 1
    man = json.load(open(os.path.join(PA["ROOT"], "Animations", "Spec", "Powers_Manifest.json")))["kits"]
    names = list(man)[chunk::nchunks]
    if os.environ.get("AK_KITS"):                      # e.g. AK_KITS="Tesla,???" renders only those kits
        names = [n for n in os.environ["AK_KITS"].split(",") if n in man]
    for kname in names:
        e = man[kname]
        folder = os.path.join(DATA, *e["folder"].split("/"))
        cells = []
        for key in ("Z", "X", "C", "V", "F"):
            mv = e["moves"][key]
            cells.append(("%s  %s" % (key, short(mv["name"])), load([mv["tap"]], folder)))
        m1 = e["moves"]["M1"]
        cells.append(("M1  %d-hit string" % m1["hits"], load(m1["clips"], folder)))
        aw = e["moves"]["Awaken"]
        cells.append(("Awaken  %s" % short(aw["name"], 20), load(aw["clips"], folder)))
        PERIOD[0] = max(sum(L for _, _, L in seq) for _, seq in cells) + PAUSE
        n = int(round(fps * PERIOD[0]))
        out = os.path.join(root, e["slug"])
        os.makedirs(out, exist_ok=True)
        grade = "??? (Outer God)" if e["grade"] == "Outer God" else e["grade"]
        title = "%s  -  %s %s  -  %s" % (kname, grade, e["type"], "bare-handed" if e["weapon"] == "none" else e["weapon"])
        layout = {"kit": kname, "folder": e["folder"], "weapon": e["weapon"], "fps": fps, "frames": n,
                  "title": title, "cells": []} if fx else None
        for f in range(n):
            frame(cells, f / fps, os.path.join(out, "f_%04d.png" % f), cols=4, title=title, stagger=False,
                  numbered=False, layout=layout if f == 0 else None)
            if f == 0 and layout is not None:
                json.dump(layout, open(os.path.join(out, "layout.json"), "w"), indent=1)
        print("[showcase] %s: %d frames -> %s" % (kname, n, out))


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if argv and argv[0] == "--kits":
        return kits_main(argv[1:])
    if argv and argv[0] == "--fxkits":
        return kits_main(argv[1:], fx=True)
    outdir = argv[0]
    fps = float(argv[1]) if len(argv) > 1 else 12.0
    os.makedirs(outdir, exist_ok=True)
    cells = [(label, load(names)) for label, names in CELLS]
    PERIOD[0] = max(sum(L for _, _, L in seq) for _, seq in cells) + PAUSE
    n = int(round(fps * PERIOD[0]))
    for f in range(n):
        frame(cells, f / fps, os.path.join(outdir, "f_%04d.png" % f))
    print("[showcase] %d frames -> %s" % (n, outdir))


main()
