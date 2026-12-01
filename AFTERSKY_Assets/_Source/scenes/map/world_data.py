"""
AFTERSKY world map: the single source of truth for the map pictures and MAP_LAYOUT.md.

Coordinates are studs. x = east, y = north, z = up. Origin = the Lantern of Kindle (on its ridge, z = +120).
Everything here agrees with _Source/scenes/WORLD_LAYOUT.md (region centres are the agreed ones; extents,
elevations and the sub-landmarks are the map designer's refinement).

Plain Python (no numpy / bpy) so Blender, the heightfield generator and the Pillow scripts can all import it.
"""
import math

SEA_LEVEL = 0.0          # the Ash Sea, Old Babel's bay and the flooded coast all sit at z = 0
SPRINT = 26.0            # studs per second (GDD: Sprint, base)

# Terrain domain (the heightfield covers this; the picture frame sits inside it)
DOMAIN = (-13600.0, 10400.0, -6400.0, 12000.0)    # x0, x1, y0, y1
TEX_STEP = 6.0           # studs per texel of the baked terrain maps
MESH_STEP = 3            # mesh uses every 3rd texel -> 18 studs per vertex

# Orthographic camera looking due north, tilted (elevation of the view direction above the horizon)
CAM_ELEV = 58.0
CAM_TARGET = (-1700.0, 3050.0, 0.0)   # ground point at the picture centre
CAM_ORTHO_W = 21000.0                 # studs across the 16:9 frame (east-west)
RES = (2560, 1440)         # terrain render; the labelled map is drawn at 3840x2160

# ---------------------------------------------------------------------------------------------
# Regions. centre = agreed centre (WORLD_LAYOUT). extent = (x0, x1, y0, y1) playable footprint.
# elev = typical ground elevation; high = highest point (studs above sea level).
# ---------------------------------------------------------------------------------------------
REGIONS = [
    dict(key="kindle", name="Kindle", kind="Haven", levels="Haven", pvp="Off",
         centre=(0, 0), extent=(-450, 450, -330, 330), elev=120, high=150,
         blurb="The only town, on a ridge above the spawn valley. Built around the Lantern."),
    dict(key="graveyard", name="The Graveyard of Trucks", levels="1–15", pvp="Off",
         centre=(0, -1800), extent=(-850, 850, -3250, -480), elev=22, high=230,
         blurb="Spawn valley. Rusted trucks, buses and trains stacked like fallen dominoes; the Lantern on the ridge to the north."),
    dict(key="old_babel", name="Old Babel", levels="15–80", pvp="On",
         centre=(-3500, 1200), extent=(-4950, -2200, 150, 2350), elev=0, high=440,
         blurb="Sunken megacity in a drowned bay that opens west to the Ash Sea. Tilted towers, flooded lower floors."),
    dict(key="rootwild", name="The Rootwild", levels="40–150", pvp="On",
         centre=(3800, 800), extent=(2200, 6400, -1600, 3000), elev=70, high=980,
         blurb="Forest grown over a city. Canopy 230-330 studs up, the canopy highway at +200 above the ground, the World Tree."),
    dict(key="coast", name="The Drowned Coast", levels="60–200", pvp="On",
         centre=(-6500, -500), extent=(-7950, -5000, -2950, 700), elev=2, high=270,
         blurb="Flooded suburbs on a low coastal plain, a dead lighthouse on the south-west point, a broadcast tower on the hills."),
    dict(key="glasslands", name="The Glasslands", levels="150–400", pvp="On",
         centre=(4500, 6000), extent=(2300, 7700, 4000, 8400), elev=210, high=300,
         blurb="Desert turned to glass by falling stars: a raised plateau of mirrored dunes and star-impact craters."),
    dict(key="frostbound", name="The Frostbound Reach", levels="250–600", pvp="On",
         centre=(-4500, 6500), extent=(-7900, -2300, 4300, 9700), elev=700, high=1650,
         blurb="Snow mountains. The pass climbs in from the south-east; the observatory sits on the highest peak."),
    dict(key="wound", name="The Wound", levels="500–1,200", pvp="Deadzone",
         centre=(0, 7500), extent=(-1150, 1150, 6350, 8650), elev=-350, high=280,
         blurb="Crater where the first star fell. Rim radius 1,150, rim crest +280, glowing floor at -350."),
    dict(key="skyfall", name="The Skyfall Isles", levels="900–2,000", pvp="Deadzone",
         centre=(0, 7500), extent=(-1000, 1000, 6550, 8450), elev=1600, high=2300,
         blurb="Debris islands floating 1,100-2,300 studs above the Wound, reached by updraft columns and grapple."),
    dict(key="descent", name="The Endless Descent", levels="1,500+", pvp="Deadzone",
         centre=(0, 7500), extent=(-140, 140, 7360, 7640), elev=-1100, high=-350,
         blurb="Infinite tower going down beneath the Wound; its mouth is the shaft at the crater's centre."),
    dict(key="underway", name="The Underway", levels="100–300", pvp="On",
         centre=(0, 0), extent=None, elev=-80, high=-40,
         blurb="Old metro under everything. Seven stations plus the Dead Station, four lines (see the Underway diagram)."),
    dict(key="ash_sea", name="The Ash Sea", levels="—", pvp="—",
         centre=(-10200, 2500), extent=(-13600, -7600, -6400, 12000), elev=0, high=0,
         blurb="Grey water and drifting ash: the whole western edge of the world. Not swimmable far out (map boundary)."),
    dict(key="rifts", name="Starfall Rifts", levels="Any", pvp="On", centre=None, extent=None, elev=None, high=None,
         blurb="Tears in the air that can open anywhere. Monsters inside scale to whoever enters."),
]
R = {r["key"]: r for r in REGIONS}

