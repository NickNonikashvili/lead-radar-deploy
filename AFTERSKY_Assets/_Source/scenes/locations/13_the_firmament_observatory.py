"""13 The Firmament Observatory - the hidden, shielded hall of the Firmament Engine (Grade ??? finale, reserved place).
Run: xvfb-run -a blender -b --factory-startup --python 13_the_firmament_observatory.py -- A [quick]
Hall centre at the origin. 8 sectors rotated 0..315 deg about the centre; sector 0 faces -Y (south) and holds the
Great Doors. Floor top z=1.0, dais top z=2.2, dome springs at z=24 (apex ~63). No windows: the observatory was shielded.
A = The Last Night (the Unwritten bursts in), B = the Stray arrives (Wren at the Engine), C = the empty chair (Worthy).
"""
import sys, math, os, time, random
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source/scenes/locations")
from scenes import scene_kit as S
import endgame_kit as E
from mathutils import Vector

t0 = time.time()
FOLDER = "13_The_Firmament_Observatory"
SH = E.shot_arg("A")
QUICK = E.quick()
LM = "Environment/Landmarks/Firmament_Observatory_"
GU = "Missions/Grade_Unknown/"
ENGINE, UNW, NOTE = GU + "Firmament_Engine", GU + "The_Unwritten", GU + "Witness_Note"
STAR, GOLD, WHITE, INK = "fff8e0", "fff1c1", "ffffff", "6a5acd"

S.new_scene()
for rel, g in [(LM + "Dome_Lower_Sector", 16), (LM + "Dome_Upper_Sector", 16), (ENGINE, 14), (UNW, 40), ("NPCs/Wren", 10)]:
    E.preload(rel, g)
rnd = random.Random(13)

# ---------------- the hall
for k in range(8):
    rz = 45 * k
    S.place(LM + "Floor_Sector", (0, 0, 0), (0, 0, rz))
    S.place(LM + ("Great_Doors" if k == 0 else "Wall_Sector"), (0, 0, 0), (0, 0, rz))
    S.place(LM + "Dome_Lower_Sector", (0, 0, 24), (0, 0, rz))
    S.place(LM + "Dome_Upper_Sector", (0, 0, 24), (0, 0, rz))
S.place(LM + "Engine_Dais", (0, 0, 0), (0, 0, 0))
S.place(ENGINE, (0, 0, 2.2), (0, 0, 0))
print("ENGINE HITS centre", E.hits_z(ENGINE, 0, 0), "front", E.hits_z(ENGINE, 0, -1.5), "back", E.hits_z(ENGINE, 0, 1.5))

# light: the Engine's stored stars, a few still-lit stars in the dome, cold void light at the doors
E.lamp((0, 0, 9), STAR, 2.2e4, 3, "EngineGlow", vol=0.9, shadow=True)
E.lamp((0, 0, 3.5), GOLD, 5e3, 3, "EngineLow", vol=0.4)
for k in range(8):
    a = math.radians(45 * k + 22.5)
    E.lamp((30 * math.cos(a), 30 * math.sin(a), 30), "e8ecff", 2.5e3, 4, "DomeStar", vol=0.2)
S.night_sky(zenith="020203", horizon="040405", glow_strength=0.0, strength=1.0)
S.fog(0.006, "b8b2a6", anisotropy=0.45, end=200)


def blank(rel):
    """'Blank Forgotten': any monster with its details erased."""
    E.override_body(rel, E.solid_mat("d9d4c8", 0.95, name="Blank_" + rel.split("/")[-1]))
    E.set_glow(rel, 6.0, WHITE)


