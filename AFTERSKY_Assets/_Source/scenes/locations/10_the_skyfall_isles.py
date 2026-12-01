"""10 The Skyfall Isles - debris islands floating above the Wound.
Run: xvfb-run -a blender -b --factory-startup --python 10_the_skyfall_isles.py -- A [quick]
Local coordinates: the Wound's centre (map 0, 7500) at the origin, x east, y north. The isles float 300-1300 studs
above the crater floor. Kit isles are used at 1x near the player (props stay true to scale) and up to 7x far away.
"""
import sys, math, os, time, random
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source/scenes/locations")
from scenes import scene_kit as S
import endgame_kit as E
from mathutils import Vector

t0 = time.time()
FOLDER = "10_The_Skyfall_Isles"
SH = E.shot_arg("A")
QUICK = E.quick()
SK = "Environment/Skyfall_Isles/"
W = "Environment/The_Wound/"
MS = "Monsters/Skyfall_Isles/"
LM = "Environment/Landmarks/"
GOLD, STAR, SILVER, DUST = "fff1c1", "fff8e0", "9cc7ff", "c9d8ff"
LARGE, MED, SMALL, ROAD = SK + "Skyfall_Floating_Isle_Large", SK + "Skyfall_Floating_Isle_Medium", \
    SK + "Skyfall_Floating_Isle_Small", SK + "Skyfall_Floating_Road_Chunk"
RAD = {LARGE: 19, MED: 12, SMALL: 6, ROAD: 17}

S.new_scene()
for rel, g in [(LARGE, 7), (MED, 7), (SMALL, 7), (ROAD, 7), (SK + "Skyfall_Updraft_Column_Emitter", 14),
               (SK + "Skyfall_Grapple_Anchor_Point", 16), (W + "Wound_Crater_Rim_Segment_A", 6),
               (W + "Wound_Glowing_Fissure_Straight", 10), (MS + "The_Star_Eater", 14), (MS + "Sky_Ray", 12),
               (MS + "Gravity_Wisp", 22), (MS + "Skyfall_Sentinel", 14), (MS + "Storm_Harpy", 14),
               (MS + "Driftstone_Colossus", 12)]:
    E.preload(rel, g)

for _r in (LARGE, MED, SMALL, ROAD):
    E.darken(_r, 0.5)
# ---------------- the Wound far below (same crater as 09)
ter, hz = E.wound_below(res=260, up_energy=0, column=True)
rnd = random.Random(10)
for i in range(56):
    th = 360 * i / 56 + rnd.uniform(-2, 2)
    rr = 532 + rnd.uniform(-10, 8)
    x, y = rr * math.cos(math.radians(th)), rr * math.sin(math.radians(th))
    S.place(W + "Wound_Crater_Rim_Segment_A", (x, y, S.ground_z(x, y) - 3), (0, 0, th + rnd.uniform(-8, 8)), rnd.uniform(2.4, 3.4))
for k in range(15):
    th = 24 * k + rnd.uniform(-9, 9)
    r_end = rnd.uniform(300, 480)
    p0 = (48 * math.cos(math.radians(th)), 48 * math.sin(math.radians(th)))
    p1 = (r_end * math.cos(math.radians(th + 5)), r_end * math.sin(math.radians(th + 5)))
    E.lay_along(W + "Wound_Glowing_Fissure_Straight", p0, p1, 25.4, scale=3.0, jitter=14, seed=k, sink=0.6)
for k in range(10):
    th = 36 * k + 11
    for rr in (140, 300):
        x, y = rr * math.cos(math.radians(th)), rr * math.sin(math.radians(th))
        E.lamp((x, y, S.ground_z(x, y) + 8), GOLD, 1.2e5, 6, "Fissure", vol=0.2)
# the Wound lights the isles from below
up = E.area_light((0, 0, hz + 30), (0, 0, hz + 1000), size=900, energy=1.4e7, hexcol="ffd28a", name="WoundUpGlow")
up.data.volume_factor = 0.03

# ---------------- isle field
placed = []  # (x, y, z, radius)


def isle(rel, x, y, z, sc, rz=None, tilt=4.0, force=False):
    r = RAD[rel] * sc
    if not force and any((x - a) ** 2 + (y - b) ** 2 + ((z - c) * 1.4) ** 2 < (r + rr + 6) ** 2 for a, b, c, rr in placed):
        return None
    placed.append((x, y, z, r))
    return S.place(rel, (x, y, z), (rnd.uniform(-tilt, tilt), rnd.uniform(-tilt, tilt), rz if rz is not None else rnd.uniform(0, 360)), sc)


