"""03 Old Babel: the sunken megacity in the drowned bay (world -3500, 1200). Renders shots A, B, C.
Built in local coordinates centred on the city (x east, y north); horizon directions follow WORLD_LAYOUT:
Kindle (tiny amber point) at azimuth ~109, the Wound at azimuth ~29, the Ash Sea to the west.

  xvfb-run -a blender -b --factory-startup --python 03_old_babel.py -- [A B C] [--preview]
"""
import sys, math, random, time
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source/scenes/locations")
import bpy
from scenes import scene_kit as S
import locart_helpers_01_04 as H
from mathutils import Vector, Euler

t0 = time.time()
SHOTS, PREVIEW = H.args()
NAME = "03_Old_Babel"
OUTD = f"{H.OUT}/{NAME}/"
SK = "Environment/Skyscrapers/"
OB = "Environment/Old_Babel/"
LM = "Environment/Landmarks/"
MB = "Monsters/Old_Babel/"
rnd = random.Random(3)
S.new_scene()
WOUND_AZ = math.degrees(math.atan2(3500, 6300))        # ~29 deg
KINDLE_AZ = math.degrees(math.atan2(3500, -1200))      # ~109 deg

S.water((9000, 9000), (0, 0, 0), "17242a", 0.05, "Bay", 0.12)
dark = H.mat_solid("2a2c2e", 0.9)


def P(rel, loc, rot=(0, 0, 0), scale=1.0):
    return S.place(rel, loc, rot, scale)


def tower(x, y, style, n_mid, top, sink, tilt=(0.0, 0.0), yaw=0.0, mids=None, seed=0):
    """Modular skyscraper from Environment/Skyscrapers (snap height 26), sunk `sink` studs, tilted as one body."""
    rr = random.Random(seed)
    if mids is None:
        pool = {"Glass": ["Mid_Intact", "Mid_Intact", "Mid_Damaged"], "Brut": ["Mid_Intact", "Mid_Damaged"],
                "Resi": ["Mid_Intact", "Mid_Intact", "Mid_Damaged"], "Skel": ["Mid_Intact", "Mid_Damaged"],
                "Deco": ["Mid_Intact", "Mid_Intact", "Mid_Damaged"], "Spire": ["Mid_Intact", "Mid_Damaged"]}[style]
        mids = [rr.choice(pool) for _ in range(n_mid)]
        if style == "Deco":
            mids = ["Mid_Setback"] + mids
    segs = ["Base"] + mids + ([top] if top else [])
    R = Euler((math.radians(tilt[0]), math.radians(tilt[1]), math.radians(yaw)), 'XYZ').to_matrix()
    for k, sgm in enumerate(segs):
        off = R @ Vector((0, 0, 26 * k))
        P(f"{SK}Sky_{style}_{sgm}", (x + off.x, y + off.y, -sink + off.z), (tilt[0], tilt[1], yaw))
    top_off = R @ Vector((0, 0, 26 * len(segs)))
    return Vector((x + top_off.x, y + top_off.y, -sink + top_off.z))


def cable(a, b, sag=6.0, r=0.18, n=16, hexcol="1d1d1f"):
    a, b = Vector(a), Vector(b)
    cd = bpy.data.curves.new("Cable", 'CURVE')
    cd.dimensions = '3D'
    cd.bevel_depth = r
    cd.bevel_resolution = 1
    sp = cd.splines.new('POLY')
    sp.points.add(n)
    for i in range(n + 1):
        t = i / n
        p = a.lerp(b, t)
        p.z -= sag * 4 * t * (1 - t)
        sp.points[i].co = (p.x, p.y, p.z, 1)
    ob = bpy.data.objects.new("Cable", cd)
    bpy.context.scene.collection.objects.link(ob)
    ob.data.materials.append(H.mat_solid(hexcol, 0.5, 0.8, "CableMat"))
    return ob