# ---------------------------------------------------------------------------------------------
# Landmarks (x, y, ground z or None = sample terrain, label)
# ---------------------------------------------------------------------------------------------
LANDMARKS = {
    "lantern": dict(pos=(0, 0), z=120, label="The Lantern"),
    "colosseum": dict(pos=(260, 120), z=None, label="Colosseum of Ash"),
    "waking_cab": dict(pos=(40, -2350), z=None, label="Waking cab (spawn)"),
    "world_tree": dict(pos=(4200, 1200), z=None, label="The World Tree", height=900),
    "lighthouse": dict(pos=(-7720, -2420), z=None, label="Dead lighthouse"),
    "broadcast": dict(pos=(-5560, -1520), z=None, label="Broadcast tower"),
    "observatory": dict(pos=(-4740, 8600), z=None, label="Observatory (highest peak)"),
    "sky_ship": dict(pos=(-3950, 7050), z=None, label="Crashed sky-ship"),
    "pass": dict(pos=(-3050, 5150), z=None, label="The pass of helmets"),
    "descent": dict(pos=(0, 7500), z=None, label="Endless Descent (shaft)"),
}

# Old Babel bay and its channel to the sea
BAY = dict(centre=(-3550, 1250), radii=(1550, 1150), floor=-45)
CHANNEL = ((-4600, 1550), (-7900, 2050), 760)          # from, to, width
# Kindle ridge (polyline, crest heights)
RIDGE = [(-1500, 380, 85), (-700, 180, 115), (0, 0, 120), (700, -60, 118), (1500, -170, 90)]
# Wound geometry
WOUND = dict(centre=(0, 7500), pit_r=140, floor_r=650, rim_r=1150, apron_r=2900, rim_z=280, floor_z=-350, pit_z=-1100)
# Glasslands star-impact craters (x, y, radius)
IMPACTS = [(3300, 5000, 230), (5600, 6700, 300), (4300, 7400, 180), (6600, 5200, 200), (2900, 7000, 150), (5200, 4600, 140)]
# Old highways (polylines); broken = list of (t0, t1) gaps along the path, 0..1
HIGHWAYS = [
    dict(pts=[(30, -3300), (10, -1500), (0, -300), (0, 0)], gaps=[(0.35, 0.40)]),                     # Graveyard - Kindle
    dict(pts=[(0, 0), (-150, 1800), (-80, 3900), (150, 6250)], gaps=[(0.52, 0.58), (0.82, 0.86)]),    # Kindle - Wound rim
    dict(pts=[(0, 0), (-1100, 420), (-2150, 860)], gaps=[(0.6, 0.66)]),                              # Kindle - Old Babel shore
    dict(pts=[(0, 0), (1200, 260), (2400, 520), (3500, 760), (4200, 1000)], gaps=[(0.33, 0.37)]),    # Kindle - Rootwild (canopy highway)
    dict(pts=[(-3900, 230), (-4700, -300), (-5600, -650), (-6500, -500)], gaps=[(0.45, 0.52)]),      # Babel - Coast
    dict(pts=[(4100, 2900), (4000, 3800), (4200, 5000)], gaps=[(0.5, 0.6)]),                          # Rootwild - Glasslands
    dict(pts=[(-1300, 3000), (-2200, 4200), (-3050, 5150), (-3900, 6050)], gaps=[(0.25, 0.31)]),     # road to the pass
]

