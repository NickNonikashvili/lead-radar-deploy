"""07 The Glasslands: a desert turned to glass by falling stars. Mirrored dunes, glass spires, mirages, a half-buried
palace, buried old-world ruins, glass rain and sandstorm haze.

Run: xvfb-run -a blender -b --factory-startup --python 07_the_glasslands.py -- [A] [B] [C]
Local frame: x east, y north. From the Glasslands (4500, 6000) the Wound lies WNW (az ~288) and is close; the moon
hangs ESE over the dunes, so the hero shot faces the moon and the glass reflects it.
"""
import sys, math, random, time
import bpy
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source/scenes/locations")
from scenes import scene_kit as S
import lockit_0508 as K
from mathutils import Vector

T0 = time.time()
SHOTS = K.args()
NAME = "07_The_Glasslands"
OUTD = f"{K.OUT}/{NAME}"
GL = "Environment/Glasslands/"
LM = "Environment/Landmarks/"
SK = "Environment/Skyscrapers/"
MON = "Monsters/Glasslands/"
WOUND_AZ = K.bearing("glasslands", "wound")     # ~288
MOON_EL = 25.0

PALACE = (520.0, -30.0, -90.0)                  # x, y, rotation: the iwan faces west
FUSED = (1150.0, -640.0)
HIGHWAY = [(-260, 520), (-900, 760), (-1700, 1050)]   # buried highway running WNW (shot B)
CAM = {
    "A": ((0.0, 0.0, None), (900.0, -240.0, None), 20.0),
    "B": ((-300.0, 540.0, None), (-1300.0, 900.0, None), 22.0),
    "C": ((352.0, -2.0, None), (520.0, -30.0, None), 22.0),
}
CAM_DZ = {"A": 34.0, "B": 6.0, "C": 7.0}
LOOK_DZ = {"A": 110.0, "B": 14.0, "C": 30.0}


def dunes(x, y):
    a = math.radians(18)
    u = x * math.cos(a) + y * math.sin(a)
    ph = u / 210.0 + 0.9 * K.fbm(x, y, 0.0016, 3, 2.0)
    f = ph - math.floor(ph)
    prof = (f / 0.78) ** 1.6 if f < 0.78 else (1 - f) / 0.22
    amp = 20 * (0.55 + 0.45 * (K.fbm(x, y, 0.0012, 2, 6.0) * 0.5 + 0.5))
    return amp * prof + 5 * K.fbm(x, y, 0.005, 3, 3.0) - 6


