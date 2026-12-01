"""12 Starfall Rifts - a tear in the air opened over a flooded avenue of Old Babel (map ~(-3500, 1200)).
Run: xvfb-run -a blender -b --factory-startup --python 12_starfall_rifts.py -- A [quick]
A/B: the avenue, camera facing north (the Wound glows NNE on the horizon, az ~29 deg from Old Babel).
C: inside the rift - a black void holding torn-off fragments of the region it opened in.
"""
import sys, math, os, time, random
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source/scenes/locations")
from scenes import scene_kit as S
import endgame_kit as E
from mathutils import Vector, Matrix, Euler

t0 = time.time()
FOLDER = "12_Starfall_Rifts"
SH = E.shot_arg("A")
QUICK = E.quick()
RF = "Environment/Starfall_Rifts/"
OB = "Environment/Old_Babel/"
SC = "Environment/Skyscrapers/"
GT = "Environment/Graveyard_of_Trucks/"
MB = "Monsters/Old_Babel/"
SK = "Environment/Skyfall_Isles/"
TEAR, TEAR_S, DEBRIS = RF + "Starfall_Rift_Tear", RF + "Starfall_Rift_Tear_Small", RF + "Starfall_Rift_Debris_Cluster"
WHITE, SILVER, DUST, GOLD = "ffffff", "9cc7ff", "c9d8ff", "fff1c1"
WOUND_DIR = (0.485, 0.875)   # from Old Babel the Wound lies at azimuth ~29 deg

S.new_scene()
for rel, g in [(TEAR, 18), (TEAR_S, 18), (DEBRIS, 14), (MB + "Faceless_Clerk", 8), (MB + "Spire_Gargoyle", 8),
               (MB + "Cable_Serpent", 8), (SK + "Skyfall_Floating_Isle_Large", 0.0), (SK + "Skyfall_Floating_Isle_Medium", 0.0),
               ("Monsters/The_Wound/Unwritten_Knight", 10)]:
    E.preload(rel, g)
rnd = random.Random(12)
VOID = E.void_mat()


def rift(loc, sc=1.0, rz=0.0, rx=0.0, small=False, light=1.0):
    S.place(TEAR_S if small else TEAR, loc, (rx, 0, rz), sc)
    # the void core: a black lens just inside the white edge (keeps it a hole whatever the lighting)
    core = E.sphere(loc, 1.0, VOID, "RiftCore", segs=24, scale=(2.6 * sc * (0.55 if small else 1), 0.35 * sc, 6.4 * sc * (0.55 if small else 1)))
    core.rotation_euler = Euler((math.radians(rx), 0, math.radians(rz)))
    if light:
        E.lamp(loc, WHITE, 6e4 * light * sc * sc, 2 * sc, "RiftWhite", vol=1.0)
        for s in (-1, 1):
            off = Vector((s * 7 * sc, 0, s * 2 * sc))
            off.rotate(Euler((0, 0, math.radians(rz))))
            E.lamp(tuple(Vector(loc) + off), SILVER, 2.5e4 * light * sc * sc, 3 * sc, "RiftBlue", vol=0.8)


def tower(x, y, mods, tilt=(0, 0), rz=0.0, sink=10.0, h=26.0, sc=1.0):
    """Stack skyscraper modules (bottom-pivoted, 26 studs per storey block) leaning by tilt=(rx, ry) degrees."""
    rot = Euler((math.radians(tilt[0]), math.radians(tilt[1]), math.radians(rz)))
    m = rot.to_matrix()
    for k, rel in enumerate(mods):
        off = m @ Vector((0, 0, k * h * sc))
        S.place(SC + rel, (x + off.x, y + off.y, -sink + off.z), (tilt[0], tilt[1], rz), sc)