# ---------------------------------------------------------------------------------------------
# The Underway (stations at depth; depth = studs below the local ground)
# ---------------------------------------------------------------------------------------------
STATIONS = {
    "kindle":  dict(name="Kindle Central", pos=(0, -180), depth=90, note="under the Lantern; stairs come up beside the bounty board"),
    "babel":   dict(name="Old Babel", pos=(-2350, 760), depth=60, note="east shore of the bay; lower platforms flooded"),
    "coast":   dict(name="Drowned Coast", pos=(-6150, -650), depth=40, note="under the flooded suburbs; tidal water on the tracks"),
    "rootwild": dict(name="Rootwild", pos=(3350, 650), depth=80, note="root-broken platforms, under the canopy highway"),
    "glass":   dict(name="Glasslands", pos=(3950, 5150), depth=120, note="under the plateau edge; glass seeps through the ceiling"),
    "pass":    dict(name="Frostbound Pass", pos=(-2900, 4900), depth=150, note="at the foot of the pass; frozen tunnel mouth"),
    "rim":     dict(name="Wound Rim", pos=(380, 6280), depth=110, note="south rim of the Wound; last stop before the deadzone"),
    "dead":    dict(name="Dead Station", pos=(-700, 3550), depth=420, note="the deepest point of the network (GDD mission); no stop sign, lights out"),
}
# Lines: proposed working names, coloured with the game's light colours.
LINES = [
    dict(key="lantern", name="Lantern Line", colour="ffb347", stops=["coast", "babel", "kindle", "rootwild"]),
    dict(key="starfall", name="Starfall Line", colour="fff1c1", stops=["kindle", "dead", "rim"]),
    dict(key="frost", name="Frost Line", colour="9cc7ff", stops=["babel", "pass", "rim"]),
    dict(key="glass", name="Glass Line", colour="d0704a", stops=["rootwild", "glass", "rim"]),
]
# Places the map marks as typical rift sightings (rifts open anywhere; these are only examples)
RIFT_ICONS = [(-1900, -900), (2100, 3600), (-5200, 3300), (6500, 2600), (-2300, 8900), (2700, -2500)]

# Elevation markers shown on the map (spot heights)
SPOT_HEIGHTS = [
    ((-4740, 8600), "1,650"), ((-3050, 5150), "520"), ((0, 0), "120"), ((-5560, -1520), "265"),
    ((150, 6350), "280"), ((5400, 5300), "220"),
]

# Directions (bearing in degrees clockwise from north)
MOON_BEARING = 112.5     # ESE
MOON_ELEV = 30.0


def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def bearing(a, b):
    """Compass bearing from a to b, degrees clockwise from north."""
    return (math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])) + 360.0) % 360.0


def compass16(deg):
    names = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE", "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]
    return names[int((deg + 11.25) // 22.5) % 16]


def project(x, y, z=0.0, res=RES):
    """Map (x, y, z) studs -> pixel (px, py) in the terrain render (orthographic camera, no roll)."""
    s = res[0] / CAM_ORTHO_W
    el = math.radians(CAM_ELEV)
    tx, ty, tz = CAM_TARGET
    v = (y - ty) * math.sin(el) + (z - tz) * math.cos(el)
    return res[0] / 2 + (x - tx) * s, res[1] / 2 - v * s
