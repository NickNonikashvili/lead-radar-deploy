import sys, math, os, time
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
from scenes import scene_kit as S
from mathutils import noise, Vector
t0 = time.time()
S.new_scene()
G = "Environment/Graveyard_of_Trucks/"
def h(x, y):
    walls = 55 * (abs(x) / 520) ** 1.8
    ridge = 150 / (1 + math.exp(-(y - 1250) / 120))
    return walls + ridge + 6 * noise.noise(Vector((x * 0.004, y * 0.004, 0.3))) + 2 * noise.noise(Vector((x * 0.03, y * 0.03, 1.7)))
S.terrain(size=(2600, 4200), res=220, height=h, ground="ash_ground", loc=(0, 900, 0))
pieces = [G + n for n in ("Truck_Cab_Sleeper", "Truck_Cab_Cabover_Tilted", "Truck_Cab_On_Side", "Trailer_Box", "Trailer_Flatbed",
          "Trailer_Box_Tilted", "Bus_City", "Bus_On_Side", "Shipping_Container_20ft", "Shipping_Container_40ft_Open",
          "Crushed_Car_Block", "Train_Boxcar", "Train_Boxcar_Derailed", "Train_Passenger_Car", "Tyre_Heap", "Wheel_Axle_Pile")]
S.scatter(pieces, (-330, 330, -330, 950), 170, seed=3, min_dist=26, rot=(0, 360), sink=0.6, tilt=4)
S.scatter([G + "Domino_Trailers", G + "Domino_Cabovers", G + "Domino_Container_Stack"], (-300, 300, -150, 900), 18, seed=9, min_dist=70, sink=0.5)
S.place_on_ground(G + "Truck_Cab_Waking", 18, -300, rot_z=160)
# Kindle on the ridge
K = "Environment/Kindle/"
kz = S.ground_z(0, 1500)
S.place(K + "The_Lantern", (0, 1500, kz - 0.5), (0, 0, 20))
S.lamp((0, 1500, kz + 27), "ffc46b", 400000, 2)
for i, (x, y) in enumerate([(-30, 1480), (25, 1470), (-55, 1530), (50, 1520), (-10, 1460)]):
    S.place_on_ground(K + "Shanty_Wall_Window", x, y, rot_z=i * 47)
S.night_sky(glow_dir=(0, 1), glow_strength=0.5)
S.fog(0.0009)
S.broken_moon(cam_loc=(25, -380, 14), az=112.5, el=30)
S.camera((22, -385, 16), (0, 900, 95), lens=26)
S.render("/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/locart/test_graveyard.png", res=(1280, 720), samples=24)
print("TOTAL", round(time.time() - t0, 1))
