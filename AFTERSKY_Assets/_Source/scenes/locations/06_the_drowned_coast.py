"""06 The Drowned Coast: flooded suburbs, half-sunk houses, a lighthouse that turns but casts no light, a broadcast
tower on the hills, and the grey Ash Sea to the west. Old Babel's tilted towers on the north-east horizon.

Run: xvfb-run -a blender -b --factory-startup --python 06_the_drowned_coast.py -- [A] [B] [C]
Local frame: x east, y north, sea level z=0. The sea is west, the hills east. From the Coast (-6500,-500) the
Wound lies NE (az ~39) and Old Babel ENE (az ~60), the moon ESE.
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
NAME = "06_The_Drowned_Coast"
OUTD = f"{K.OUT}/{NAME}"
DC = "Environment/Drowned_Coast/"
LM = "Environment/Landmarks/"
SK = "Environment/Skyscrapers/"
MON = "Monsters/Drowned_Coast/"
WOUND_AZ = K.bearing("coast", "wound")          # ~39
BABEL_AZ = K.bearing("coast", "old_babel")      # ~60

LIGHTHOUSE = (-205.0, 700.0)
TOWER = (650.0, 560.0)
GRID_ROT = 15.0                                 # streets run NNW (az ~345)
CAM = {
    "A": ((150.0, -520.0, 62.0), (470.0, 560.0, 50.0), 20.0),
    "B": ((41.4, -154.5, None), (-180.0, 680.0, 16.0), 22.0),
    "C": ((-128.0, 610.0, None), (-205.0, 700.0, 46.0), 20.0),
}


def seg(x, y, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0, min(1, ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(x - a[0] - t * dx, y - a[1] - t * dy)


def height(x, y):
    # sea floor west, suburb flats ~-2.5 (flooded), land rising east into hills
    h = -2.6 + 1.2 * K.fbm(x, y, 0.01, 2, 2.0)
    h += -16 * K.smooth(-330, -560, x + 0.25 * y)       # deeper sea to the west
    h += 70 * K.smooth(380, 900, x - 0.1 * y) + 30 * K.fbm(x, y, 0.002, 4, 5.0) * K.smooth(350, 700, x)
    # the broadcast-tower hill
    h += 95 * math.exp(-((x - TOWER[0]) ** 2 + (y - TOWER[1]) ** 2) / (2 * 230 ** 2))
    # rocky headland with the lighthouse
    d = seg(x, y, (60, 600), LIGHTHOUSE)
    hd = 17 * K.smooth(70, 18, d) + 4 * K.fbm(x, y, 0.03, 3, 7.0) * K.smooth(80, 30, d)
    h = max(h, h * (1 - K.smooth(80, 30, d)) + hd)
    return h


def build_world(V, cam):
    S.terrain(size=(3600, 3600), res=400, height=height, ground="beach_ash", loc=(200, 300, 0))
    # far land backdrop east/north-east (hills behind the coast)
    def far_h(x, y):
        if abs(x - 200) < 1770 and abs(y - 300) < 1770:
            return -200.0                                  # hidden under the detailed terrain
        if x < 700:
            return -30.0                                   # the open Ash Sea, west and north-west
        a = K.bearing((150, -520), (x, y))
        if abs(a - BABEL_AZ) < 22 and math.hypot(x - 150, y + 520) > 1900:
            return -30.0                                   # the drowned bay of Old Babel
        return 60 + 140 * K.smooth(700, 3200, x) + 60 * K.fbm(x, y, 0.0009, 4, 9.0)
    K.terrain_mesh((12000, 12000), 260, far_h, K.ground_mat("rock_dark", name="FarLand"), loc=(0, 0, 0))
    S.water(size=(14000, 14000), loc=(0, 0, 0.0), hexcol="40464a", rough=0.09, ripple=0.12, name="AshSea")

    vis = V.vis

    rnd = random.Random(5)
    # ---------------------------------------------------------------- flooded suburb on a street grid
    houses = []
    for i in range(-5, 6):
        for j in range(-6, 8):
            # lot centre in grid space: blocks 110 wide (E-W) x 46 deep, streets N-S every 110
            for side in (-1, 1):
                gx, gy = i * 110 + side * 30, j * 46
                x, y = K.rot2(gx, gy, GRID_ROT)
                if height(x, y) > 1.0 or height(x, y) < -9 or not vis(x, y, 10, 2200):
                    continue
                if seg(x, y, (60, 600), LIGHTHOUSE) < 70:
                    continue
                if rnd.random() < 0.12:
                    continue
                face = GRID_ROT + (-90 if side > 0 else 90)    # front door (-Y) toward the street
                houses.append((x, y, face, rnd.random(), rnd.random()))
    for (x, y, face, r1, r2) in houses:
        gz = S.ground_z(x, y)
        dd = K.dec_for(V.dist(x, y), 500, 1300)
        depth = -gz                                         # water depth at the lot
        if r1 < 0.45:
            z = -5.5 - r2 * 2.5
            K.P(DC + "Drowned_Coast_Flooded_House_A", (x, y, z), (0, 0, face + rnd.uniform(-4, 4)), 1.0, dd)
            if r2 < 0.5:
                px, py = K.rot2(0, -7.5 - 3.5, face)
                S.place(DC + "Drowned_Coast_Flooded_Porch", (x + px, y + py, z), (0, 0, face))
        elif r1 < 0.7:
            K.P(DC + "Drowned_Coast_Flooded_House_B_Tilted", (x, y, gz - 1.5 - r2 * 2),
                (rnd.uniform(-3, 3), rnd.uniform(-3, 3), face + rnd.uniform(-8, 8)), 1.0, dd)
        else:
            S.place(DC + "Drowned_Coast_Flooded_House_Roof", (x, y, -0.6 - r2 * 3.0),
                    (rnd.uniform(-4, 4), rnd.uniform(-4, 4), face + rnd.uniform(-6, 6)))
        # fence along the lot front
        if rnd.random() < 0.55:
            fx, fy = K.rot2(0, -13.5, face)
            S.place(DC + rnd.choice(["Drowned_Coast_Picket_Fence_Section", "Drowned_Coast_Picket_Fence_Broken"]),
                    (x + fx, y + fy, S.ground_z(x + fx, y + fy) - 0.3), (0, rnd.uniform(-6, 6), face))
    # cars, buoys, lamp posts in the streets
    for k in range(60):
        i, j = rnd.randint(-5, 5), rnd.uniform(-6, 8)
        x, y = K.rot2(i * 110 + rnd.uniform(-6, 6), j * 46, GRID_ROT)
        if height(x, y) > 0.5 or not vis(x, y, 10, 1500):
            continue
        S.place(DC + "Drowned_Coast_Half_Sunk_Car", (x, y, S.ground_z(x, y) - 0.5),
                (rnd.uniform(-5, 5), rnd.uniform(-5, 5), GRID_ROT + rnd.choice([0, 180]) + rnd.uniform(-35, 35)))
    for k in range(30):
        i, j = rnd.randint(-5, 5), rnd.uniform(-6, 8)
        x, y = K.rot2(i * 110 + rnd.choice([-12, 12]), j * 46, GRID_ROT)
        if height(x, y) > 0.5 or not vis(x, y, 10, 1500):
            continue
        S.place("Environment/Kindle/Lamp_Post_Traffic", (x, y, S.ground_z(x, y) - 1),
                (rnd.uniform(-12, 12), rnd.uniform(-12, 12), rnd.uniform(0, 360)))
    K.recolor("Environment/Kindle/Lamp_Post_Traffic", emit="1e1e1e", strength=0.0)   # drowned, dead lamps
    for k in range(12):
        x, y = rnd.uniform(-900, -250), rnd.uniform(-600, 1200)
        if vis(x, y, 10, 2500) and height(x, y) < -3:
            S.place(DC + "Drowned_Coast_Channel_Buoy", (x, y, -2.6), (rnd.uniform(-10, 10), rnd.uniform(-10, 10),
                                                                     rnd.uniform(0, 360)), 1.0)

    # ---------------------------------------------------------------- lighthouse on the headland
    lx, ly = LIGHTHOUSE
    lz = S.ground_z(lx, ly) - 1.0
    S.place(DC + "Drowned_Coast_Lighthouse_Tower_Base", (lx, ly, lz), (0, 0, 200))
    S.place(DC + "Drowned_Coast_Lighthouse_Tower_Upper", (lx, ly, lz + 32), (0, 0, 200))
    S.place(DC + "Drowned_Coast_Lighthouse_Lantern_Room", (lx, ly, lz + 60), (0, 0, 200))
    S.place(DC + "Drowned_Coast_Lighthouse_Lens", (lx, ly, lz + 60 + 5.4), (0, 0, 33))
    # pier from the headland into the sea
    px, py = lx + 30, ly + 62
    for k in range(6):
        S.place(DC + "Drowned_Coast_Pier_Section", (px - 8 * k * 0.0, py + 20 * k, -1.2), (0, 0, 0))
    S.place(DC + "Drowned_Coast_Pier_End", (px, py + 20 * 6 - 2, -1.2), (0, 0, 0))

    # ---------------------------------------------------------------- broadcast tower on the hill
    tx, ty = TOWER
    tz = S.ground_z(tx, ty) - 1.0
    if vis(tx, ty, 20, 9999):
        S.place(DC + "Drowned_Coast_Broadcast_Tower_Base", (tx, ty, tz), (0, 0, 20))
        for k in range(4):
            S.place(DC + "Drowned_Coast_Broadcast_Tower_Segment", (tx, ty, tz + 32 + 36 * k), (0, 0, 20))
        S.place(DC + "Drowned_Coast_Broadcast_Tower_Top", (tx, ty, tz + 32 + 144), (0, 0, 20))
        S.glow_orb((tx, ty, tz + 32 + 144 + 37.5), 0.5, "ff4a3a", 3.0)       # dead beacon: barely a glint
    # flooded power station on the shore below the hill, palace ruins in the shallows
    S.place(LM + "Coast_Flooded_Power_Station_Turbine_Hall", (420, 120, S.ground_z(420, 120) - 2), (0, 0, 75))
    S.place(LM + "Coast_Flooded_Power_Station_Turbine_Hall", (440, 150, S.ground_z(440, 150) - 2 + 0), (0, 0, 75))
    for k, (x, y, r) in enumerate([(-420, 260, 10), (-452, 262, 10)]):
        S.place(LM + "Coast_Flooded_Palace_Colonnade", (x, y, -5.0), (0, 0, r))
    S.place(LM + "Coast_Flooded_Palace_Gate", (-436, 236, -5.0), (0, 0, 10))
    S.place(LM + "Coast_Flooded_Palace_Throne_Hall", (-436, 292, -5.0), (0, 0, 10))
    # Ogre Island far out in the Ash Sea (west-north-west)
    oi = (-1700, 1500)
    K.terrain_mesh((500, 400), 60, lambda x, y: 40 * max(0, 1 - ((x - oi[0]) / 230) ** 2 - ((y - oi[1]) / 180) ** 2)
                   + 6 * K.fbm(x, y, 0.02, 3, 3.0) - 6, K.ground_mat("rock_dark", name="IslandRock"), loc=(*oi, 0))
    S.place(LM + "Coast_Ogre_Island_Fortress_Gate", (oi[0], oi[1] - 60, 26), (0, 0, 140), 1.6)

    # ---------------------------------------------------------------- Old Babel on the NE horizon
    for k, (daz, d, nm, r, s, sink, tl) in enumerate([
            (-12, 3100, "Sky_Skyline_Leaning", 200, 1.2, 40, (0, 0)), (-7, 3400, "Sky_Skyline_Tired_Giants", 80, 1.1, 30, (0, 0)),
            (-3, 3000, "Sky_Skyline_Flooded", 30, 1.2, 75, (0, 0)), (2, 3300, "Sky_Skyline_Snapped", 120, 1.15, 30, (0, 0)),
            (5, 3600, "Sky_Skyline_Glass", 0, 1.0, 40, (9, -4)), (9, 3200, "Sky_Skyline_Residential", 45, 1.1, 30, (-6, 5)),
            (-9, 3700, "Sky_Skyline_Deco", 10, 1.0, 50, (5, 7)), (12, 3500, "Sky_Skyline_Skeleton", 70, 1.1, 30, (-8, -3)),
            (0, 3900, "Sky_Skyline_Spire", 0, 1.0, 60, (7, 0))]):
        p = K.az_point(cam, BABEL_AZ + daz, d, -sink)
        S.place(SK + nm, p, (tl[0], tl[1], r), s)
    rb = random.Random(9)
    for k in range(18):
        p = K.az_point(cam, BABEL_AZ + rb.uniform(-16, 16), rb.uniform(3300, 4300), 0)
        w, hgt = rb.uniform(30, 60), rb.uniform(90, 260)
        S.box((w, w * rb.uniform(0.7, 1.3), hgt), (p[0], p[1], hgt / 2 - 20), "2a2d33", 0.9, None, "BabelBlock",
              (rb.uniform(-9, 9), rb.uniform(-9, 9), rb.uniform(0, 90)))


def ash(cam, look, seed, count=2500):
    return K.streaks(cam, look, count=count, near=18, far=160, fov=90, length=(0.03, 0.08), hexcol="b8b4ad", strength=0.4,
              alpha=0.7, seed=seed, flake=True, name="AshFlakes")


def detail_A(c, look):
    S.place_on_ground(MON + "Kelp_Horror", 120, -330, 150, 1.0, 3.0)
    S.place_on_ground(MON + "Ash_Crab", 190, -360, 200, 1.0, 1.0)
    for (x, y, r) in [(60, -250, 180), (75, -262, 170)]:
        S.place_on_ground(MON + "Tide_Wraith", x, y, r, 1.0, 1.5)
    # a lit window: someone still keeps a lamp in a roof attic; a lantern on the pier end
    S.place(DC + "Drowned_Coast_Flooded_House_A", (225, -300, -6.0), (0, 0, GRID_ROT - 90))
    S.lamp((225, -300, 9.0), "ffb347", 5000, 1.5)
    lx, ly = LIGHTHOUSE
    S.glow_orb((lx + 30, ly + 62 + 118, 10.1 - 1.2 + 6), 0.45, "ffb347", 25, 2500)


def detail_B(c, look):
    rnd = random.Random(12)
    # close street dressing in the shallows
    for (gx, gy, r, nm, sc, sink) in [(0, 30, 165, "Drowned_Coast_Half_Sunk_Car", 1.0, 0.3), (-8, 120, 10, "Drowned_Coast_Half_Sunk_Car", 1.0, 0.4),
                                      (9, 75, 200, "Drowned_Coast_Channel_Buoy", 1.0, 0.0),
                                      (-14, 52, 0, "Drowned_Coast_Picket_Fence_Broken", 1.0, 0.0),
                                      (14, 18, 90, "Drowned_Coast_Picket_Fence_Section", 1.0, 0.0)]:
        x, y = K.rot2(gx, gy, GRID_ROT)
        x, y = c[0] + x, c[1] + y
        z = -2.6 if "Buoy" in nm else S.ground_z(x, y) - sink
        S.place(DC + nm, (x, y, z), (rnd.uniform(-4, 4), rnd.uniform(-4, 4), GRID_ROT + r), sc)
    x, y = K.rot2(4, 34, GRID_ROT)
    S.place(MON + "Ash_Crab", (c[0] + x, c[1] + y, S.ground_z(c[0] + x, c[1] + y) - 0.6), (0, 0, GRID_ROT + 200))
    x, y = K.rot2(-10, 95, GRID_ROT)
    S.place(MON + "Diver_Hollowed", (c[0] + x, c[1] + y, S.ground_z(c[0] + x, c[1] + y) - 0.5), (0, 0, GRID_ROT + 170))
    x, y = K.rot2(12, 160, GRID_ROT)
    S.place(MON + "Kelp_Horror", (c[0] + x, c[1] + y, S.ground_z(c[0] + x, c[1] + y) - 1.5), (0, 0, GRID_ROT + 190))
    # one warm window down the street
    x, y = K.rot2(-30, 140, GRID_ROT)
    S.lamp((c[0] + x, c[1] + y, 6.5), "ffb347", 5000, 1.0)


def detail_C(c, look):
    lx, ly = LIGHTHOUSE
    rnd = random.Random(21)
    S.place_on_ground(MON + "Lighthouse_Echo", lx + 6, ly - 13, 160, 1.0)
    S.place_on_ground(MON + "Tide_Wraith", lx + 38, ly - 34, 120, 1.0, 1.0)
    S.place_on_ground(DC + "Drowned_Coast_Beached_Rowboat", lx + 52, ly - 52, 30, 1.0, 0.4)
    S.place_on_ground(DC + "Drowned_Coast_Rowboat_Oar", lx + 47, ly - 47, 70, 1.0, 0.0)
    S.place("Missions/Historical/Tesla/White_Pigeon", (lx + 6, ly - 6, S.ground_z(lx, ly) - 1 + 60 + 1.2), (0, 0, 40), 1.4)
    # rocks: scatter rough outcrops along the headland (dark weathered stone)
    # lightning far out over the sea (thunderstorms on the Coast)


DETAIL = {"A": detail_A, "B": detail_B, "C": detail_C}
EXPO = {"A": 1.7, "B": 1.8, "C": 1.7}

# one scene build, three cameras (the lead's fast pipeline)
views = {}
for shot in SHOTS:
    c, look, lens = CAM[shot]
    c = (c[0], c[1], max(height(c[0], c[1]), -1.2) + 6.0 if c[2] is None else c[2])
    views[shot] = (c, look, lens)
V = K.Views(list(views.values()))
c0 = views[SHOTS[0]][0]
K.new_scene()
build_world(V, c0)
local = {}
for shot in SHOTS:
    c, look, lens = views[shot]
    DETAIL[shot](c, look)
    local[shot] = [ash(c, look, 4 + ord(shot), 3000)]
before = K.rig_begin()
K.glow_card(c0, WOUND_AZ, dist=6000, width=8000, height=1500, z=-50, strength=2.2)
K.skyfall_isles(c0, WOUND_AZ, dist=6000, spread=9, count=8, el=(2.5, 6.0), scale=(3.5, 8), seed=6)
K.atmosphere(c0, WOUND_AZ, fog=0.00045, fog_hex="8e949b", fog_end=6000, glow=1.6, moon_el=30, moon_energy=3.0,
             moon_glow=3.0, wound_light=0.22, fill=0.2, shadow_dist=1500)
rig = K.rig_end(before)
K.mist((0, 300), (6000, 6000), -5, 45, density=0.006, hexcol="9ba2aa", falloff=1.6)
print(f"[LOCKIT] {len(bpy.data.objects)} objects, build {time.time() - T0:.0f}s")
for shot in SHOTS:
    c, look, lens = views[shot]
    rig.location = (c[0] - c0[0], c[1] - c0[1], c[2] - c0[2])
    K.shot_only(local, shot)
    S.camera(c, look, lens=lens)
    K.render(f"{OUTD}/{NAME}_{shot}.png", shot, exposure=EXPO[shot])
print("TOTAL", round(time.time() - T0, 1))
