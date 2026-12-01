"""04 The Underway: the old metro under everything. A dead station (under Kindle) with the Last Train coming in,
and the flooded Victorian theater off one of the lines. Renders shots A, B, C.

  xvfb-run -a blender -b --factory-startup --python 04_the_underway.py -- [A B C] [--preview]
"""
import sys, math, random, time
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source/scenes/locations")
import bpy
from scenes import scene_kit as S
import locart_helpers_01_04 as H
from mathutils import Vector

t0 = time.time()
SHOTS, PREVIEW = H.args()
NAME = "04_The_Underway"
OUTD = f"{H.OUT}/{NAME}/"
U = "Environment/Underway/"
LM = "Environment/Landmarks/"
MU = "Monsters/Underway/"
rnd = random.Random(4)
S.new_scene()


def P(rel, loc, rot=(0, 0, 0), scale=1.0):
    return S.place(rel, loc, rot, scale)


conc = H.mat_solid("3a3936", 0.95)
conc2 = H.mat_solid("2b2a28", 0.95)
tile = H.mat_solid("8d8778", 0.6)
Y0, Y1 = -132, 132                      # station length (platform modules every 24)
TX = 10.0                               # track centres at x = +-10
PE = 15.2                               # platform edges at x = +-15.2, back walls at +-27.2

# ---------------------------------------------------------------- the station box
for y in range(Y0 + 12, Y1, 24):
    P(U + "Underway_Platform_Straight", (PE, y, 0), (0, 0, 0))
    P(U + "Underway_Platform_Straight", (-PE, y, 0), (0, 0, 180))
    P(U + "Underway_Station_Wall_Tiled", (PE + 12, y, 4.2), (0, 0, 0))
    P(U + "Underway_Station_Wall_Tiled", (-PE - 12, y, 4.2), (0, 0, 180))
for y in range(Y0 - 12, Y1 + 120, 24):
    for x in (TX, -TX):
        P(U + "Underway_Track_Straight", (x, y, 0), (0, 0, 0))
H.mesh_box((60, 300, 1.0), (0, 0, -0.5), mat=conc2, name="TrackBed")
H.mesh_box((62, 290, 2.0), (0, 0, 21.0), mat=conc, name="Ceiling")
for y in range(Y0, Y1 + 1, 24):                     # central pillars + ceiling beams
    H.mesh_box((2.4, 2.4, 20), (0, y, 10), mat=tile, name="Pillar")
    H.mesh_box((56, 2.0, 1.6), (0, y, 19.4), mat=conc, name="Beam")
H.mesh_box((60, 2, 22), (0, Y0 - 13, 10), mat=conc, name="SouthWall")
# north headwall round the two tunnel bores
for x0, x1 in ((-31, -19.4), (-0.6, 0.6), (19.4, 31)):
    H.mesh_box((x1 - x0, 3, 22), ((x0 + x1) / 2, Y1 + 1.5, 10), mat=conc, name="Headwall")
H.mesh_box((62, 3, 6), (0, Y1 + 1.5, 19), mat=conc, name="HeadwallTop")
for x in (TX, -TX):
    for k in range(5):
        P(U + "Underway_Tunnel_Straight", (x, Y1 + 15 + 24 * k, -2.6), (0, 0, 0))
# stairs up at the south end of the east platform, signs, furniture
P(U + "Underway_Platform_Stairs", (PE + 6, Y0 + 2, 4.2), (0, 0, 180))
for y in range(Y0 + 30, Y1 - 10, 48):
    for side in (1, -1):
        P(U + "Underway_Sign_Hanging", (side * (PE + 4), y, 18.6), (0, 0, 0))
        P(U + "Underway_Bench", (side * (PE + 9.5), y + 12, 4.2), (0, 0, 90 * side))
for side in (1, -1):
    P(U + "Underway_Sign_Line_Map", (side * (PE + 10.8), -40, 4.2), (0, 0, 90 * side))
    P(U + "Underway_Ticket_Machine", (side * (PE + 10.6), -84, 4.2), (0, 0, 90 * side))
    P(U + "Underway_Ticket_Machine", (side * (PE + 10.6), -80, 4.2), (0, 0, 90 * side))
    for k in range(4):
        P(U + "Underway_Turnstile", (side * (PE + 2 + 3.2 * k), -108, 4.2), (0, 0, 0))
    P(U + "Underway_Maintenance_Ladder", (side * (PE + 11.4), 60, 4.2), (0, 0, 90 * side))
