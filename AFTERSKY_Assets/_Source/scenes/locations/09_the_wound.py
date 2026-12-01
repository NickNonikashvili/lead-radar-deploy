"""09 The Wound - the crater where the first star fell.
Run: xvfb-run -a blender -b --factory-startup --python 09_the_wound.py -- A B C [quick]
Local coordinates: crater centre = map (0, 7500) placed at the origin; x east, y north (same axes as the world map).
"""
import sys, math, os, time, random
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source/scenes/locations")
from scenes import scene_kit as S
import endgame_kit as E
from mathutils import Vector, noise

t0 = time.time()
FOLDER = "09_The_Wound"
SHOTS = [a for a in sys.argv[sys.argv.index("--") + 1:] if a in "ABC"] if "--" in sys.argv else ["A", "B", "C"]
QUICK = E.quick()

W = "Environment/The_Wound/"
SK = "Environment/Skyfall_Isles/"
M = "Monsters/The_Wound/"
OB = "Environment/Old_Babel/"
SC = "Environment/Skyscrapers/"
GOLD, STAR, EMBER, SILVER = "fff1c1", "fff8e0", "ff5a1f", "9cc7ff"

R, D = 560.0, 175.0          # rim crest radius, depth of the bowl floor below the plain
CAM_A = (-150.0, -R - 10.0)


def h(x, y):
    r = math.hypot(x, y)
    th = math.atan2(y, x)
    rr = r / R
    base = 28 * math.exp(-max(r - R, 0) / 320) - D * max(0.0, 1 - rr ** 3.2)
    rim = 46 * math.exp(-((r - R) / 70) ** 2)
    mound = 26 * math.exp(-(r / 95) ** 2) - 16 * math.exp(-(r / 34) ** 2)
    # slumped terraces on the inner wall and radial gullies
    wall = E.smoothstep(0.45, 0.97, rr) * (1 - E.smoothstep(1.0, 1.1, rr))
    terr = wall * 7 * math.sin(r * 0.06 + 3 * noise.noise(Vector((x * 0.004, y * 0.004, 2.0))))
    gully = wall * 9 * noise.noise(Vector((math.cos(th) * 9, math.sin(th) * 9, r * 0.004)))
    big = 14 * noise.noise(Vector((x * 0.0028, y * 0.0028, 0.7)))
    mid = 4.5 * noise.noise(Vector((x * 0.012, y * 0.012, 1.3)))
    fine = 1.4 * noise.noise(Vector((x * 0.05, y * 0.05, 4.1)))
    return base + rim + mound + terr + gully + big + mid + fine


S.new_scene()
# far terrain (horizon) first, fine crater terrain last (ground_z follows the last one)
S.terrain(size=(9000, 9000), res=180, height=lambda x, y: h(x, y) - 2.5, ground="rock_dark", name="FarGround")
ter = S.terrain(size=(1700, 1700), res=420, height=h, ground="crater", glow=GOLD, name="CraterGround")
E.crater_glow_boost(ter, (0, 0), r0=20, r1=260, inner=7.0, outer=0.0)
E.add_crack_layer(ter, scale=0.0045, width=0.011, strength=5.0, hexcol=GOLD, r1=400)

# ---------------- glow levels before first placement
for rel, g in [(W + "Wound_Crater_Rim_Segment_A", 5), (W + "Wound_Crater_Rim_Segment_B", 5),
               (W + "Wound_Glowing_Fissure_Straight", 9), (W + "Wound_Glowing_Fissure_Branch", 9),
               (W + "Wound_Star_Fused_Rubble", 8), (W + "Wound_Crater_Debris", 10),
               (M + "The_Crater_Heart", 30), (M + "Starburnt_Hollowed", 16), (M + "Crater_Wyrm", 14),
               (M + "Unwritten_Knight", 10), (M + "Ink_Behemoth", 12), (M + "Myth_Engine_Drone", 14),
               (SK + "Skyfall_Floating_Isle_Large", 6), (SK + "Skyfall_Floating_Isle_Medium", 6),
               (SK + "Skyfall_Floating_Isle_Small", 6), (SK + "Skyfall_Floating_Road_Chunk", 6),
               (SK + "Skyfall_Updraft_Column_Emitter", 12)]:
    E.preload(rel, g)
