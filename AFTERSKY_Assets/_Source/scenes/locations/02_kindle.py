"""02 Kindle: the only town, built round the Lantern on the ridge (world 0, 0, +120). Renders shots A, B, C.

  xvfb-run -a blender -b --factory-startup --python 02_kindle.py -- [A B C] [--preview]
"""
import sys, math, random, time
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source/scenes/locations")
import bpy
from scenes import scene_kit as S
import locart_helpers_01_04 as H
from mathutils import noise, Vector

t0 = time.time()
SHOTS, PREVIEW = H.args()
NAME = "02_Kindle"
OUTD = f"{H.OUT}/{NAME}/"
K = "Environment/Kindle/"
G = "Environment/Graveyard_of_Trucks/"
NP = "NPCs/"
rnd = random.Random(2)
S.new_scene()


def ss(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def h(x, y):
    n1 = noise.noise(Vector((x * 0.003, y * 0.003, 0.7)))
    n2 = noise.noise(Vector((x * 0.02, y * 0.02, 2.3)))
    r = math.hypot(x, y - 20)
    drop = 70 * ss((r - 230) / 600) + 40 * ss((r - 900) / 1200)
    south = 80 * ss((-y - 180) / 420)                          # the ridge falls away to the Graveyard valley
    west = 75 * ss((-x - 1300) / 1500)                         # down into Old Babel's drowned bay
    return 120 + 1.2 * n2 + 3.0 * n1 * ss((r - 60) / 200) - drop - south * (1 - 0.5 * ss((r - 900) / 600)) - west


S.terrain(size=(10000, 10000), res=160, height=lambda x, y: h(x, y) - 1.5, ground="dirt", loc=(0, 0, 0), name="FarTerrain")
S.terrain(size=(1700, 1700), res=300, height=h, ground="dirt", loc=(0, 0, 0))
S.water((5000, 5000), (-3600, 1200, 0), "17242a", 0.06, "Bay", 0.12)
# street + plaza paths (packed ash), the road down to the Graveyard
H.ribbon([(0, -40), (0, -120), (4, -175), (-10, -260), (20, -420), (0, -700)], 14, "ash_ground", 0.12, 4.0, "MainStreet")
H.ribbon([(-36, 0), (-20, 20), (0, 28), (22, 22), (34, 0), (24, -24), (0, -32), (-24, -24), (-36, 0)], 12, "ash_ground", 0.1, 3.0, "PlazaRing")
H.ribbon([(-40, 10), (-100, 40), (-140, 60)], 10, "ash_ground", 0.1, 4.0, "ColosseumLane")

# ---------------------------------------------------------------- the town (shared builder) + life
LZ = H.kindle(detail="full", lantern_rot=60.0)
Z = lambda x, y: S.ground_z(x, y) - 0.2


def npc(rel, x, y, face_to=None, rz=None):
    yaw = rz if rz is not None else H.face(face_to[0] - x, face_to[1] - y)
    return S.place(NP + rel, (x, y, Z(x, y)), (0, 0, yaw))


# keepers at their posts
npc("Lamplighter_Female", 3.5, -6.5, rz=200)
npc("Lamplighter_Male", -5.5, -4.0, face_to=(0, 0))
npc("The_Collector", -17.5, -9.5, face_to=(10, -10))
npc("Two_Hands_Ozzie", -46, 33, face_to=(-30, 20))
npc("Noodle_Stall_Cook", 25.5, -20.5, face_to=(10, -35))
S.place(K + "Forge_Anvil", (-43, 30, Z(-43, 30)), (0, 0, 40))
S.place(K + "Forge_Workbench", (-58, 42, Z(-58, 42)), (0, 0, 220))
S.place(K + "Forge_Quench_Trough", (-48, 27, Z(-48, 27)), (0, 0, 30))
S.place(K + "Ledger_Lectern", (40, 15, Z(40, 15)), (0, 0, H.face(-1, -0.45)))
H.lamp((40, 14, Z(40, 15) + 6), "ffc070", 300, 0.4, False, "Ledger")
# townsfolk and Strays in the plaza and the market street (repeated keepers' models, varied facing)
crowd = [("Lamplighter_Male", 12, -12, 30), ("Lamplighter_Female", -10, -14, 150), ("Two_Hands_Ozzie", 19, -26, 300),
         ("The_Collector", -14, -31, 20), ("Lamplighter_Male", 8, -48, 170), ("Lamplighter_Female", -6, -62, 10),
         ("Noodle_Stall_Cook", 7, -71, 250), ("Lamplighter_Male", -8, -84, 95), ("Lamplighter_Female", 9, -118, 190),
         ("Two_Hands_Ozzie", -4, -132, 340), ("Lamplighter_Male", 24, 6, 120), ("Lamplighter_Female", -28, -6, 260),
         ("The_Collector", 2, 30, 180), ("Lamplighter_Male", -18, 40, 210), ("Noodle_Stall_Cook", 21, -15, 140),
         ("Lamplighter_Female", 15, -88, 330), ("Lamplighter_Male", -11, -104, 60)]
for rel, x, y, rz in crowd:
    npc(rel, x, y, rz=rz)
# a few bucket stools / crates by the noodle stall, a deposit queue at the Lantern
for (x, y) in ((20, -27), (28, -27), (17, -22)):
    S.place(K + "Barrel_Drum", (x, y, Z(x, y)), (0, 0, rnd.uniform(0, 360)), 0.6)

# ---------------------------------------------------------------- the world around the ridge
# Old Babel's tilted towers far to the west-north-west (and Fable-blue nothing: just grey silhouettes)
for i, (rel, az, d, sc, tilt, rz) in enumerate([("Sky_Skyline_Leaning", 284, 3400, 1.25, (0, 4), 30),
                                                 ("Sky_Skyline_Tired_Giants", 292, 3600, 1.2, (0, 0), 70),
                                                 ("Sky_Skyline_Snapped", 279, 3200, 1.2, (3, 0), 10),
                                                 ("Sky_Skyline_Flooded", 297, 3300, 1.25, (5, -6), 0),
                                                 ("Sky_Skyline_Spire", 288, 3900, 1.2, (-4, 3), 0),
                                                 ("Sky_Skyline_Skeleton", 300, 3500, 1.2, (6, 4), 40),
                                                 ("Sky_Skyline_Glass", 276, 3700, 1.2, (-7, 2), 15)]):
    v = H.dirvec(az) * d
    S.place("Environment/Skyscrapers/" + rel, (v.x, v.y, -30), (tilt[0], tilt[1], rz), sc)
# wrecks and junk on the ridge slopes outside the fence
pieces = [G + n for n in ("Truck_Cab_Sleeper", "Trailer_Box", "Bus_On_Side", "Shipping_Container_20ft", "Crushed_Car_Block",
          "Truck_Cab_On_Side", "Tyre_Heap", "Shipping_Container_40ft_Open")]
S.scatter(pieces, (-700, 700, -700, 500), 140, seed=5, min_dist=30, sink=0.8, tilt=10,
          keep=lambda x, y: math.hypot(x, y - 20) > 200)
S.place(G + "Domino_Trailers", (150, -230, S.ground_z(150, -230) - 0.5), (0, 0, 20))
S.place(G + "Domino_Container_Stack", (-170, -200, S.ground_z(-170, -200) - 0.5), (0, 0, 70))

# ---------------------------------------------------------------- sky, light, haze
vol = H.world(glow_dir=(0, 1), glow_strength=0.25, fog_density=0.00022, fog_hex="7c838f", fog_end=3800)
H.moonlight(2.2, 30, cascade_dist=350)
S.sun(292, 55, 0.18, "8090b0", 10, "SkyFill").data.use_shadow = False
H.ground_haze((0, 0, 60), (2600, 2600), 75, 0.0022, "9aa1ab", falloff=2.4)
H.ground_haze((0, 20, LZ - 2), (420, 420), 26, 0.0035, "a7a29a", falloff=1.6, name="TownHaze")

print("BUILD", round(time.time() - t0, 1))
for sh in SHOTS:
    if sh == "A":
        cam = (118, -118, LZ + 50)
        look = (-90, 70, LZ - 8)
        H.moon(cam)
        g = H.horizon_glow(cam, 0, 5000, 7000, 520, "fff1c1", 1.0, base_z=20, power_z=2.8)
        isl = H.skyfall_isles(cam, 0, 4800, 1400, 650, 6, (3.5, 6))
        H.shot(OUTD + NAME + "_A.png", cam, look, 26, 1.35, PREVIEW, fog_vol=vol, fog_density=0.00022)
        H.remove([g] + isl)
    elif sh == "B":
        cam = (1.5, -102, S.ground_z(1.5, -102) + 6.0)
        look = (-1, 40, cam[2] + 12)
        H.moon(cam)
        g = H.horizon_glow(cam, 0, 5000, 7000, 520, "fff1c1", 1.0, base_z=20, power_z=2.8)
        isl = H.skyfall_isles(cam, 0, 4800, 1400, 650, 6, (3.5, 6))
        H.shot(OUTD + NAME + "_B.png", cam, look, 24, 1.35, PREVIEW, fog_vol=vol, fog_density=0.00024)
        H.remove([g] + isl)
    elif sh == "C" and (PREVIEW or H.c_allowed()):
        cam = (-36, 12, S.ground_z(-36, 12) + 4.5)
        look = (0, 0, LZ + 21)
        H.moon(cam, el=31, distance=2400, scale=8.0, glow=0.9)
        fill = H.lamp((-44, 16, cam[2] + 10), "9fb0d0", 3000, 6, False, "CamFill")
        H.shot(OUTD + NAME + "_C.png", cam, look, 22, 1.3, PREVIEW, fog_vol=vol, fog_density=0.00028)
        H.remove([fill])
    print("SHOT", sh, round(time.time() - t0, 1))
print("TOTAL", round(time.time() - t0, 1))
