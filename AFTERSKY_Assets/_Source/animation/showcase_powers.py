"""Animated showcase of the 25 v3 power base animation types: a 5x5 grid, every figure playing its base on loop.

    xvfb-run -a blender -b --factory-startup --python _Source/animation/showcase_powers.py -- <frames_dir> [fps]

Writes <frames_dir>/f_0000.png ... ; turn them into a GIF / MP4 with ImageMagick or ffmpeg (see README section 6).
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
PAUSE = 0.35          # seconds of idle between loops
PERIOD = [3.0]


def load(names):
    out = []
    for n in names:
        a = json.load(open(os.path.join(BASE, n + ".json")))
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


def frame(cells, t, out):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scn = bpy.context.scene
    rows = math.ceil(len(cells) / COLS)
    for i, (label, seq) in enumerate(cells):
        cx, cy = i % COLS, i // COLS
        off = Vector((-cx * CW, 0, (rows - 1 - cy) * CH))
        a, tr, lt = at(seq, t + PERIOD[0] * (i * 7 % len(cells)) / len(cells), PERIOD[0])   # staggered starts
        W = PA["pose_matrices"](tr, lt)
        for j in PA["ORDER"]:
            _, _, c, s, col = PA["J"][j]
            PA["_box"](j, c, s, W[j], off, col)
        PA["_box"]("nose", (0, 1.55, -0.65), (0.25, 0.25, 0.25), W["Head"], off, (0.95, 0.7, 0.2))
        for hand, c, s, col in PA["PROPS"].get(a.get("weapon", "none"), []):
            PA["_box"]("prop", c, s, W[hand], off, col)
        PA["_text"]("%d %s" % (i + 1, label), off + Vector((0, 1.5, -3.9)), 0.5, (1, 0.9, 0.7))
        me = bpy.data.meshes.new("floor")
        me.from_pydata([(2.6, -2.2, -3.02), (-2.6, -2.2, -3.02), (-2.6, 1.6, -3.02), (2.6, 1.6, -3.02)], [], [(0, 3, 2, 1)])
        fl = bpy.data.objects.new("floor", me)
        fl.location = off
        fl.color = (0.16, 0.16, 0.18, 1)
        scn.collection.objects.link(fl)
    cam_d = bpy.data.cameras.new("cam")
    cam_d.type = 'ORTHO'
    width = COLS * CW
    height = rows * CH
    cam_d.ortho_scale = max(width, height) + 0.6
    cam = bpy.data.objects.new("cam", cam_d)
    scn.collection.objects.link(cam)
    centre = Vector((-(COLS - 1) * CW / 2, 0, (rows - 1) * CH / 2 + 0.4))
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
    px = 26
    scn.render.resolution_x = int(width * px)
    scn.render.resolution_y = int(height * px)
    if height > width:
        cam_d.sensor_fit = 'VERTICAL'
        cam_d.ortho_scale = height + 0.6
    scn.view_settings.view_transform = 'Standard'
    scn.render.filepath = out
    bpy.ops.render.render(write_still=True)


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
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
