"""08 The Frostbound Reach: frozen mountains, the crashed sky-ship, the narrow pass full of frozen helmets, and the
abandoned observatory on the highest peak. Aurora (allowed at night here).

Run: xvfb-run -a blender -b --factory-startup --python 08_the_frostbound_reach.py -- [A] [B] [C]
Local frame: x east, y north. From the Reach (-4500, 6500) the Wound lies ENE (az ~77) behind the highest peak's
shoulder, and the moon ESE: the hero shot faces east, with both on the eastern horizon.
"""
import sys, math, random, time
import bpy
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source/scenes/locations")
from scenes import scene_kit as S
import lockit_0508 as K
from mathutils import Vector, noise

T0 = time.time()
SHOTS = K.args()
NAME = "08_The_Frostbound_Reach"
OUTD = f"{K.OUT}/{NAME}"
FR = "Environment/Frostbound_Reach/"
LM = "Environment/Landmarks/"
SK = "Environment/Skyscrapers/"
MON = "Monsters/Frostbound_Reach/"
WOUND_AZ = K.bearing("frostbound", "wound")     # ~77

PEAK = (2150.0, 40.0)            # the highest peak (observatory on top)
PASS_Y = -110.0                  # the narrow pass runs east-west at this y, between two ridges
PASS_X = (520.0, 1300.0)
SHIP = (180.0, 40.0)             # crash site on the glacier shelf
CAM = {
    "A": ((-70.0, -120.0, None), (1400.0, 80.0, None), 20.0),
    "B": ((640.0, PASS_Y + 2, None), (1500.0, PASS_Y + 60, None), 20.0),
    "C": ((None, None, None), (None, None, None), 22.0),
}


def rfbm(x, y, sc, octaves=5, seed=0.0):
    """Ridged fbm in ~[0, 1]."""
    tot, amp, norm, f = 0.0, 1.0, 0.0, sc
    for i in range(octaves):
        n = 1.0 - abs(noise.noise(Vector((x * f, y * f, seed + i * 7.3))))
        tot += amp * n * n
        norm += amp
        amp *= 0.5
        f *= 2.03
    return tot / norm


def g(x, y, cx, cy, s):
    return math.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * s * s))