def roof(c, size, yaw=0.0, parapet=1.4, hexcol="5b5752"):
    """Flat roof slab with a parapet on top of a modular stack (c = top centre)."""
    H.mesh_box((size[0], size[1], 1.2), (c.x, c.y, c.z + 0.6), (0, 0, yaw), H.mat_solid(hexcol, 0.95), "Roof")
    for dx, dy, sx, sy in ((0, size[1] / 2, size[0], 0.8), (0, -size[1] / 2, size[0], 0.8), (size[0] / 2, 0, 0.8, size[1]), (-size[0] / 2, 0, 0.8, size[1])):
        wx, wy = H.local((c.x, c.y), yaw, dx, dy)
        H.mesh_box((sx, sy, parapet), (wx, wy, c.z + 1.2 + parapet / 2), (0, 0, yaw), H.mat_solid("4d4945", 0.95), "Parapet")
    return c.z + 1.2


# ---------------------------------------------------------------- the flooded cathedral (waterline z=6 -> sink 6)
CX, CY, CZ = 0.0, 0.0, -6.0
P(LM + "Babel_Flooded_Cathedral_West_Front", (CX, CY, CZ))
for k in range(4):
    y = CY + 12 + 16 * k
    P(LM + "Babel_Flooded_Cathedral_Nave_Bay", (CX, y, CZ))
    P(LM + ("Babel_Flooded_Cathedral_Nave_Vault_Collapsed" if k == 2 else "Babel_Flooded_Cathedral_Nave_Vault"), (CX, y, CZ + 22))
P(LM + "Babel_Flooded_Cathedral_Apse", (CX, CY + 12 + 16 * 4, CZ))
P(LM + "Babel_Flooded_Cathedral_Bell_Tower_Base", (CX - 24, CY, CZ))
P(LM + "Babel_Flooded_Cathedral_Bell_Tower_Belfry", (CX - 24, CY, CZ + 36))
P(LM + "Babel_Flooded_Cathedral_Bell_Tower_Spire", (CX - 24, CY, CZ + 51))
P("Missions/Historical/Joan_of_Arc/Sunken_Siege_Bell", (CX - 24, CY - 14, -3.5), (8, -14, 30))
# the old fortified plaza ramparts, drowned to the wall-walk (waterline z=6)
RX0, RX1, RY0, RY1 = -80, 80, -64, 128
for i, x in enumerate(range(RX0 + 16, RX1, 32)):
    if i not in (1, 2):
        P(LM + "Babel_Cathedral_Plaza_Rampart_Wall", (x, RY0, -6), (0, 0, 0))
    if i != 1:
        P(LM + "Babel_Cathedral_Plaza_Rampart_Wall", (x, RY1, -6), (0, 0, 180))
for i, y in enumerate(range(RY0 + 16, RY1, 32)):
    if i != 3:
        P(LM + "Babel_Cathedral_Plaza_Rampart_Wall", (RX0, y, -6), (0, 0, -90))
    if i != 2:
        P(LM + "Babel_Cathedral_Plaza_Rampart_Wall", (RX1, y, -6), (0, 0, 90))
for (x, y, rz) in ((RX0, RY0, 0), (RX1, RY0, 90), (RX1, RY1, 180), (RX0, RY1, 270)):
    P(LM + "Babel_Cathedral_Plaza_Corner_Tower", (x, y, -6), (0, 0, rz))


def in_plaza(x, y, m=40):
    return RX0 - m < x < RX1 + m and RY0 - m < y < RY1 + m


# ---------------------------------------------------------------- the drowned towers
CAM_A = (-430.0, 40.0)
CAMPS = [(-370, 30, "Brut", 1, 20), (-150, -40, "Resi", 1, 14), (90, -250, "Brut", 2, 18), (330, 60, "Resi", 2, 10),
         (190, 330, "Brut", 3, 16)]