def street():
    S.water(size=(6000, 6000), loc=(0, 0, 0), hexcol="10171a", rough=0.035, ripple=0.06)
    # ---- the elevated highway running up the avenue (deck surface ~26)
    dk = OB + "Babel_Highway_Deck_Straight"
    tz = E.top_z(dk, 0, 0) or 6.0
    mn, mx = E.bbox(dk)
    deck_base = 26.0 - tz
    for i, y in enumerate(range(-200, 400, 40)):
        S.place(dk, (0, y, deck_base), (0, 0, 0))
        S.place(OB + "Babel_Highway_Pier", (0, y - 20, deck_base + mn.z - 33.4 + 0.5), (0, 0, 0))
    S.place(OB + "Babel_Highway_Deck_Broken", (0, 400, deck_base), (0, 0, 0))
    # ---- old-world traffic frozen on the deck
    for (x, y, rz, rel) in [(-6, -20, 4, "Truck_Cab_Sleeper"), (7, 30, 178, "Bus_City"), (-7, 85, -6, "Trailer_Box"),
                            (6, 150, 186, "Crushed_Car_Block"), (-5, 180, 12, "Crushed_Car_Block"), (7, -90, 172, "Truck_Cab_Cabover_Tilted"),
                            (-6, -140, 2, "Crushed_Car_Block")]:
        S.place(GT + rel, (x, y, 26.0 - 0.2), (0, 0, rz), 1.0)
    # ---- avenue walls: leaning tower stacks, lower floors flooded
    G = ["Sky_Glass_Base", "Sky_Glass_Mid_Intact", "Sky_Glass_Mid_Damaged", "Sky_Glass_Mid_Intact", "Sky_Glass_Mid_Sheared", "Sky_Glass_Top_Broken"]
    Dc = ["Sky_Deco_Base", "Sky_Deco_Mid_Intact", "Sky_Deco_Mid_Damaged", "Sky_Deco_Mid_Setback", "Sky_Deco_Mid_Intact", "Sky_Deco_Top_Crown"]
    B = ["Sky_Brut_Base", "Sky_Brut_Mid_Intact", "Sky_Brut_Mid_Damaged", "Sky_Brut_Mid_Collapsed", "Sky_Brut_Top_Broken"]
    Rs = ["Sky_Resi_Base", "Sky_Resi_Mid_Intact", "Sky_Resi_Mid_Damaged", "Sky_Resi_Top_Broken"]
    Sk = ["Sky_Skel_Base", "Sky_Skel_Mid_Intact", "Sky_Skel_Mid_Damaged", "Sky_Skel_Top_Broken"]
    kinds = [G, Dc, B, Rs, Sk]
    for side in (-1, 1):
        y = -260
        k = 0 if side < 0 else 2
        while y < 560:
            kind = kinds[k % len(kinds)]
            n = rnd.randint(3, len(kind))
            mods = [kind[0]] + [kind[1 + (j % (len(kind) - 2))] for j in range(n - 2)] + [kind[-1]]
            x = side * rnd.uniform(62, 74)
            lean = (rnd.uniform(-3, 3), side * rnd.uniform(2, 8)) if rnd.random() < 0.6 else (0, 0)
            tower(x, y, mods, lean, rz=rnd.choice([0, 90, 180, 270]) + rnd.uniform(-4, 4), sink=rnd.uniform(6, 14))
            y += rnd.uniform(50, 62)
            k += 1
    # ---- the drowned skyline behind: leaning giants
    for (x, y, rz, rel, tilt) in [(-260, 900, 20, "Sky_Skyline_Tired_Giants", (0, 0)), (230, 780, -10, "Sky_Skyline_Leaning", (0, 0)),
                                  (40, 1300, 35, "Sky_Skyline_Snapped", (0, 0)), (-520, 1250, 5, "Sky_Skyline_Flooded", (0, -6)),
                                  (480, 1150, 60, "Sky_Skyline_Glass", (4, 0)), (-80, 1700, 0, "Sky_Skyline_Deco", (0, 3)),
                                  (650, 1700, 10, "Sky_Skyline_Skeleton", (-3, 5)), (-760, 800, 30, "Sky_Skyline_Glass_Fused", (0, 0)),
                                  (300, 1900, 0, "Sky_Skyline_Spire", (0, -4)), (-400, 2100, 0, "Sky_Skyline_Brutalist", (5, 0))]:
        S.place(SC + rel, (x, y, -12), (tilt[0], tilt[1], rz), 1.0)
    # ---- rooftops linked by a fallen crane and cables
    S.place(OB + "Babel_Crane_Jib_Bridge", (-8, 120, 98), (0, 6, 92), 1.6)
    S.place(OB + "Babel_Cable_Line", (0, 60, 60), (0, 0, 90), 1.7)
    S.place(OB + "Babel_Cable_Line", (0, 260, 78), (0, 0, 84), 1.7)
    # ---- the Skyfall Isles as dark shapes over the Wound's glow (NNE horizon)
    for i, (d, z, sc) in enumerate([(6400, 520, 12), (6800, 760, 16), (6200, 380, 9), (7000, 600, 11), (6600, 950, 14)]):
        a = math.radians(29 + (i - 2) * 2.2)
        S.place(SK + ("Skyfall_Floating_Isle_Large" if i % 2 == 0 else "Skyfall_Floating_Isle_Medium"),
                (d * math.sin(a), d * math.cos(a), z), (0, 0, i * 70), sc)
    S.night_sky(zenith="06070a", horizon="22252b", glow_dir=WOUND_DIR, glow_hex=GOLD, glow_strength=0.9, glow_width=0.22)
    S.fog(0.0009, "8e949c", anisotropy=0.5, end=2600)


