"""The Graveyard of Trucks at night, a Starfall Rift torn open above the wrecks, two Hollowed closing in.
Backdrop for the combat / gamepad / mobile HUD mockups."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from scene_lib import *

OUT = os.environ.get("OUT", "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source/ui/renders/graveyard_rift.png")
RES = tuple(int(x) for x in os.environ.get("RES", "1920x1080").split("x"))
SAMPLES = int(os.environ.get("SAMPLES", "64"))
LENS = float(os.environ.get("LENS", "26"))

reset()
night_world(fog=0.0028, fog_col=(0.5, 0.56, 0.68), zenith=(0.0012, 0.0016, 0.0035), horizon=(0.008, 0.010, 0.017))
ground(base=(0.03, 0.027, 0.024), tint=(0.055, 0.045, 0.036), puddles=0.56)

G = "Environment/Graveyard_of_Trucks/"
random.seed(11)
# the wreck valley: walls of stacked vehicles on both sides, receding
imp(G + "Domino_Cabovers", (-30, 30, 0), rz=70)
imp(G + "Domino_Container_Stack", (-44, 62, 0), rz=20)
imp(G + "Bus_On_Side", (-27, 16, 0), rz=-15)
imp(G + "Truck_Cab_Cabover_Tilted", (24, 18, 0), rz=-120)
imp(G + "Domino_Trailers", (40, 52, 0), rz=-60)
imp(G + "Train_Boxcar_Derailed", (14, 88, 0), rz=75)
imp(G + "Tyre_Heap", (-9, 30, 0), rz=30)
imp(G + "Crushed_Car_Block", (17, 36, 0), rz=-20)
imp(G + "Wheel_Axle_Pile", (-16, 44, 0), rz=50)
imp(G + "Truck_Cab_On_Side", (-6, 72, 0), rz=10)
imp(G + "Truck_Cab_Sleeper", (30, 8, 0), rz=-150)
cab, _ = imp(G + "Truck_Cab_Waking", (-70, 90, 0), rz=40)
dc, _ = imp(G + "Domino_Cabovers", (-90, 120, 0), rz=10)
instance(dc, (60, 120, 0), rz=-30)
instance(dc, (-10, 150, 0), rz=90)
ct, _ = imp(G + "Domino_Container_Stack", (90, 80, 0), rz=-40)
instance(ct, (-120, 60, 0), rz=60)
instance(ct, (110, 160, 0), rz=10)
# the rift, torn open above the wrecks
R = "Environment/Starfall_Rifts/"
imp(R + "Starfall_Rift_Tear", (6, 84, 15), rz=8, s=1.2, glow_strength=2.6)
imp(R + "Starfall_Rift_Debris_Cluster", (6, 86, 15), rz=40, s=1.3, glow_strength=2.0)
point((6, 78, 15), 26000, "9cc7ff", radius=3, name="RiftLight")
spot((14, 2, 17), (3, 24, 3), 14000, "a9bce0", angle=28, radius=2, name="EnemyKey")
point((6, 40, 8), 2500, "9cc7ff", radius=2, name="RiftFill")
# enemies
imp("Monsters/Graveyard_of_Trucks/Hollowed_Scavenger", (1.5, 21, 0), rz=-10, glow_strength=6)
imp("Monsters/Factions/Hollowed_Husk_A", (9, 30, 0), rz=-30, glow_strength=8)
imp("Monsters/Graveyard_of_Trucks/Glass_Crow", (24, 18, 13.5), rz=-140, glow_strength=8)
# a Hollowed camp fire for warm contrast
imp("Environment/Kindle/Barrel_Burn", (-11, 22, 0), rz=10, glow_strength=16)
point((-11, 22, 4.2), 5200, "ff8a3a", radius=0.8)
# sky
stars(n=30, radius=2200, seed=21, min_el=10, max_el=50, az_range=(-60, 60), size=(1.6, 3.4), strength=26)
sun((0.4, 1.0, 0.8), 0.3, "9cb4ff", angle=3)
# player stand-in + katana
wr, _ = imp("NPCs/Wren", (-3.2, 5, 0), rz=170, glow_strength=0.4, glow_override={"glow_white": "8a8a90"})
kat, kobjs = imp("Weapons/Katanas/Moonwater_Katana", (-2.35, 5.3, 2.5), rz=-18, rx=-112, ry=0, glow_strength=8)
spot((2, 30, 10), (-3.2, 5, 3), 1400, "9cc7ff", angle=35, radius=1.5, name="rim")
camera((0.6, -10, 7.6), (-2.5, 48, 4.2), lens=LENS)
eevee(res=RES, samples=SAMPLES, bloom=0.08, vol_end=280)
render(OUT)
print("RENDERED", OUT)