for (x, y) in ((PE + 6, -20), (-PE - 6, 34), (PE + 4, 70)):
    P(U + "Underway_Floor_Grate", (x, y, 4.21))
# rubble, puddles in the track pit
for i in range(30):
    x = rnd.choice((-1, 1)) * rnd.uniform(1, 14)
    y = rnd.uniform(Y0, Y1)
    H.mesh_box((rnd.uniform(0.8, 3), rnd.uniform(0.8, 3), rnd.uniform(0.4, 1.4)), (x, y, 0.3), (rnd.uniform(0, 20), rnd.uniform(0, 20), rnd.uniform(0, 90)), conc, "Rubble")
pud = S.water((26, 70), (0, 40, 0.35), "141b1e", 0.04, "Puddle", 0.08)

# ---------------------------------------------------------------- trains
# dead metro train on the east track, doors jammed open
P(U + "Underway_Metro_Cab_Car", (TX, -96, 1.3), (0, 0, 0))
for k in range(3):
    P(U + "Underway_Metro_Carriage", (TX, -56 + 40 * k, 1.3), (0, 0, 0))
# the Last Train bursting out of the north tunnel on the west track (region boss, silver-blue ghost light)
P(MU + "The_Last_Train_Locomotive", (-TX, 112, 1.3), (0, 0, 0))
P(MU + "The_Last_Train_Carriage", (-TX, 152, 1.3), (0, 0, 0))
H.lamp((-TX, 88, 8), "a9c8ff", 30000, 3, True, "GhostHead")
H.lamp((-TX, 120, 20), "8fb4ff", 12000, 6, False, "GhostSteam")
H.halo((-TX, 92, 9), (0, -138, 13), 26, "b8d4ff", 1.2, 2.0, "GhostHalo")
P(U + "Underway_Maintenance_Locomotive", (TX, 150, 1.3), (0, 0, 180))

# ---------------------------------------------------------------- light: dead lamps, a few that remain, moon shafts
H.lamp((PE + 10, 60, 12), "ff3b3b", 900, 0.4, False, "Emergency")
S.glow_orb((PE + 11.3, 60, 12), 0.35, "ff3b3b", 20)
H.lamp((-PE - 10, -30, 12), "ff3b3b", 700, 0.4, False, "Emergency2")
S.glow_orb((-PE - 11.3, -30, 12), 0.35, "ff3b3b", 20)
for (x, y) in ((PE + 9, -60), (-PE - 8, 10), (PE + 7, 24), (PE + 9.3, -110), (-PE - 9, -96)):   # Strays' lanterns
    S.glow_orb((x, y, 6.0), 0.35, "ffb347", 24)
    H.lamp((x, y, 6.5), "ffa040", 1200, 0.3, False, "Lantern")
for (y, x) in ((-70, 4.0), (-6, -8.0), (52, 6.0), (100, -2.0)):     # vent shafts: thin moonlight through grates
    H.mesh_box((7, 7, 2.3), (x, y, 21.0), mat=H.mat_emit("3a4866", 1.6, "Grate"), name="Shaft")
    S.spot((x, y, 19.6), (x + 0.6, y + 1.5, 0), "b8c6e0", 20000, 24, "MoonShaft").data.spot_blend = 0.5
for y in range(Y0 + 6, Y1, 24):
    H.lamp((0, y, 15), "6a7690", 1600, 3, False, "Ambient")

# ---------------------------------------------------------------- the Forgotten and Ashborn
P(MU + "Stationmaster", (-PE - 5, 58, 4.2), (0, 0, 190))
P(MU + "Signal_Wraith", (PE + 5, 88, 4.2), (0, 0, 175))
P(MU + "Train_Ghoul", (-PE - 3, 20, 4.2), (0, 0, 160))
P(MU + "Train_Ghoul", (-PE - 7, 12, 4.2), (0, 0, 200))
P(MU + "Train_Ghoul", (PE + 2.6, 30, 4.2), (0, 0, 240))
P(MU + "Tunnel_Rat_Swarm", (TX - 1, -20, 0.6), (0, 0, 30))
P(MU + "Tunnel_Rat_Swarm", (PE + 6, -44, 4.2), (0, 0, 150))
for (x, y) in ((-3, -40), (5, 20), (-6, 76)):
    P(MU + "Echo_Bat", (x, y, 18.4), (180, 0, rnd.uniform(0, 360)))

