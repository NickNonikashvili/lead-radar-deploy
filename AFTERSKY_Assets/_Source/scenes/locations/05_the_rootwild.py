"""05 The Rootwild: a forest grown over a city. Trees taller than towers, a highway in the branches 200 studs
up, overgrown skyscrapers, and the World Tree at its heart.

Run: xvfb-run -a blender -b --factory-startup --python 05_the_rootwild.py -- [A] [B] [C]
Local frame: x east, y north. The World Tree stands at local WT (NE of the region centre, as on the map);
the Wound lies NNW (az ~330), the moon ESE, Kindle WSW. Each shot builds a fresh scene from the same
deterministic layout, culled to that camera's view.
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
NAME = "05_The_Rootwild"
OUTD = f"{K.OUT}/{NAME}"
RW = "Environment/Rootwild/"
LM = "Environment/Landmarks/"
SK = "Environment/Skyscrapers/"
GT = "Environment/Graveyard_of_Trucks/"
MON = "Monsters/Rootwild/"
WOUND_AZ = K.bearing("rootwild", "wound")      # ~330
WT = (150.0, 1650.0)

# camera: (position, look-at, lens); z=None -> 6 studs above the ground
CAM = {
    "A": ((-175.0, -720.0, 262.0), (60.0, 1500.0, 360.0), 22.0),
    "B": ((395.0, -250.0, None), (-120.0, 120.0, 55.0), 20.0),
    "C": ((-405.0, -790.0, None), (-575.0, -585.0, 18.0), 24.0),
}

# ---------------------------------------------------------------------------------------------- layout
ROAD = [(470, -330), (330, -215), (170, -95), (30, 15), (-110, 120), (-260, 230)]
CREEK_Y = -690.0
BRIDGE_X = -540.0
CHURCH = (-585.0, -560.0)           # chapel
YARD = (-530.0, -605.0)             # nine graves
COTTAGE = (-690.0, -612.0)


def creek_y(x):
    return CREEK_Y + 22 * math.sin(x / 110.0) + 10 * math.sin(x / 47.0)


def dist_poly(x, y, pts):
    best = 1e9
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        dx, dy = x1 - x0, y1 - y0
        t = max(0, min(1, ((x - x0) * dx + (y - y0) * dy) / (dx * dx + dy * dy)))
        best = min(best, math.hypot(x - x0 - t * dx, y - y0 - t * dy))
    return best


def tilt(x, y):
    return -0.05 * (x * 0.6 - y * 0.8)


def base(x, y):
    return 28 * K.fbm(x, y, 0.0011, 4, 1.3) + 7 * K.fbm(x, y, 0.006, 3, 4.1) + tilt(x, y)


WB = base(BRIDGE_X, creek_y(BRIDGE_X)) - 12.0      # creek bed
WATER = WB + 3.5


def height(x, y):
    h = base(x, y)
    d = dist_poly(x, y, ROAD)
    if d < 70:
        f = K.smooth(70, 16, d)
        h = h * (1 - f) + (tilt(x, y) + 3) * f
    if -1100 < y < -300 and -1200 < x < 300:
        h += 9 * K.smooth(150, 30, math.hypot(x - (YARD[0] - 20), y - (YARD[1] + 20)))
        dc = abs(y - creek_y(x))
        f = K.smooth(65, 9, dc)
        h = h * (1 - f) + WB * f
    return h


# highway tiles (200 up)
HW_Z = 200.0
TURNS = [0, 0, 0, 0, 0.5, 1, 1, 1, 0.5, 0, -0.5, -1, -1, -1.5, -1, -0.5, 0, 0, 0.5, 1, 1, 1, 0.5, 0, 0, -0.5,
         -1, -1, -1, -0.5, 0, 0, 0, 0.5, 0.5, 0.5]
TILES = K.path_tiles((-150.0, -690.0), 26.0, TURNS)
GAP = (20, 21)
HWPTS = [(x, y) for x, y, h in TILES]


CAMA = (-175.0, -720.0)


def in_cone(x, y, half=7.5, mind=160):
    """Keep the sight line from the hero camera to the World Tree clear."""
    dx, dy = x - CAMA[0], y - CAMA[1]
    d = math.hypot(dx, dy)
    if d < mind:
        return False
    a = math.degrees(math.atan2(dx, dy) - math.atan2(WT[0] - CAMA[0], WT[1] - CAMA[1]))
    return abs((a + 180) % 360 - 180) < half + math.degrees(math.atan(26.0 / d))


def blocked(x, y):
    if dist_poly(x, y, HWPTS) < 66 or in_cone(x, y):
        return True
    if math.hypot(x - WT[0], y - WT[1]) < 420:
        return True
    if dist_poly(x, y, ROAD) < 36:
        return True
    if math.hypot(x - BRIDGE_X, y - (CREEK_Y + 60)) < 165:
        return True
    if abs(y - creek_y(x)) < 32 and -1200 < x < 300:
        return True
    return False


def forest_points():
    rnd = random.Random(42)
    pts = []
    sp = 185.0
    for gx in range(-12, 13):
        for gy in range(-9, 16):
            x = gx * sp + rnd.uniform(-0.42, 0.42) * sp
            y = gy * sp + rnd.uniform(-0.42, 0.42) * sp
            s = rnd.uniform(1.25, 1.6)
            target = rnd.uniform(330, 460)
            pts.append((x, y, s, target, rnd.random(), rnd.uniform(0, 360), rnd.uniform(0, 360), rnd.uniform(0, 360)))
    return pts


# ---------------------------------------------------------------------------------------------- builders
def build_world(cam, look, lens, maxd=2600):
    S.terrain(size=(5600, 5600), res=420, height=height, ground="moss_forest", loc=(0, 400, 0))
    K.ribbon_on_ground(ROAD, 20, K.ground_mat("asphalt", rough=0.85, bump=0.5, mid=0.08, name="OldRoad"), lift=0.35,
                       name="OldMainRoad")
    S.water(size=(1100, 260), loc=(-560, CREEK_Y, WATER), hexcol="121819", rough=0.03, ripple=0.06)

    def vis(x, y, m=14, md=maxd):
        return K.in_view(cam, look, lens, x, y, m, md)

    # highway
    for i, (x, y, h) in enumerate(TILES):
        if not vis(x, y, 20):
            continue
        dx, dy = math.sin(math.radians(h)), math.cos(math.radians(h))
        if i == GAP[0]:
            S.place(RW + "Rootwild_Canopy_Highway_Deck_Broken", (x - 5 * dx, y - 5 * dy, HW_Z), (0, 0, -h))
        elif i == GAP[1]:
            S.place(RW + "Rootwild_Canopy_Highway_Deck_Broken", (x + 5 * dx, y + 5 * dy, HW_Z), (0, 0, -h + 180))
        else:
            S.place(RW + "Rootwild_Canopy_Highway_Deck", (x, y, HW_Z), (0, 0, -h))
    gx, gy, gh = TILES[GAP[0]]
    if vis(gx, gy):
        S.place(RW + "Rootwild_Canopy_Highway_Deck_Broken", (gx + 12, gy + 4, HW_Z - 140), (52, 10, -gh + 15))
    for i, (x, y, h) in enumerate(TILES):
        if i % 2 or i in GAP:
            continue
        side = 1 if (i // 2) % 2 == 0 else -1
        px, py = K.rot2(side * 35, 0, -h)
        tx, ty = x + px, y + py
        if not vis(tx, ty, 20) or in_cone(tx, ty, 5.0):
            continue
        S.place(RW + "Rootwild_Highway_Support_Branch", (x, y, HW_Z), (0, 0, -h))
        gz = S.ground_z(tx, ty)
        secs = max(4, round((370 + (i % 3) * 25 - (gz + 42)) / 50.4))
        away = (-h if side > 0 else -h + 180) % 360
        br = [(2, away + 20)]
        if i % 4 == 0:
            br.append((secs - 2, away + 180 - 25))
        d = math.hypot(tx - cam[0], ty - cam[1])
        K.giant_tree(tx, ty, secs, 1.4, rot=i * 37, branches=br, seed=i, lod=0 if d < 900 else 1, dec=K.dec_for(d))

    # world tree
    if vis(*WT, 25, 99999):
        K.world_tree(WT[0], WT[1], s=3.4, sections=6, seed=5,
                     dec=K.dec_for(math.hypot(WT[0] - cam[0], WT[1] - cam[1]) * 0.5))

    # forest
    for k, (x, y, s, target, r0, rot, b1, b2) in enumerate(forest_points()):
        if blocked(x, y) or not vis(x, y, 12):
            continue
        d = math.hypot(x - cam[0], y - cam[1])
        if d < 25:
            continue
        gz = S.ground_z(x, y)
        secs = max(4, round((target - gz - 30 * s) / (36 * s)))
        lod = 0 if d < 650 else (1 if d < 1400 else 2)
        br = []
        if lod < 2:
            br.append((1 + int(r0 * (secs - 2)), b1))
        if lod == 0 and r0 > 0.45:
            br.append((min(secs - 1, 2 + int(r0 * (secs - 3))), b2))
        K.giant_tree(x, y, secs, s, rot=rot, branches=br, seed=100 + k, lod=lod, hang=lod == 0, fungus=lod == 0,
                     dec=K.dec_for(d))

    # overgrown skyline towers (shorter than the trees) and broken modular towers between the trunks
    for (x, y, r, sc) in [(-165, -60, 20, 1.0), (230, 260, -15, 0.95), (-240, 640, 60, 1.05), (300, 900, 5, 1.0),
                          (-180, 1250, 35, 0.9), (700, 500, 10, 1.1), (-650, 300, 70, 1.0), (-260, -360, 15, 0.9)]:
        if vis(x, y, 20) and not in_cone(x, y, 4):
            S.place(SK + "Sky_Skyline_Overgrown", (x, y, S.ground_z(x, y) - 4), (0, 0, r), sc)
    rnd = random.Random(8)
    for j, (x, y, r, st, mids) in enumerate([(-200, 120, 12, "Resi", 3), (250, 240, -8, "Deco", 4),
                                              (-460, 820, 25, "Brut", 2), (420, 760, 40, "Glass", 4),
                                              (-80, 820, 5, "Resi", 2), (700, 250, -20, "Skel", 3)]):
        if not vis(x, y, 20):
            continue
        ztop = K.tower(st, x, y, mids, rot=r, mid_kinds=("Mid_Intact", "Mid_Damaged"), seed=j, sink=2)
        for k in range(4):
            a = r + k * 90
            vx, vy = K.rot2(0, -17, a)
            S.place(RW + "Rootwild_Hanging_Vines", (x + vx, y + vy, ztop - rnd.uniform(5, 40)), (0, 0, a), 1.6)
    # ground-level ruins
    for j in range(40):
        x, y = rnd.uniform(-1000, 1000), rnd.uniform(-900, 1300)
        n, r = rnd.randint(1, 3), rnd.uniform(0, 360)
        if blocked(x, y) or not vis(x, y, 10, 1600):
            continue
        z = S.ground_z(x, y) - 1
        for k in range(n):
            S.place(RW + "Rootwild_Overgrown_Building_Shell", (x, y, z + 13 * k), (0, 0, r))
        S.place(RW + "Rootwild_Overgrown_Building_Shell_Top", (x, y, z + 13 * n), (0, 0, r))
    for j in range(14):
        x, y, r, s = rnd.uniform(-1000, 1000), rnd.uniform(-900, 1300), rnd.uniform(0, 360), rnd.uniform(1.0, 1.3)
        if not blocked(x, y) and vis(x, y, 10, 1600):
            S.place_on_ground(RW + "Rootwild_Root_Wrapped_Building", x, y, r, s, 1)

    # far forest silhouettes filling the horizon (trunk + leaf masses)
    for k in range(140):
        a = rnd.uniform(0, 360)
        d = rnd.uniform(2500, 3800)
        x, y = WT[0] * 0 + math.sin(math.radians(a)) * d, 300 + math.cos(math.radians(a)) * d
        s, hh = rnd.uniform(1.8, 2.6), rnd.uniform(6, 9)
        if not vis(x, y, 8, 99999):
            continue
        z = S.ground_z(x, y) if abs(x) < 2700 and -2300 < y < 3100 else 0
        K.P(RW + "Rootwild_Giant_Trunk_Section_A", (x, y, z), (0, 0, 0), (s, s, hh), dec=0.06)
        for c in range(2):
            K.P(RW + "World_Tree_Canopy_Cluster", (x + rnd.uniform(-25, 25), y + rnd.uniform(-25, 25),
                                                        z + 36 * hh * 0.97), (0, 0, rnd.uniform(0, 360)), s * 2.4, dec=0.06)


def lantern_moths(center, n, rad, zr, seed, energy=9000, ground=False):
    r = random.Random(seed)
    for k in range(n):
        x = center[0] + r.uniform(-rad, rad)
        y = center[1] + r.uniform(-rad, rad)
        z = r.uniform(*zr) + (S.ground_z(x, y) if ground else 0)
        S.place(MON + "Lantern_Moth", (x, y, z), (r.uniform(-15, 15), r.uniform(-20, 20), r.uniform(0, 360)),
                r.uniform(0.9, 1.3))
        S.lamp((x, y, z - 1), "ffc76b", energy, 1.5)


def detail_A():
    def on_deck(i, lat, along=0.0):
        x, y, h = TILES[i]
        dx, dy = K.rot2(lat, along, -h)
        return x + dx, y + dy, h
    Z = HW_Z + 4.3
    for (i, lat, al, nm, rr, sc) in [(6, 6, 4, GT + "Bus_City", 14, 1.0), (9, -8, -6, GT + "Truck_Cab_On_Side", 70, 1.0),
                                     (5, -9, 10, GT + "Crushed_Car_Block", 10, 1.0),
                                     (11, 3, 0, RW + "Rootwild_Fallen_Log_Fungus", 80, 1.6),
                                     (13, -5, 0, GT + "Trailer_Box_Tilted", -8, 1.0),
                                     (16, 5, 8, GT + "Crushed_Car_Block", 40, 1.0)]:
        x, y, h = on_deck(i, lat, al)
        S.place(nm, (x, y, Z), (0, 0, -h + rr), sc)
    r = random.Random(7)
    for i in range(4, 20):
        for k in range(4):
            x, y, h = on_deck(i, r.uniform(-12.5, 12.5), r.uniform(-19, 19))
            S.place(RW + r.choice(["Rootwild_Fern_Cluster", "Rootwild_Undergrowth_Cluster", "Rootwild_Fern_Cluster"]),
                    (x, y, Z), (0, 0, r.uniform(0, 360)), r.uniform(0.5, 0.85))
    for (lat, al, rr) in [(-2, 0, 160), (4, 12, 175), (-7, 20, 150)]:
        x, y, h = on_deck(7, lat, al)
        S.place(MON + "Thorn_Wolf", (x, y, Z), (0, 0, -h + rr), 1.0)
    x, y, h = on_deck(8, 9, 5)
    S.place(MON + "Root_Hollowed", (x, y, Z), (0, 0, -h + 190), 1.0)
    for i in range(0, 34, 2):
        for side in (-1, 1):
            x, y, h = on_deck(i, side * 13.5, r.uniform(-15, 15))
            S.place(RW + "Rootwild_Hanging_Roots", (x, y, HW_Z + 1), (0, 0, -h + r.uniform(-30, 30)), r.uniform(1.0, 1.6))
    lantern_moths((10, -300), 12, 200, (175, 300), 3, 9000)
    lantern_moths((40, 400), 12, 300, (150, 330), 5, 14000)


def detail_B():
    c = CAM["B"][0]
    r = random.Random(11)
    gx, gy = -215, 200
    S.place(LM + "Rootwild_Ruined_City_Gate", (gx, gy, S.ground_z(gx, gy) - 1), (0, 0, -52), 1.0)
    for (x, y, rr, nm) in [(300, -190, 30, "Crushed_Car_Block"), (215, -150, 128, "Truck_Cab_Sleeper"),
                           (120, -40, -60, "Bus_On_Side"), (60, -55, 20, "Crushed_Car_Block")]:
        S.place_on_ground(GT + nm, x, y, rr, 1.0, 0.8, (r.uniform(-4, 4), r.uniform(-4, 4)))
    for (x, y, rr, n) in [(370, -150, 40, 2), (290, -300, 35, 1), (180, -10, 38, 3), (100, -200, 30, 1),
                          (-20, 80, 40, 2)]:
        z = S.ground_z(x, y) - 1
        for k in range(n):
            S.place(RW + "Rootwild_Overgrown_Building_Shell", (x, y, z + 13 * k), (0, 0, rr))
        S.place(RW + "Rootwild_Overgrown_Building_Shell_Top", (x, y, z + 13 * n), (0, 0, rr))
    S.place_on_ground(RW + "Rootwild_Root_Wrapped_Building", 255, -95, 215, 1.2, 1)
    near = (c[0] - 280, c[0] + 60, c[1] - 60, c[1] + 340)
    S.scatter([RW + "Rootwild_Undergrowth_Cluster", RW + "Rootwild_Fern_Cluster", RW + "Rootwild_Fern_Cluster"], near,
              260, seed=21, min_dist=6, scale=(0.8, 1.5), avoid=lambda x, y: dist_poly(x, y, ROAD) < 8)
    S.scatter([RW + "Rootwild_Fern_Cluster"], near, 120, seed=22, min_dist=4, scale=(0.6, 1.0),
              keep=lambda x, y: 8 < dist_poly(x, y, ROAD) < 14)
    S.scatter([RW + "Rootwild_Fallen_Log_Fungus"], near, 14, seed=23, min_dist=25, scale=(1.0, 1.8),
              avoid=lambda x, y: dist_poly(x, y, ROAD) < 10)
    for k, (x, y, s) in enumerate([(430, -205, 1.5), (345, -330, 1.4), (230, -40, 1.55), (150, -230, 1.4),
                                    (40, 110, 1.5), (-60, -40, 1.45)]):
        gz = S.ground_z(x, y)
        K.giant_tree(x, y, 6, s, rot=k * 51, branches=[(2, r.uniform(0, 360)), (4, r.uniform(0, 360))], seed=300 + k)
    S.place_on_ground(MON + "Barkback_Boar", 330, -185, 150, 1.0)
    S.place_on_ground(MON + "Thorn_Wolf", 230, -100, 120, 1.0)
    S.place_on_ground(MON + "Root_Hollowed", 140, -70, 100, 1.0)
    lantern_moths((280, -120), 9, 110, (12, 60), 9, 6000, ground=True)
    S.glow_orb((-200, 186, S.ground_z(-200, 186) + 9), 0.6, "ffb347", 20, 3000)


def detail_C():
    r = random.Random(31)
    bx = BRIDGE_X
    cy = creek_y(bx)
    zb = max(S.ground_z(bx, cy - 32), S.ground_z(bx, cy + 32))
    S.place(LM + "Rootwild_Covered_Bridge_Abutment", (bx, cy - 17 - 4.8 + 1.5, zb - 6.0), (0, 0, 0))
    S.place(LM + "Rootwild_Covered_Bridge_Abutment", (bx, cy + 17 + 4.8 - 1.5, zb - 6.0), (0, 0, 180))
    S.place("Missions/Fable/The_Headless_Horseman/Covered_Bridge", (bx, cy, zb - 6.0 + 6.6), (0, 0, 0))
    S.place(LM + "Rootwild_Old_Churchyard_Chapel", (CHURCH[0], CHURCH[1], S.ground_z(*CHURCH) - 0.5), (0, 0, -20))
    cx0, cy0 = YARD
    for k in range(4):
        a = -20 + k * 90
        for m in (-1, 0, 1):
            ox, oy = K.rot2(m * 16, -26, a)
            x, y = cx0 + ox, cy0 + oy
            if k == 0 and m == 0:
                S.place(LM + "Rootwild_Old_Churchyard_Wall_Gate", (x, y, S.ground_z(x, y) - 0.4), (0, 0, a))
            elif not (k == 1 and m == 1):
                S.place(LM + "Rootwild_Old_Churchyard_Wall", (x, y, S.ground_z(x, y) - 0.4), (0, 0, a + r.uniform(-3, 3)))
    for k in range(9):
        ox, oy = K.rot2((k % 3 - 1) * 9 + r.uniform(-1, 1), (k // 3 - 1) * 10 + r.uniform(-1, 1), -20)
        x, y = cx0 + ox, cy0 + oy
        S.place("Missions/Fable/The_Headless_Horseman/Churchyard_Grave", (x, y, S.ground_z(x, y) - 0.2),
                (r.uniform(-6, 6), r.uniform(-6, 6), -20 + r.uniform(-8, 8)))
    cox, coy = COTTAGE
    gz = S.ground_z(cox, coy)
    S.place(LM + "Rootwild_Grandmothers_Cottage", (cox, coy, gz - 0.5), (0, 0, 35))
    wx, wy = K.rot2(3, -9.5, 35)
    S.lamp((cox + wx, coy + wy, gz + 4), "ffb05a", 2500, 1.0)
    S.lamp((cox, coy, gz + 5), "ffb05a", 3500, 2.0)
    path = [(bx, cy + 30), (-590, cy + 60), (-640, -615), (cox + 8, coy - 6)]
    K.ribbon_on_ground(path, 4.5, K.ground_mat("dirt", name="Path"), lift=0.2, name="Path")
    for k, (x, y, s) in enumerate([(-735, -540, 1.6), (-420, -545, 1.5), (-780, -720, 1.45), (-330, -700, 1.4),
                                    (-640, -830, 1.5), (-480, -900, 1.35)]):
        K.giant_tree(x, y, 6, s, rot=k * 61, branches=[(2, r.uniform(0, 360)), (3, r.uniform(0, 360))], seed=400 + k)
    S.scatter([RW + "Rootwild_Undergrowth_Cluster", RW + "Rootwild_Fern_Cluster"], (-760, -330, -900, -500), 260,
              seed=33, min_dist=7, scale=(0.8, 1.4),
              avoid=lambda x, y: abs(y - creek_y(x)) < 16 or math.hypot(x - cx0, y - cy0) < 32 or
              math.hypot(x - CHURCH[0], y - CHURCH[1]) < 22 or dist_poly(x, y, path) < 4 or
              math.hypot(x - cox, y - coy) < 15)
    S.scatter([RW + "Rootwild_Fallen_Log_Fungus"], (-740, -350, -880, -520), 12, seed=34, min_dist=30,
              avoid=lambda x, y: abs(y - creek_y(x)) < 14)
    S.place_on_ground("Environment/Drowned_Coast/Drowned_Coast_Beached_Rowboat", -470, cy - 17, 75, 1.0, 0.5)
    S.place_on_ground(MON + "Paper_Dryad", cx0 + 4, cy0 - 6, 200, 1.0)
    S.lamp((cx0 + 4, cy0 - 6, S.ground_z(cx0 + 4, cy0 - 6) + 5), "9cc7ff", 1500, 1.0)
    lantern_moths((-500, cy), 7, 80, (zb + 6, zb + 40), 13, 4000)
    S.place_on_ground(MON + "Barkback_Boar", -470, cy + 42, 200, 1.0)


DETAIL = {"A": detail_A, "B": detail_B, "C": detail_C}
EXPO = {"A": 1.9, "B": 2.0, "C": 1.9}

for shot in SHOTS:
    K.new_scene()
    c, look, lens = CAM[shot]
    c = (c[0], c[1], height(c[0], c[1]) + 6.0 if c[2] is None else c[2])
    if shot != "A":
        look = (look[0], look[1], height(c[0], c[1]) + look[2])
    build_world(c, look, lens)
    DETAIL[shot]()
    K.glow_card(c, WOUND_AZ, dist=5200, width=7000, height=1700, z=150, strength=2.6)
    K.skyfall_isles(c, WOUND_AZ, dist=5000, spread=10, count=8, el=(3.5, 8.5), scale=(6, 13), seed=4)
    K.atmosphere(c, WOUND_AZ, fog=0.00042, fog_hex="8b94a2", fog_end=5200, glow=1.6, moon_el=30, moon_energy=3.0,
                 moon_glow=3.0, wound_light=0.25, fill=0.22, shadow_dist=1600)
    K.mist((0, 300), (5600, 5600), -30, 230, density=0.011, hexcol="9aa4b2", falloff=1.4)
    S.camera(c, look, lens=lens)
    print(f"[LOCKIT] {shot}: {len(bpy.data.objects)} objects, build {time.time() - T0:.0f}s")
    K.render(f"{OUTD}/{NAME}_{shot}.png", shot, exposure=EXPO[shot])
print("TOTAL", round(time.time() - T0, 1))
