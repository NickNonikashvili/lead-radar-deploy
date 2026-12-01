"""11 The Endless Descent - an infinite tower going down beneath the Wound (reserved place).
Run: xvfb-run -a blender -b --factory-startup --python 11_the_endless_descent.py -- A [quick]
Grid: 32-stud modules. Floor pitch 20 studs (2-stud slab + 18-stud walls). Floor N slab top at z = -20 N + 1.95.
A = the shaft from above, B = a Warden gate floor (every 10 floors), C = a Depth Lord arena (every 100 floors).
"""
import sys, math, os, time, random
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source/scenes/locations")
from scenes import scene_kit as S
import endgame_kit as E
from mathutils import Vector

t0 = time.time()
FOLDER = "11_The_Endless_Descent"
SH = E.shot_arg("A")
QUICK = E.quick()
D = "Environment/Endless_Descent/"
MD = "Monsters/Endless_Descent/"
SLAB, WALL, DOOR, GATE, STAIR, ARENA = (D + n for n in ("Descent_Floor_Slab", "Descent_Wall_Segment", "Descent_Wall_Doorway",
                                                         "Descent_Warden_Gate", "Descent_Stairwell",
                                                         "Descent_Depth_Lord_Arena_Centrepiece"))
FP, M, WALK = 20.0, 32.0, 1.95
AMBER, FIRE, GOLD, STAR, INK = "ffb347", "ffa21f", "fff1c1", "fff8e0", "6a5acd"

S.new_scene()
for rel, g in [(WALL, 10), (GATE, 16), (ARENA, 18), (MD + "Descent_Warden", 12), (MD + "The_Nameless", 14),
               ("Monsters/The_Wound/Unwritten_Knight", 10), ("Monsters/The_Wound/Starburnt_Hollowed", 12)]:
    E.preload(rel, g)
rnd = random.Random(11)


def wall(x, y, z, side, rel=WALL):
    """side: 'N','S','E','W' = which edge of the room the wall stands on; the decorated face looks into the room."""
    rz = {"N": 0, "S": 180, "W": 90, "E": -90}[side]
    return S.place(rel, (x, y, z), (0, 0, rz))


def room(nx, ny, z, height_rows=1, doors=(), gates=(), skip_slabs=(), ceiling=True, cx=0.0, cy=0.0, wall_lamps=True,
         lamp_e=2500.0, skip_walls=()):
    """Rectangular hall of nx x ny modules centred on (cx, cy); floor slab top at z + WALK.
    doors/gates: list of (side, index) bays. Returns the inner half extents."""
    hx, hy = nx * M / 2, ny * M / 2
    for i in range(nx):
        for j in range(ny):
            if (i, j) in skip_slabs:
                continue
            S.place(SLAB, (cx - hx + M / 2 + i * M, cy - hy + M / 2 + j * M, z))
    for row in range(height_rows):
        zz = z + WALK + row * 18.0
        for side, n in (("N", nx), ("S", nx), ("E", ny), ("W", ny)):
            for k in range(n):
                if (side, k) in skip_walls:
                    continue
                if side in "NS":
                    x = cx - hx + M / 2 + k * M
                    y = cy + (hy if side == "N" else -hy)
                else:
                    y = cy - hy + M / 2 + k * M
                    x = cx + (hx if side == "E" else -hx)
                if row == 0 and (side, k) in gates:
                    wall(x, y, zz, side, GATE)
                    continue
                if row == 1 and (side, k) in gates:
                    wall(x, y, zz + 6.7, side, WALL)
                    continue
                rel = DOOR if (row == 0 and (side, k) in doors) else WALL
                wall(x, y, zz, side, rel)
                if wall_lamps and rel == WALL and row == 0:
                    # sconce light (the sconce sits on the inner face, near the middle, ~11 up)
                    inward = {"N": (0, -1), "S": (0, 1), "E": (-1, 0), "W": (1, 0)}[side]
                    E.lamp((x + inward[0] * 4, y + inward[1] * 4, zz + 11), FIRE, lamp_e, 0.6, "Sconce", vol=0.6)
    if ceiling:
        zc = z + WALK + height_rows * 18.0
        for i in range(nx):
            for j in range(ny):
                if (i, j) in skip_slabs:
                    continue
                S.place(SLAB, (cx - hx + M / 2 + i * M, cy - hy + M / 2 + j * M, zc))
    return hx, hy