def unwritten_flood(n=10):
    # the Great Doors burst (phase 1): the Unwritten and a tide of blank shapes pour in from the south
    S.place(UNW, (0, -31, 1.0), (0, 0, 180), 1.0)
    rels = ["Monsters/The_Wound/Unwritten_Knight", "Monsters/The_Wound/Starburnt_Hollowed", "Monsters/Old_Babel/Faceless_Clerk",
            "Monsters/The_Wound/Crater_Wyrm", "Monsters/Graveyard_of_Trucks/" + "Rust_Hound"]
    rels = [r for r in rels if os.path.exists(os.path.join(S.ROOT, r))]
    for r in rels:
        blank(r)
    for i in range(n):
        x = rnd.uniform(-12, 12); y = rnd.uniform(-34, -22)
        if abs(x) < 4 and y < -27:
            continue
        S.place(rnd.choice(rels), (x, y, 1.0), (0, 0, 180 + rnd.uniform(-30, 30)), 1.0)
    # black light with a white edge spilling through the doorway
    E.area_light((0, -46, 12), (0, 0, 6), size=14, energy=2.5e4, hexcol=WHITE, name="DoorVoidEdge").data.volume_factor = 1.0
    E.lamp((0, -33, 8), WHITE, 6e3, 1, "UnwrittenEdge", vol=0.6)


def wren(loc, rz, alpha=0.5, strength=3.0):
    E.override_body("NPCs/Wren", E.light_figure_mat(GOLD, strength, alpha, "WrenLight"))
    S.place("NPCs/Wren", loc, (0, 0, rz), 1.0)
    E.lamp((loc[0], loc[1], loc[2] + 3.5), GOLD, 1.5e3, 1.5, "WrenGlow", vol=0.5)


def shot_A():
    unwritten_flood(12)
    wren((3.5, -8.6, 2.2), 15, 0.55, 3.5)
    S.place("NPCs/Lamplighter_Female", (-5, -15, 1.0), (0, 0, 0), 1.0)   # the Stray, guarding the Engine
    return dict(cam=(23, 19, 13), look=(-5, -36, 13), lens=16, exp=1.25, gtao=2.0)


def shot_B():
    wren((0, -9.6, 2.2), 0, 0.6, 3.0)
    S.place("NPCs/Lamplighter_Male", (2.2, -24, 1.0), (0, 0, 180), 1.0)   # the Stray (third person)
    return dict(cam=(3.5, -33, 7.0), look=(0, 0, 15), lens=17, exp=1.3, gtao=2.0)


def shot_C():
    # after the first Witness: the light has gone, the chair is empty, a folded note waits on the seat
    hits = [z for z in E.hits_z(ENGINE, 0, -0.6) if 2.6 < z < 7.5]
    seat = (hits[-1] if hits else 4.2) + 2.2
    print("SEAT", seat)
    S.place(NOTE, (0.2, -0.6, seat + 0.02), (0, 0, 20), 1.0)
    E.lamp((0, -2.5, seat + 2.5), WHITE, 60, 0.3, "NoteKey", vol=0.0)
    E.lamp((-1, -6, 14), "e8ecff", 900, 2, "LoneStar", vol=0.4)
    E.lamp((-6, -12, 9), "aab6d0", 500, 3, "ColdFill", vol=0.1)
    return dict(cam=(-5.2, -9.5, seat + 3.2), look=(0.1, -0.4, seat + 0.6), lens=32, exp=0.6, gtao=2.0)


groups, specs = {}, []
for name, fn in (("A", shot_A), ("B", shot_B), ("C", shot_C)):
    with E.Track() as t:
        sp = fn()
    groups[name] = t.objs
    specs.append((name, sp))


def only(name):
    def f():
        for k, objs in groups.items():
            E.show(objs, k == name)
    return f


import bpy


def dim_for_c():
    only("C")()
    # after the first Witness the Engine is dark: stored stars dimmed, its lamps out
    E.set_glow(ENGINE, 0.6)
    for n in ("EngineGlow", "EngineLow"):
        ob = bpy.data.objects.get(n)
        if ob:
            ob.hide_render = True


for name, sp in specs:
    sp["pre"] = only(name) if name != "C" else dim_for_c
print("BUILD", round(time.time() - t0, 1), flush=True)
ONLY = [a for a in sys.argv[sys.argv.index("--") + 1:] if a in ("A", "B", "C")] if "--" in sys.argv else []
E.run_shots(FOLDER, [sp for sp in specs if not ONLY or sp[0] in ONLY], t0=t0)
print("TOTAL", round(time.time() - t0, 1))
