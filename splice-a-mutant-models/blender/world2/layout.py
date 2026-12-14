"""
Grow a Mutant - world redesign: the one source of truth for the new map.

Pure Python (no Blender). The maps (make_maps.py), the 3D island renders (assemble.py) and the placement
tables in World_Redesign/ are all generated from this file.

Conventions
-----------
* Roblox studs. x = east, z = south, y = up. North on every map = -Z.
* Heights are above the island's ground level (GROUND = top of the grass).
* yaw = the compass direction the model's FRONT faces: 0 north (-Z), 90 east (+X), 180 south (+Z),
  270 west (-X). Every model is built facing north (-Z in Roblox), so in Roblox:
      model:PivotTo(CFrame.new(x, GROUND + y, z) * CFrame.Angles(0, math.rad(-yaw), 0))
* fp = footprint for the maps and the clear-space checks: ("rect", width, depth) in the model's own frame
  (width across its front) or ("circle", radius).
"""
import math
import random

GROUND = 4.0             # top of the island grass (Config.ISLAND_TOP in the old code)


# ----------------------------------------------------------------------------- helpers
def compass(c, r, deg):
    """Point at distance r from c in compass direction deg (0 north, 90 east)."""
    a = math.radians(deg)
    return (c[0] + r * math.sin(a), c[1] - r * math.cos(a))


def yaw_to(x, z, tx, tz):
    """Yaw that turns a model at (x, z) to face the point (tx, tz)."""
    return math.degrees(math.atan2(tx - x, -(tz - z))) % 360.0


def catmull_closed(pts, n=8):
    out = []
    m = len(pts)
    for i in range(m):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % m], pts[(i + 2) % m]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in range(2)))
    return out


def blob(c, r, seed, wobble=0.08, n=20):
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6.28) for _ in range(3)]
    pts = []
    for i in range(n):
        a = 360.0 * i / n
        k = 1 + wobble * (math.sin(math.radians(a) * 2 + ph[0]) * 0.6 + math.sin(math.radians(a) * 3 + ph[1]) * 0.3
                          + math.sin(math.radians(a) * 5 + ph[2]) * 0.2)
        pts.append(compass(c, r * k, a))
    return pts


def point_in_poly(p, poly):
    x, z = p
    inside = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, zi = poly[i]
        xj, zj = poly[j]
        if (zi > z) != (zj > z) and x < (xj - xi) * (z - zi) / (zj - zi + 1e-12) + xi:
            inside = not inside
        j = i
    return inside


# ----------------------------------------------------------------------------- islands
ISLANDS = {}
FLOORS = []          # paved ground: dict(island, kind circle|rect|path, ..., material)
PLACE = []           # every placed model
ZONES = []           # gameplay areas (breakable fields, enemy areas, gardens): dict(island, id, shape, ...)


def place(island, district, pid, model, x, z, yaw=0.0, y=0.0, fp=None, note="", label=None, opens=None,
          kind="feature"):
    PLACE.append(dict(island=island, district=district, id=pid, model=model, x=round(x, 2), z=round(z, 2),
                      y=round(y, 2), yaw=round(yaw % 360.0, 1), fp=fp, note=note, label=label, opens=opens,
                      kind=kind))


# Where floors touch, the higher layer is on top. Floors that touch are never in the same layer:
# 0 = lab lanes and the Wilds ring, 1 = avenues, lab front paths and other paths, 2 = round plazas.
FLOOR_LAYER = dict(ring=0, rect=0, path=1, circle=2)


def floor(island, kind, material, **kw):
    d = dict(island=island, kind=kind, material=material, layer=FLOOR_LAYER[kind])
    d.update(kw)
    FLOORS.append(d)


# =============================================================================
# 1. SPLICE LAB (main island)
# =============================================================================
MAIN = "Main"
MAIN_COAST_CTRL = [
    (0, -146), (60, -142), (120, -138), (172, -136), (200, -124), (212, -92), (216, -40), (218, 20),
    (216, 70), (210, 112), (196, 136), (170, 150), (130, 164), (92, 180), (40, 198), (0, 204),
    (-36, 202), (-58, 196), (-74, 186), (-100, 176), (-140, 160), (-180, 144), (-204, 116), (-214, 70),
    (-218, 20), (-216, -40), (-212, -92), (-200, -124), (-172, -136), (-120, -138), (-60, -142),
]
ISLANDS[MAIN] = dict(name="Splice Lab", coast=catmull_closed(MAIN_COAST_CTRL, 6), beach=10.0,
                     cliff_north=True, centre=(0.0, 0.0))

# --- the Hub: spawn, landmark tower, quest board ------------------------------------------
HUB_R = 34.0
floor(MAIN, "circle", "Slab", c=(0, 0), r=HUB_R, trim="SlabDark")
place(MAIN, "Hub", "tower", "Hub_HelixTower", 0, 0, 180, fp=("circle", 13),
      note="The landmark. Seen from every island. The Sky Climb winds up around it; the daily chest sits on top.",
      label="Helix Tower")
place(MAIN, "Hub", "spawn", "Hub_SpawnPad", 0, 22, 0, fp=("circle", 7),
      note="Players spawn here facing north: the tower in front, the Gateway and the islands behind it.",
      label="Spawn")
place(MAIN, "Hub", "quest", "Hub_QuestBoard", -19, 23, yaw_to(-19, 23, 0, 22), fp=("rect", 9, 3),
      note="First stop of the tutorial, 19 studs from the spawn.", label="Quest Board", opens="Quest Board")

# Sky Climb: a spiral of platforms around the tower (start on the north side so it never blocks the spawn view)
CLIMB = []
for i in range(19):
    ang = 0 + i * 28.0                       # compass angle around the tower
    r = 16.5 + (2.0 if i % 3 == 1 else 0.0)
    x, z = compass((0, 0), r, ang)
    top = 4.0 + i * 3.35                    # walking surface of the step above the ground
    model_ = ("Climb_Pad", "Climb_Beam", "Climb_Ledge")[i % 3]
    CLIMB.append(dict(x=round(x, 2), z=round(z, 2), y=round(top - 3.0, 2), top=round(top, 2),
                      yaw=round((ang + 90) % 360, 1), model=model_))
    place(MAIN, "Hub", "climb%02d" % (i + 1), model_, x, z, (ang + 90) % 360, y=top - 3.0, kind="climb",
          fp=("circle", 2.5), note="Sky Climb step %d: walking surface %.1f studs up" % (i + 1, top))