E.darken(OB + "Babel_Highway_Deck_Broken", 0.45)
for _r in ("Large", "Medium", "Small"):
    E.darken(SK + f"Skyfall_Floating_Isle_{_r}", 0.5)
E.darken(SK + "Skyfall_Floating_Road_Chunk", 0.5)
E.darken(OB + "Babel_Highway_Pier", 0.45)
E.darken(SC + "Sky_Skel_Mid_Collapsed", 0.5)
E.darken(SC + "Sky_Skel_Top_Broken", 0.5)

rnd = random.Random(9)

# ---------------- the rim: a ring of glassy rim ridges with glowing veins (inner face -X -> rotate so -X faces centre)
for i in range(64):
    th = 360 * i / 64 + rnd.uniform(-2, 2)
    rr = R - 28 + rnd.uniform(-10, 8)
    x, y = rr * math.cos(math.radians(th)), rr * math.sin(math.radians(th))
    sc = rnd.uniform(2.0, 3.2)
    if "A" in SHOTS and math.hypot(x - CAM_A[0], y - CAM_A[1]) < 150:
        continue
    rel = W + ("Wound_Crater_Rim_Segment_B" if i % 3 == 0 else "Wound_Crater_Rim_Segment_A")
    S.place(rel, (x, y, S.ground_z(x, y) - 3), (rnd.uniform(-4, 4), rnd.uniform(-6, 2), th + rnd.uniform(-8, 8)), sc)
# second, inner broken ring (slumped blocks) on the upper wall
for i in range(48):
    th = 360 * i / 48 + rnd.uniform(-3, 3)
    rr = R - 95 + rnd.uniform(-25, 15)
    x, y = rr * math.cos(math.radians(th)), rr * math.sin(math.radians(th))
    rel = W + ("Wound_Crater_Rim_Segment_A" if i % 2 else "Wound_Crater_Rim_Segment_B")
    S.place(rel, (x, y, S.ground_z(x, y) - 4), (rnd.uniform(-8, 8), rnd.uniform(-14, 0), th + rnd.uniform(-20, 20)),
            rnd.uniform(1.2, 2.0))

# ---------------- radial fissures converging on the heart
for k in range(11):
    th = 360 * k / 11 + rnd.uniform(-14, 14)
    r_end = rnd.uniform(200, 420)
    p0 = (48 * math.cos(math.radians(th)), 48 * math.sin(math.radians(th)))
    p1 = (r_end * math.cos(math.radians(th + rnd.uniform(-6, 6))), r_end * math.sin(math.radians(th + rnd.uniform(-6, 6))))
    rel = W + "Wound_Glowing_Fissure_Straight"
    E.lay_along(rel, p0, p1, 25.4, scale=rnd.uniform(1.5, 2.1), jitter=22, seed=k, sink=0.6)
    # a branch half-way
    tb = th + rnd.choice([-1, 1]) * rnd.uniform(18, 30)
    rb = r_end * 0.5
    pb0 = (rb * math.cos(math.radians(th)), rb * math.sin(math.radians(th)))
    pb1 = (rb * 1.5 * math.cos(math.radians(tb)), rb * 1.5 * math.sin(math.radians(tb)))
    E.lay_along(W + "Wound_Glowing_Fissure_Branch", pb0, pb1, 23.0, scale=1.8, jitter=10, seed=k + 50, sink=0.5)

# ---------------- star-fused rubble and scorched old-world debris
S.scatter([W + "Wound_Star_Fused_Rubble"], (-480, 480, -480, 480), 70, seed=4, min_dist=30, scale=(1.0, 2.4), sink=0.8,
          tilt=6, keep=lambda x, y: 70 < math.hypot(x, y) < 470)