# ---------------------------------------------------------------- the flooded Victorian theater (off the line, x=600)
TH = Vector((600, 0, 0))
P(LM + "Underway_Flooded_Theater_Stage", (TH.x, TH.y, 0), (0, 0, 180))
P(LM + "Underway_Flooded_Theater_Proscenium", (TH.x, TH.y - 10, 0), (0, 0, 180))
P(LM + "Underway_Flooded_Theater_Stalls", (TH.x, TH.y + 22, 0), (0, 0, 0))
P(LM + "Underway_Flooded_Theater_Balcony", (TH.x, TH.y + 36, 0), (0, 0, 0))
P("Missions/Historical/Houdini/Stage_Handcuffs", (TH.x, TH.y - 2, 4.05), (0, 0, 20))
P("Missions/Historical/Houdini/Water_Torture_Cell", (TH.x + 10, TH.y - 5, 4.0), (0, 0, 200))
P("Missions/Historical/Houdini/Forgotten_Spirit_Medium", (TH.x - 11, TH.y - 6, 4.0), (0, 0, 160))
plaster = H.mat_solid("4a3c34", 0.9)
red = H.mat_solid("3a1a18", 0.9)
H.mesh_box((2, 70, 34), (TH.x - 17.5, TH.y + 13, 15), mat=plaster, name="ThWallW")
H.mesh_box((2, 70, 34), (TH.x + 17.5, TH.y + 13, 15), mat=plaster, name="ThWallE")
H.mesh_box((40, 2, 34), (TH.x, TH.y + 46, 15), mat=red, name="ThWallBack")
H.mesh_box((40, 2, 34), (TH.x, TH.y - 24, 15), mat=red, name="ThBackstage")
H.mesh_box((40, 72, 2), (TH.x, TH.y + 11, 33), mat=plaster, name="ThCeiling")
S.water((34, 70), (TH.x, TH.y + 12, 2.5), "1a2224", 0.03, "ThWater", 0.06)
# the ONE working followspot on the balcony rail, aimed at the handcuffs
spot_src = (TH.x + 0.5, TH.y + 27, 14.5)
sp = S.spot(spot_src, (TH.x, TH.y - 2, 4.1), "ffcf8a", 60000, 9, "Followspot")
sp.data.spot_blend = 0.35
sp.data.shadow_soft_size = 0.2
S.glow_orb((spot_src[0], spot_src[1] + 0.8, spot_src[2]), 0.5, "ffd27a", 30).visible_shadow = False
for (x, y) in ((-16.3, 20), (16.3, 20), (-16.3, 34), (16.3, 34)):     # dim sconces
    H.lamp((TH.x + x * 0.94, TH.y + y, 12), "ff9a50", 700, 0.3, False, "Sconce")
H.lamp((TH.x, TH.y + 10, 26), "5a6680", 4000, 8, False, "ThAmbient")
P(MU + "Echo_Bat", (TH.x - 6, TH.y + 8, 31.8), (180, 0, 40))

# ---------------------------------------------------------------- atmosphere (no sky: black world, dusty haze)
S.night_sky(zenith="000000", horizon="000000", glow_strength=0.0)
vol = S.fog(0.004, "8a8c90", 0.5, 400)

print("BUILD", round(time.time() - t0, 1))
for sh in SHOTS:
    if sh == "A":
        cam = (-9, Y0 - 9, 14.0)
        look = (-5, 60, 6)
        H.shot(OUTD + NAME + "_A.png", cam, look, 20, 2.0, PREVIEW, fog_vol=vol, fog_density=0.004, fog_end=400, cull_margin=None)
    elif sh == "B":
        cam = (PE + 6.5, -66, 4.2 + 6.0)
        look = (PE + 3.5, 40, 8.5)
        H.shot(OUTD + NAME + "_B.png", cam, look, 22, 1.6, PREVIEW, fog_vol=vol, fog_density=0.004, fog_end=400, cull_margin=None)
    elif sh == "C" and (PREVIEW or H.c_allowed()):
        cam = (TH.x + 12, TH.y + 23, 8.5)
        look = (TH.x - 2, TH.y - 6, 9)
        H.shot(OUTD + NAME + "_C.png", cam, look, 22, 1.5, PREVIEW, fog_vol=vol, fog_density=0.005, fog_end=200, cull_margin=None)
    print("SHOT", sh, round(time.time() - t0, 1))
print("TOTAL", round(time.time() - t0, 1))