KEEP_CLEAR = [(-290, 210, 80), (CAM_A[0], CAM_A[1], 95)] + [(x, y, 45) for x, y, *_ in CAMPS]
STY = ["Glass", "Glass", "Brut", "Resi", "Skel", "Deco", "Glass", "Resi"]
TOPS = {"Glass": ["Top_Crown", "Top_Broken", "Mid_Sheared"], "Brut": ["Top_Crown", "Top_Broken", "Mid_Collapsed"],
        "Resi": ["Top_Crown", "Top_Broken", "Mid_Collapsed"], "Skel": ["Top_Crown", "Top_Broken", "Mid_Collapsed"],
        "Deco": ["Top_Crown", "Top_Broken", "Mid_Sheared"], "Spire": ["Top_Crown", "Top_Broken", "Mid_Sheared"]}
tops = {}
grid = []
for gx in range(-560, 900, 92):
    for gy in range(-460, 980, 92):
        x, y = gx + rnd.uniform(-22, 22), gy + rnd.uniform(-22, 22)
        if in_plaza(x, y) or any((x - ex) ** 2 + (y - ey) ** 2 < er ** 2 for ex, ey, er in KEEP_CLEAR):
            continue
        if rnd.random() < 0.18:
            continue
        grid.append((x, y))
for i, (x, y) in enumerate(grid):
    st = rnd.choice(STY)
    n = rnd.choice([1, 2, 2, 3, 3, 4, 5]) if math.hypot(x, y) > 250 else rnd.choice([1, 2, 2, 3])
    tilt = (rnd.uniform(-9, 9), rnd.uniform(-9, 9)) if rnd.random() < 0.55 else (rnd.uniform(-2, 2), rnd.uniform(-2, 2))
    tops[i] = tower(x, y, st, n, rnd.choice(TOPS[st]), rnd.uniform(8, 30), tilt, rnd.choice((0, 90, 180, 270)) + rnd.uniform(-8, 8), seed=i)
# low drowned blocks (flooded storeys) along the old streets close to the cathedral
for i in range(26):
    a = rnd.uniform(0, 2 * math.pi)
    r = rnd.uniform(150, 330)
    x, y = r * math.sin(a) + 20, r * math.cos(a) + 30
    if in_plaza(x, y, 25):
        continue
    yaw = rnd.choice((0, 90)) + rnd.uniform(-6, 6)
    for k in range(rnd.randint(1, 3)):
        P(OB + ("Babel_Tower_Floor_Flooded" if k == 0 else rnd.choice(["Babel_Tower_Floor_Concrete", "Babel_Tower_Floor_Bay"])),
          (x, y, -5 + 13 * k), (0, 0, yaw))
# skyline giants round the bay (single-mesh towers for distance), tilted further by the subsidence
far = [("Sky_Skyline_Leaning", 1.2), ("Sky_Skyline_Tired_Giants", 1.15), ("Sky_Skyline_Snapped", 1.1), ("Sky_Skyline_Flooded", 1.2),
       ("Sky_Skyline_Spire", 1.15), ("Sky_Skyline_Skeleton", 1.1), ("Sky_Skyline_Glass", 1.1), ("Sky_Skyline_Deco", 1.1),
       ("Sky_Skyline_Residential", 1.1), ("Sky_Skyline_Brutalist", 1.15)]
for i in range(34):
    a = rnd.uniform(0, 360)
    r = rnd.uniform(1000, 2300)
    v = H.dirvec(a) * r
    rel, sc = far[i % len(far)]
    z = -70 * sc if rel == "Sky_Skyline_Flooded" else -rnd.uniform(15, 50)
    P(SK + rel, (v.x + 150, v.y + 200, z), (rnd.uniform(-7, 7), rnd.uniform(-7, 7), rnd.uniform(0, 360)), sc)
for (az, r, rel) in ((95, 760, "Sky_Skyline_Tired_Giants"), (70, 820, "Sky_Skyline_Leaning"), (118, 900, "Sky_Skyline_Spire"),
                     (20, 700, "Sky_Skyline_Snapped"), (40, 980, "Sky_Skyline_Flooded"), (135, 650, "Sky_Skyline_Skeleton")):
    v = H.dirvec(az) * r
    P(SK + rel, (v.x, v.y, -70 if rel.endswith("Flooded") else -30), (rnd.uniform(-5, 5), rnd.uniform(-6, 6), rnd.uniform(0, 360)), 1.1)

