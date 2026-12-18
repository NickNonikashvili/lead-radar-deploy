"""
Grow a Mutant v0.6 - layout of Feral Wild II (Frozen Wild) and Feral Wild III (Abyss Wild).

Pure Python (no Blender). The maps (make_island_maps.py), the renders (assemble_islands.py) and the placement JSON
files are all made from this file. Both islands copy the Feral Wilds plan (blender/world2/layout.py, WILDS):
a round island, five pie areas of 72 degrees around a central crater, a ring path with a level gate at the start of
areas 2-5, rock ridges on the area borders, one causeway from the arrival beach to the crater.

Conventions (same as World_Redesign): Roblox studs, x = east, z = south, y = up, north = -Z on the maps.
yaw = the compass direction the model's FRONT faces (0 north, 90 east). Every model is built facing north (-Z), so:
    model:PivotTo(CFrame.new(x, GROUND + y, z) * CFrame.Angles(0, math.rad(-yaw), 0))
"""
import json
import math
import os
import random

GROUND = 4.0
R = 262.0               # island radius
CRATER_R = 56.0
RING_PATH_R = 150.0
ARRIVAL_ANG = 240.0
ENEMY_R = 158.0          # enemy circle centre distance from the island centre
ENEMY_RADIUS = 56.0


def compass(c, r, deg):
    a = math.radians(deg)
    return (c[0] + r * math.sin(a), c[1] - r * math.cos(a))


def yaw_to(x, z, tx, tz):
    return math.degrees(math.atan2(tx - x, -(tz - z))) % 360.0


def blob(c, r, seed, wobble=0.05, n=36):
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6.28) for _ in range(3)]
    pts = []
    for i in range(n):
        a = 360.0 * i / n
        k = 1 + wobble * (math.sin(math.radians(a) * 2 + ph[0]) * 0.6 + math.sin(math.radians(a) * 3 + ph[1]) * 0.3
                          + math.sin(math.radians(a) * 5 + ph[2]) * 0.2)
        pts.append(compass(c, r * k, a))
    return pts


# ------------------------------------------------------------------------------------------------- the two islands
# area: id, name, from, to (compass deg), level, ground colour (palette), decor models, boss arena
ISLAND_DEFS = {
    "FrozenWild": dict(
        name="Frozen Wild", prefix="FrostWild_", centre=(1500.0, -150.0), sea="Shark", coast_seed=410,
        rim="FrostWild_Ridge", coast_models=("FrostWild_Ridge", "FrostWild_FrozenRock", "FrostWild_Ridge",
                                             "FrostWild_IcicleSpire"),
        crater=("FrostWild_Crater_FrostColossus", "Frozen Crater", "Frost Colossus", "Giant Mammoth", 80),
        areas=[
            ("F1", "Frost Shore", 204, 276, 55, "Snow", ("FrostWild_IceFloe", "FrostWild_Snowdrift",
                                                         "FrostWild_FrozenRock", "FrostWild_SnowPine"),
             ("FrostWild_Arena_Den", "Snowball Goo", "Giant Blob", 60)),
            ("F2", "Pine Drifts", 276, 348, 65, "FrostLight", ("FrostWild_SnowPine", "FrostWild_SnowPine",
                                                              "FrostWild_Snowdrift", "FrostWild_FrozenRock"), None),
            ("F3", "Ice Caverns", 348, 420, 75, "IceBlue", ("FrostWild_IceArch", "FrostWild_IcicleCluster",
                                                           "FrostWild_FrozenRock", "FrostWild_IcicleCluster"),
             ("FrostWild_Arena_Den", "The Frostbite Hydra", "Giant Hydra", 85)),
            ("F4", "Aurora Fields", 60, 132, 85, "Frost", ("FrostWild_AuroraCrystal", "FrostWild_Snowdrift",
                                                          "FrostWild_AuroraCrystal", "FrostWild_IcicleCluster"), None),
            ("F5", "Blizzard Peak", 132, 204, 95, "FrostDark", ("FrostWild_IcicleSpire", "FrostWild_FrozenRock",
                                                               "FrostWild_IcicleCluster", "FrostWild_Snowdrift"),
             ("FrostWild_Arena_BlizzardWyrm", "The Blizzard Wyrm", "Giant Wyvern", 105)),
        ],
        eggs=[("F5", "FrostWild_EggStand", "Frost Egg", 95)],
        portal_area="F5", portal_model="Portal_ToAbyss",
        portal_note="To the Abyss Wild. Opens once The Blizzard Wyrm is calmed.",
        prev="Feral Wilds",
    ),
    "AbyssWild": dict(
        name="Abyss Wild", prefix="Abyss_", centre=(2400.0, -150.0), sea="NightDark", coast_seed=520,
        rim="Abyss_Ridge", coast_models=("Abyss_Ridge", "Abyss_BrainCoral", "Abyss_Ridge", "Abyss_KelpStalk"),
        crater=("Abyss_Crater_TheMaw", "The Maw", "Deep Leviathan", "Giant Leviathan", 200),
        areas=[
            ("B1", "Kelp Forest", 204, 276, 110, "ShoreDark", ("Abyss_KelpStalk", "Abyss_KelpStalk",
                                                              "Abyss_GiantClam", "Abyss_BubbleVent"),
             ("Abyss_Arena_Den", "Old Clamjaw", "Giant Crab", 120)),
            ("B2", "Coral Maze", 276, 348, 140, "Shore", ("Abyss_CoralBush", "Abyss_CoralFan", "Abyss_BrainCoral",
                                                          "Abyss_CoralBush"), None),
            ("B3", "Sunken Wrecks", 348, 420, 175, "SandstoneDark", ("Abyss_WreckHull", "Abyss_Anchor",
                                                                     "Abyss_KelpStalk", "Abyss_BubbleVent"),
             ("Abyss_Arena_Den", "The Gloom Angler", "Giant Piranha", 185)),
            ("B4", "Glow Trench", 60, 132, 215, "Starwhale", ("Abyss_GlowAnemone", "Abyss_BubbleVent",
                                                              "Abyss_GlowAnemone", "Abyss_BrainCoral"), None),
            ("B5", "Abyss Rift", 132, 204, 255, "Obsidian", ("Abyss_RiftVent", "Abyss_GlowAnemone",
                                                            "Abyss_RiftVent", "Abyss_BubbleVent"),
             ("Abyss_Arena_AbyssSovereign", "The Abyss Sovereign", "Giant Kraken", 290)),
        ],
        eggs=[("B2", "Abyss_EggStand", "Abyss Egg", 140), ("B4", "Abyss_TrenchEggStand", "Trench Egg", 215)],
        portal_area=None, portal_model=None, portal_note=None,
        prev="Frozen Wild",
    ),
}