def shot_A():
    # the shaft: a 2x2-module open well ringed by 1-module ledges, walls on the outer 4x4 edge, 34 floors deep
    NF = 34
    well = {(1, 1), (1, 2), (2, 1), (2, 2)}
    lamps = 0
    for f in range(NF):
        z = -f * FP
        for i in range(4):
            for j in range(4):
                if (i, j) not in well:
                    S.place(SLAB, (-48 + i * M, -48 + j * M, z))
        zz = z + WALK
        for side in "NSEW":
            for k in range(4):
                if side in "NS":
                    x, y = -48 + k * M, (64 if side == "N" else -64)
                else:
                    x, y = (64 if side == "E" else -64), -48 + k * M
                rel = DOOR if (k + f + (side in "EW")) % 3 == 0 else WALL
                if f % 10 == 3 and side == "N" and k == 2:
                    rel = GATE
                wall(x, y, zz, side, rel)
                if rel == WALL and f < 12 and (k + f) % 2 == 0 and lamps < 90:
                    inward = {"N": (0, -1), "S": (0, 1), "E": (-1, 0), "W": (1, 0)}[side]
                    E.lamp((x + inward[0] * 4, y + inward[1] * 4, zz + 11), FIRE, 4000, 0.6, "Sconce", vol=0.5)
                    lamps += 1
        # a spiral stair in a corner, changing corner every floor
        c = [(-48, -48), (48, -48), (48, 48), (-48, 48)][f % 4]
        S.place(STAIR, (c[0] + 8 * (1 if c[0] < 0 else -1), c[1] + 8 * (1 if c[1] < 0 else -1), z + WALK - FP + 0.5), (0, 0, 90 * f))
        if f % 10 == 3:
            E.lamp((16, 54, zz + 14), STAR, 3e4, 2, "GateGlow", vol=0.8)
    # the Depth Lord arena glow far below
    E.lamp((0, 0, -NF * FP - 40), STAR, 4e6, 20, "DeepGlow", vol=1.0)
    E.glow_volume((0, 0, -NF * FP - 200), (70, 70, 260), GOLD, density=0.002, emission=0.03, fall=1.5, name="DeepVol")
    # the mouth above opens into the Wound: crater light falling in from above
    E.area_light((0, 0, 60), (0, 0, -400), size=120, energy=1.2e5, hexcol=GOLD, name="WoundAbove").data.volume_factor = 0.6
    # players at the brink of the top ledge
    S.place("NPCs/Lamplighter_Female", (-20, -34, WALK), (0, 0, 10), 1.0)
    S.place("NPCs/Lamplighter_Male", (-30, -38, WALK), (0, 0, -20), 1.0)
    S.place(MD + "Descent_Warden", (36, 46, -3 * FP + WALK), (0, 0, 180), 1.0)
    return dict(cam=(-12, -27, 24), look=(6, 8, -420), lens=17, exp=1.1, fog=0.0016)


