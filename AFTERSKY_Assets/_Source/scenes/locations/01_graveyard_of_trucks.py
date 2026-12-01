"""01 Graveyard of Trucks: the spawn valley south of Kindle (world 0, -1800). Renders shots A, B, C.

  xvfb-run -a blender -b --factory-startup --python 01_graveyard_of_trucks.py -- [A B C] [--preview]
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
NAME = "01_Graveyard_of_Trucks"
OUTD = f"{H.OUT}/{NAME}/"
G = "Environment/Graveyard_of_Trucks/"
MG = "Monsters/Graveyard_of_Trucks/"
rnd = random.Random(1)
S.new_scene()


def ss(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def h(x, y):
    n1 = noise.noise(Vector((x * 0.0022, y * 0.0022, 0.3)))
    n2 = noise.noise(Vector((x * 0.011, y * 0.011, 1.7)))
    n3 = noise.noise(Vector((x * 0.045, y * 0.045, 4.1)))
    ax = abs(x - 70 * math.sin(y * 0.0017))
    walls = 150 * ss((ax - 430 - 110 * n1) / 650) + 90 * ss((ax - 1100) / 500)
    ridge = 122 / (1 + math.exp(-(y + 430) / 120))
    south = 70 / (1 + math.exp((y + 3050) / 150))
    return walls * (1 - 0.5 * ridge / 122) + ridge + south + 8 * n1 + 2.2 * n2 + 0.5 * n3


S.terrain(size=(3400, 4600), res=420, height=h, ground="ash_ground", loc=(0, -1300, 0))

# ---------------------------------------------------------------- the old highway: leading line up to Kindle
ROAD = [(-70, -3500), (-30, -3100), (30, -2750), (-5, -2450), (-55, -2150), (-10, -1850), (45, -1550), (25, -1250),
        (-30, -980), (5, -760), (55, -560), (15, -380), (-25, -240), (0, -110)]
road, rpts = H.ribbon(ROAD, 38, "asphalt", 0.25, 6.0, "Highway")
H.lane_marks(rpts, (-9.5, 0.0, 9.5))


def road_frame(i):
    p = rpts[i]
    d = (rpts[min(i + 1, len(rpts) - 1)] - rpts[max(i - 1, 0)]).normalized()
    return p, d, Vector((d.y, -d.x, 0))


def near_road(x, y, w=26):
    return min((Vector((x, y, 0)) - p).length for p in rpts[::2]) < w


RA, RB = Vector((-900, -2700, 0)), Vector((760, -1150, 0))      # rail line across the valley
RD = (RB - RA).normalized()
RYAW = math.degrees(math.atan2(-RD.x, RD.y))


def near_rail(x, y, w=18):
    p = Vector((x, y, 0)) - RA
    t = p.dot(RD)
    return -20 < t < (RB - RA).length + 20 and (p - RD * t).length < w


CA = (115.0, -2800.0)                                            # shot A camera (map x, y)
CB_I = min(range(len(rpts)), key=lambda i: abs(rpts[i].y + 1160))
CB_P = rpts[CB_I] + Vector((2.0, 0, 0))                          # shot B camera, on the road
CB_D = (Vector((0, 0, 0)) - CB_P).normalized()                  # line of sight to the Lantern
CB_R = Vector((CB_D.y, -CB_D.x, 0))
WAKE = (205.0, -2320.0)                                          # the spawn truck (shot C)
CC = (WAKE[0] - 37.0, WAKE[1] - 13.0)


def player_lane(x, y, flen=330):
    v = Vector((x, y, 0)) - CB_P
    f, s = v.dot(CB_D), v.dot(CB_R)
    return -18 < f < flen and -8 < s < 8


def busy(x, y):
    return near_road(x, y, 28) or near_rail(x, y, 15) or player_lane(x, y) or \
        (x - WAKE[0]) ** 2 + (y - WAKE[1]) ** 2 < 45 ** 2 or (x - CA[0]) ** 2 + (y - CA[1]) ** 2 < 30 ** 2


# ---------------------------------------------------------------- arrangements
def domino_row(x, y, yaw, n, rel, spacing, lean0=70, lean1=0, sink=0.6, seed=0):
    rr = random.Random(seed)
    for k in range(n):
        t = k / max(n - 1, 1)
        lean = lean0 + (lean1 - lean0) * t + rr.uniform(-5, 5)
        wx, wy = H.local((x, y), yaw, k * spacing, rr.uniform(-2, 2))
        S.place(rel, (wx, wy, S.ground_z(wx, wy) - sink - 2.5 * math.sin(math.radians(lean))), (0, lean, yaw + rr.uniform(-4, 4)))


def stack(x, y, yaw, levels, seed=0):
    rr = random.Random(seed)
    z = S.ground_z(x, y) - 0.4
    for k in range(levels):
        rel = G + rr.choice(["Shipping_Container_20ft", "Shipping_Container_40ft_Open", "Shipping_Container_20ft"])
        tilt = (rr.uniform(-2, 2), rr.uniform(-2, 2)) if k < levels - 1 else (rr.uniform(-8, 8), rr.uniform(-12, 12))
        S.place(rel, (x + rr.uniform(-1.5, 1.5), y + rr.uniform(-1.5, 1.5), z + 8.5 * k), (tilt[0], tilt[1], yaw + rr.uniform(-9, 9)))
    if rr.random() < 0.5:
        S.place(G + rr.choice(["Bus_City", "Truck_Cab_Sleeper", "Crushed_Car_Block", "Bus_On_Side"]), (x, y, z + 8.5 * levels),
                (rr.uniform(-7, 7), rr.uniform(-7, 7), yaw + rr.uniform(-30, 30)))


def car_wall(x, y, yaw, n, h, seed=0):
    rr = random.Random(seed)
    for a in range(n):
        for b in range(rr.randint(max(1, h - 1), h)):
            wx, wy = H.local((x, y), yaw, a * 15.5, rr.uniform(-0.6, 0.6))
            S.place(G + "Crushed_Car_Block", (wx, wy, S.ground_z(wx, wy) - 0.3 + 4.5 * b), (rr.uniform(-2, 2), rr.uniform(-2, 2), yaw + rr.uniform(-6, 6)))


def bus_pile(x, y, yaw, seed=0):
    rr = random.Random(seed)
    z = S.ground_z(x, y)
    S.place(G + "Bus_On_Side", (x, y, z - 0.6), (0, 0, yaw))
    S.place(G + rr.choice(["Bus_City", "Truck_Cab_On_Side", "Bus_On_Side"]), (x + rr.uniform(-3, 3), y + rr.uniform(-3, 3), z + 8.0),
            (rr.uniform(-10, 10), rr.uniform(-14, 14), yaw + rr.uniform(-35, 35)))


SINGLE = [G + n for n in ("Truck_Cab_Sleeper", "Truck_Cab_Cabover_Tilted", "Truck_Cab_On_Side", "Trailer_Box", "Trailer_Flatbed",
          "Trailer_Box_Tilted", "Bus_City", "Bus_On_Side", "Shipping_Container_20ft", "Shipping_Container_40ft_Open",
          "Crushed_Car_Block", "Train_Boxcar", "Train_Boxcar_Derailed", "Tyre_Heap", "Wheel_Axle_Pile")]
SETS = [G + "Domino_Trailers", G + "Domino_Cabovers", G + "Domino_Container_Stack"]
ROWS = [G + "Trailer_Box", G + "Train_Boxcar", G + "Bus_City", G + "Shipping_Container_40ft_Open", G + "Trailer_Box"]


def wedge_fill(cam_xy, az0, az1, r0, r1, count, min_dist, seed, cluster_p=0.3):
    rr = random.Random(seed)
    pts, tries = [], 0
    while len(pts) < count and tries < count * 40:
        tries += 1
        r = math.sqrt(rr.uniform(r0 * r0, r1 * r1))
        a = math.radians(rr.uniform(az0, az1))
        x, y = cam_xy[0] + r * math.sin(a), cam_xy[1] + r * math.cos(a)
        if busy(x, y):
            continue
        big = rr.random() < cluster_p
        md = min_dist * (2.6 if big else 1.0)
        if any((x - px) ** 2 + (y - py) ** 2 < (md + pm) ** 2 for px, py, pm in pts[-500:]):
            continue
        pts.append((x, y, md * 0.5))
        yaw = rr.uniform(0, 360)
        if big:
            k = rr.random()
            if k < 0.35:
                domino_row(x, y, yaw, rr.randint(4, 7), rr.choice(ROWS), rr.uniform(9.5, 11.5), rr.uniform(55, 80), rr.uniform(0, 25), seed=len(pts))
            elif k < 0.6:
                stack(x, y, yaw, rr.randint(2, 4), seed=len(pts))
                sx, sy = H.local((x, y), yaw, 9, rr.uniform(-4, 4))
                stack(sx, sy, yaw, rr.randint(1, 3), seed=len(pts) + 999)
            elif k < 0.75:
                S.place(rr.choice(SETS), (x, y, S.ground_z(x, y) - 0.5), (0, 0, yaw))
            elif k < 0.88:
                car_wall(x, y, yaw, rr.randint(3, 6), rr.randint(2, 4), seed=len(pts))
            else:
                bus_pile(x, y, yaw, seed=len(pts))
        else:
            S.place(rr.choice(SINGLE), (x, y, S.ground_z(x, y) - 0.6), (rr.uniform(-5, 5), rr.uniform(-5, 5), yaw))
    return pts


# ---------------------------------------------------------------- traffic jam frozen on the highway
UNITS = ["semi", "semi", "semi", "bus", "cab", "cabover", "crushed", "onside", "busside", "tilted", "jack", "flat", "semi2"]


def put_unit(kind, p, d, yaw):
    z = S.ground_z(p.x, p.y)
    j = rnd.uniform(-4, 4)
    if kind in ("semi", "semi2", "jack"):
        cab = G + ("Truck_Cab_Sleeper" if kind != "semi2" else "Truck_Cab_Cabover_Tilted")
        q = p + d * 13
        S.place(cab, (q.x, q.y, S.ground_z(q.x, q.y) - 0.4), (rnd.uniform(-2, 2), rnd.uniform(-2, 2), yaw + j))
        jy = rnd.uniform(25, 50) * rnd.choice((-1, 1)) if kind == "jack" else rnd.uniform(-5, 5)
        q = p - d * 15
        S.place(G + rnd.choice(["Trailer_Box", "Trailer_Box", "Trailer_Flatbed"]), (q.x, q.y, S.ground_z(q.x, q.y) - 0.4), (0, 0, yaw + jy))
    elif kind == "bus":
        S.place(G + "Bus_City", (p.x, p.y, z - 0.5), (rnd.uniform(-2, 2), 0, yaw + j))
    elif kind == "cab":
        S.place(G + "Truck_Cab_Sleeper", (p.x, p.y, z - 0.4), (0, 0, yaw + j * 3))
    elif kind == "cabover":
        S.place(G + "Truck_Cab_Cabover_Tilted", (p.x, p.y, z - 0.4), (0, 0, yaw + j * 3))
    elif kind == "crushed":
        for k in range(rnd.randint(1, 3)):
            S.place(G + "Crushed_Car_Block", (p.x + rnd.uniform(-1, 1), p.y + rnd.uniform(-1, 1), z - 0.3 + 4.4 * k), (0, 0, yaw + 90 + rnd.uniform(-12, 12)))
    elif kind == "onside":
        S.place(G + "Truck_Cab_On_Side", (p.x, p.y, z - 0.5), (0, 0, yaw + rnd.uniform(-30, 30)))
    elif kind == "busside":
        S.place(G + "Bus_On_Side", (p.x, p.y, z - 0.6), (0, 0, yaw + rnd.uniform(-20, 20)))
    elif kind == "tilted":
        S.place(G + "Trailer_Box_Tilted", (p.x, p.y, z - 0.5), (0, 0, yaw + rnd.uniform(-10, 10)))
    elif kind == "flat":
        S.place(G + "Trailer_Flatbed", (p.x, p.y, z - 0.4), (0, 0, yaw + j))


for lane in (-14, -5, 5, 14):
    i = rnd.randint(0, 6)
    while i < len(rpts) - 30:
        p, d, r = road_frame(i)
        if p.y > -330:
            break
        c = p + r * (lane + rnd.uniform(-1.2, 1.2))
        heading = d if lane > 0 else -d
        yaw = math.degrees(math.atan2(-heading.x, heading.y)) + 180
        kind = rnd.choice(UNITS)
        if player_lane(c.x, c.y) or (c.x - CA[0]) ** 2 + (c.y - CA[1]) ** 2 < 25 ** 2:
            kind = None
        if kind:
            put_unit(kind, c, heading, yaw)
        i += rnd.randint(7, 13)

# ---------------------------------------------------------------- the valley fill (dense where the cameras look)
wedge_fill(CA, -34, 30, 45, 520, 230, 15, seed=11, cluster_p=0.35)
wedge_fill(CA, -30, 27, 520, 1150, 230, 20, seed=12, cluster_p=0.4)
wedge_fill(CA, -26, 24, 1150, 2050, 200, 28, seed=13, cluster_p=0.45)
wedge_fill((CB_P.x, CB_P.y), -55, 55, 10, 260, 150, 12, seed=14, cluster_p=0.35)
wedge_fill(CC, 40, 150, 40, 300, 60, 16, seed=15, cluster_p=0.5)
# wrecks that rolled down the valley walls, and junk between the big pieces
S.scatter(SINGLE[:11], (-1100, 1100, -2900, -700), 170, seed=21, min_dist=34, rot=(0, 360), sink=1.0, tilt=14,
          keep=lambda x, y: 560 < abs(x - 70 * math.sin(y * 0.0017)) < 1050)
# wrecks strewn up the ridge slope toward Kindle
S.scatter(SINGLE[:13], (-520, 520, -900, -260), 120, seed=22, min_dist=24, rot=(0, 360), sink=0.9, tilt=10, avoid=busy)
S.scatter([G + "Tyre_Heap", G + "Tyre_Stack", G + "Wheel_Axle_Pile"], (-400, 420, -2900, -1500), 110,
          seed=31, min_dist=12, rot=(0, 360), sink=0.4, tilt=6, avoid=busy)

# ---------------------------------------------------------------- the rail line and its derailed train
L = (RB - RA).length
k = 0.0
while k < L:
    p = RA + RD * k
    S.place("Environment/Underway/Underway_Track_Straight", (p.x, p.y, S.ground_z(p.x, p.y) - 0.9), (0, 0, RYAW))
    k += 24
train = ["Train_Boxcar", "Train_Passenger_Car", "Train_Boxcar", "Train_Boxcar_Derailed", "Train_Passenger_Car", "Train_Boxcar"]
k, ci = 140.0, 0
while k < L - 60:
    p = RA + RD * k
    rel = train[ci % len(train)]
    off = 0 if rel != "Train_Boxcar_Derailed" else rnd.choice((-8, 8))
    jitter = rnd.uniform(-3, 3) if rnd.random() < 0.65 else rnd.uniform(-40, 40)
    roll = 0 if rnd.random() < 0.7 else rnd.choice((-1, 1)) * rnd.uniform(15, 80)
    q = p + Vector((RD.y, -RD.x, 0)) * (off + (abs(roll) * 0.12 if roll else 0))
    if not player_lane(q.x, q.y):
        S.place(G + rel, (q.x, q.y, S.ground_z(q.x, q.y) + (0.5 if not roll else -0.8)), (0, roll, RYAW + jitter))
    k += 43 + abs(jitter) * 0.4
    ci += 1

# ---------------------------------------------------------------- the spawn truck (shot C)
for o in list(bpy.data.objects):
    if o.instance_type == 'COLLECTION' and ((o.location.x - WAKE[0]) ** 2 + (o.location.y - WAKE[1]) ** 2 < 30 ** 2 or
                                           (o.location.x - CC[0]) ** 2 + (o.location.y - CC[1]) ** 2 < 16 ** 2):
        bpy.data.objects.remove(o, do_unlink=True)
wz = S.ground_z(*WAKE)
S.place(G + "Truck_Cab_Waking", (WAKE[0], WAKE[1], wz - 0.3), (0, 0, 168))
H.lamp((WAKE[0] - 5.0, WAKE[1] + 0.5, wz + 7.5), "ffd27a", 40, 0.4, False, "CabGlow")
domino_row(WAKE[0] + 34, WAKE[1] - 34, 88, 7, G + "Trailer_Box", 10.5, 74, 6, seed=77)
stack(WAKE[0] + 30, WAKE[1] + 26, 20, 3, seed=78)
stack(WAKE[0] + 22, WAKE[1] + 40, 35, 2, seed=79)
bus_pile(WAKE[0] - 4, WAKE[1] + 30, 75, seed=80)
S.place(G + "Tyre_Heap", (WAKE[0] - 12, WAKE[1] - 13, S.ground_z(WAKE[0] - 12, WAKE[1] - 13) - 0.3), (0, 0, 30))
S.place(G + "Wheel_Axle_Pile", (WAKE[0] + 4, WAKE[1] - 22, S.ground_z(WAKE[0] + 4, WAKE[1] - 22) - 0.3), (0, 0, 120))
S.place(G + "Truck_Cab_On_Side", (WAKE[0] + 22, WAKE[1] - 6, S.ground_z(WAKE[0] + 22, WAKE[1] - 6) - 0.5), (0, 0, 200))
S.place(MG + "Glass_Crow", (WAKE[0] + 1.0, WAKE[1] - 3, wz + 14.6), (0, 0, 250))
S.place(MG + "Rust_Rat", (WAKE[0] - 12, WAKE[1] + 9, S.ground_z(WAKE[0] - 12, WAKE[1] + 9) - 0.1), (0, 0, 230))
S.place(MG + "Paper_Shade", (WAKE[0] + 13, WAKE[1] - 15, S.ground_z(WAKE[0] + 13, WAKE[1] - 15) - 0.2), (0, 0, H.face(-1, 0.05)))

# ---------------------------------------------------------------- shot B: a Paper Shade rising between two buses
for o in list(bpy.data.objects):
    if o.instance_type == 'COLLECTION' and player_lane(o.location.x, o.location.y) and "Crushed" not in o.name:
        bpy.data.objects.remove(o, do_unlink=True)
pb = CB_P + CB_D * 58 - CB_R * 19
byaw = math.degrees(math.atan2(-CB_D.x, CB_D.y)) + 180
for side in (-1, 1):
    q = pb + CB_R * side * 8.5 + CB_D * side * 2
    S.place(G + "Bus_City", (q.x, q.y, S.ground_z(q.x, q.y) - 0.5), (0, 0, byaw + side * 4))
S.place(MG + "Paper_Shade", (pb.x, pb.y, S.ground_z(pb.x, pb.y) - 0.2), (0, 0, H.face(-CB_D.x, -CB_D.y) + 25))
ph = CB_P + CB_D * 30 + CB_R * 4
S.place(MG + "Rust_Rat", (ph.x, ph.y, S.ground_z(ph.x, ph.y)), (0, 0, 140))
q = CB_P + CB_D * 75 + CB_R * 16
S.place(MG + "Glass_Crow", (q.x, q.y, S.ground_z(q.x, q.y) + 14.7), (0, 0, 200))

# Hollowed scavengers round burn barrels (warm accents mid-valley) and the Tow-King in a clearing
for ci_, (bx, by) in enumerate(((-60, -2420), (160, -1700), (-90, -1380), (60, -2600), (-190, -2050), (120, -2200), (230, -1450))):
    for o in list(bpy.data.objects):
        if o.instance_type == 'COLLECTION' and (o.location.x - bx) ** 2 + (o.location.y - by) ** 2 < 9 ** 2:
            bpy.data.objects.remove(o, do_unlink=True)
    bz = S.ground_z(bx, by)
    S.place("Environment/Kindle/Barrel_Burn", (bx, by, bz - 0.2))
    H.flame((bx + 3.5, by - 2, bz), 1.3, 5000, seed=ci_)
    for a in (40, 170, 290):
        S.place(MG + "Hollowed_Scavenger", (bx + 4 * math.sin(math.radians(a)), by + 4 * math.cos(math.radians(a)), bz - 0.1), (0, 0, a + 180))
TK = (300, -1900)
S.place(MG + "The_Tow_King", (TK[0], TK[1], S.ground_z(*TK) - 0.4), (0, 0, 215))

# ---------------------------------------------------------------- Kindle on the ridge + its Lantern
H.kindle(detail="far")
LZ = S.ground_z(0, 0) + 26
lb = H.clear_sightline((CB_P.x, CB_P.y, S.ground_z(CB_P.x, CB_P.y) + 6), (0, 0, LZ - 20), 24, 16)
la = H.clear_sightline((CA[0], CA[1], S.ground_z(*CA) + 30), (0, 0, LZ), 18, 14)
print("sightline cleared", lb, la)

# ---------------------------------------------------------------- sky, light, haze
vol = H.world(glow_dir=(0, 1), glow_strength=0.25, fog_density=0.00026, fog_hex="7c838f", fog_end=3600)
H.moonlight(2.4, 30, cascade_dist=450)
S.sun(292, 55, 0.15, "8090b0", 10, "SkyFill").data.use_shadow = False
H.horizon_glow((0, -2600, 40), 0, 5200, 7000, 560, "fff1c1", 1.0, base_z=60, power_z=2.8)
H.skyfall_isles((0, -2600, 40), 0, 4900, 1400, 640, 7, (3.5, 6))
H.ground_haze((0, -1850, -15), (1500, 2800), 55, 0.0042, "9aa1ab", falloff=2.0)

n_inst = sum(1 for o in bpy.context.scene.collection.objects if o.instance_type == 'COLLECTION')
print("BUILD", round(time.time() - t0, 1), "instances", n_inst)
# ---------------------------------------------------------------- shots
for sh in SHOTS:
    if sh == "A":
        cam = (CA[0], CA[1], S.ground_z(*CA) + 30)
        look = (-10, -300, cam[2] - 95)
        H.moon(cam)
        hl = [H.halo((0, 0, LZ), cam, 42, "ffb347", 2.6, 2.4, "LanternHalo"), H.halo((0, 0, LZ + 6), cam, 220, "ff9a40", 0.22, 2.0, "KindleHalo")]
        H.shot(OUTD + NAME + "_A.png", cam, look, 38, 1.35, PREVIEW, fog_vol=vol, fog_density=0.00028)
        H.remove(hl)
    elif sh == "B":
        cam = (CB_P.x, CB_P.y, S.ground_z(CB_P.x, CB_P.y) + 6.0)
        look = (cam[0] + CB_D.x * 400 - CB_R.x * 30, cam[1] + CB_D.y * 400 - CB_R.y * 30, cam[2] + 30)
        H.moon(cam)
        hl = [H.halo((0, 0, LZ), cam, 16, "ffb347", 2.4, 2.4, "LanternHalo"), H.halo((0, 0, LZ + 6), cam, 80, "ff9a40", 0.12, 2.0, "KindleHalo")]
        H.shot(OUTD + NAME + "_B.png", cam, look, 24, 1.4, PREVIEW, fog_vol=vol, fog_density=0.0003)
        H.remove(hl)
    elif sh == "C":
        cam = (CC[0], CC[1], S.ground_z(*CC) + 4.5)
        look = (WAKE[0] + 30, WAKE[1] - 8, wz + 24)
        H.moon(cam, el=28, distance=2400, scale=8.5, glow=0.9)
        fill = H.lamp((CC[0] - 10, CC[1] - 6, cam[2] + 12), "9fb0d0", 12000, 8, False, "CamFill")
        H.shot(OUTD + NAME + "_C.png", cam, look, 24, 1.4, PREVIEW, fog_vol=vol, fog_density=0.0004)
        H.remove([fill])
    print("SHOT", sh, round(time.time() - t0, 1))
print("TOTAL", round(time.time() - t0, 1))