# where Portal_ToFrozen goes in the existing Feral Wilds (blender/world2/layout.py: W_C = (660, -150), Storm = A30)
FERAL_C = (660.0, -150.0)
PORTAL_TO_FROZEN = dict(model="Portal_ToFrozen", x=None, z=None, yaw=None, r=214.0, ang=192.0,
                        note="Feral Wilds, far end of the Storm area (A30, compass 132-204), near the coast. "
                             "Opens once The Storm Tyrant is calmed (FeralWild_Final).")
PORTAL_TO_FROZEN["x"], PORTAL_TO_FROZEN["z"] = (round(v, 2) for v in compass(FERAL_C, PORTAL_TO_FROZEN["r"],
                                                                              PORTAL_TO_FROZEN["ang"]))
PORTAL_TO_FROZEN["yaw"] = round(yaw_to(PORTAL_TO_FROZEN["x"], PORTAL_TO_FROZEN["z"], *FERAL_C), 1)


def build(key):
    D = ISLAND_DEFS[key]
    C = D["centre"]
    PLACE, ZONES, FLOORS = [], [], []

    def place(area, pid, model, x, z, yaw=0.0, y=0.0, fp=None, note="", label=None, kind="feature", **extra):
        d = dict(area=area, id=pid, model=model, x=round(x, 2), z=round(z, 2), y=round(y, 2),
                 yaw=round(yaw % 360.0, 1), local_x=round(x - C[0], 2), local_z=round(z - C[1], 2), fp=fp,
                 note=note, label=label, kind=kind)
        d.update(extra)
        PLACE.append(d)

    coast = blob(C, R, D["coast_seed"], 0.05, 36)
    rnd = random.Random(23 if key == "FrozenWild" else 29)
    areas = {}
    for ai, (aid, name, a0, a1, lvl, ground, decor, boss) in enumerate(D["areas"]):
        mid = (a0 + a1) / 2.0
        areas[aid] = dict(name=name, a0=a0 % 360, a1=a1 % 360, level=lvl, ground=ground, mid=mid % 360, n=ai + 1)
        ec = compass(C, ENEMY_R, mid)
        ZONES.append(dict(area=aid, id="enemies_" + aid, kind="enemies", c=(round(ec[0], 2), round(ec[1], 2)),
                          r=ENEMY_RADIUS, note="%s monsters (Lv. %d) wander inside this circle." % (name, lvl)))
        if ai > 0:
            gx, gz = compass(C, RING_PATH_R, a0)
            place(aid, aid + "_gate", D["prefix"] + "AreaGate", gx, gz, (a0 + 90) % 360, fp=("rect", 18, 5),
                  note="Level gate into %s (Lv. %d)." % (name, lvl), label="Lv. %d gate" % lvl, kind="gate")
        for k in range(8):
            rr = CRATER_R + 10 + k * 25
            if rr > R - 14:
                break
            if abs(rr - RING_PATH_R) < 13 and ai > 0:
                continue
            x, z = compass(C, rr, a0)
            place(aid, "%s_ridge%d" % (aid, k + 1), D["rim"], x, z, (a0 + 90) % 360, fp=("rect", 26, 10), kind="wall")
        if boss:
            arena, bname, body, blvl = boss
            final = arena.endswith(("BlizzardWyrm", "AbyssSovereign"))
            bx, bz = compass(C, 198 if final else 200, mid + (6 if final else 16))
            place(aid, "arena_" + aid, arena, bx, bz, yaw_to(bx, bz, *C), fp=("circle", 24 if final else 19),
                  note="%s (%s, Lv. %d) spawns on the disc in the middle.%s" % (
                      bname, body, blvl, " FINAL boss of the island." if final else ""),
                  label=("FINAL: " if final else "") + bname, kind="arena", boss=bname, body=body, boss_level=blvl,
                  final=final)
        for egg_area, egg_model, egg, egg_lvl in D["eggs"]:
            if aid != egg_area:
                continue
            ex, ez = compass(C, 108, mid - 16)
            place(aid, "eggstand_" + aid, egg_model, ex, ez, yaw_to(ex, ez, *compass(C, RING_PATH_R, mid)),
                  fp=("rect", 10, 8), note="%s stand (unlock Lv. %d; see 1_Config stands_new)." % (egg, egg_lvl),
                  label=egg, kind="station")
        if aid == D["portal_area"]:
            px, pz = compass(C, R - 40, a1 - 12)
            place(aid, "portal_next", D["portal_model"], px, pz, yaw_to(px, pz, *C), fp=("rect", 17, 8),
                  note=D["portal_note"], label="Portal: Abyss Wild", kind="portal")
    # crater
    cm, cname, cboss, cbody, clvl = D["crater"]
    place("Crater", "crater", cm, C[0], C[1], ARRIVAL_ANG, fp=("circle", 40),
          note="%s: %s (%s, Lv. %d) for the whole server. Open to every level; the causeway from the arrival "
               "beach is the only way in." % (cname, cboss, cbody, clvl), label=cname, kind="arena", boss=cboss,
          body=cbody, boss_level=clvl, final=False)
    FLOORS.append(dict(kind="path", pts=[compass(C, CRATER_R - 6, ARRIVAL_ANG), compass(C, RING_PATH_R, ARRIVAL_ANG),
                                         compass(C, R - 26, ARRIVAL_ANG)], w=12))
    FLOORS.append(dict(kind="ring", c=C, r=RING_PATH_R, w=10, a0=ARRIVAL_ANG - 33, a1=ARRIVAL_ANG + 360 - 39))
    # arrival
    ax, az = compass(C, R - 30, ARRIVAL_ANG)
    place("F1" if key == "FrozenWild" else "B1", "arrival_pad", "Hub_SpawnPad", ax, az, yaw_to(ax, az, *C),
          fp=("circle", 7), note="Arrival point (players land here from the portal).", label="Arrival", kind="spawn")
    a1_ = "F1" if key == "FrozenWild" else "B1"
    sx, sz = compass((ax, az), 15, ARRIVAL_ANG + 90)
    place(a1_, "arrival_sign", D["prefix"] + "ArrivalSign", sx, sz, yaw_to(sx, sz, *C), fp=("rect", 10, 3),
          note="Map board of the five areas with their levels.", label="Map board", kind="sign")
    rx, rz = compass((ax, az), 18, ARRIVAL_ANG - 90)
    place(a1_, "portal_home", "Portal_Return", rx, rz, yaw_to(rx, rz, *C), fp=("rect", 17, 8),
          note="Return portal to your base. Always open.", label="Portal: Base", kind="portal", target="Base")
    bx, bz = compass(C, R - 9, ARRIVAL_ANG - 10)
    place(a1_, "portal_back", "Portal_Return", bx, bz, yaw_to(bx, bz, *C), fp=("rect", 17, 8),
          note="Return portal to the %s. Always open." % D["prev"], label="Portal: " + D["prev"], kind="portal",
          target=D["prev"])
    # decor
    for ai, (aid, name, a0, a1, lvl, ground, decor, boss) in enumerate(D["areas"]):
        mid = (a0 + a1) / 2.0
        ec = compass(C, ENEMY_R, mid)
        made = 0
        for k in range(600):
            if made >= 52:
                break
            edge = rnd.random() < 0.55
            a = rnd.uniform(a0 + 3, a0 + 12) if edge and rnd.random() < 0.5 else (
                rnd.uniform(a1 - 12, a1 - 3) if edge else rnd.uniform(a0 + 3, a1 - 3))
            rr = rnd.uniform(CRATER_R + 14, R - 16)
            x, z = compass(C, rr, a)
            if math.hypot(x - ec[0], z - ec[1]) < 50 or abs(math.hypot(x - C[0], z - C[1]) - RING_PATH_R) < 11:
                continue
            clear = 9.0
            bad = False
            for q in PLACE:
                fr = q["fp"][1] if q["fp"] and q["fp"][0] == "circle" else (max(q["fp"][1:]) / 2 if q["fp"] else 4)
                if math.hypot(x - q["x"], z - q["z"]) < fr + clear:
                    bad = True
                    break
            if bad:
                continue
            da = math.radians(abs(((a - ARRIVAL_ANG + 180) % 360) - 180))
            if da < math.pi / 2 and rr * math.sin(da) < 13:
                continue
            made += 1
            m = decor[made % len(decor)]
            place(aid, "%s_decor%02d" % (aid, made), m, x, z, rnd.uniform(0, 360), fp=("circle", 4), kind="decor")
    # coast wall
    rc = random.Random(D["coast_seed"])
    for k in range(52):
        a = k * (360 / 52) + rc.uniform(-1.5, 1.5)
        if abs(((a - ARRIVAL_ANG + 180) % 360) - 180) < 17:
            continue
        m = D["coast_models"][k % 4]
        x, z = compass(C, R - 6, a)
        if any(q["kind"] == "portal" and math.hypot(x - q["x"], z - q["z"]) < 16 for q in PLACE):
            continue
        yaw = (a + 90) % 360 if m == D["rim"] else rc.uniform(0, 360)
        place("Coast", "coast%02d" % k, m, x, z, yaw, fp=("rect", 26, 10) if m == D["rim"] else ("circle", 4),
              kind="decor")
    return dict(key=key, name=D["name"], centre=C, radius=R, crater_r=CRATER_R, ring_path_r=RING_PATH_R,
                arrival_ang=ARRIVAL_ANG, ground_y=GROUND, coast=[(round(x, 2), round(z, 2)) for x, z in coast],
                areas=areas, place=PLACE, zones=ZONES, floors=FLOORS, sea=D["sea"])