TOWER_DECK = 66.0
ax, az = compass((0, 0), 4.6, 144.0)
place(MAIN, "Hub", "chest", "Hub_DailyChest", ax, az, 144.0, y=TOWER_DECK, kind="climb",
      fp=("rect", 4.3, 2.9), note="On the tower's top deck (66 studs up), facing the landing arm.")

# hub rim: lamps, planters, benches (only on the rim, never in the walking circle)
for k, ang in enumerate((28, 62, 118, 152, 208, 242, 298, 332)):
    x, z = compass((0, 0), HUB_R - 1.5, ang)
    place(MAIN, "Hub", "lamp%d" % (k + 1), "Street_Lamp", x, z, yaw_to(x, z, 0, 0), fp=("circle", 1), kind="decor")
for k, ang in enumerate((45, 135, 225, 315)):
    x, z = compass((0, 0), HUB_R - 6, ang)
    place(MAIN, "Hub", "planter%d" % (k + 1), "Street_Planter", x, z, 0, fp=("circle", 3.5), kind="decor")
    bx, bz = compass((0, 0), HUB_R - 6, ang + 14)
    place(MAIN, "Hub", "bench%d" % (k + 1), "Street_Bench", bx, bz, yaw_to(bx, bz, 0, 0), fp=("rect", 6, 2),
          kind="decor")

# --- avenues ---------------------------------------------------------------------------------
AVE = 10.0      # half width: avenues are 20 studs wide
floor(MAIN, "rect", "Slab", x0=-AVE, x1=AVE, z0=-90, z1=-HUB_R + 2, trim="SlabDark", layer=1)       # north avenue (meets the Gateway plaza)
floor(MAIN, "rect", "Slab", x0=-AVE, x1=AVE, z0=HUB_R - 2, z1=66, trim="SlabDark", layer=1)         # south avenue
floor(MAIN, "rect", "Slab", x0=-86, x1=-HUB_R + 2, z0=-AVE, z1=AVE, trim="SlabDark", layer=1)       # west avenue (meets the lab lane)
floor(MAIN, "rect", "Slab", x0=HUB_R - 2, x1=86, z0=-AVE, z1=AVE, trim="SlabDark", layer=1)         # east avenue (meets the lab lane)
LANE_X = (86.0, 100.0)         # the lab lanes run north-south at |x| 86..100
floor(MAIN, "rect", "Slab", x0=-LANE_X[1], x1=-LANE_X[0], z0=-106, z1=106, trim="SlabDark")
floor(MAIN, "rect", "Slab", x0=LANE_X[0], x1=LANE_X[1], z0=-106, z1=106, trim="SlabDark")
for sx in (-1, 1):             # bollards along the lanes, one every 28 studs, on the lawn side
    for zz in range(-94, 95, 28):
        if any(abs(zz + 14 - jz) < AVE + 2 for jz in (-76.0, 0.0, 70.0)):
            continue           # keep the mouths of the avenue and the diagonal paths clear
        place(MAIN, "Lanes", "bollard%s%d" % ("W" if sx < 0 else "E", zz), "Street_Bollard",
              sx * (LANE_X[0] - 1.2), zz + 14, 0, fp=("circle", 0.6), kind="decor")

# --- Gateway (north): portals to the Mutant Simulator and the Feral Wilds -----------------------------
floor(MAIN, "circle", "Slab", c=(0, -90), r=26, trim="SlabDark", half="north")
place(MAIN, "Gateway", "gateway", "Hub_Gateway", 0, -104, 180, fp=("rect", 46, 10),
      note="Two portal rings in one frame: Mutant Simulator (west ring), Feral Wilds (east ring). "
           "Behind it the north cliff and the view of both islands.", label="Gateway",
      opens="travel: Simulator / Wilds")
for k, xx in enumerate((-34, -22, 22, 34)):
    place(MAIN, "Gateway", "rail%d" % (k + 1), "Street_Railing", xx, -118 + abs(xx) * 0.12, 0, fp=("rect", 12, 1),
          kind="decor")
for k, xx in enumerate((-26, 26)):
    place(MAIN, "Gateway", "glamp%d" % (k + 1), "Street_Lamp", xx, -82, 180, fp=("circle", 1), kind="decor")