def field(n, cx, cy, rxy, z0, z1, s0, s1, seed, kinds=(LARGE, LARGE, MED, MED, SMALL, ROAD)):
    r2 = random.Random(seed)
    got, tries = [], 0
    while len(got) < n and tries < n * 30:
        tries += 1
        a = r2.uniform(0, 2 * math.pi); d = rxy * math.sqrt(r2.uniform(0, 1))
        x, y, z = cx + d * math.cos(a), cy + d * math.sin(a), r2.uniform(z0, z1)
        sc = r2.uniform(s0, s1) * (0.7 + 0.6 * (z - z0) / max(1, z1 - z0))
        ob = isle(r2.choice(kinds), x, y, z, sc)
        if ob:
            got.append((x, y, z, sc))
    return got


TOP = {}
for rel in (LARGE, MED, SMALL, ROAD):
    TOP[rel] = E.top_z(rel, 0, 0) or 0.0
print("ISLE TOPS", {k.split("/")[-1]: round(v, 2) for k, v in TOP.items()})


def hero_isle(rel, x, y, top, sc, rz):
    """Place an isle so that its walking surface (at its local centre) sits at world z=top."""
    z = top - TOP[rel] * sc
    return isle(rel, x, y, z, sc, rz, tilt=0, force=True), z


def updraft(x, y, z_base, height, sc=1.0):
    S.place(SK + "Skyfall_Updraft_Column_Emitter", (x, y, z_base - 0.3), (0, 0, rnd.uniform(0, 360)), sc)
    E.beam((x, y, z_base + 1), 7 * sc, height, SILVER, strength=2.6, alpha=0.5, power=1.5, r_top=10 * sc, name="Updraft")
    E.lamp((x, y, z_base + 6 * sc), SILVER, 2.5e4 * sc * sc, 3, "UpdraftLamp", vol=0.4)


def wisps(n, cx, cy, cz, spread, seed):
    r2 = random.Random(seed)
    for i in range(n):
        S.place(MS + "Gravity_Wisp", (cx + r2.uniform(-spread, spread), cy + r2.uniform(-spread, spread),
                                       cz + r2.uniform(-spread * 0.4, spread * 0.4)), (0, 0, r2.uniform(0, 360)), 1.0)


def rays(n, cx, cy, cz, az, spread, seed, sc=1.0):
    r2 = random.Random(seed)
    rz = E.heading_rot(MS + "Sky_Ray", "Body", "Tail1", az)
    for i in range(n):
        S.place(MS + "Sky_Ray", (cx + r2.uniform(-spread, spread), cy + r2.uniform(-spread, spread), cz + r2.uniform(-spread / 3, spread / 3)),
                (r2.uniform(-15, 15), r2.uniform(-25, 25), rz + r2.uniform(-15, 15)), sc)


# the main archipelago above the crater, an outer ring over the rim, and a high crown
field(34, 0, 60, 520, 260, 1150, 2.2, 5.5, 1)
field(30, 0, 0, 980, 240, 900, 1.4, 3.6, 2)
field(10, 60, 120, 260, 1100, 1500, 3.5, 6.5, 3, kinds=(LARGE, LARGE, MED, ROAD))
# landmark isles: the floating Jade Palace (Havoc) and the Cloud Castle gate (Jack and the Beanstalk)
jp, jz = hero_isle(LARGE, -330, 420, 820, 2.0, 30)
S.place(LM + "Skyfall_Jade_Palace_Terrace", (-330, 420, 820), (0, 0, 30), 1.0)
S.place(LM + "Skyfall_Jade_Palace_Pagoda", (-342, 430, 838), (0, 0, 30), 1.0)
cc, cz = hero_isle(LARGE, 380, 330, 760, 1.8, -20)
S.place(LM + "Skyfall_Cloud_Castle_Gate", (380, 330, 760), (0, 0, 160), 1.0)
# chains between nearby isles
pl = sorted(placed, key=lambda p: p[2])
chained = 0
for i, a in enumerate(pl):
    for b in pl[i + 1:]:
        d = math.dist(a[:3], b[:3])
        if 90 < d < 210 and chained < 26 and rnd.random() < 0.18:
            E.chain_between((a[0], a[1], a[2] - a[3] * 0.25), (b[0], b[1], b[2] - b[3] * 0.25), scale=1.6, sag=0.06)
            chained += 1
# updraft columns from the rim up to the lowest isles, and between tiers
for (x, y) in [(-430, -330), (300, -460), (-560, 120), (520, 160)]:
    gz = S.ground_z(x, y)
    updraft(x, y, gz, 330 - gz, 3.0)
for p in pl[:40:5]:
    updraft(p[0], p[1], p[2] + p[3] * 0.3, 160, 1.2)
wisps(30, 0, 0, 700, 600, 5)

S.night_sky(zenith="06070b", horizon="25262a", glow_dir=(0, 1), glow_hex=GOLD, glow_strength=0.7, glow_width=0.35)
S.fog(0.00038, "9c9a94", anisotropy=0.5, end=12000)