ISLANDS = {k: build(k) for k in ISLAND_DEFS}


def feral_wilds_clearance():
    """Ids of Feral Wilds decor (blender/world2/layout.py) that sit inside the Portal_ToFrozen footprint."""
    import sys
    here = os.path.dirname(os.path.abspath(__file__))
    w2 = os.path.normpath(os.path.join(here, "..", "..", "..", "blender", "world2"))
    sys.path.insert(0, w2)
    try:
        import layout as WL
    except Exception:
        return []
    px, pz = PORTAL_TO_FROZEN["x"], PORTAL_TO_FROZEN["z"]
    out = []
    for q in WL.PLACE:
        if q["island"] == WL.WILDS and math.hypot(q["x"] - px, q["z"] - pz) < 14 and q["kind"] in ("decor",
                                                                                                   "secret"):
            out.append(q["id"])
    return out


def write_json(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    for k, isl in ISLANDS.items():
        doc = dict(island=isl["name"], centre=isl["centre"], radius=isl["radius"], ground_y=GROUND,
                   note="x/z are world studs for the suggested centre; local_x/local_z are offsets from the island "
                        "centre, so the island can be moved. yaw = compass direction the model's front faces. "
                        "PivotTo(CFrame.new(x, ground_y + y, z) * CFrame.Angles(0, math.rad(-yaw), 0)).",
                   areas=isl["areas"], enemy_zones=isl["zones"], floors=isl["floors"], place=isl["place"])
        with open(os.path.join(out_dir, "placement_%s.json" % k), "w") as f:
            json.dump(doc, f, indent=1)
    with open(os.path.join(out_dir, "placement_FeralWilds_portal.json"), "w") as f:
        json.dump(dict(PORTAL_TO_FROZEN, remove_feral_decor=feral_wilds_clearance()), f, indent=1)


if __name__ == "__main__":
    for k, isl in ISLANDS.items():
        kinds = {}
        for q in isl["place"]:
            kinds[q["kind"]] = kinds.get(q["kind"], 0) + 1
        print(k, len(isl["place"]), kinds)
        for q in isl["place"]:
            if q["kind"] in ("arena", "portal", "station", "spawn", "sign"):
                print("   %-14s %-32s (%7.1f, %7.1f) yaw %5.1f  local (%6.1f, %6.1f)" % (
                    q["id"], q["model"], q["x"], q["z"], q["yaw"], q["local_x"], q["local_z"]))
    print("Portal_ToFrozen", PORTAL_TO_FROZEN, feral_wilds_clearance())