# --- the six player labs ------------------------------------------------------------------------------
LAB_ZS = (-80.0, 0.0, 80.0)
LAB_FRONT_X = 102.0            # lab plots start 2 studs behind the lane
PLOT_W, PLOT_D = 70.0, 86.0    # plot: 70 across, 86 deep
HOUSE_D0, HOUSE_D1 = 8.0, 36.0  # lab building: 8..36 studs behind the plot front
GARDEN_D0, GARDEN_D1 = 39.0, 84.0
GARDEN_W = 64.0
LABS = []
for side, sx in (("W", -1), ("E", 1)):
    for k, zc in enumerate(LAB_ZS):
        n = k + 1 if sx < 0 else k + 4
        fx = sx * LAB_FRONT_X
        yaw = 90.0 if sx < 0 else 270.0          # entrance faces the lane (towards the island middle)
        inward = -sx                              # +1 = east

        def lp(depth, lateral, fx=fx, zc=zc, sx=sx):
            """lab-local (depth behind the plot front, lateral to the lab's right when facing in) -> world"""
            return (fx + sx * depth, zc + (-lateral if sx < 0 else lateral))
        LABS.append(dict(n=n, front=(fx, zc), yaw=yaw, sx=sx, lp=lp))
        hx, hz = lp((HOUSE_D0 + HOUSE_D1) / 2, 0)
        place(MAIN, "Labs", "lab%d" % n, "Home_Lab", hx, hz, yaw, fp=("rect", 46, HOUSE_D1 - HOUSE_D0),
              note="Lab %d. Splicer room with 3 splicer bays, Dex terminal, 3 incubators, back door to the garden." % n,
              label="Lab %d" % n)
        (ax_, az_), (bx_, bz_) = lp(-2.0, -6.0), lp(HOUSE_D0 + 0.5, 6.0)   # front path: lane -> lab door
        floor(MAIN, "rect", "Slab", x0=min(ax_, bx_), x1=max(ax_, bx_), z0=min(az_, bz_), z1=max(az_, bz_),
              trim="SlabDark", layer=1)
        px, pz = lp(4.0, 18.0)
        place(MAIN, "Labs", "lab%d_pedestal" % n, "Home_Pedestal", px, pz, yaw, fp=("circle", 3.2),
              note="Best mutant on show, in the front yard where everyone walking past sees it.")
        gx, gz = lp((GARDEN_D0 + GARDEN_D1) / 2, 0)
        ZONES.append(dict(island=MAIN, id="garden%d" % n, kind="garden", shape="rect", c=(gx, gz),
                          w=GARDEN_W - 4, d=GARDEN_D1 - GARDEN_D0 - 4, yaw=yaw,
                          note="Mutant garden of lab %d (mutants wander here; keep 3.5 studs from the wall)" % n))
        # garden wall: posts every 8.25 studs along 3 sides (the lab's back wall closes the 4th)
        segs = []
        for j in range(8):
            segs.append((GARDEN_D1, -GARDEN_W / 2 + 4.0 + j * 8.0, 0.0))            # back
        for j in range(6):
            dd = GARDEN_D0 + 3.75 + j * 7.5
            segs.append((dd, -GARDEN_W / 2, 90.0))
            segs.append((dd, GARDEN_W / 2, 90.0))
        for j, (dd, ll, rot) in enumerate(segs):
            wx, wz = lp(dd, ll)
            place(MAIN, "Labs", "lab%d_wall%02d" % (n, j), "Home_GardenWall", wx, wz, (yaw + rot) % 360,
                  fp=("rect", 8.25, 1.2), kind="wall")
        for corner in ((GARDEN_D1, -GARDEN_W / 2), (GARDEN_D1, GARDEN_W / 2)):
            wx, wz = lp(*corner)
            place(MAIN, "Labs", "lab%d_post%d" % (n, len(PLACE)), "Home_GardenPost", wx, wz, yaw,
                  fp=("circle", 1), kind="wall")
        # the lab's own lamp at the yard corner
        lx, lz = lp(2.0, -30.0)
        place(MAIN, "Labs", "lab%d_lamp" % n, "Street_Lamp", lx, lz, yaw, fp=("circle", 1), kind="decor")

# --- Market Square (south): Market Hall, Lucky Pavilion, Hall of Champions ---------------------------
SQ_C, SQ_R = (0.0, 104.0), 42.0
floor(MAIN, "circle", "Slab", c=SQ_C, r=SQ_R, trim="SlabDark", inlay="Verdigris")
place(MAIN, "Market", "market_hall", "Market_Hall", -62, 104, 90, fp=("rect", 60, 36),
      note="One covered hall with four bays: Specimen Shop, Food Market, Mutant Dealer, DNA Recycler.",
      label="Mutant Market")
MARKET_BAYS = [  # bay, model, local offset across the hall front (+ = to the hall's right = south)
    ("Specimen Shop", "Market_SpecimenCounter", -19.5, "Specimen Shop"),
    ("Food Market", "Market_FoodCounter", -6.5, "Food Market"),
    ("Mutant Dealer", "Market_DealerBooth", 6.5, "Mutant Dealer"),
    ("DNA Recycler", "Market_Recycler", 19.5, "DNA Recycler"),
]
for bay, model_, off, opens in MARKET_BAYS:
    place(MAIN, "Market", "bay_" + bay.replace(" ", ""), model_, -56, 104 + off, 90, fp=("rect", 11, 5),
          note="Inside the Market Hall, %s bay." % bay, opens=opens, kind="station")
place(MAIN, "Market", "shopkeeper", "NPC_Shopkeeper", -60.5, 84.5, 90, fp=("circle", 1.5),
      note="Behind the Specimen Shop counter. Replaces the old crowned Blob.", kind="station")

place(MAIN, "Lucky", "pavilion", "Lucky_Pavilion", 64, 104, 270, fp=("circle", 21),
      note="Round open pavilion: the Mutant Wheel in the middle, Robux Store, Codes and Gift kiosks around it.",
      label="Lucky Pavilion")
place(MAIN, "Lucky", "wheel", "Lucky_Wheel", 68, 104, 270, fp=("rect", 15, 6), opens="Mutant Wheel", kind="station")
for nm, model_, ang, opens in (("store", "Lucky_StoreKiosk", 220, "Store"), ("codes", "Lucky_CodesKiosk", 320, "Codes"),
                               ("gift", "Lucky_GiftKiosk", 140, "Gift or Trade")):
    x, z = compass((64, 104), 12.5, ang)
    place(MAIN, "Lucky", nm, model_, x, z, yaw_to(x, z, 34, 104),
          fp=("rect", 6, 4), opens=opens, kind="station")
place(MAIN, "Lucky", "vip", "Lucky_VIPLounge", 84, 140, yaw_to(84, 140, 34, 104), fp=("rect", 20, 16),
      note="VIP Room: velvet-rope door, only VIP Lab owners get in.", label="VIP Room", opens="VIP Lab")

place(MAIN, "Fame", "colonnade", "Fame_Colonnade", 0, 162, 0, fp=("rect", 62, 18),
      note="Hall of Champions: a curved colonnade on the south rim of the square.", label="Hall of Champions")
place(MAIN, "Fame", "leaderboard", "Fame_Leaderboard", -20, 157, yaw_to(-20, 157, 0, 104), fp=("rect", 14, 3),
      opens="Leaderboard", kind="station")