S.scatter([W + "Wound_Crater_Debris"], (-520, 520, -520, 520), 55, seed=5, min_dist=34, scale=(1.0, 1.8), sink=0.3,
          tilt=4, keep=lambda x, y: 90 < math.hypot(x, y) < 540)
# ring of fused rubble around the heart (the arena)
for i, (x, y) in enumerate(E.ring(0, 0, 44, 11, 7)):
    S.place_on_ground(W + "Wound_Star_Fused_Rubble", x, y, rot_z=i * 37, scale=1.6 + 0.3 * (i % 3), sink=1.0, tilt=(4, -6))
# the old world's bones: steel skeletons and a highway that snaps off at the rim (south)
for (x, y, rz, rel, sc) in [(-150, -330, 30, SC + "Sky_Skel_Mid_Collapsed", 1.0), (210, -300, -60, SC + "Sky_Skel_Top_Broken", 1.0),
                            (-330, 120, 80, SC + "Sky_Skel_Mid_Collapsed", 1.1), (300, 260, 10, SC + "Sky_Skel_Top_Broken", 1.2),
                            (40, 380, 45, SC + "Sky_Skel_Mid_Collapsed", 1.0)]:
    S.place(rel, (x, y, S.ground_z(x, y) - 6), (rnd.uniform(-12, 12), rnd.uniform(-18, 18), rz), sc)

# ---------------- The Crater Heart (region boss) at the centre
hz = S.ground_z(0, 0)
S.place(M + "The_Crater_Heart", (0, 0, hz - 2), (0, 0, 200), 1.6)
CLOSE = SHOTS[0] in "BC"
E.lamp((0, 0, hz + 22), STAR, 2.5e6 if not CLOSE else 1.2e6, 8, "HeartLight", vol=0.5 if not CLOSE else 0.12, shadow=True)
E.lamp((0, 0, hz + 6), GOLD, 6e5 if not CLOSE else 2e5, 4, "HeartLow", vol=0.3 if not CLOSE else 0.05)
up = E.area_light((0, 0, hz + 40), (0, 0, hz + 800), size=300, energy=5e6, hexcol="ffd28a", name="WoundUpGlow")
up.data.volume_factor = 0.04 if not CLOSE else 0.0
# haze column of starlight above the heart
E.glow_volume((0, 0, hz - 10), (280, 280, 1000), GOLD, density=0.0015, emission=0.014 if not CLOSE else 0.006, fall=2.4 if not CLOSE else 3.5, name="HeartColumn",
              noise_scale=0.006)
if not CLOSE:
    E.glow_volume((0, 0, hz - 10), (1000, 1000, 200), GOLD, density=0.0005, emission=0.0025, fall=1.2, name="CraterHaze")
# lights along the fissures (emissive meshes don't light the scene in EEVEE)
for k in range(10):
    th = 36 * k + 11
    for rr in (120, 230, 340):
        x, y = rr * math.cos(math.radians(th)), rr * math.sin(math.radians(th))
        E.lamp((x, y, S.ground_z(x, y) + 6), GOLD, 9e4 * (1.4 - rr / 400), 6, "Fissure", vol=0.3 if not CLOSE else 0.03)

# ---------------- the Skyfall Isles floating above
ZK = 0.72  # isle height compression for the crater shots
isles = [SK + "Skyfall_Floating_Isle_Large", SK + "Skyfall_Floating_Isle_Medium", SK + "Skyfall_Floating_Isle_Small",
         SK + "Skyfall_Floating_Road_Chunk"]