def shot_A():
    # hero: from the southern edge of the archipelago, high up, looking N over layered isles down to the Wound
    cam = Vector((-150, -1120, 640))
    fx, fy = cam.x - 26, cam.y + 30
    isl, iz = hero_isle(LARGE, fx, fy, cam.z - 14, 1.5, 200)
    E.place_on(LARGE, (fx, fy, iz), 200, 1.5, SK + "Skyfall_Grapple_Anchor_Point", 8, 6, rot_z=20)
    E.place_on(LARGE, (fx, fy, iz), 200, 1.5, MS + "Skyfall_Sentinel", -4, -8, rot_z=-20)
    E.place_on(LARGE, (fx, fy, iz), 200, 1.5, "NPCs/Lamplighter_Male", 4, -2, rot_z=150)
    # road chunk lower right, mid isles stepping down toward the crater
    hero_isle(ROAD, cam.x + 90, cam.y + 120, cam.z - 70, 1.2, -25)
    hero_isle(MED, cam.x - 140, cam.y + 210, cam.z - 120, 1.6, 10)
    hero_isle(LARGE, cam.x + 40, cam.y + 340, cam.z - 190, 2.4, 70)
    hero_isle(SMALL, cam.x + 60, cam.y + 60, cam.z - 30, 1.0, 0)
    E.chain_between((fx + 10, fy + 20, cam.z - 22), (cam.x + 90, cam.y + 110, cam.z - 76), scale=1.0, sag=0.05)
    E.chain_between((cam.x + 96, cam.y + 140, cam.z - 78), (cam.x + 40, cam.y + 320, cam.z - 196), scale=1.4, sag=0.05)
    updraft(cam.x - 140, cam.y + 210, cam.z - 120 + 2, 260, 1.4)
    # the Star-Eater crossing the middle distance, rays and harpies around
    se = E.heading_rot(MS + "The_Star_Eater", "Head", "Tail1", 80)
    S.place(MS + "The_Star_Eater", (cam.x + 60, cam.y + 420, cam.z - 40), (0, -12, se), 1.0)
    rays(9, cam.x - 60, cam.y + 300, cam.z - 30, 75, 70, 7)
    rays(6, cam.x + 200, cam.y + 600, cam.z + 40, 100, 90, 8)
    hr = E.heading_rot(MS + "Storm_Harpy", "Head", "LowerTorso", 200) if False else 160
    for (dx, dy, dz) in [(40, 70, 8), (70, 110, 22)]:
        S.place(MS + "Storm_Harpy", (cam.x + dx, cam.y + dy, cam.z + dz), (10, 0, hr), 1.0)
    S.broken_moon(cam_loc=tuple(cam), az=112.5, el=30, distance=5000, scale=23, light_energy=1.0)
    S.camera(tuple(cam), (cam.x + 70, cam.y + 1000, cam.z - math.tan(math.radians(16)) * 1000), lens=18)
    return 1.0