def seg(x, y, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0, min(1, ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(x - a[0] - t * dx, y - a[1] - t * dy)


def height(x, y):
    h = 40 + 30 * K.fbm(x, y, 0.002, 3, 1.0)
    # the highest peak and its massif
    h += 760 * g(x, y, PEAK[0], PEAK[1], 330) ** 0.8 + 260 * g(x, y, PEAK[0] + 200, PEAK[1] + 500, 420)
    # ridges either side of the narrow pass
    for (a, b, hh, w) in [((420, PASS_Y + 140), (1500, PASS_Y + 230), 330, 120),
                          ((420, PASS_Y - 140), (1500, PASS_Y - 220), 300, 115),
                          ((1500, PASS_Y + 230), (2000, PASS_Y + 300), 380, 160),
                          ((1500, PASS_Y - 220), (1950, PASS_Y - 330), 360, 160)]:
        d = seg(x, y, a, b)
        h += hh * math.exp(-(d / w) ** 2)
    # the pass floor: a narrow notch
    if PASS_X[0] - 200 < x < PASS_X[1] + 300:
        dp = abs(y - PASS_Y - 8 * math.sin(x / 60))
        h -= 260 * math.exp(-(dp / 34) ** 2) * K.smooth(PASS_X[0] - 200, PASS_X[0] + 60, x) * \
            (1 - K.smooth(PASS_X[1], PASS_X[1] + 300, x))
    # camera shoulder (west) and the glacier shelf where the ship came down
    h += 150 * g(x, y, -520, -170, 260)
    h += -25 * g(x, y, SHIP[0], SHIP[1], 160)
    # northern and southern ranges framing the valley
    h += 520 * K.smooth(500, 1200, abs(y - 0)) * K.smooth(-600, 600, x)
    # ridged rock detail everywhere, stronger on steep high ground
    h += 230 * (rfbm(x, y, 0.0022, 5, 3.0) - 0.45) * (0.25 + 0.75 * K.smooth(80, 400, h))
    return max(h, 20)


def far_height(x, y):
    if abs(x - 900) < 2280 and abs(y) < 2280:
        return -300.0                                   # hidden under the detailed terrain
    d = math.hypot(x - 900, y)
    m = 900 * (rfbm(x, y, 0.00045, 5, 11.0) - 0.25) * K.smooth(2200, 3800, d) + 120
    return max(height(x, y), m)


def build_world(V, cam):
    S.terrain(size=(4600, 4600), res=440, height=height, ground="snow", loc=(900, 0, 0))
    K.terrain_mesh((16000, 16000), 260, far_height, K.ground_mat("snow", name="FarSnow"), loc=(0, 0, 0))

    vis = V.vis

    rnd = random.Random(4)
    # ---------------------------------------------------------------- the observatory on the highest peak
    ox, oy = PEAK
    oz = height(ox, oy) - 0.6
    S.place(FR + "Frostbound_Observatory_Base", (ox, oy, oz), (0, 0, 20))
    S.place(FR + "Frostbound_Observatory_Dome", (ox, oy, oz + 12), (0, 0, 20))
    tx, ty = K.rot2(0, 3, 20)
    S.place(FR + "Frostbound_Observatory_Telescope", (ox + tx, oy + ty, oz + 0.6), (0, 0, 20))
    cx, cy = K.rot2(-4, -5, 20)
    S.place(FR + "Frostbound_Observatory_Dusty_Chair", (ox + cx, oy + cy, oz + 0.6), (0, 0, 150))
    S.place(FR + "Frostbound_Observatory_Thermos", (ox + cx + 0.8, oy + cy - 0.6, oz + 0.6), (0, 0, 0))
    for k in range(10):
        a = rnd.uniform(0, 360)
        r = rnd.uniform(30, 70)
        if 200 < (a % 360) < 250:
            continue                              # keep the view from the south-west (shot C) clear
        x, y = ox + math.cos(math.radians(a)) * r, oy + math.sin(math.radians(a)) * r
        S.place_on_ground(FR + rnd.choice(["Frostbound_Frozen_Rock_Outcrop", "Frostbound_Ice_Spike_Cluster"]), x, y,
                          rnd.uniform(0, 360), rnd.uniform(0.8, 1.6), 1.5)

    # ---------------------------------------------------------------- the crashed sky-ship on the glacier shelf
    sx, sy = SHIP
    hr = 62.0                                   # hull heading (bow toward +Y rotated)
    def hp(ly, lx=0.0):
        x, y = K.rot2(lx, ly, hr)
        return sx + x, sy + y
    x, y = hp(0)
    S.place(FR + "Frostbound_Sky_Ship_Hull_Midship", (x, y, S.ground_z(x, y) - 5), (6, -14, hr))
    x, y = hp(-17 - 17 - 6, 3)                  # stern torn off, a little apart
    S.place(FR + "Frostbound_Sky_Ship_Hull_Stern", (x, y, S.ground_z(x, y) - 4), (-4, 9, hr + 14))
    x, y = hp(17 + 17 + 26, -10)                # bow ploughed further ahead, nose-down
    S.place(FR + "Frostbound_Sky_Ship_Hull_Bow", (x, y, S.ground_z(x, y) - 6), (-12, 6, hr - 18))
    x, y = hp(-6)
    S.place(FR + "Frostbound_Sky_Ship_Broken_Mast", (x, y, S.ground_z(x, y) - 5 + 12.45), (6, -14, hr))
    for (ly, lx, rr) in [(-4, -11, 90), (6, 11, -90)]:
        x, y = hp(ly, lx)
        S.place(FR + "Frostbound_Sky_Ship_Rigging", (x, y, S.ground_z(x, y) + 6), (0, -14, hr + rr), 1.0)
    for k, (ly, lx, rr) in enumerate([(-80, 30, 20), (-60, -40, 70), (40, 45, 140), (95, 30, 10), (-110, -15, 200)]):
        x, y = hp(ly, lx)
        S.place(FR + "Frostbound_Sky_Ship_Deck_Section", (x, y, S.ground_z(x, y) - 0.6),
                (rnd.uniform(-12, 12), rnd.uniform(-12, 12), hr + rr))
    # the wheel on the stern quarterdeck, Captain Hoarfrost still at it
    x, y = hp(-17 - 17 - 6 + 8, 3)
    zq = S.ground_z(x, y) - 4 + 15
    S.place(FR + "Frostbound_Sky_Ship_Wheel_Helm", (x, y, zq), (-4, 9, hr + 14))
    # crash furrow debris: ice spikes and rocks heaped along the line of the crash
    for k in range(26):
        ly = rnd.uniform(-180, 160)
        x, y = hp(ly, rnd.uniform(-35, 35))
        S.place_on_ground(FR + rnd.choice(["Frostbound_Frozen_Rock_Outcrop", "Frostbound_Ice_Spike_Cluster",
                                           "Frostbound_Frozen_Rock_Outcrop"]), x, y, rnd.uniform(0, 360),
                          rnd.uniform(0.6, 1.5), 1.2)

    # ---------------------------------------------------------------- the narrow pass of frozen helmets
    for k in range(int((PASS_X[1] - PASS_X[0]) / 22)):
        x = PASS_X[0] + k * 22 + 11
        if not vis(x, PASS_Y, 25, 2500):
            continue
        yc = PASS_Y + 8 * math.sin(x / 60)
        for side in (-1, 1):
            # find the wall foot: step outward until the terrain rises ~6 above the floor
            fl = height(x, yc)
            off = 6.0
            while off < 40 and height(x, yc + side * off) < fl + 5:
                off += 1.5
            y = yc + side * (off - 3)
            S.place(FR + "Frostbound_Frozen_Helmet_Wall", (x, y, height(x, y) - 2.5),
                    (0, 0, (0 if side > 0 else 180) + rnd.uniform(-6, 6)), rnd.uniform(1.0, 1.3))
        if k % 2 == 0:
            S.place(FR + "Frostbound_Frozen_Helmet_Cluster", (x + rnd.uniform(-8, 8), yc + rnd.uniform(-4, 4),
                                                              height(x, yc) - 1.2), (0, 0, rnd.uniform(0, 360)), 1.0)

    # ---------------------------------------------------------------- the valley: pines, ruins, ice
    for k in range(260):
        x, y = rnd.uniform(-900, 2200), rnd.uniform(-1200, 1200)
        hz = height(x, y)
        if hz > 230 or not vis(x, y, 10, 2400) or math.hypot(x - sx, y - sy) < 140:
            continue
        if abs(y - PASS_Y) < 50 and PASS_X[0] - 100 < x < PASS_X[1] + 200:
            continue
        d = V.dist(x, y)
        nm = FR + ("Frostbound_Snowy_Pine_Tall" if rnd.random() < 0.6 else "Frostbound_Snowy_Pine_Small")
        K.P(nm, (x, y, hz - 1), (0, 0, rnd.uniform(0, 360)), rnd.uniform(0.9, 1.6), dec=1.0 if d < 500 else 0.4)
    for k in range(70):
        x, y = rnd.uniform(-700, 2000), rnd.uniform(-900, 900)
        if not vis(x, y, 10, 2200):
            continue
        S.place_on_ground(FR + rnd.choice(["Frostbound_Frozen_Rock_Outcrop", "Frostbound_Ice_Spike_Cluster",
                                           "Frostbound_Frozen_Rock_Outcrop"]), x, y, rnd.uniform(0, 360),
                          rnd.uniform(1.0, 3.0), 2.0)
    S.place(SK + "Sky_Skyline_Frozen", (900, 520, height(900, 520) - 40), (4, -6, 25), 1.0)
    S.place(LM + "Reach_Old_Mill", (-60, 380, height(-60, 380) - 1), (0, 0, 200), 1.0)
    S.place(LM + "Reach_Snowbound_Palace_Ruin_Facade", (420, -480, height(420, -480) - 2), (0, 0, 10), 1.0)
    S.place(LM + "Reach_Snowbound_Palace_Cellar_Entrance", (440, -440, height(440, -440) - 1), (0, 0, 10), 1.0)
    S.place("Missions/Historical/Hannibal/Frozen_Elephant_Skeleton", (-180, -60, height(-180, -60) - 2), (0, 0, 120), 1.0)


def aurora_sky(cam, seed=2):
    r = random.Random(seed)
    # curtains folding across the northern and eastern sky
    for k, (az0, az1, d, bz, hh, st) in enumerate([(20, 95, 3600, 900, 1100, 3.2), (35, 120, 4300, 1300, 1300, 2.4),
                                                    (-10, 60, 3900, 1100, 1000, 2.2), (60, 140, 5000, 1700, 1200, 1.6)]):
        pts = []
        for i in range(7):
            t = i / 6
            a = az0 + (az1 - az0) * t
            dd = d * (1 + 0.12 * math.sin(t * 7 + k))
            p = K.az_point(cam, a, dd)
            pts.append((p[0], p[1]))
        K.aurora(pts, bz, hh, seed=seed + k, strength=st, ray_scale=55 + 10 * k, name=f"Aurora{k}")


def detail_A(c, look):
    rnd = random.Random(51)
    sx, sy = SHIP
    S.place_on_ground(MON + "Captain_Hoarfrost", sx - 30, sy - 22, 70, 0.9, 1.0)
    for (x, y, r) in [(-210, -120, 80), (-196, -112, 100), (-230, -95, 60)]:
        S.place_on_ground(MON + "Rimehorn_Ram", x, y, r, 1.0)
    S.place(MON + "Ice_Wraith", (sx + 60, sy + 90, S.ground_z(sx, sy) + 70), (0, 10, 200), 1.2)
    S.place_on_ground(MON + "Aurora_Fox", -260, -150, 60, 1.0)
    # Strays camping in the lee of the wreck: one small fire
    fx, fy = sx - 70, sy - 70
    S.glow_orb((fx, fy, S.ground_z(fx, fy) + 1.2), 1.0, "ff9a3c", 30, 9000)
    S.place_on_ground("Environment/Kindle/Fence_Scrap", fx + 6, fy + 4, 30, 1.0)


def detail_B(c, look):
    rnd = random.Random(61)
    x0 = c[0]
    # the narrowest point: the helmet ice sheet and loose helmets
    for k in range(5):
        x = x0 + 30 + k * 26
        yc = PASS_Y + 8 * math.sin(x / 60)
        S.place("Missions/Historical/Leonidas/Frozen_Broken_Helmets", (x, yc, height(x, yc) - 0.4), (0, 0, rnd.uniform(-8, 8)),
                1.0)
    for k in range(70):
        x = x0 + rnd.uniform(8, 220)
        yc = PASS_Y + 8 * math.sin(x / 60) + rnd.uniform(-10, 10)
        S.place("Missions/Historical/Leonidas/Broken_Helmet", (x, yc, height(x, yc) - 0.1),
                (rnd.uniform(-90, 90), rnd.uniform(-90, 90), rnd.uniform(0, 360)), rnd.uniform(1.0, 1.4))
    for k, (dx, dy, r) in enumerate([(90, 4, 260), (120, -6, 280), (150, 3, 265), (210, -2, 270)]):
        x = x0 + dx
        y = PASS_Y + 8 * math.sin(x / 60) + dy
        S.place(MON + "Frozen_Legionary", (x, y, height(x, y) - 0.2), (0, 0, r + rnd.uniform(-10, 10)), 1.0)
    for k in range(10):
        x = x0 + rnd.uniform(20, 300)
        y = PASS_Y + rnd.choice([-1, 1]) * rnd.uniform(14, 22)
        S.place(FR + "Frostbound_Ice_Spike_Cluster", (x, y, height(x, y) - 1.5), (0, 0, rnd.uniform(0, 360)),
                rnd.uniform(0.8, 1.4))


def detail_C(c, look):
    ox, oy = PEAK
    oz = height(ox, oy)
    S.place_on_ground(MON + "Aurora_Fox", ox - 20, oy - 26, 30, 1.0)
    S.place_on_ground(MON + "Ice_Wraith", ox + 70, oy + 30, 240, 1.0, -40)


DETAIL = {"A": detail_A, "B": detail_B, "C": detail_C}
EXPO = {"A": 1.4, "B": 1.6, "C": 1.4}
LOOK_DZ = {"A": 125.0, "B": 230.0, "C": 14.0}

# one scene build, three cameras (the lead's fast pipeline)
views = {}
for shot in SHOTS:
    c, look, lens = CAM[shot]
    if shot == "C":
        ox, oy = PEAK
        c = (ox - 66.0, oy - 64.0, max(height(ox - 66.0, oy - 64.0) + 6.0, height(ox, oy) + 9.0))
        look = (ox, oy, None)
    c = (c[0], c[1], height(c[0], c[1]) + 6.0 if c[2] is None else c[2])
    if shot == "A":
        c = (c[0], c[1], c[2] + 30)
    look = (look[0], look[1], (height(look[0], look[1]) if shot == "C" else height(c[0], c[1])) + LOOK_DZ[shot])
    views[shot] = (c, look, lens)
V = K.Views(list(views.values()))
c0 = views[SHOTS[0]][0]
K.new_scene()
build_world(V, c0)
local = {}
for shot in SHOTS:
    c, look, lens = views[shot]
    DETAIL[shot](c, look)
    local[shot] = [K.streaks(c, look, count=2500, near=18, far=160, fov=90, length=(0.03, 0.08), hexcol="eef4ff",
                             strength=0.7, alpha=0.7, seed=3 + ord(shot), flake=True, name="Snow",
                             zmax=c[2] - 2)]
before = K.rig_begin()
aurora_sky(c0)
K.glow_card(c0, WOUND_AZ, dist=5000, width=7000, height=1600, z=100, strength=2.6)
K.skyfall_isles(c0, WOUND_AZ, dist=5000, spread=9, count=8, el=(4.0, 9.0), scale=(3.5, 8), seed=8)
K.atmosphere(c0, WOUND_AZ, fog=0.00028, fog_hex="9aa8bc", fog_end=6000, glow=1.8, moon_el=27, moon_scale=12,
             moon_energy=2.8, moon_glow=3.0, wound_light=0.25, fill=0.2, shadow_dist=2000)
rig = K.rig_end(before)
K.mist((900, 0), (6000, 6000), 0, 140, density=0.003, hexcol="a6b3c4", falloff=2.2)
print(f"[LOCKIT] {len(bpy.data.objects)} objects, build {time.time() - T0:.0f}s")
for shot in SHOTS:
    c, look, lens = views[shot]
    rig.location = (c[0] - c0[0], c[1] - c0[1], c[2] - c0[2])
    K.shot_only(local, shot)
    S.camera(c, look, lens=lens)
    K.render(f"{OUTD}/{NAME}_{shot}.png", shot, exposure=EXPO[shot])
print("TOTAL", round(time.time() - T0, 1))
