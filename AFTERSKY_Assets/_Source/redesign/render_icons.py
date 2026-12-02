"""Inventory icon renders for the consumables, from the real models: 3/4 view, warm key + cool rim light,
transparent background.  xvfb-run -a blender -b --factory-startup --python _Source/redesign/render_icons.py
Writes Redesign_v3/Art/Icons/raw/<Item>.png (512x512, transparent)."""
import sys, os, math
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
from scenes import scene_kit as S
from mathutils import Vector
import bpy

R = "/workspace/lead-radar-deploy/AFTERSKY_Assets/"
OUT = R + "Redesign_v3/Art/Icons/raw/"
os.makedirs(OUT, exist_ok=True)
items = sorted(os.listdir(R + "Items/Consumables"))
S.new_scene()
s = bpy.context.scene
s.render.engine = 'BLENDER_EEVEE'
s.eevee.taa_render_samples = 48
s.eevee.use_bloom = True
s.eevee.bloom_intensity = 0.06
s.eevee.use_gtao = True
s.eevee.use_soft_shadows = True
s.render.film_transparent = True
s.render.resolution_x = s.render.resolution_y = 512
s.view_settings.view_transform = 'AgX'
try:
    s.view_settings.look = 'AgX - Medium High Contrast'
except Exception:
    pass
s.view_settings.exposure = 0.6
w = bpy.data.worlds.new("W")
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.08, 0.085, 0.1, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.6
s.world = w
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
s.collection.objects.link(cam)
s.camera = cam
cam.data.lens = 60


def light(name, kind, energy, color, size=2.0):
    ld = bpy.data.lights.new(name, kind)
    ld.energy = energy
    ld.color = color
    if kind == 'AREA':
        ld.size = size
    ob = bpy.data.objects.new(name, ld)
    s.collection.objects.link(ob)
    return ob


key = light("Key", 'AREA', 400, (1.0, 0.88, 0.72))
rim = light("Rim", 'AREA', 500, (0.55, 0.75, 1.0))
fill = light("Fill", 'AREA', 120, (0.9, 0.9, 1.0))
for it in items:
    rel = "Items/Consumables/" + it
    try:
        col = S.load(rel, glow_strength=6.0)
    except FileNotFoundError:
        continue
    inst = S.place(rel)
    pts = [o.matrix_world @ Vector(c) for o in col.objects if o.type == 'MESH' for c in o.bound_box]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    c = (lo + hi) / 2
    size = max((hi - lo).length, 0.1)
    az, el = math.radians(35), math.radians(22)
    dist = size * 2.05
    d = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
    cam.location = c + d * dist
    cam.rotation_euler = (c - cam.location).to_track_quat('-Z', 'Y').to_euler()
    for ob, (a, e_, k) in ((key, (-40, 45, 1.6)), (rim, (150, 30, 1.8)), (fill, (60, 5, 2.0))):
        dd = Vector((math.sin(math.radians(a)) * math.cos(math.radians(e_)), -math.cos(math.radians(a)) * math.cos(math.radians(e_)), math.sin(math.radians(e_))))
        ob.location = c + dd * size * k
        ob.rotation_euler = (c - ob.location).to_track_quat('-Z', 'Y').to_euler()
        ob.data.size = size * 1.2
        ob.data.energy = {"Key": 90, "Rim": 120, "Fill": 30}[ob.name] * size * size
    s.render.filepath = OUT + it + ".png"
    bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(inst)
    print("[ICON]", it, round(size, 2))