def seg(x, y, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0, min(1, ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(x - a[0] - t * dx, y - a[1] - t * dy)


def dpoly(x, y, pts):
    return min(seg(x, y, a, b) for a, b in zip(pts[:-1], pts[1:]))


def height(x, y):
    h = dunes(x, y)
    # the palace sits in a broad dune that buries its lower half
    dp = math.hypot(x - PALACE[0], y - PALACE[1])
    h = h * (1 - K.smooth(160, 40, dp)) + (10 + 6 * K.smooth(70, 20, dp)) * K.smooth(160, 40, dp)
    # the buried highway: a flattened glassy strip
    d = dpoly(x, y, HIGHWAY)
    if d < 70:
        f = K.smooth(70, 14, d)
        h = h * (1 - f) + (-1.0) * f
    # A camera crest
    h += 18 * math.exp(-((x - 0) ** 2 + (y - 0) ** 2) / (2 * 70 ** 2))
    return h


def build_world(V, cam):
    S.terrain(size=(5200, 5200), res=420, height=height, ground="none", loc=(0, 0, 0))
    ter = bpy.data.objects["Terrain"]
    ter.data.materials.append(K.ground_mat("glass", cols=["6f7473", "9ea3a0", "c3c6c0", "e0e1da"], rough=0.13,
                                           bump=0.18, macro=0.003, mid=0.03, name="GlassSand"))
    far = lambda x, y: (-200.0 if abs(x) < 2560 and abs(y) < 2560 else 0.35 * dunes(x * 0.7, y * 0.7) * 2.2 - 6)
    K.terrain_mesh((14000, 14000), 220, far, K.ground_mat("glass", cols=["5f6463", "8a8f8c", "a8aba5", "c6c7c0"],
                                                           rough=0.2, bump=0.1, name="FarGlass"), loc=(0, 0, -2.5))
    # mirror flats: fused glass pools in the dune troughs
    S.water(size=(5200, 5200), loc=(0, 0, -5.2), hexcol="9fa6a9", rough=0.012, ripple=0.01, name="MirrorFlats")

    vis = V.vis

    rnd = random.Random(3)
    # ---------------------------------------------------------------- the half-buried palace
    px, py, pr = PALACE
    fz = 1.0
    S.place(LM + "Glasslands_Buried_Palace_Throne_Room", (px, py, fz), (0, 0, pr), 1.6)
    S.place(LM + "Glasslands_Buried_Palace_Dome", (px, py, fz + 20 * 1.6 - 4), (0, 0, pr), 1.6)
    ix, iy = K.rot2(0, -12 * 1.6 - 6 * 1.6 + 2, pr)
    S.place(LM + "Glasslands_Buried_Palace_Iwan", (px + ix, py + iy, fz), (0, 0, pr), 1.6)
    for k, (ox, oy, rr) in enumerate([(-46, -10, 20), (40, 20, -30), (-20, 52, 80), (58, -40, 10)]):
        x, y = K.rot2(ox, oy, pr)
        S.place_on_ground(GL + "Glasslands_Buried_Columns", px + x, py + y, pr + rr, 1.4, 1.5)
    # ---------------------------------------------------------------- buried old-world ruins
    fx, fy = FUSED
    if vis(fx, fy, 20, 9999):
        S.place(SK + "Sky_Skyline_Glass_Fused", (fx, fy, S.ground_z(fx, fy) - 6), (0, 0, 35), 1.0)
    for (x, y, nm, r, s, sink, tl) in [(1500, -200, "Sky_Skyline_Skeleton", 20, 1.0, 90, (8, -5)),
                                       (900, -1150, "Sky_Skyline_Snapped", 70, 1.0, 60, (0, 0)),
                                       (1900, -900, "Sky_Skyline_Glass", 10, 1.0, 140, (-10, 6)),
                                       (-1500, 1300, "Sky_Skyline_Leaning", 300, 1.0, 120, (0, 0)),
                                       (-2300, 600, "Sky_Skyline_Brutalist", 15, 1.0, 70, (6, 9))]:
        if vis(x, y, 20, 9999):
            S.place(SK + nm, (x, y, S.ground_z(x, y) - sink), (tl[0], tl[1], r), s)
    for k in range(3):
        x, y = 820 + k * 50, 240 - k * 40
        if vis(x, y):
            S.place(LM + "Glasslands_Buried_Pyramid_Tier", (x, y, S.ground_z(x, y) - 4 + k * 10 * 1.5), (0, 0, 15), 1.5 - k * 0.25)
    S.place(LM + "Glasslands_Buried_Temple_Pylon", (-600, -420, S.ground_z(-600, -420) - 3), (0, 0, 60), 1.5)

    # ---------------------------------------------------------------- glass: spires, dunes, shards, impacts
    spires = []
    for k in range(120):
        x, y = rnd.uniform(-1800, 2200), rnd.uniform(-1700, 1700)
        if math.hypot(x - px, y - py) < 120 or dpoly(x, y, HIGHWAY) < 40 or math.hypot(x, y) < 50:
            continue
        if not vis(x, y, 12, 2600):
            continue
        s = rnd.uniform(1.5, 4.5) if rnd.random() < 0.6 else rnd.uniform(4.5, 7.0)
        nm = "Glasslands_Glass_Spire_Tall" if rnd.random() < 0.55 else "Glasslands_Glass_Spire_Cluster"
        d = V.dist(x, y)
        K.P(GL + nm, (x, y, S.ground_z(x, y) - 1.5 * s), (rnd.uniform(-8, 8), rnd.uniform(-8, 8), rnd.uniform(0, 360)),
            s, dec=1.0 if d < 600 else 0.35)
    for k in range(70):
        x, y = rnd.uniform(-1500, 2000), rnd.uniform(-1500, 1500)
        if not vis(x, y, 10, 2200) or math.hypot(x - px, y - py) < 110 or dpoly(x, y, HIGHWAY) < 30:
            continue
        nm = rnd.choice(["Glasslands_Mirror_Dune_A", "Glasslands_Mirror_Dune_B"])
        S.place(GL + nm, (x, y, S.ground_z(x, y) - 2.5), (0, 0, rnd.uniform(-20, 20) + 18), rnd.uniform(2.5, 5.0))
    for k in range(90):
        x, y = rnd.uniform(-1300, 1800), rnd.uniform(-1300, 1300)
        if not vis(x, y, 10, 1600) or math.hypot(x - px, y - py) < 70:
            continue
        nm = rnd.choice(["Glasslands_Glass_Shard_Field", "Glasslands_Glass_Shard_Field", "Glasslands_Star_Impact_Splash",
                         "Glasslands_Star_Impact_Fulgurite"])
        S.place_on_ground(GL + nm, x, y, rnd.uniform(0, 360), rnd.uniform(1.0, 2.2), 0.5)

    # ---------------------------------------------------------------- the caravan route (sun-bleached posts)
    route = [(-120, 160), (60, 90), (220, 40), (360, 0), (445, -28)]
    for k in range(len(route) - 1):
        (x0, y0), (x1, y1) = route[k], route[k + 1]
        for t in (0.0, 0.5):
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            if vis(x, y, 10, 1500):
                S.place_on_ground("Missions/Historical/Mansa_Musa/Caravan_Post", x, y, rnd.uniform(0, 360), 1.2, 0.8,
                                  (rnd.uniform(-6, 6), rnd.uniform(-6, 6)))

    # ---------------------------------------------------------------- mirage: the golden city floating on the horizon
    for org, maz in ((cam, 72), ((-300.0, 540.0, 0.0), 262)):
      mc = K.az_point(org, maz, 2600, 30)
      for (ox, nm, s) in [(0, "Glasslands_Golden_City_Gate", 4.0), (-110, "Glasslands_Mudbrick_Library_Tower", 4.0),
                        (120, "Glasslands_Mudbrick_Library_Tower", 3.4), (-60, "Glasslands_Mudbrick_Library_Facade", 3.6),
                        (70, "Glasslands_Mudbrick_Library_Facade", 3.2), (190, "Glasslands_Mudbrick_Library_Tower", 2.8)]:
          d = Vector(mc) - Vector(org)
          side = Vector((d.y, -d.x, 0)).normalized()
          p = Vector(mc) + side * ox * 1.4
          face = math.degrees(math.atan2(-d.x, d.y))
          K.ghost(LM + nm, (p.x, p.y, 64), (0, 0, face), s, "ffd59a", 4.0, 0.3, "Mirage", fade_z=(64, 92))
          K.ghost(LM + nm, (p.x, p.y, 60), (0, 0, face), (s, s, -s * 0.6), "ffd59a", 2.5, 0.15, "MirageRefl")


def glass_rain(cam, look, seed, count=2500, far=220):
    return K.streaks(cam, look, count=count, near=20, far=far, fov=90, length=(1.5, 3.5), width=0.03, tilt=(0.15, 0.3),
              hexcol="dfe6f0", strength=0.45, alpha=0.22, seed=seed, name="GlassRain")


def detail_A(c, look):
    rnd = random.Random(31)
    # crest foreground (camera-relative: degrees off the view axis, distance): shards, spires, a fulgurite
    for (da, dist, nm, r, s) in [(30, 85, "Glasslands_Glass_Spire_Cluster", 30, 3.2), (-30, 80, "Glasslands_Glass_Shard_Field", 0, 2.4),
                                 (-12, 95, "Glasslands_Star_Impact_Fulgurite", 40, 2.0), (8, 110, "Glasslands_Glass_Shard_Field", 90, 2.6),
                                 (36, 120, "Glasslands_Glass_Spire_Tall", 0, 3.6), (-24, 140, "Glasslands_Star_Impact_Splash", 0, 2.4),
                                 (16, 170, "Glasslands_Buried_Car_Roof", 30, 1.4), (-38, 120, "Glasslands_Glass_Spire_Tall", 50, 2.8),
                                 (-36, 200, "Glasslands_Buried_Road_Sign", 200, 1.6), (24, 230, "Glasslands_Glass_Shard_Field", 10, 2.2)]:
        x, y = K.rel(c, look, da, dist)
        S.place_on_ground(GL + nm, x, y, r, s, 0.6)
    x, y = K.rel(c, look, -12, 95)
    S.lamp((x, y, S.ground_z(x, y) + 8), "fff1c1", 2500, 1.0)
    # a pack of glass-backed wolves on the next crest, a shard golem by the spires
    for k, (da, dist, r) in enumerate([(4, 250, 250), (6, 262, 240), (2, 268, 265), (8, 245, 230)]):
        x, y = K.rel(c, look, da, dist)
        S.place_on_ground(MON + "Glass_backed_Wolf", x, y, r, 1.0)
    x, y = K.rel(c, look, 26, 160)
    S.place_on_ground(MON + "Shard_Golem", x, y, 200, 1.3)
    x, y = K.rel(c, look, -20, 190)
    S.place_on_ground(MON + "Sand_Leviathan_Hatchling", x, y, 300, 1.2, 2.0)


def detail_B(c, look):
    rnd = random.Random(41)
    hw = HIGHWAY
    # the painted starting line across the buried road, the hare beside it, signs and buried cars along it
    S.place_on_ground("Missions/Fable/The_Tortoise/Finish_Line", -360, 560, 72, 1.0, 0.3)
    S.place_on_ground("Missions/Fable/The_Tortoise/The_Hare", -372, 574, 120, 1.0)
    S.lamp((-372, 574, S.ground_z(-372, 574) + 3), "9cc7ff", 600, 0.5)
    S.place_on_ground("Missions/Fable/The_Tortoise/Broken_Highway_Sign", -470, 625, 70, 1.3, 0.5)
    for (x, y, nm, r, s) in [(-520, 600, "Glasslands_Buried_Car_Roof", 80, 1.0), (-650, 690, "Glasslands_Buried_Road_Sign", 250, 1.3),
                             (-760, 700, "Glasslands_Buried_Car_Roof", 120, 1.0), (-420, 520, "Glasslands_Glass_Shard_Field", 0, 1.2),
                             (-330, 600, "Glasslands_Glass_Shard_Field", 40, 1.0), (-580, 560, "Glasslands_Star_Impact_Splash", 0, 1.3),
                             (-450, 680, "Glasslands_Glass_Spire_Cluster", 10, 2.4), (-610, 520, "Glasslands_Glass_Spire_Tall", 0, 3.0),
                             (-900, 830, "Glasslands_Buried_Columns", 30, 1.5)]:
        S.place_on_ground(GL + nm, x, y, r, s, 0.5)
    # lane markings on the buried road
    mat = K.ground_mat("asphalt", cols=["3a3a3c", "4a4a4c", "5a5a5c", "6a6a6c"], rough=0.35, bump=0.2, name="FusedAsphalt")
    K.ribbon_on_ground([(-260, 520), (-900, 760), (-1700, 1050)], 26, mat, lift=0.2, name="BuriedHighway")
    # caravan posts marching along the road
    for k in range(9):
        t = k / 8
        x, y = -300 - 1100 * t, 600 + 420 * t
        S.place_on_ground("Missions/Historical/Mansa_Musa/Caravan_Post", x, y + 22, rnd.uniform(0, 360), 1.2, 0.8,
                          (rnd.uniform(-7, 7), rnd.uniform(-7, 7)))
    S.place_on_ground(MON + "Mirage_Stalker", -560, 640, 110, 1.0)
    S.place_on_ground(MON + "Sunscorched_Hollowed", -430, 545, 120, 1.0)


def detail_C(c, look):
    px, py, pr = PALACE
    ix, iy = K.rot2(0, -36, pr)                  # just in front of the iwan arch
    S.place_on_ground(MON + "Sunscorched_Hollowed", px + ix - 6, py + iy + 9, 270, 1.0)
    S.place_on_ground(MON + "Mirage_Stalker", px + ix - 22, py + iy - 14, 250, 1.0)
    for (da, dist, nm, r, s) in [(-22, 60, "Glasslands_Star_Impact_Fulgurite", 30, 2.0), (18, 45, "Glasslands_Glass_Shard_Field", 0, 1.6),
                                 (-30, 35, "Glasslands_Glass_Spire_Cluster", 60, 2.2), (26, 80, "Glasslands_Glass_Spire_Tall", 0, 3.4),
                                 (8, 30, "Glasslands_Glass_Shard_Field", 120, 1.2), (-8, 95, "Glasslands_Star_Impact_Splash", 0, 1.6)]:
        x, y = K.rel(c, look, da, dist)
        S.place_on_ground(GL + nm, x, y, r, s, 0.5)
    x, y = K.rel(c, look, -22, 60)
    S.lamp((x, y, S.ground_z(x, y) + 8), "fff1c1", 2500, 1.0)
    # a brazier still burning in the iwan (someone camps here)
    bx, by = K.rot2(0, -24, pr)
    S.glow_orb((px + bx, py + by, S.ground_z(px + bx, py + by) + 1.5), 0.7, "ffb347", 25, 9000)


DETAIL = {"A": detail_A, "B": detail_B, "C": detail_C}
EXPO = {"A": 1.6, "B": 1.6, "C": 1.7}

# one scene build, three cameras (the lead's fast pipeline)
views = {}
for shot in SHOTS:
    c, look, lens = CAM[shot]
    c = (c[0], c[1], height(c[0], c[1]) + CAM_DZ[shot])
    look = (look[0], look[1], height(c[0], c[1]) + LOOK_DZ[shot])
    views[shot] = (c, look, lens)
V = K.Views(list(views.values()))
c0 = views[SHOTS[0]][0]
K.new_scene()
build_world(V, c0)
local = {}
for shot in SHOTS:
    c, look, lens = views[shot]
    DETAIL[shot](c, look)
    local[shot] = [glass_rain(c, look, 5 + ord(shot), 1100, 200)]
before = K.rig_begin()
K.glow_card(c0, WOUND_AZ, dist=4200, width=7000, height=1800, z=-80, strength=3.0)
K.skyfall_isles(c0, WOUND_AZ, dist=4200, spread=12, count=10, el=(3.5, 9.0), scale=(3, 7), seed=7)
K.atmosphere(c0, WOUND_AZ, fog=0.00055, fog_hex="a59d90", fog_end=5000, glow=2.0, moon_el=MOON_EL, moon_scale=12,
             moon_energy=2.8, moon_glow=3.0, wound_light=0.35, fill=0.2, shadow_dist=1500)
rig = K.rig_end(before)
# sandstorm haze: a warm low dust layer, thicker far away
K.mist((0, 0), (7000, 7000), -10, 120, density=0.0035, hexcol="b3a690", falloff=1.4, noise_scale=0.002,
       noise_amt=0.7, name="DustHaze")
print(f"[LOCKIT] {len(bpy.data.objects)} objects, build {time.time() - T0:.0f}s")
for shot in SHOTS:
    c, look, lens = views[shot]
    rig.location = (c[0] - c0[0], c[1] - c0[1], c[2] - c0[2])
    K.shot_only(local, shot)
    S.camera(c, look, lens=lens)
    K.render(f"{OUTD}/{NAME}_{shot}.png", shot, exposure=EXPO[shot])
print("TOTAL", round(time.time() - T0, 1))