RIFT = (0.0, 238.0, 52.0)


def the_rift():
    rift(RIFT, 2.1, rz=0, light=1.0)
    rift((-26, 252, 86), 1.0, rz=20, rx=10, small=True, light=0.6)
    rift((30, 226, 34), 0.8, rz=-25, rx=-8, small=True, light=0.6)
    for (dx, dz, sc, rz) in [(-22, 6, 1.7, 0), (24, -8, 1.5, 120), (4, 26, 1.3, 240), (-8, -20, 1.2, 60)]:
        S.place(DEBRIS, (RIFT[0] + dx, RIFT[1] + rnd.uniform(-8, 8), RIFT[2] + dz), (rnd.uniform(-20, 20), rnd.uniform(-20, 20), rz), sc)
    # the Forgotten walking out of it onto the highway
    for (x, y) in [(-4, 214), (5, 205), (-1, 196), (8, 188)]:
        S.place(MB + "Faceless_Clerk", (x, y, 26.0 - 0.2), (0, 0, rnd.uniform(-20, 20)), 1.0)
    S.place(MB + "Spire_Gargoyle", (18, 214, 56), (10, 0, -20), 1.0)
    S.place(MB + "Cable_Serpent", (-8, 226, 26.0), (0, 0, 20), 1.0)


def shot_A():
    street()
    the_rift()
    S.place("NPCs/Lamplighter_Male", (2, 120, 25.8), (0, 0, 180), 1.0)
    S.place("NPCs/Lamplighter_Female", (-5, 112, 25.8), (0, 0, 188), 1.0)
    cam = Vector((-26, -150, 64))
    S.broken_moon(cam_loc=tuple(cam), az=112.5, el=30, distance=5000, scale=23, light_energy=0.9)
    S.camera(tuple(cam), (6, 240, 50), lens=24)
    return 1.15


def shot_B():
    street()
    the_rift()
    # third-person player on the deck, walking up to the tear
    S.place("NPCs/Lamplighter_Female", (2.5, 172, 25.8), (0, 0, 180), 1.0)
    cam = Vector((5.5, 160, 26.0 + 6.0))
    S.broken_moon(cam_loc=tuple(cam), az=112.5, el=30, distance=5000, scale=23, light_energy=0.9)
    S.camera(tuple(cam), (0, 240, 44), lens=22)
    return 1.15