def shot_B():
    # player's eye on a snapped highway isle at the SW edge, looking NE across a grapple gap
    px, py, pz = -700, -640, 360
    hd = 45  # heading (az)
    rz = -hd
    isl, iz = hero_isle(ROAD, px, py, pz, 1.0, rz)
    fwd = Vector((math.sin(math.radians(hd)), math.cos(math.radians(hd)), 0))
    rgt = Vector((fwd.y, -fwd.x, 0))
    road_top = lambda ly: (E.top_z(ROAD, 0, ly) or TOP[ROAD])
    pl_ = Vector((px, py, 0)) + fwd * 4 + rgt * 1.5
    S.place("NPCs/Lamplighter_Female", (pl_.x, pl_.y, iz + road_top(4)), (0, 0, E.face_to((0, 0), (fwd.x, fwd.y))), 1.0)
    cam = Vector((px, py, 0)) - fwd * 7 + rgt * 3
    cam.z = iz + road_top(-7) + 6
    # across the gap: a grapple isle with an anchor and a Sentinel
    g = Vector((px, py, 0)) + fwd * 62 + rgt * -6
    gi, gz = hero_isle(LARGE, g.x, g.y, pz - 8, 1.2, 230)
    E.place_on(LARGE, (g.x, g.y, gz), 230, 1.2, SK + "Skyfall_Grapple_Anchor_Point", 0, -14, rot_z=0)
    E.place_on(LARGE, (g.x, g.y, gz), 230, 1.2, MS + "Skyfall_Sentinel", 6, -4, rot_z=230 + 180 - 30)
    E.place_on(LARGE, (g.x, g.y, gz), 230, 1.2, MS + "Driftstone_Colossus", -8, 4, rot_z=200)
    m = Vector((px, py, 0)) + fwd * 30 + rgt * -46
    hero_isle(MED, m.x, m.y, pz + 10, 1.3, 15)
    updraft(m.x, m.y, pz + 10 + 0.5, 220, 1.3)
    hero_isle(SMALL, (Vector((px, py, 0)) + fwd * 24 + rgt * 22).x, (Vector((px, py, 0)) + fwd * 24 + rgt * 22).y, pz - 22, 1.0, 40)
    hero_isle(MED, (Vector((px, py, 0)) + fwd * 120 + rgt * 40).x, (Vector((px, py, 0)) + fwd * 120 + rgt * 40).y, pz + 40, 1.6, 100)
    a = Vector((px, py, 0)) + fwd * 14
    E.chain_between((a.x, a.y, pz - 6), (g.x - fwd.x * 18, g.y - fwd.y * 18, pz - 14), scale=0.8, sag=0.1)
    for (dx, dz) in [(40, 30), (70, 46)]:
        h = Vector((px, py, 0)) + fwd * dx + rgt * (dz - 30)
        S.place(MS + "Storm_Harpy", (h.x, h.y, pz + dz), (12, 0, -hd + 180), 1.0)
    rays(7, (Vector((px, py, 0)) + fwd * 260).x, (Vector((px, py, 0)) + fwd * 260).y, pz + 60, 120, 60, 9)
    se = E.heading_rot(MS + "The_Star_Eater", "Head", "Tail1", 120)
    s = Vector((px, py, 0)) + fwd * 420 + rgt * -60
    S.place(MS + "The_Star_Eater", (s.x, s.y, pz + 120), (0, -8, se), 1.0)
    wisps(6, g.x, g.y, pz + 14, 30, 12)
    S.broken_moon(cam_loc=tuple(cam), az=112.5, el=30, distance=5000, scale=23, light_energy=1.1)
    look = cam + fwd * 100
    look.z = cam.z - math.tan(math.radians(13)) * 100
    S.camera(tuple(cam), tuple(look), lens=18)
    return 1.1


def shot_C():
    # landmark: the highest isle, crowned by the Throne Room of the Twelve, against the broken moon (ESE)
    tx, ty, tt = 160, 240, 1460
    ti, tz = hero_isle(LARGE, tx, ty, tt, 2.2, 140)
    for (dx, dy, dz, sc, rel) in [(-34, 10, -30, 1.4, MED), (30, -22, -40, 1.2, LARGE), (8, 30, -58, 1.0, SMALL),
                                  (-14, -26, -66, 1.0, SMALL), (20, 12, -86, 0.9, SMALL)]:
        isle(rel, tx + dx, ty + dy, tz + dz, sc, force=True)
    S.place(LM + "Skyfall_Throne_Room_of_the_Twelve", (tx, ty, tt - 0.5), (0, 0, 15), 1.0)
    E.lamp((tx, ty, tt + 10), STAR, 3e4, 4, "ThroneGlow", vol=0.5)
    d = E.dir_azel(292.5, -16)
    cam = Vector((tx, ty, tt + 8)) + d * 300
    # foreground isles below the camera, chains rising to the crown
    hero_isle(MED, cam.x + 40, cam.y - 30, cam.z - 40, 1.3, 50)
    hero_isle(SMALL, cam.x + 20, cam.y + 40, cam.z - 18, 1.0, 0)
    E.chain_between((cam.x + 46, cam.y - 26, cam.z - 42), (tx - 30, ty + 10, tz - 10), scale=1.2, sag=0.05)
    E.chain_between((tx + 20, ty - 30, tz - 40), (tx + 120, ty - 140, tt - 260), scale=1.6, sag=0.04)
    se = E.heading_rot(MS + "The_Star_Eater", "Head", "Tail1", 20)
    S.place(MS + "The_Star_Eater", (tx - 70, ty + 60, tt - 120), (0, 10, se), 1.0)
    rays(5, tx - 120, ty + 120, tt - 60, 40, 40, 13)
    wisps(8, tx, ty, tt + 10, 50, 14)
    S.broken_moon(cam_loc=tuple(cam), az=112.5, el=30, distance=5000, scale=23, light_energy=1.2)
    S.camera(tuple(cam), (tx, ty, tt + 34), lens=26)
    return 1.1


exp = {"A": shot_A, "B": shot_B, "C": shot_C}[SH]()
print("BUILD", SH, round(time.time() - t0, 1), flush=True)
path = E.out_path(FOLDER, SH)
if QUICK:
    path = f"/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/locart9/q_{FOLDER}_{SH}.png"
    S.render(path, res=(960, 540), samples=12, exposure=exp, bloom=0.1, vol_tile='16', vol_samples=24)
else:
    S.render(path, samples=24, exposure=exp, bloom=0.1)
print("TOTAL", SH, round(time.time() - t0, 1))