ISLES = [  # x, y, z, scale, which
    (-60, 80, 260, 6.5, 0), (140, -10, 360, 5.0, 3), (-230, 210, 430, 7.5, 0), (260, 230, 520, 6.0, 1),
    (40, 300, 640, 8.0, 0), (-120, -80, 170, 3.2, 1), (110, 120, 210, 2.6, 2), (-300, -20, 300, 3.8, 3),
    (320, 40, 290, 3.0, 2), (-20, -160, 320, 2.4, 2), (190, 360, 380, 3.4, 1), (-380, 330, 600, 5.0, 1),
    (420, 420, 700, 6.0, 0), (-180, 420, 760, 7.0, 3), (80, -120, 470, 2.2, 2), (-90, 160, 540, 2.8, 2),
    (380, -180, 450, 2.6, 1), (-420, 90, 470, 3.0, 2), (0, 40, 880, 9.0, 0), (230, -80, 650, 3.0, 2),
]
ISLES = [(x, y, z, min(sc * 0.62, 4.2), wi) for (x, y, z, sc, wi) in ISLES]
ISLES += [(-200, 60, 380, 1.8, 1), (60, 200, 300, 1.6, 2), (300, 150, 430, 2.2, 3), (-150, 300, 340, 2.0, 2),
          (150, -200, 250, 1.6, 1), (-330, 200, 220, 2.0, 2), (230, 320, 260, 1.8, 2), (-40, 220, 470, 2.4, 1),
          (360, -60, 560, 2.0, 1), (-260, -150, 520, 2.2, 2), (120, 40, 760, 3.0, 1), (-60, -40, 640, 2.6, 3)]
for i, (x, y, z, sc, wi) in enumerate(ISLES):
    S.place(isles[wi], (x, y, hz + ZK * z), (rnd.uniform(-6, 6), rnd.uniform(-6, 6), rnd.uniform(0, 360)), sc)
# chains between some isles
for a, b in [(0, 1), (0, 5), (1, 8), (2, 7), (3, 10), (0, 4)]:
    xa, ya, za, sa, _ = ISLES[a]
    xb, yb, zb, sb, _ = ISLES[b]
    E.chain_between((xa, ya, hz + ZK * za - 4 * sa), (xb, yb, hz + ZK * zb - 4 * sb), scale=2.2, sag=0.05)
# updraft columns from the crater floor up to the lowest isles
for (x, y, top) in [(-120, -60, 170), (95, 110, 210), (-260, 40, 300)]:
    gz = S.ground_z(x, y)
    S.place(SK + "Skyfall_Updraft_Column_Emitter", (x, y, gz - 0.5), (0, 0, rnd.uniform(0, 360)), 2.0)
    E.beam((x, y, gz), 14, hz + ZK * top - gz, SILVER, strength=3.0, alpha=0.55, power=1.6, r_top=20, name="Updraft")
    E.lamp((x, y, gz + 10), SILVER, 6e4, 6, "UpdraftLamp", vol=0.4)

# ---------------- monsters: they spawn thick
MON = [M + "Starburnt_Hollowed", M + "Starburnt_Hollowed", M + "Crater_Wyrm", M + "Unwritten_Knight", M + "Ink_Behemoth"]
pts = S.scatter(MON, (-500, 500, -500, 500), 80, seed=21, min_dist=16, sink=0.0,
                keep=lambda x, y: 60 < math.hypot(x, y) < 520)
for i in range(26):
    th = rnd.uniform(0, 360); rr = rnd.uniform(80, 480)
    x, y = rr * math.cos(math.radians(th)), rr * math.sin(math.radians(th))
    S.place(M + "Myth_Engine_Drone", (x, y, S.ground_z(x, y) + rnd.uniform(14, 40)), (0, rnd.uniform(-10, 10), rnd.uniform(0, 360)), 1.4)

# ---------------- sky, moon, fog
S.night_sky(zenith="07070b", horizon="2a2620", glow_dir=(0, 1), glow_hex=GOLD, glow_strength=1.1, glow_width=0.45)
S.fog(0.00042 if not CLOSE else 0.00022, "a39a8c", anisotropy=0.55, end=9000)


