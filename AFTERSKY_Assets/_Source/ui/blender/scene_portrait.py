"""Transparent full-body render of the Wren stand-in for the inventory paper-doll mockup."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from scene_lib import *

OUT = os.environ.get("OUT", "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source/ui/renders/wren_portrait.png")
reset()
w = bpy.data.worlds.new("W"); bpy.context.scene.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.02, 0.022, 0.026, 1)
imp("NPCs/Wren", (0, 0, 0), rz=0, glow_strength=0.4, glow_override={"glow_white": "8a8a90"})
imp("Weapons/Katanas/Fox_Fire_Katana", (0.95, -0.05, 2.45), rz=0, rx=-100, ry=8, glow_strength=6)
spot((-6, -8, 9), (0, 0, 2.8), 2600, "ffe2b8", angle=40, radius=2.5, name="key")
spot((7, 4, 7), (0, 0, 3), 2200, "9cc7ff", angle=40, radius=2, name="rim")
spot((0, -9, 2), (0, 0, 2.5), 500, "c9c4b8", angle=50, radius=3, name="fill")
camera((0, -16, 2.9), (0, 0, 2.75), lens=60)
eevee(res=(900, 1400), samples=48, bloom=0.03, vol_end=10)
bpy.context.scene.render.film_transparent = True
bpy.context.scene.render.image_settings.color_mode = 'RGBA'
render(OUT)
print("RENDERED", OUT)