place(MAIN, "Fame", "prestige", "Fame_PrestigePortal", 20, 157, yaw_to(20, 157, 0, 104), fp=("circle", 6),
      opens="Prestige", kind="station")
SHOWCASE = []
for i in range(10):
    ang = 112 + i * (136.0 / 9)          # an arc on the square's south rim
    x, z = compass(SQ_C, SQ_R - 7, ang)
    SHOWCASE.append((round(x, 2), round(z, 2)))
    place(MAIN, "Fame", "showcase%02d" % (i + 1), "Fame_ShowcasePedestal", x, z, yaw_to(x, z, *SQ_C),
          fp=("circle", 2.6), note="Showcase Arena place %d" % (i + 1), kind="station")

# --- Hatchery Walk (the south avenue): Sprout, Bloom, Toxic stands ----------------------------------------
for nm, model_, x, z in (("Sprout", "Hatch_Sprout", -22, 40), ("Bloom", "Hatch_Bloom", 22, 40),
                         ("Toxic", "Hatch_Toxic", -22, 56)):
    place(MAIN, "Hatchery", "hatch_" + nm, model_, x, z, 90 if x < 0 else 270, fp=("rect", 11, 9),
          opens="%s stand" % nm, label=nm + " stand", kind="station")
place(MAIN, "Hatchery", "signpost_s", "Street_Signpost", 20, 56, 270, fp=("circle", 1.2), kind="decor",
      note="Arrows to every district")
for nm, x, z, yaw in (("signpost_hub_nw", -31, -31, 135), ("signpost_hub_ne", 31, -31, 225)):
    place(MAIN, "Hub", nm, "Street_Signpost", x, z, yaw, fp=("circle", 1.2), kind="decor")

# --- Fishing Dock (south-west cove) -------------------------------------------------------------------
floor(MAIN, "path", "Slab", pts=[(-30, 134), (-52, 158), (-72, 176)], w=10, trim="SlabDark")
DOCK_DIR = 205.0                      # the pier runs south-south-west
dock_root = (-80.0, 182.0)
place(MAIN, "Dock", "bait_shack", "Dock_BaitShack", -66, 178, yaw_to(-66, 178, -30, 134), fp=("rect", 9, 7),
      note="Rods and the fish log.", opens="Fishing rods", kind="station", label="Fishing Dock")
for i in range(3):
    x, z = compass(dock_root, 9 + i * 18, DOCK_DIR)
    place(MAIN, "Dock", "pier%d" % (i + 1), "Dock_Pier", x, z, DOCK_DIR, y=-2.4, fp=("rect", 8, 18), kind="dock")
x, z = compass(dock_root, 9 + 3 * 18 - 4, DOCK_DIR)
place(MAIN, "Dock", "pier_end", "Dock_PierEnd", x, z, DOCK_DIR, y=-2.4, fp=("rect", 16, 10), kind="dock")
for i, (along, side) in enumerate(((22, -9), (40, 9), (58, -11), (66, 11))):
    bx, bz = compass(dock_root, along, DOCK_DIR)
    ox, oz = compass((0, 0), side, DOCK_DIR + 90)
    place(MAIN, "Dock", "spot%d" % (i + 1), "Dock_FishingSpot", bx + ox, bz + oz, 0, y=-GROUND, fp=("circle", 3),
          note="Fishing spot %d (floats on the sea)" % (i + 1), opens="Fishing", kind="station")

# --- parkland decor (frame the space, never fill it) -------------------------------------------------------
# Groves sit in the lawn corners; at least 60 % of each lawn stays open for meteors, events and running about.
GROVES = [
    # centre, radius, count, models
    ((-60, -60), 14, 6, ("Flora_GlowTree", "Flora_PodTree", "Flora_Bush")),
    ((60, -60), 14, 6, ("Flora_PodTree", "Flora_GlowTree", "Flora_Bush")),
    ((-64, 44), 10, 4, ("Flora_SpireTree", "Flora_Bush", "Flora_Fern")),
    ((64, 44), 10, 4, ("Flora_SpireTree", "Flora_Bush", "Flora_Fern")),
    ((-46, -110), 10, 4, ("Flora_SpireTree", "Flora_Bush")),
    ((46, -110), 10, 4, ("Flora_SpireTree", "Flora_Bush")),
    ((-30, 184), 10, 4, ("Flora_PodTree", "Flora_Bush", "Flora_GrassClump")),
    ((44, 178), 12, 5, ("Flora_PodTree", "Flora_Bush", "Flora_GrassClump")),
    ((140, -122), 9, 3, ("Flora_SpireTree", "Flora_Bush")),
    ((-140, -122), 9, 3, ("Flora_SpireTree", "Flora_Bush")),
    ((132, 128), 9, 3, ("Flora_PodTree", "Flora_Bush")),
    ((-140, 130), 9, 3, ("Flora_PodTree", "Flora_Bush")),
]
MUSHROOM_SPOTS = [(-26, -66), (30, -70), (-72, -26), (74, 26), (-40, 76), (40, 72)]
# garden paths from the hub rim to the corner labs (narrow, so the lawns stay lawns)
for sx in (-1, 1):
    for sz in (-1, 1):
        a = compass((0, 0), HUB_R - 1, math.degrees(math.atan2(sx, -sz)))
        floor(MAIN, "path", "Slab", pts=[a, (sx * 50, sz * 50), (sx * 86, sz * (70 if sz > 0 else 76))], w=7,
              trim="SlabDark")


