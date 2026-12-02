"""Loading-screen key art: the Graveyard of Trucks at night looking ESE at the broken moon, one star falling.
xvfb-run -a blender -b --factory-startup --python _Source/scenes/loading/loading_keyart.py -- [preview]"""
import sys, math, os
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
from scenes import scene_kit as S
from mathutils import noise, Vector
import bpy

PREVIEW = "preview" in sys.argv
OUT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/UI/LoadingScreen/Loading_KeyArt.png"
S.new_scene()
G = "Environment/Graveyard_of_Trucks/"
AZ = 100.0          # camera heading; the moon stays at its fixed ESE bearing (112.5) -> right of centre
MOON_AZ = 112.5
fx, fy = math.sin(math.radians(AZ)), math.cos(math.radians(AZ))     # forward (ESE)
rx, ry = fy, -fx                                                      # right of forward


def h(x, y):
    # valley running along the view direction; walls left/right, a far ridge
    side = x * rx + y * ry
    fwd = x * fx + y * fy
    walls = 70 * (abs(side) / 520) ** 1.8
    far = 90 / (1 + math.exp(-(fwd - 1500) / 160))
    return walls + far + 5 * noise.noise(Vector((x * 0.005, y * 0.005, 0.2))) + 1.5 * noise.noise(Vector((x * 0.04, y * 0.04, 2.1)))


S.terrain(size=(4200, 4200), res=200 if PREVIEW else 260, height=h, ground="ash_ground", loc=(fx * 900, fy * 900, 0))
pieces = [G + n for n in ("Truck_Cab_Sleeper", "Truck_Cab_Cabover_Tilted", "Truck_Cab_On_Side", "Trailer_Box", "Trailer_Flatbed",
          "Trailer_Box_Tilted", "Bus_City", "Bus_On_Side", "Shipping_Container_20ft", "Shipping_Container_40ft_Open",
          "Crushed_Car_Block", "Train_Boxcar", "Train_Passenger_Car", "Tyre_Heap", "Wheel_Axle_Pile")]


def inview(x, y):
    fwd = x * fx + y * fy
    side = x * rx + y * ry
    return 20 < fwd < 1400 and abs(side) < 120 + fwd * 0.9


import random
rnd = random.Random(5)
step = 30 if PREVIEW else 26
f = 34.0
while f < 950:
    half = 50 + f * 0.85
    sd = -half
    while sd < half:
        if rnd.random() > 0.22 and not (f < 90 and abs(sd) < 22):
            jx, jy = rnd.uniform(-8, 8), rnd.uniform(-8, 8)
            x = fx * (f + jx) + rx * (sd + jy)
            y = fy * (f + jx) + ry * (sd + jy)
            S.place_on_ground(rnd.choice(pieces), x, y, rnd.uniform(0, 360), 1.0, 0.6, (rnd.uniform(-5, 5), rnd.uniform(-5, 5)))
        sd += step * rnd.uniform(0.8, 1.25)
    f += step * rnd.uniform(0.85, 1.15)
S.scatter([G + "Domino_Trailers", G + "Domino_Cabovers", G + "Domino_Container_Stack"], (-1500, 1500, -1500, 1500), 22, seed=4,
          min_dist=80, sink=0.5, keep=inview)
# hero foreground: a toppled domino stack right, the waking cab left, a burning barrel
S.place_on_ground(G + "Domino_Cabovers", fx * 70 + rx * 34, fy * 70 + ry * 34, rot_z=200)
S.place_on_ground(G + "Truck_Cab_Waking", fx * 42 - rx * 26, fy * 42 - ry * 26, rot_z=AZ + 150)
bx, by = fx * 58 - rx * 8, fy * 58 - ry * 8
S.place_on_ground("Environment/Kindle/Barrel_Burn", bx, by, rot_z=30)
S.lamp((bx, by, S.ground_z(bx, by) + 4.5), "ff9a3c", 9000, 1.5)
# sky
S.night_sky(glow_dir=(0, 1), glow_strength=0.6)
S.fog(0.0007, end=1300)
cam = (0, 0, 14)
S.broken_moon(cam_loc=cam, az=MOON_AZ, el=25, distance=3200, scale=5.5, glow=0.75, light_energy=2.4)
# the single falling star (opening scene): a long silver streak, high and to the left of the moon
sd = Vector((math.sin(math.radians(AZ - 24)), math.cos(math.radians(AZ - 24)), math.tan(math.radians(25)))).normalized()
sp = Vector(cam) + sd * 3000
S.load("Environment/Sky/Sky_Shooting_Star_Streak", glow_strength=3.0)
streak = S.place("Environment/Sky/Sky_Shooting_Star_Streak", tuple(sp), (0, 0, 0), (5, 14, 5))
look = (Vector(cam) - sp).normalized()
right = look.cross(Vector((0, 0, 1))).normalized()
up = right.cross(look).normalized()
# orient the streak (its length is along local Y) diagonally down-right across the sky
d = (right * 0.85 - up * 0.55).normalized()
streak.rotation_euler = d.to_track_quat('Y', 'Z').to_euler()
camo = S.camera(cam, (cam[0] + fx * 100, cam[1] + fy * 100, cam[2] + 100 * math.tan(math.radians(10))), lens=24)
if "anim" in sys.argv:
    # trailer shot: glide forward and up over the trucks; the star streaks down across the sky
    frames = 2 if "test" in sys.argv else 132
    end = (fx * 85 + rx * 6, fy * 85 + ry * 6, 30)
    S.cam_keys(camo, [(1, (cam[0] - fx * 10, cam[1] - fy * 10, 9), (cam[0] + fx * 100, cam[1] + fy * 100, 9 + 100 * math.tan(math.radians(14)))),
                      (frames, end, (end[0] + fx * 100, end[1] + fy * 100, end[2] + 100 * math.tan(math.radians(4))))])
    p0 = streak.location.copy()
    streak.location = p0 - d * 900
    streak.keyframe_insert("location", frame=1)
    streak.location = p0 + d * 700
    streak.keyframe_insert("location", frame=frames)
    S.render_anim("/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/anim/valley", frames, exposure=0.9)
    raise SystemExit
S.render(OUT if not PREVIEW else OUT.replace(".png", "_preview.png"), res=(1280, 720) if PREVIEW else (2560, 1440),
         samples=16 if PREVIEW else 64, vol_tile='16' if PREVIEW else '8', vol_samples=16 if PREVIEW else 48, exposure=0.9)
