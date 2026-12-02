"""Two new frames for the entrance scene (the rest reuse the location design renders).
  forgotten : a Paper Shade (the first Forgotten) rising between two buses, burning barrel behind, broken moon
  cab       : the waking cab, door handle faintly glowing, the Lantern a tiny amber point on the ridge to the north
xvfb-run -a blender -b --factory-startup --python _Source/scenes/entrance/entrance_shots.py -- <forgotten|cab> [preview]"""
import sys, math, random
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
from scenes import scene_kit as S
from mathutils import noise, Vector
import bpy

SHOT = "cab" if "cab" in sys.argv else "forgotten"
PREVIEW = "preview" in sys.argv
OUT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/Story/EntranceScene/Frames/Entrance_%s.png" % ("Forgotten" if SHOT == "forgotten" else "Cab")
G = "Environment/Graveyard_of_Trucks/"
S.new_scene()


def h(x, y):
    # valley floor, walls east and west, Kindle's ridge rising to the north
    walls = 60 * (abs(x) / 600) ** 1.8
    ridge = 120 / (1 + math.exp(-(y - 1700) / 180))
    return walls + ridge + 4 * noise.noise(Vector((x * 0.005, y * 0.005, 0.3))) + 1.2 * noise.noise(Vector((x * 0.04, y * 0.04, 1.7)))


S.terrain(size=(4600, 4600), res=200 if PREVIEW else 260, height=h, ground="ash_ground", loc=(0, 1200, 0))
pieces = [G + n for n in ("Truck_Cab_Sleeper", "Truck_Cab_Cabover_Tilted", "Truck_Cab_On_Side", "Trailer_Box", "Trailer_Flatbed",
          "Trailer_Box_Tilted", "Bus_City", "Bus_On_Side", "Shipping_Container_20ft", "Shipping_Container_40ft_Open",
          "Crushed_Car_Block", "Train_Boxcar", "Tyre_Heap")]
rnd = random.Random(11)


def fill(cx, cy, heading, near, far, clear):
    fx, fy = math.sin(math.radians(heading)), math.cos(math.radians(heading))
    rx, ry = fy, -fx
    f = near
    while f < far:
        half = 40 + f * 0.8
        sd = -half
        while sd < half:
            if rnd.random() > 0.25 and not clear(f, sd):
                x = cx + fx * (f + rnd.uniform(-7, 7)) + rx * (sd + rnd.uniform(-7, 7))
                y = cy + fy * (f + rnd.uniform(-7, 7)) + ry * (sd + rnd.uniform(-7, 7))
                S.place_on_ground(rnd.choice(pieces), x, y, rnd.uniform(0, 360), 1.0, 0.6, (rnd.uniform(-5, 5), rnd.uniform(-5, 5)))
            sd += 27 * rnd.uniform(0.8, 1.25)
        f += 27 * rnd.uniform(0.85, 1.15)
    return fx, fy, rx, ry


S.night_sky(glow_dir=(0, 1), glow_strength=0.7)
S.fog(0.0008, end=1500)

