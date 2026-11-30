"""Kindle at night, the Lantern centre-right, Star Shop left, player (Wren stand-in) from behind.
Backdrop for the exploration HUD + menu mockups. Run:
xvfb-run -a blender -b --factory-startup --python scene_kindle.py
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from scene_lib import *

OUT = os.environ.get("OUT", "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source/ui/renders/kindle_night.png")
RES = tuple(int(x) for x in os.environ.get("RES", "1920x1080").split("x"))
SAMPLES = int(os.environ.get("SAMPLES", "64"))

reset()
night_world(fog=0.0032)
ground(puddles=0.52)

K = "Environment/Kindle/"
# hero: the Lantern
lan, _ = imp(K + "The_Lantern", (7, 58, 0), rz=-15, glow_strength=14)
point((7, 58, 25.5), 70000, "ffd27a", radius=1.5, name="LanternLight")
point((7, 58, 14.5), 2500, "ffb347", radius=1.0, name="CountLight")
# Star Shop + Collector (interact target)
imp(K + "Star_Shop", (-22, 30, 0), rz=28, glow_strength=12)
point((-20, 25, 8), 2200, "ffd27a", radius=1.0)
point((-27, 28, 8), 1600, "ffd27a", radius=1.0)
imp("NPCs/The_Collector", (-14.5, 21.5, 0), rz=200, glow_strength=8)
imp(K + "Crate_Stack", (-35, 24, 0), rz=15)
imp(K + "Barrel_Cluster", (-9, 30, 0), rz=-20)
# fires
for p in [(4, 22, 0), (20, 60, 0)]:
    imp(K + "Barrel_Burn", p, rz=random.uniform(0, 360), glow_strength=16)
    point((p[0], p[1], 4.2), 2600, "ff8a3a", radius=0.8)
# noodle stall right
imp(K + "Noodle_Stall", (24, 24, 0), rz=-35, glow_strength=10)
point((24, 22, 6.5), 1200, "ffd27a", radius=0.8)
# forge back right
imp(K + "Ozzie_Forge", (42, 62, 0), rz=-25, glow_strength=14)
point((40, 60, 4), 6000, "ff6a2a", radius=1.5)
# lamp posts
for p, r in [((-19, 6, 0), 30), ((15, 12, 0), -40), ((-12, 56, 0), 10)]:
    imp(K + "Lamp_Post_Pipe", p, rz=r, glow_strength=10)
    point((p[0], p[1], 11.5), 1800, "ffd27a", radius=0.6)
imp(K + "Lamp_Post_Traffic", (30, 36, 0), rz=-70, glow_strength=8)
# market stalls / board
imp(K + "Market_Stall_Tarp", (-34, 46, 0), rz=60)
imp(K + "Market_Stall_Hood", (30, 44, 0), rz=-60)
imp(K + "Bounty_Board", (-12, 70, 0), rz=8, glow_strength=8)
point((-7.5, 69, 8), 500, "ffd27a", radius=0.5)
imp(K + "Ledger_Lectern", (2, 46, 0), rz=-10, glow_strength=8)
# halls in the back
imp(K + "Lamplighters_Hall", (-46, 82, 0), rz=20, glow_strength=10)
point((-46, 70, 10), 2500, "ffd27a", radius=1)
imp(K + "Hall_of_Classes", (14, 100, 0), rz=-5, glow_strength=10)
point((14, 86, 6), 2500, "ffa21f", radius=1)
# shanty rows
wall, _ = imp(K + "Shanty_Wall_Window", (-28, 70, 0), rz=10)
door, _ = imp(K + "Shanty_Wall_Door", (-16, 72, 0), rz=5)
roof, _ = imp(K + "Shanty_Roof", (-22, 76, 13), rz=10)
for i, x in enumerate([34, 46, 58, 70]):
    instance(wall if i % 2 else door, (x, 82 + i * 2, 0), rz=-12)
for x in [-60, -72]:
    instance(wall, (x, 66, 0), rz=35)
imp(K + "Fence_Scrap", (-45, 34, 0), rz=70)
imp(K + "Fence_Scrap", (46, 30, 0), rz=-70)
# distant leaning towers (Old Babel silhouettes)
B = "Environment/Old_Babel/"
fl, _ = imp(B + "Babel_Tower_Floor_Concrete", (0, -2000, 0))
for tx, ty, tilt, floors, rz in [(-260, 520, 7, 16, 20), (-150, 600, -5, 22, 40), (150, 560, 9, 18, -15), (290, 640, -4, 24, 5), (-380, 700, 3, 20, 70)]:
    for f in range(floors):
        z = f * 12.6
        dx = math.sin(math.radians(tilt)) * z
        instance(fl, (tx + dx, ty, z * math.cos(math.radians(tilt))), rz=rz, ry=tilt)
# sky: three moon fragments drifting apart, few Living Sky stars
for name, loc, s, rot in [("A", (-600, 1500, 300), 3.3, (0, 15, 120)), ("B", (-360, 1560, 350), 3.0, (10, -10, 95)), ("C", (-150, 1520, 285), 2.6, (-10, 20, 60))]:
    r, objs = imp("Environment/Sky/Sky_Broken_Moon_Fragment_" + name, loc, rz=rot[2], rx=rot[0], ry=rot[1], s=s, glow_strength=6)
    for o in objs:
        if o.type == 'MESH' and not o.name.endswith("Glow"):
            for m in o.data.materials:
                if m and m.use_nodes and "Emission Strength" in m.node_tree.nodes.get("Principled BSDF").inputs:
                    b = m.node_tree.nodes["Principled BSDF"]
                    tex = [n for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image and n.image.name.endswith("Color")]
                    if tex:
                        m.node_tree.links.new(tex[0].outputs[0], b.inputs["Emission Color"])
                    b.inputs["Emission Strength"].default_value = 0.75
stars(n=34, radius=2200, seed=7, min_el=14, max_el=55, az_range=(-55, 55), size=(1.6, 3.6), strength=26)
# moonlight
sun((-0.3, 1.0, 0.9), 0.35, "9cb4ff", angle=3)
# player: Wren stand-in, seen from behind
imp("NPCs/Wren", (-5, 8, 0), rz=180, glow_strength=0.4, glow_override={"glow_white": "8a8a90"})
# rim light from the lantern side onto the player
spot((-1, 18, 9), (-5, 8, 3.5), 700, "ffd9a0", angle=40, radius=1.0, name="rim")
camera((-1.0, -14, 8), (-3.5, 45, 4.5), lens=26)
eevee(res=RES, samples=SAMPLES, bloom=0.07, vol_end=260)
render(OUT)
print("RENDERED", OUT)