# ---------------------------------------------------------------- elevated highway snapping off in mid-air
hw0, hyaw = Vector((-520, -340, 0)), 38.0
hd = H.dirvec(hyaw)
for k in range(14):
    c = hw0 + hd * (40 * k)
    if in_plaza(c.x, c.y, 10):
        continue
    P(OB + "Babel_Highway_Pier", (c.x, c.y, -6), (rnd.uniform(-2, 2), rnd.uniform(-2, 2), -hyaw + 90 + 90))
    if k in (5, 6) or k == 13:
        continue
    deck = OB + ("Babel_Highway_Deck_Broken" if k in (4, 12) else "Babel_Highway_Deck_Straight")
    q = c + hd * 20
    P(deck, (q.x, q.y, 27.4 + rnd.uniform(-0.5, 0.5)), (rnd.uniform(-1.5, 1.5), 0, -hyaw))

# ---------------------------------------------------------------- B: the rooftop + crane bridges and cables
RB_T = tower(-300, 180, "Resi", 2, None, 12, (0, 0), 0, mids=["Mid_Intact", "Mid_Intact"], seed=901)
RBZ = roof(RB_T, (34, 26), 0)
for rel, dx, dy, rz in ((OB + "Babel_Rooftop_Water_Tank", -9, 5, 10), (OB + "Babel_Rooftop_AC_Unit", 8, -6, 0),
                        (OB + "Babel_Rooftop_AC_Unit", 9, 4, 180), (OB + "Babel_Rooftop_Stair_Hut", -10, -6, 90),
                        (OB + "Babel_Rooftop_Antenna", 11, 9, 0)):
    P(rel, (RB_T.x + dx, RB_T.y + dy, RBZ), (0, 0, rz))
# neighbour to the NNE that the jib reaches, and another across the street
NB_T = tower(-272, 240, "Brut", 2, None, 16, (0, 0), 0, mids=["Mid_Intact", "Mid_Damaged"], seed=902)
NBZ = roof(NB_T, (40, 32), 0)
P(OB + "Babel_Rooftop_Billboard", (NB_T.x + 4, NB_T.y + 10, NBZ), (0, 0, 200))
P(OB + "Babel_Rooftop_Water_Tank", (NB_T.x - 12, NB_T.y - 4, NBZ), (0, 0, 40))
P(LM + "Babel_Rooftop_Fox_Shrine", (NB_T.x + 10, NB_T.y - 6, NBZ - 1.0), (0, 0, 200))
P("Missions/Fable/The_Kitsune/Fox_Shrine", (NB_T.x + 10 + 1.6, NB_T.y - 6 - 4.5, NBZ + 0.8), (0, 0, 200))
# fallen crane jib bridging the two roofs
a = Vector((RB_T.x + 4, RB_T.y + 11, RBZ + 0.2))
b = Vector((NB_T.x - 4, NB_T.y - 14, NBZ + 0.4))
mid = (a + b) / 2
yaw_j = math.degrees(math.atan2((b - a).y, (b - a).x))
pitch = math.degrees(math.atan2(b.z - a.z, (b - a).xy.length))
P(OB + "Babel_Crane_Jib_Bridge", (mid.x, mid.y, mid.z - 1.0), (6, -pitch, yaw_j))
# crane masts rising out of the water with their heads, more jibs between roofs
for (x, y, n, tl, yaw) in ((-235, 150, 4, (4, -6), 30), (180, -120, 5, (-3, 5), 200), (-120, 360, 5, (6, 2), 120)):
    R = Euler((math.radians(tl[0]), math.radians(tl[1]), 0), 'XYZ').to_matrix()
    for k in range(n):
        o = R @ Vector((0, 0, 20 * k))
        P(OB + "Babel_Crane_Mast_Segment", (x + o.x, y + o.y, -10 + o.z), (tl[0], tl[1], 0))
    o = R @ Vector((0, 0, 20 * n))
    P(OB + "Babel_Crane_Slewing_Cab", (x + o.x, y + o.y, -10 + o.z), (tl[0], tl[1], yaw))