def figure_pack(cx, cy, face, n, seed, rels=None, spread=8):
    r2 = random.Random(seed)
    rels = rels or [M + "Starburnt_Hollowed"]
    for i in range(n):
        x, y = cx + r2.uniform(-spread, spread), cy + r2.uniform(-spread, spread)
        S.place(r2.choice(rels), (x, y, S.ground_z(x, y) - 0.2), (0, 0, E.face_to((x, y), face) + r2.uniform(-25, 25)), 1.0)


def shot_A():
    # hero: from the south rim crest, looking N down into the glowing bowl to the heart, the isles massing above
    cam = Vector((CAM_A[0], CAM_A[1], 0)); cam.z = S.ground_z(cam.x, cam.y) + 66
    # lower-left: a highway that snaps off at the rim; framing rim ridges left and right
    hx, hy = -232, -R + 18
    S.place(OB + "Babel_Highway_Deck_Broken", (hx, hy, S.ground_z(hx, hy) + 4), (6, -4, 12), 1.0)
    S.place(OB + "Babel_Highway_Deck_Straight", (hx - 8, hy - 38, S.ground_z(hx - 8, hy - 38) + 2), (2, -3, 12), 1.0)
    S.place(OB + "Babel_Highway_Pier", (hx - 5, hy - 20, S.ground_z(hx - 5, hy - 20) - 8), (0, 3, 12), 0.9)
    for (x, y, rz, sc, rel) in [(-262, -R - 40, 55, 2.4, "B"), (-40, -R - 30, 120, 2.2, "A"), (-12, -R + 10, 110, 1.6, "B")]:
        S.place(W + f"Wound_Crater_Rim_Segment_{rel}", (x, y, S.ground_z(x, y) - 2), (0, 0, rz), sc)
    for (x, y, sc) in [(-206, -R + 4, 1.3), (-96, -R + 22, 1.0), (-60, -R + 2, 1.6), (-190, -R + 40, 1.1)]:
        S.place_on_ground(W + "Wound_Star_Fused_Rubble", x, y, rot_z=x * 3, scale=sc, sink=0.6, tilt=(5, -4))
    # a hunting pack climbing out over the rim, below the camera
    figure_pack(-150, -R + 50, (CAM_A[0], CAM_A[1]), 5, 3, [M + "Starburnt_Hollowed", M + "Starburnt_Hollowed", M + "Unwritten_Knight"], 12)
    figure_pack(-212, -R + 62, (CAM_A[0], CAM_A[1]), 3, 4, [M + "Starburnt_Hollowed", M + "Crater_Wyrm"], 10)
    S.place(M + "Ink_Behemoth", (-112, -R + 78, S.ground_z(-112, -R + 78)), (0, 0, 190), 1.0)
    for (x, y, z) in [(-140, -R + 40, 26), (-112, -R + 70, 40), (-186, -R + 80, 34)]:
        S.place(M + "Myth_Engine_Drone", (x, y, S.ground_z(x, y) + z), (0, 0, 160), 1.4)
    S.broken_moon(cam_loc=tuple(cam), az=112.5, el=30, distance=5000, scale=23, light_energy=1.0)
    # dark framing ridges in front of the camera, left and right
    for (x, y, rz, sc, rel) in [(-232, -R + 44, 70, 1.6, "B"), (-60, -R + 52, 115, 1.4, "A"), (-262, -R + 90, 80, 1.2, "A")]:
        S.place(W + f"Wound_Crater_Rim_Segment_{rel}", (x, y, S.ground_z(x, y) - 2), (0, -8, rz), sc)
    S.camera(tuple(cam), (-20, 40, cam.z - 0.11 * 610), lens=19)
    return 0.95