if SHOT == "forgotten":
    AZ = 105.0   # facing ESE so the broken moon sits in frame
    cam = (0, 0, 3.6)
    fx, fy, rx, ry = fill(0, 0, AZ, 60, 900, lambda f, sd: f < 140 and abs(sd) < 30)
    # a corridor between a bus and a trailer, the Paper Shade standing in it, the barrel burning beyond
    S.place_on_ground(G + "Bus_City", fx * 30 - rx * 17, fy * 30 - ry * 17, rot_z=AZ + 3)
    S.place_on_ground(G + "Trailer_Box", fx * 34 + rx * 18, fy * 34 + ry * 18, rot_z=AZ - 4)
    S.place_on_ground(G + "Trailer_Box_Tilted", fx * 85 + rx * 36, fy * 85 + ry * 36, rot_z=AZ + 70)
    sx, sy = fx * 21 + rx * 1.0, fy * 21 + ry * 1.0
    S.place_on_ground("Monsters/Graveyard_of_Trucks/Paper_Shade", sx, sy, rot_z=AZ + 180 + 12, scale=1.2)
    bx, by = fx * 46 - rx * 5, fy * 46 - ry * 5
    S.place_on_ground("Environment/Kindle/Barrel_Burn", bx, by, rot_z=10)
    S.lamp((bx, by, S.ground_z(bx, by) + 4.5), "ff9a3c", 6000, 1.5)
    S.lamp((sx + fx * 5, sy + fy * 5, S.ground_z(sx, sy) + 7), "9cc7ff", 260, 2.0)   # cold rim behind the paper
    S.broken_moon(cam_loc=cam, az=112.5, el=25, distance=3200, scale=4.6, glow=0.7, light_energy=2.2)
    S.camera(cam, (cam[0] + fx * 100, cam[1] + fy * 100, cam[2] + 100 * math.tan(math.radians(13))), lens=30)
else:
    AZ = 18.0    # facing north-north-east, up the valley toward Kindle's ridge
    cam = (0, 0, 5.5)
    fx, fy, rx, ry = fill(0, 0, AZ, 50, 1500, lambda f, sd: f < 70 and abs(sd) < 26)
    # the waking cab, three-quarter front view of the driver's door, off to the right of frame
    cx, cy = fx * 40 + rx * 9, fy * 40 + ry * 9
    S.place_on_ground(G + "Truck_Cab_Waking", cx, cy, rot_z=AZ + 308)
    S.place_on_ground(G + "Domino_Cabovers", fx * 95 - rx * 55, fy * 95 - ry * 55, rot_z=AZ + 200)
    S.place_on_ground(G + "Trailer_Box", fx * 62 + rx * 34, fy * 62 + ry * 34, rot_z=AZ + 85)
    # the Lantern of Kindle: one small steady amber light on the ridge, left of the cab
    lx, ly = -150, 1900
    S.glow_orb((lx, ly, S.ground_z(lx, ly) + 18), radius=5.0, hexcol="ffb347", strength=60.0, light=0)
    S.lamp((lx, ly, S.ground_z(lx, ly) + 18), "ffb347", 60000, 4.0)
    S.sun(az=112.5, el=28, energy=0.45)
    tx, ty = cx - rx * 9, cy - ry * 9
    S.camera(cam, (tx, ty, S.ground_z(cx, cy) + 9), lens=35)
ANIM_DIR = "/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/anim/"
if "anim" in sys.argv:
    camo = bpy.context.scene.camera
    if SHOT == "forgotten":
        # fast handheld push toward the Paper Shade, ending close and low
        tgt = (sx, sy, S.ground_z(sx, sy) + 5.5)
        S.cam_keys(camo, [(1, cam, (cam[0] + fx * 100, cam[1] + fy * 100, cam[2] + 100 * math.tan(math.radians(13)))),
                          (72, (fx * 12, fy * 12, 4.4), tgt)], shake=0.06)
        frames = 72
    else:
        # slow push in on the cab, drifting left to reveal the Lantern
        S.cam_keys(camo, [(1, cam, (tx, ty, S.ground_z(cx, cy) + 9)),
                          (96, (fx * 14 - rx * 3, fy * 14 - ry * 3, 4.8), (cx - rx * 4, cy - ry * 4, S.ground_z(cx, cy) + 8))])
        frames = 96
    if "test" in sys.argv:
        frames = 2
    S.render_anim(ANIM_DIR + SHOT, frames, exposure=0.95)
    raise SystemExit
S.render(OUT if not PREVIEW else OUT.replace(".png", "_preview.png"), res=(1280, 720) if PREVIEW else (1920, 1080),
         samples=16 if PREVIEW else 64, vol_tile='16' if PREVIEW else '8', vol_samples=16 if PREVIEW else 48, exposure=0.95)