ks = sorted(tops.keys(), key=lambda i: math.hypot(tops[i].x + 300, tops[i].y - 180))
links = 0
for i in ks[:40]:
    for j in ks[:40]:
        if j <= i:
            continue
        pa, pb = tops[i], tops[j]
        d = (pb - pa).length
        if 70 < d < 110 and abs(pa.z - pb.z) < 30 and links < 14 and rnd.random() < 0.4:
            cable(pa + Vector((0, 0, -2)), pb + Vector((0, 0, -2)), rnd.uniform(5, 14))
            cable(pa + Vector((2, 1, -3)), pb + Vector((2, 1, -3)), rnd.uniform(8, 16), 0.12)
            links += 1
cable((RB_T.x + 12, RB_T.y + 9, RBZ + 22), (NB_T.x + 10, NB_T.y + 12, NBZ + 18), 7)
cable((RB_T.x - 14, RB_T.y + 12, RBZ + 3), (NB_T.x - 18, NB_T.y - 14, NBZ + 2), 10)
cable((RB_T.x + 15, RB_T.y - 10, RBZ + 2), (-180, 140, 60), 18)

# ---------------------------------------------------------------- other landmarks of the bay
P(LM + "Babel_Sunken_Museum_Portico", (240, 120, -3.6), (0, 0, 180))
P(LM + "Babel_Sunken_Museum_Statue_Gallery", (240, 104, 0.4), (0, 0, 180))
for k, (dx, rz) in enumerate(((0, 0), (32, 0), (64, 0))):
    P(LM + "Babel_Drowned_Stadium_Stand", (420 + dx, -260, -8), (0, 0, 180))
P(LM + "Babel_Drowned_Stadium_Stand_Corner", (518, -260, -8), (0, 0, 180))
P(LM + "Babel_Drowned_Stadium_Floodlight_Mast", (400, -230, -6), (0, 0, 180))
P(LM + "Babel_Drowned_Stadium_Floodlight_Mast", (540, -230, -6), (0, 0, 180))

# ---------------------------------------------------------------- life: warm camps, monsters
for (x, y, z) in ((RB_T.x - 2, RB_T.y - 9, RBZ), (NB_T.x - 4, NB_T.y + 2, NBZ)):
    P("Environment/Kindle/Barrel_Burn", (x, y, z))
    H.flame((x + 2.5, y, z), 0.9, 2500, seed=int(x))
for i, (x, y, st, nm, sk) in enumerate(CAMPS):
    t = tower(x, y, st, nm, None, sk, (0, 0), rnd.uniform(-5, 5), seed=700 + i)
    rz = roof(t, (40, 32) if st == "Brut" else (34, 26), 0)
    P("Environment/Kindle/Barrel_Burn", (t.x - 4, t.y - 3, rz))
    H.flame((t.x - 1, t.y - 4, rz), 1.1, 4500, seed=i)
    P(OB + rnd.choice(["Babel_Rooftop_Water_Tank", "Babel_Rooftop_Antenna", "Babel_Rooftop_Stair_Hut"]), (t.x + 8, t.y + 6, rz), (0, 0, rnd.uniform(0, 360)))
    P(OB + "Babel_Rooftop_AC_Unit", (t.x - 9, t.y + 7, rz), (0, 0, 90))
    if i == 0:
        FG_ROOF = (t, rz)