def shot_B():
    # player's eye, 6 studs up on the crater floor, SSW of the heart, following a fissure toward it
    px, py = -70, -235
    cam = Vector((px, py, S.ground_z(px, py) + 6.0))
    # the player (a Stray, stand-in figure) in front-left of the camera
    S.place("NPCs/Lamplighter_Female", (px + 2.8, py + 9, S.ground_z(px + 2.8, py + 9)), (0, 0, E.face_to((px, py), (0, 0)) + 6), 1.0)
    # pack ahead
    figure_pack(-40, -150, (px, py), 5, 11, [M + "Starburnt_Hollowed", M + "Starburnt_Hollowed", M + "Unwritten_Knight"], 10)
    S.place(M + "Ink_Behemoth", (-12, -120, S.ground_z(-12, -120)), (0, 0, E.face_to((-12, -120), (px, py))), 1.0)
    S.place(M + "Crater_Wyrm", (-62, -192, S.ground_z(-62, -192)), (0, 0, E.face_to((-62, -192), (px, py)) + 30), 1.0)
    S.place(M + "Crater_Wyrm", (-92, -178, S.ground_z(-92, -178)), (0, 0, E.face_to((-92, -178), (px, py)) - 20), 1.0)
    S.place(M + "Myth_Engine_Drone", (-48, -200, S.ground_z(-48, -200) + 12), (0, 0, E.face_to((-48, -200), (px, py))), 1.4)
    S.place(M + "Myth_Engine_Drone", (-80, -170, S.ground_z(-80, -170) + 18), (0, 0, E.face_to((-80, -170), (px, py))), 1.4)
    # the fissure we walk along
    E.lay_along(W + "Wound_Glowing_Fissure_Straight", (px + 4, py - 30), (-6, -40), 25.4, scale=1.4, jitter=8, seed=77, sink=0.4)
    for (x, y, sc) in [(px - 14, py + 18, 1.2), (px + 16, py + 30, 1.0), (px - 26, py + 46, 1.5)]:
        S.place_on_ground(W + "Wound_Star_Fused_Rubble", x, y, rot_z=x * 7, scale=sc, sink=0.5)
    E.lamp((px + 4, py + 14, S.ground_z(px, py) + 3), GOLD, 6000, 2, "FissureNear", vol=0.2)
    S.broken_moon(cam_loc=tuple(cam), az=112.5, el=30, distance=5000, scale=23, light_energy=1.0)
    S.camera(tuple(cam), (-14, -10, cam.z + 22), lens=22)
    return 0.8


def shot_C():
    # landmark: The Crater Heart, low and close, the fused-rubble arena ring, the starlight column and isles above
    cam = Vector((38, -78, 0)); cam.z = S.ground_z(cam.x, cam.y) + 9
    figure_pack(18, -34, (30, -60), 3, 31, [M + "Starburnt_Hollowed"], 6)
    S.place("NPCs/Lamplighter_Male", (30, -60, S.ground_z(30, -60)), (0, 0, E.face_to((30, -60), (0, 0)) ), 1.0)
    S.place(M + "Unwritten_Knight", (-20, -40, S.ground_z(-20, -40)), (0, 0, E.face_to((-20, -40), (30, -60))), 1.0)
    S.broken_moon(cam_loc=tuple(cam), az=112.5, el=30, distance=5000, scale=23, light_energy=1.0)
    S.camera(tuple(cam), (-6, 10, hz + 26), lens=24)
    return 0.8


FN = {"A": shot_A, "B": shot_B, "C": shot_C}
for sh in SHOTS:
    # remove previous camera/moon light between shots in one run is messy: run one shot per process when iterating
    exp = FN[sh]()
    print("BUILD", sh, round(time.time() - t0, 1), flush=True)
    path = E.out_path(FOLDER, sh)
    if QUICK:
        path = f"/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/locart9/q_{FOLDER}_{sh}.png"
        S.render(path, res=(960, 540), samples=12, exposure=exp, bloom=0.1, vol_tile='16', vol_samples=24)
    else:
        S.render(path, samples=24, exposure=exp, bloom=0.1)
    print("SHOT", sh, round(time.time() - t0, 1))
print("TOTAL", round(time.time() - t0, 1))