def _clear(x, z, pad=3.0):
    """True if (x, z) keeps clear of paved ground, plots and other features."""
    if not point_in_poly((x, z), ISLANDS[MAIN]["coast"]):
        return False
    for f in FLOORS:
        if f["island"] != MAIN:
            continue
        if f["kind"] == "circle" and math.hypot(x - f["c"][0], z - f["c"][1]) < f["r"] + pad:
            return False
        if f["kind"] == "rect" and f["x0"] - pad < x < f["x1"] + pad and f["z0"] - pad < z < f["z1"] + pad:
            return False
    if abs(x) > LANE_X[1] - 2 and any(abs(z - zc) < PLOT_W / 2 + 2 for zc in LAB_ZS) and abs(x) < 192:
        return False
    for f in FLOORS:
        if f["island"] == MAIN and f["kind"] == "path":
            for i in range(len(f["pts"]) - 1):
                (ax, az), (bx, bz) = f["pts"][i], f["pts"][i + 1]
                vx, vz = bx - ax, bz - az
                t = max(0.0, min(1.0, ((x - ax) * vx + (z - az) * vz) / (vx * vx + vz * vz)))
                if math.hypot(x - ax - vx * t, z - az - vz * t) < f["w"] / 2 + pad:
                    return False
    for p in PLACE:
        if p["island"] != MAIN or p["kind"] in ("decor", "climb") or not p["fp"]:
            continue
        rr = p["fp"][1] if p["fp"][0] == "circle" else math.hypot(p["fp"][1], p["fp"][2]) / 2
        if math.hypot(x - p["x"], z - p["z"]) < rr + pad + 3:
            return False
    return True


_rnd = random.Random(7)
for gi, (c, rad, cnt, models) in enumerate(GROVES):
    made = 0
    tries = 0
    while made < cnt and tries < 200:
        tries += 1
        a = _rnd.uniform(0, 360)
        rr = rad * math.sqrt(_rnd.uniform(0.05, 1))
        x, z = compass(c, rr, a)
        if not _clear(x, z):
            continue
        if any(math.hypot(x - p["x"], z - p["z"]) < 7 for p in PLACE if p["island"] == MAIN and p["kind"] == "decor"
               and p["district"] == "Park"):
            continue
        m = models[made % len(models)]
        place(MAIN, "Park", "grove%d_%d" % (gi + 1, made + 1), m, x, z, _rnd.uniform(0, 360),
              fp=("circle", 4 if "Tree" in m else 2), kind="decor")
        made += 1
for k, (x, z) in enumerate(MUSHROOM_SPOTS):
    place(MAIN, "Park", "mushroom%d" % (k + 1), "Flora_CapMushroom", x, z, _rnd.uniform(0, 360),
          fp=("circle", 3), kind="decor")