H.lamp((mid.x, mid.y, mid.z + 3), "ffb347", 600, 0.5, False, "JibLantern")
S.glow_orb((mid.x, mid.y, mid.z + 2.5), 0.35, "ffd27a", 20)
P(MB + "Spire_Gargoyle", (NB_T.x - 18, NB_T.y - 13, NBZ + 2.6), (0, 0, 200))
P(MB + "Spire_Gargoyle", (-24 + 6.5, -6.5, 45.3), (0, 0, 190), 1.0)
P(MB + "Cable_Serpent", (NB_T.x + 14, NB_T.y + 8, NBZ), (0, 0, 120))
P(MB + "Crane_Stalker", (30, -105, -3.0), (0, 0, 150))
P(MB + "Crane_Stalker", (-46, -96, -3.2), (0, 0, 210))
for (x, y) in ((-26, -80), (18, -72), (-8, -118)):
    P(MB + "Drowned_Commuter", (x, y, -2.2), (0, 0, rnd.uniform(140, 220)))
P(MB + "Faceless_Clerk", (RB_T.x + 12, RB_T.y + 2, RBZ), (0, 0, 150))
t_, rz_ = FG_ROOF
P("NPCs/Lamplighter_Male", (t_.x + 10, t_.y - 6, rz_), (0, 0, H.face(1, -0.2)))

# ---------------------------------------------------------------- sky, light, haze
vol = H.world(glow_dir=(math.sin(math.radians(WOUND_AZ)), math.cos(math.radians(WOUND_AZ))), glow_strength=0.25,
              fog_density=0.00024, fog_hex="7d8792", fog_end=3600)
H.moonlight(2.4, 30, cascade_dist=500)
S.sun(292, 55, 0.2, "8090b0", 10, "SkyFill").data.use_shadow = False
H.ground_haze((100, 150, -5), (3000, 3000), 45, 0.0035, "93a0a8", falloff=2.2)
kp = H.dirvec(KINDLE_AZ) * 3000
S.glow_orb((kp.x, kp.y, 125), 3.0, "ffc46b", 40)

print("BUILD", round(time.time() - t0, 1))
for sh in SHOTS:
    if sh == "A":
        cam = (CAM_A[0], CAM_A[1], 44)
        look = (cam[0] + 400 * math.sin(math.radians(102)), cam[1] + 400 * math.cos(math.radians(102)), 44)
        H.moon(cam, el=27, distance=2600, scale=8.5)
        hl = H.halo((kp.x, kp.y, 125), cam, 30, "ffb347", 3.0, 2.4)
        H.shot(OUTD + NAME + "_A.png", cam, look, 24, 1.3, PREVIEW, fog_vol=vol, fog_density=0.00024, shift_y=0.12)
        H.remove(hl)
    elif sh == "B":
        cam = (RB_T.x - 1, RB_T.y - 4, RBZ + 6.0)
        look = (cam[0] + 120 * math.sin(math.radians(24)), cam[1] + 120 * math.cos(math.radians(24)), cam[2] + 14)
        H.moon(cam)
        g = H.horizon_glow(cam, WOUND_AZ, 5000, 7000, 560, "fff1c1", 1.1, base_z=-40, power_z=2.8)
        isl = H.skyfall_isles(cam, WOUND_AZ, 4800, 1400, 700, 6, (3.5, 6))
        H.shot(OUTD + NAME + "_B.png", cam, look, 24, 1.35, PREVIEW, fog_vol=vol, fog_density=0.00024)
        H.remove([g] + isl)
    elif sh == "C" and (PREVIEW or H.c_allowed()):
        cam = (-28, -165, 7)
        look = (8, 20, 34)
        H.moon(cam)
        g = H.horizon_glow(cam, WOUND_AZ, 5000, 7000, 560, "fff1c1", 1.1, base_z=-40, power_z=2.8)
        isl = H.skyfall_isles(cam, WOUND_AZ, 4800, 1400, 700, 6, (3.5, 6))
        H.shot(OUTD + NAME + "_C.png", cam, look, 30, 1.35, PREVIEW, fog_vol=vol, fog_density=0.00026)
        H.remove([g] + isl)
    print("SHOT", sh, round(time.time() - t0, 1))
print("TOTAL", round(time.time() - t0, 1))