def shot_C():
    # inside: black void, fragments of Old Babel adrift, white-edged cracks, the way out
    S.night_sky(zenith="000000", horizon="020203", glow_strength=0.0)
    S.fog(0.0022, "c7d2e6", anisotropy=0.6, end=900)
    S.sun(112.5, 25, 0.12, "9fb3d6", 3.0, "VoidFill")
    exit_ = (6, 230, 46)
    rift(exit_, 3.2, rz=0, light=2.4)
    pieces = [OB + "Babel_Tower_Floor_Concrete", OB + "Babel_Tower_Floor_Bay", OB + "Babel_Tower_Floor_Corner",
              OB + "Babel_Tower_Floor_Flooded", OB + "Babel_Tower_Top_Broken", OB + "Babel_Highway_Deck_Broken",
              OB + "Babel_Rooftop_Stair_Hut", GT + "Bus_On_Side", GT + "Crushed_Car_Block", OB + "Babel_Rooftop_Water_Tank",
              SC + "Sky_Interior_Office_Floor_Wrecked"]
    # a drifting path of fragments toward the exit
    path = [(-6, 10, 0, 0), (14, 44, 6, 1), (-16, 78, 14, 2), (12, 112, 8, 3), (-8, 148, 22, 0), (20, 182, 30, 5),
            (-24, 196, 54, 4), (34, 150, 60, 10), (-40, 120, 40, 6), (44, 90, 24, 8), (-44, 40, 30, 9), (40, 20, 46, 7)]
    for i, (x, y, z, pi) in enumerate(path):
        tilt = (rnd.uniform(-10, 10), rnd.uniform(-10, 10)) if i else (0, 0)
        S.place(pieces[pi], (x, y, z), (tilt[0], tilt[1], rnd.uniform(0, 360) if i else 15), 1.0)
    # far fragments: upside-down towers, chunks of street drifting in the black
    for i in range(26):
        a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(120, 420)
        x, y, z = r * math.cos(a), 120 + r * math.sin(a), rnd.uniform(-120, 220)
        S.place(rnd.choice(pieces), (x, y, z), (rnd.uniform(0, 360), rnd.uniform(0, 360), rnd.uniform(0, 360)), rnd.uniform(0.8, 1.6))
    for i in range(30):
        a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(20, 300)
        S.place(DEBRIS, (r * math.cos(a), 110 + r * math.sin(a), rnd.uniform(-40, 140)),
                (rnd.uniform(0, 360), rnd.uniform(0, 360), rnd.uniform(0, 360)), rnd.uniform(0.8, 2.2))
    # cracks in the void (closing tears)
    for i in range(14):
        a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(40, 260)
        loc = (r * math.cos(a), 130 + r * math.sin(a), rnd.uniform(-10, 140))
        rift(loc, rnd.uniform(0.5, 1.4), rz=rnd.uniform(0, 360), rx=rnd.uniform(-40, 40), small=True, light=0.35 if i < 8 else 0)
    # what lives in here: blank Forgotten and region monsters, scaled to whoever entered
    for (x, y, z, rel, rz) in [(14, 44, 6, MB + "Faceless_Clerk", 190), (18, 50, 6, MB + "Faceless_Clerk", 170),
                               (-16, 78, 14, "Monsters/The_Wound/Unwritten_Knight", 200), (12, 112, 8, MB + "Cable_Serpent", 160),
                               (-8, 148, 22, "Monsters/The_Wound/Unwritten_Knight", 180)]:
        tz = E.top_z(pieces[[p[3] for p in path if (p[0], p[1]) == (x, y)][0]], 0, 0) or 0
        S.place(rel, (x, y, z + tz), (0, 0, rz - 180), 1.0)
    S.place(MB + "Spire_Gargoyle", (-30, 100, 60), (15, 0, 140), 1.2)
    S.place(MB + "Spire_Gargoyle", (40, 160, 80), (-10, 10, 220), 1.0)
    # the player, just arrived
    tz0 = E.top_z(pieces[0], 0, 0) or 0
    S.place("NPCs/Lamplighter_Male", (-4, 14, tz0), (0, 0, 190), 1.0)
    S.camera((-14, -22, tz0 + 16), (4, 200, 40), lens=22)
    return 1.3


exp = {"A": shot_A, "B": shot_B, "C": shot_C}[SH]()
print("BUILD", SH, round(time.time() - t0, 1), flush=True)
path = E.out_path(FOLDER, SH)
if QUICK:
    path = f"/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/locart9/q_{FOLDER}_{SH}.png"
    S.render(path, res=(960, 540), samples=12, exposure=exp, bloom=0.1, vol_tile='16', vol_samples=24)
else:
    S.render(path, samples=24, exposure=exp, bloom=0.1)
print("TOTAL", SH, round(time.time() - t0, 1))