# shore: reeds and rocks on the beach band, cliffs on the north edge
coast = ISLANDS[MAIN]["coast"]
for k in range(0, len(coast), 3):
    x, z = coast[k]
    cx, cz = x * 0.965, z * 0.965                 # a little inland
    if z < -124:
        place(MAIN, "Shore", "cliff%d" % k, "Rock_Cliff", x * 0.995, z * 0.995, yaw_to(x, z, 0, 0) + 180,
              y=-6.0, fp=("circle", 7), kind="decor")
    elif k % 2 == 0 and not (-120 < x < -50 and z > 168):     # keep the dock cove open
        model_ = ("Rock_Boulder", "Flora_Reeds", "Rock_Cluster")[(k // 6) % 3]
        place(MAIN, "Shore", "shore%d" % k, model_, cx, cz, _rnd.uniform(0, 360), fp=("circle", 2.5), kind="decor")

# Lost Specimens on this island (8 of 20): tucked behind things, never on a path
LOST_MAIN = [(-196, -40), (198, 44), (-12, -128), (112, -126), (-150, 150), (126, 160), (60, -84), (-80, 68)]
for k, (x, z) in enumerate(LOST_MAIN):
    place(MAIN, "Secrets", "lost%02d" % (k + 1), "Prop_LostSpecimen", x, z, _rnd.uniform(0, 360),
          fp=("circle", 1), note="Lost Specimen %d" % (k + 1), kind="secret")

ZONES.append(dict(island=MAIN, id="meteor_hub", kind="meteor", shape="circle", c=(0, 0), r=HUB_R - 4,
                  note="Meteors land on the hub plaza ..."))
for k, c in enumerate(((-50, -38), (50, -38), (-56, 22), (56, 22))):
    ZONES.append(dict(island=MAIN, id="meteor_lawn%d" % (k + 1), kind="meteor", shape="circle", c=c, r=12,
                      note="... and on the four open lawns"))

# =============================================================================
# 2. MUTANT SIMULATOR: six zone islands in a ring, joined by bridges
# =============================================================================
SIM = "Sim"
SIM_RING_C = (0.0, -700.0)
SIM_RING_R = 180.0
SIM_ZONES = [
    # id, name, compass angle on the ring, island radius, ground, level, breakables, decor, stand
    ("Crystal", "Crystal Field", 180, 72, "Crystal", "free", ("Smash_Crystal", "Smash_BigCrystal"),
     ("Crystal_Spire", "Crystal_Cluster"), "Crystal_Arch", None),
    ("Goo", "Goo Marsh", 240, 72, "Goo", "Lv. 7", ("Smash_GooPod", "Smash_GooMound"),
     ("Goo_Mangrove", "Goo_Stalk", "Goo_BubblePool"), None, None),
    ("Vault", "Treasure Vault", 300, 72, "Vault", "Lv. 12", ("Smash_CoinPile", "Smash_VaultChest"),
     ("Vault_Column", "Vault_GoldHeap"), "Vault_Idol", "Hatch_Gilded"),
    ("Frost", "Frozen Mine", 0, 72, "Frost", "Lv. 17", ("Smash_IceShard", "Smash_FrostGeode"),
     ("Frost_IcePine", "Frost_IceSpire", "Frost_MineCart"), None, "Hatch_Glacier"),
    ("Rift", "Cosmic Rift", 60, 72, "Rift", "Lv. 22", ("Smash_StarShard", "Smash_VoidGeode"),
     ("Rift_FloatRock", "Rift_StarPlant"), "Rift_Monolith", "Hatch_Void"),
    ("Chest", "Chest Island", 120, 56, "Chest", "Lv. 30", ("Smash_MegaChest",),
     ("Chest_Torch", "Chest_Banner"), None, None),
]
ISLANDS[SIM] = dict(name="Mutant Simulator", centre=SIM_RING_C, parts={})
place(SIM, "Sim", "beacon", "Zone_Beacon", SIM_RING_C[0], SIM_RING_C[1], 180, y=-GROUND, fp=("circle", 12),
      note="A sea stack with a glowing crystal in the middle of the ring: you can see it from every zone.",
      label="Beacon")
_rs = random.Random(11)
prev = None
for zi, (zid, zname, ang, rad, ground, lvl, smash, decor, landmark, stand) in enumerate(SIM_ZONES):
    c = compass(SIM_RING_C, SIM_RING_R, ang)
    ISLANDS[SIM]["parts"][zid] = dict(name=zname, c=c, r=rad, ground=ground, level=lvl,
                                      coast=blob(c, rad, 100 + zi, 0.06))
    field_r = rad - 22
    ZONES.append(dict(island=SIM, id="field_" + zid, kind="breakables", shape="circle", c=c, r=field_r,
                      note="%s: breakables spawn only inside this circle (%s)" % (zname, ", ".join(smash))))
    to_centre = yaw_to(c[0], c[1], *SIM_RING_C)
    # landmark at the far side of the island (away from the ring centre)
    if landmark:
        lx, lz = compass(c, rad - 12, (to_centre + 180) % 360)
        place(SIM, zid, zid.lower() + "_landmark", landmark, lx, lz, yaw_to(lx, lz, *c), fp=("circle", 8),
              kind="feature", label=None)
    # decor ring: between the field and the shore, never on the bridge lines
    ndec = 22 if zid != "Chest" else 12
    for k in range(ndec):
        a = k * (360.0 / ndec) + _rs.uniform(-6, 6)
        rr = field_r + _rs.uniform(5, rad - field_r - 6)
        x, z = compass(c, rr, a)
        m = decor[k % len(decor)]
        place(SIM, zid, "%s_decor%02d" % (zid.lower(), k + 1), m, x, z, _rs.uniform(0, 360), fp=("circle", 3),
              kind="decor", note="decor ring")
    # shore rocks: low boulders round the edge, clear of bridge heads (every 30 deg)
    for k in range(12):
        a = k * 30.0 + 15.0
        x, z = compass(c, rad - 3.5, a)
        if any(math.hypot(x - q["x"], z - q["z"]) < 16 for q in PLACE if q["island"] == SIM and
               q["model"] in ("Zone_Bridge", "Zone_Gate", "Zone_Kiosk", "Hub_SpawnPad")):
            continue
        place(SIM, zid, "%s_rock%02d" % (zid.lower(), k + 1), ("Rock_Boulder", "Rock_Cluster")[k % 2], x, z,
              _rs.uniform(0, 360), fp=("circle", 2.5), kind="decor")
    # breakables (for the render and the density check; the game spawns its own)
    if zid == "Chest":
        place(SIM, zid, "megachest", "Smash_MegaChest", c[0], c[1], to_centre, fp=("circle", 8), kind="breakable",
              note="The shared chest (1.2M health, every 15 min) in the middle of the arena ring.")
        for k in range(12):
            x, z = compass(c, 20, k * 30)
            place(SIM, zid, "ring%02d" % (k + 1), "Chest_Ring", x, z, (k * 30) % 360, fp=("rect", 10, 2),
                  kind="decor", note="arena ring")
    else:
        for k in range(16):
            a = _rs.uniform(0, 360)
            rr = field_r * math.sqrt(_rs.uniform(0.04, 0.95))
            x, z = compass(c, rr, a)
            place(SIM, zid, "%s_smash%02d" % (zid.lower(), k + 1), smash[0 if k % 4 else 1], x, z, _rs.uniform(0, 360),
                  fp=("circle", 2.5), kind="breakable")
    if stand:
        sx_, sz_ = compass(c, field_r + 9, (to_centre + 40) % 360)
        place(SIM, zid, "stand_" + zid, stand, sx_, sz_, yaw_to(sx_, sz_, *c), fp=("rect", 11, 9),
              opens="%s stand" % stand.split("_")[1], kind="station")
    # bridge from the previous island, gate + kiosk on the near end
    if prev is not None:
        pc, prad = prev
        d = math.hypot(c[0] - pc[0], c[1] - pc[1])
        byaw = yaw_to(pc[0], pc[1], c[0], c[1])
        start = compass(pc, prad - 3, byaw)
        end = compass(c, rad - 3, (byaw + 180) % 360)
        length = math.hypot(end[0] - start[0], end[1] - start[1])
        nseg = int(round(length / 20.0))
        for k in range(nseg):
            t = (k + 0.5) / nseg
            x, z = start[0] + (end[0] - start[0]) * t, start[1] + (end[1] - start[1]) * t
            place(SIM, zid, "%s_bridge%d" % (zid.lower(), k + 1), "Zone_Bridge", x, z, byaw, fp=("rect", 10, 20),
                  kind="bridge", y=-0.6)
        gx, gz = compass(pc, prad - 8, byaw)
        place(SIM, zid, "%s_gate" % zid.lower(), "Zone_Gate", gx, gz, (byaw + 180) % 360, fp=("rect", 16, 4),
              note="Gate to %s (%s). The barrier hides for players who unlocked it." % (zname, lvl),
              label="%s gate" % zname, opens="unlock zone")
        kx, kz = compass((gx, gz), 12, (byaw + 90) % 360)
        kx, kz = compass((kx, kz), 5, (byaw + 180) % 360)
        place(SIM, zid, "%s_kiosk" % zid.lower(), "Zone_Kiosk", kx, kz, (byaw + 180) % 360, fp=("rect", 4, 3),
              opens="unlock zone", kind="station")
    prev = (c, rad)
# arrival on the Crystal Field (the island nearest the Splice Lab)
cc = ISLANDS[SIM]["parts"]["Crystal"]["c"]
SIM_ARRIVAL = compass(cc, 50, 180)
place(SIM, "Crystal", "sim_arrival_pad", "Hub_SpawnPad", SIM_ARRIVAL[0], SIM_ARRIVAL[1], 0, fp=("circle", 7),
      note="Arrival point. The portal back to the Splice Lab stands beside it.", label="Arrival")
place(SIM, "Crystal", "sim_return", "Zone_Gate", SIM_ARRIVAL[0] - 16, SIM_ARRIVAL[1] + 2, 90, fp=("rect", 16, 4),
      note="Return portal (use the Gateway portal model's ring, or this arch with the barrier hidden)",
      opens="travel: Splice Lab / Wilds")
LOST_SIM = [compass(ISLANDS[SIM]["parts"][z]["c"], ISLANDS[SIM]["parts"][z]["r"] - 7, a)
            for z, a in (("Crystal", 250), ("Goo", 330), ("Vault", 30), ("Frost", 100), ("Rift", 160), ("Chest", 260))]
for k, (x, z) in enumerate(LOST_SIM):
    place(SIM, "Secrets", "lost%02d" % (9 + k), "Prop_LostSpecimen", x, z, 0, fp=("circle", 1),
          note="Lost Specimen %d" % (9 + k), kind="secret")

# =============================================================================
# 3. FERAL WILDS: one big island, five areas around a central crater
# =============================================================================
WILDS = "Wilds"
W_C, W_R = (660.0, -150.0), 250.0
ARRIVAL_ANG = 240.0
W_AREAS = [
    # id, label, from, to (compass), level, ground, monsters, decor, boss
    ("A5", "Lv. 5 area", 204, 276, 5, "Shore", ("Shore_Palm", "Shore_Driftwood", "Shore_TidePool"), "BigGoo"),
    ("A15", "Lv. 15 area", 276, 348, 15, "Jungle", ("Jungle_Giant", "Jungle_Fern", "Jungle_Vines"), None),
    ("A20", "Lv. 20 area", 348, 420, 20, "Ember", ("Ember_Rock", "Ember_Vent", "Ember_LavaPool"), "Abomination"),
    ("A25", "Lv. 25 area", 60, 132, 25, "Bog", ("Bog_Tree", "Bog_Stalk", "Bog_Bubbles"), None),
    ("A30", "Lv. 30 area", 132, 204, 30, "Storm", ("Storm_Crystal", "Storm_Rock", "Storm_Rod"), None),
]
W_EXTRA = dict(A5=("Flora_Reeds", "Rock_Cluster"), A15=("Flora_Bush", "Flora_Fern", "Jungle_Giant"),
               A20=("Rock_Cluster", "Ember_Rock"), A25=("Flora_CapMushroom", "Bog_Tree"), A30=("Rock_Boulder",
                                                                                             "Storm_Crystal"))
CRATER_R = 54.0
RING_PATH_R = 142.0
ISLANDS[WILDS] = dict(name="Feral Wilds", centre=W_C, r=W_R, coast=blob(W_C, W_R, 300, 0.05, 36), crater_r=CRATER_R,
                      areas={})
_rw = random.Random(23)
for ai, (aid, alabel, a0, a1, lvl, ground, decor, boss) in enumerate(W_AREAS):
    mid = (a0 + a1) / 2.0
    ISLANDS[WILDS]["areas"][aid] = dict(label=alabel, a0=a0 % 360, a1=a1 % 360, level=lvl, ground=ground, mid=mid % 360)
    ec = compass(W_C, 150, mid)
    ZONES.append(dict(island=WILDS, id="enemies_" + aid, kind="enemies", shape="circle", c=ec, r=56,
                      note="%s: monsters wander inside this circle (the area itself is the whole sector)" % alabel))
    # gate on the ring path at the start of every area but the first
    if ai > 0:
        gx, gz = compass(W_C, RING_PATH_R, a0)
        place(WILDS, aid, aid + "_gate", "Wild_AreaGate", gx, gz, (a0 + 90) % 360, fp=("rect", 18, 5),
              note="Level gate into the %s (Lv. %d). Only way in: ridges close the rest of the border." % (alabel, lvl),
              label="Lv. %d gate" % lvl, opens="level gate")
    # ridge along the border line (from the crater rim to the coast), with a gap for the ring path
    for k in range(8):
        rr = CRATER_R + 10 + k * 24
        if abs(rr - RING_PATH_R) < 13 and ai > 0:
            continue
        x, z = compass(W_C, rr, a0)
        place(WILDS, aid, "%s_ridge%d" % (aid, k + 1), "Rock_Ridge", x, z, (a0 + 90) % 360, fp=("rect", 26, 10),
              kind="wall")
    # decor: clusters near the sector edges and the coast, keep the enemy circle and the path open
    made = 0
    for k in range(400):
        if made >= 55:
            break
        edge = _rw.random() < 0.55
        a = _rw.uniform(a0 + 3, a0 + 12) if edge and _rw.random() < 0.5 else (
            _rw.uniform(a1 - 12, a1 - 3) if edge else _rw.uniform(a0 + 3, a1 - 3))
        rr = _rw.uniform(CRATER_R + 14, W_R - 12)
        x, z = compass(W_C, rr, a)
        if math.hypot(x - ec[0], z - ec[1]) < 54 or abs(math.hypot(x - W_C[0], z - W_C[1]) - RING_PATH_R) < 10:
            continue
        if any(math.hypot(x - q["x"], z - q["z"]) < 8 for q in PLACE if q["island"] == WILDS):
            continue
        da = math.radians(abs(((a - ARRIVAL_ANG + 180) % 360) - 180))
        if da < math.pi / 2 and rr * math.sin(da) < 11:
            continue           # keep the causeway from the arrival pad to the crater clear
        made += 1
        m = (decor + W_EXTRA[aid])[made % (len(decor) + len(W_EXTRA[aid]))]
        place(WILDS, aid, "%s_decor%02d" % (aid, made), m, x, z, _rw.uniform(0, 360), fp=("circle", 4), kind="decor")
    if boss:
        bx, bz = compass(W_C, 196, mid + 16)
        place(WILDS, aid, "arena_" + boss, "Wild_Arena_" + boss, bx, bz, yaw_to(bx, bz, *W_C), fp=("circle", 19),
              note="%s spawns in the middle of this arena." % boss, label=boss + " arena")
    if lvl in (25, 30):
        ex, ez = compass(W_C, 104, mid - 16)
        place(WILDS, aid, "eggstand_" + aid, "Wild_EggStand", ex, ez, yaw_to(ex, ez, *compass(W_C, RING_PATH_R, mid)),
              fp=("rect", 10, 8), opens="Mythic egg" if lvl == 25 else "Chromatic egg", kind="station",
              label="%s egg stand" % ("Mythic" if lvl == 25 else "Chromatic"))
# central crater: world boss, reached by one causeway from the arrival area
place(WILDS, "Crater", "arena_Colossus", "Wild_Arena_Colossus", W_C[0], W_C[1], (ARRIVAL_ANG) % 360,
      fp=("circle", 40), note="Feral Colossus world boss. Open to every level: the causeway from the arrival "
                              "area is the only way in.", label="Colossus crater")
for k in range(5):
    rr = CRATER_R + 6 + k * 18
    x, z = compass(W_C, rr, ARRIVAL_ANG)
    floor(WILDS, "circle", "Slab", c=(x, z), r=0.1)  # marker only (the causeway is drawn as a path below)
floor(WILDS, "path", "Slab", pts=[compass(W_C, CRATER_R - 6, ARRIVAL_ANG), compass(W_C, RING_PATH_R, ARRIVAL_ANG),
                                  compass(W_C, W_R - 26, ARRIVAL_ANG)], w=12, trim="SlabDark")
floor(WILDS, "ring", "Slab", c=W_C, r=RING_PATH_R, w=10, a0=ARRIVAL_ANG - 33, a1=ARRIVAL_ANG + 360 - 39,
      trim="SlabDark")
W_ARRIVAL = compass(W_C, W_R - 30, ARRIVAL_ANG)
place(WILDS, "A5", "wilds_arrival_pad", "Hub_SpawnPad", W_ARRIVAL[0], W_ARRIVAL[1], yaw_to(*W_ARRIVAL, *W_C),
      fp=("circle", 7), note="Arrival point; the portal back stands beside it.", label="Arrival")
sx_, sz_ = compass(W_ARRIVAL, 14, ARRIVAL_ANG + 90)
place(WILDS, "A5", "wilds_sign", "Wild_ArrivalSign", sx_, sz_, yaw_to(sx_, sz_, *W_C), fp=("rect", 10, 3),
      note="Big map board of the five areas with their levels (names left blank for the owner).")
rx_, rz_ = compass(W_ARRIVAL, 14, ARRIVAL_ANG - 90)
place(WILDS, "A5", "wilds_return", "Wild_AreaGate", rx_, rz_, yaw_to(rx_, rz_, *W_C), fp=("rect", 18, 5),
      note="Return portal to the Splice Lab: here the curtain is the portal and is never hidden.",
      label="Portal home", opens="travel home")
# coast: basalt cliffs and boulders all round, open at the arrival beach
_rc = random.Random(31)
for k in range(48):
    a = k * 7.5 + _rc.uniform(-2, 2)
    if abs(((a - ARRIVAL_ANG + 180) % 360) - 180) < 16:
        continue
    x, z = compass(W_C, W_R - 5, a)
    m = ("Rock_Cliff", "Rock_Boulder", "Rock_Cliff", "Rock_Cluster")[k % 4]
    place(WILDS, "Coast", "wcoast%02d" % k, m, x, z, _rc.uniform(0, 360), fp=("circle", 7 if m == "Rock_Cliff" else 2.5),
          kind="decor")
LOST_WILDS = [compass(W_C, 228, a) for a in (226, 300, 20, 92, 160)] + [compass(W_C, CRATER_R + 4, 60)]
for k, (x, z) in enumerate(LOST_WILDS):
    place(WILDS, "Secrets", "lost%02d" % (15 + k), "Prop_LostSpecimen", x, z, 0, fp=("circle", 1),
          note="Lost Specimen %d" % (15 + k), kind="secret")

# =============================================================================
# numbers for the docs
# =============================================================================
WALK = 16.0  # studs per second (default WalkSpeed)


def walk_time(a, b, via=None):
    pts = [a] + (via or []) + [b]
    d = sum(math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1))
    return d, d / WALK


def summary():
    spawn = (0.0, 22.0)
    rows = []
    for nm, target, via in (
            ("Quest Board", (-19, 23), None),
            ("Hatchery Walk", (-16, 40), None),
            ("Lab 2 / Lab 5 entrance", (-102, 0), [(-24, 14)]),
            ("Lab 1 / 3 / 4 / 6 entrance", (-102, 80), [(-24, 24), (-52, 52), (-86, 76)]),
            ("Specimen Shop counter", (-50, 84), [(-6, 64)]),
            ("Mutant Wheel", (52, 104), [(6, 64)]),
            ("Gateway portals", (0, -100), [(-20, 10), (-8, -32)]),
            ("Hall of Champions", (0, 150), None),
            ("Fishing Dock", (-80, 182), [(-6, 64), (-30, 134), (-72, 176)]),
    ):
        d, t = walk_time(spawn, target, via)
        rows.append((nm, round(d), round(t, 1)))
    return rows


def area(poly):
    s = 0.0
    for i in range(len(poly)):
        x1, z1 = poly[i - 1]
        x2, z2 = poly[i]
        s += x1 * z2 - x2 * z1
    return abs(s) / 2


if __name__ == "__main__":
    print("placements:", len(PLACE), " floors:", len(FLOORS), " zones:", len(ZONES))
    from collections import Counter
    print(Counter(p["island"] for p in PLACE))
    print(Counter(p["kind"] for p in PLACE))
    print("main island area: %.0f studs^2" % area(ISLANDS[MAIN]["coast"]))
    xs = [p[0] for p in ISLANDS[MAIN]["coast"]]
    zs = [p[1] for p in ISLANDS[MAIN]["coast"]]
    print("main extents x %.0f..%.0f z %.0f..%.0f" % (min(xs), max(xs), min(zs), max(zs)))
    for r in summary():
        print("  %-28s %4d studs  %4.1f s" % r)
    print(sorted(set(p["model"] for p in PLACE)))