def shot_B():
    # a Warden floor (floor 10, 20, 30 ...): double-height hall, the Warden Gate in the north wall
    hx, hy = room(5, 4, 0.0, height_rows=2, doors=[("E", 1), ("W", 2), ("S", 2)], gates=[("N", 2)],
                  skip_slabs=(), lamp_e=3500)
    # stairwell arriving from the floor above (south-west corner)
    S.place(STAIR, (-60, -42, WALK - 0.2), (0, 0, 0))
    # the Warden before the gate, Deep monsters waiting along the walls
    S.place(MD + "Descent_Warden", (2, hy - 22, WALK), (0, 0, 0), 1.0)
    for (x, y, rz, rel) in [(-46, 30, 200, "Monsters/The_Wound/Unwritten_Knight"), (44, 26, 160, "Monsters/The_Wound/Unwritten_Knight"),
                            (-30, 44, 190, "Monsters/The_Wound/Starburnt_Hollowed"), (30, 40, 170, "Monsters/The_Wound/Starburnt_Hollowed"),
                            (58, 2, 120, "Monsters/The_Wound/Unwritten_Knight")]:
        S.place(rel, (x, y, WALK), (0, 0, rz - 180), 1.0)
    E.darken("Monsters/The_Wound/Unwritten_Knight", 0.5)
    E.darken("Monsters/The_Wound/Starburnt_Hollowed", 0.45)
    # player
    S.place("NPCs/Lamplighter_Female", (5, -40, WALK), (0, 0, 175), 1.0)
    # gate light: braziers + sigil
    E.lamp((-12, hy - 6, WALK + 25), FIRE, 2.2e4, 1, "Brazier", vol=0.8)
    E.lamp((12, hy - 6, WALK + 25), FIRE, 2.2e4, 1, "Brazier", vol=0.8)
    E.lamp((0, hy - 9, WALK + 9), STAR, 3e4, 3, "Sigil", vol=0.8)
    E.lamp((2, hy - 18, WALK + 12), INK, 3e3, 1, "WardenLantern", vol=0.5)
    return dict(cam=(7, -hy + 12, WALK + 6), look=(0, hy, WALK + 13), lens=22, exp=1.35, fog=0.004)


def shot_C():
    # Depth Lord arena (floor 100, 200 ...): 7x7 module hall, walls 2 rows high, open to the dark above
    hx, hy = room(7, 7, 0.0, height_rows=2, doors=[("S", 3), ("E", 3), ("W", 3)], gates=[("N", 3)],
                  ceiling=False, lamp_e=6000)
    S.place(ARENA, (0, 0, WALK), (0, 0, 0), 1.0)
    # the Depth Lord: The Nameless (rotation this century), behind the spire facing the challengers
    S.place(MD + "The_Nameless", (0, 46, WALK), (0, 0, 0), 1.0)
    S.place("NPCs/Lamplighter_Female", (-14, -30, WALK), (0, 0, 170), 1.0)
    S.place("NPCs/Lamplighter_Male", (-4, -34, WALK), (0, 0, 190), 1.0)
    # light: spire seams, back-wall braziers to silhouette the Lord, cold void edge
    E.lamp((0, 0, WALK + 14), STAR, 4e4, 2, "Spire", vol=0.7)
    E.lamp((0, 3, WALK + 2), "ffffff", 6e3, 4, "VoidEdge", vol=0.2)
    for x in (-60, -20, 20, 60):
        E.lamp((x, hy - 10, WALK + 22), FIRE, 4e4, 3, "BackWall", vol=0.9)
    E.area_light((0, -40, 160), (0, 10, 0), size=60, energy=2.5e5, hexcol="c9d0e0", name="HighCold").data.volume_factor = 1.0
    return dict(cam=(-52, -98, WALK + 15), look=(2, 22, WALK + 17), lens=22, exp=1.3, fog=0.003)


# the three spaces are built far apart (no shadows on lamps, so keep their light out of each other's reach)
S.night_sky(zenith="030304", horizon="050505", glow_strength=0.0)
S.fog(0.003, "7a7168", anisotropy=0.35, end=1300)
specs = []
for name, fn, off in (("A", shot_A, (0, 0, 0)), ("B", shot_B, (9000, 0, 0)), ("C", shot_C, (18000, 0, 0))):
    with E.Track() as t:
        sp = fn()
    o = Vector(off)
    for ob in t.objs:
        ob.location = ob.location + o
    sp["cam"] = tuple(Vector(sp["cam"]) + o)
    sp["look"] = tuple(Vector(sp["look"]) + o)
    specs.append((name, sp))
print("BUILD", round(time.time() - t0, 1), flush=True)
ONLY = [a for a in sys.argv[sys.argv.index("--") + 1:] if a in ("A", "B", "C")] if "--" in sys.argv else []
E.run_shots(FOLDER, [sp for sp in specs if not ONLY or sp[0] in ONLY], t0=t0)
print("TOTAL", round(time.time() - t0, 1))
