"""
World redesign: write the placement data and the model table from layout.py and the build manifest.

    python world2/make_world_docs.py OUT_DIR MANIFEST_JSON

Writes
    OUT_DIR/4_Placement/placement.json   every model: island, district, id, model, Roblox position and yaw
    OUT_DIR/4_Placement/placement.csv    the same as a spreadsheet
    OUT_DIR/4_Placement/floors.json      paved floors (circle / rect / path / ring) and island shapes
    OUT_DIR/4_Placement/zones.json       gameplay areas (gardens, breakable fields, enemy areas, meteor lawns)
    OUT_DIR/3_Models/MODELS.md           every model: size, triangles, named parts, where it is used
"""
import csv
import json
import math
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import layout as L  # noqa: E402

GROUND = 4.0   # the game's ground height (studs); layout heights are above it
ORIGINS = {"Main": (0.0, 0.0), "Sim": L.ISLANDS["Sim"]["centre"], "Wilds": L.ISLANDS["Wilds"]["centre"]}
ISLAND_NAME = {"Main": "Splice Lab (main island)", "Sim": "Mutant Simulator", "Wilds": "Feral Wilds"}


def r2(v):
    return round(float(v), 2)


def main():
    out, manifest_path = sys.argv[1], sys.argv[2]
    pdir = os.path.join(out, "4_Placement")
    os.makedirs(pdir, exist_ok=True)
    rows = []
    for p in L.PLACE:
        ox, oz = ORIGINS[p["island"]]
        rows.append(dict(id=p["id"], island=p["island"], district=p["district"], model=p["model"], kind=p["kind"],
                         x=r2(p["x"]), y=r2(GROUND + p["y"]), z=r2(p["z"]), yaw=r2(p["yaw"]),
                         local_x=r2(p["x"] - ox), local_z=r2(p["z"] - oz), height_above_ground=r2(p["y"]),
                         label=p.get("label") or "", opens=p.get("opens") or "", note=p.get("note") or ""))
    doc = dict(
        about="Grow a Mutant world redesign: where every model goes. Roblox studs. x = east, z = south, "
              "y = up (ground at %g). yaw = compass direction the model's front faces (0 = north = -Z, 90 = east). "
              "Place with CFrame.new(x, y, z) * CFrame.Angles(0, math.rad(-yaw), 0) on the model's pivot "
              "(bottom centre). To move a whole island, add the same offset to every x/z of that island "
              "(local_x/local_z are relative to the island origin)." % GROUND,
        ground_y=GROUND, island_origins={k: [r2(v[0]), r2(v[1])] for k, v in ORIGINS.items()},
        count=len(rows), placements=rows)
    with open(os.path.join(pdir, "placement.json"), "w") as f:
        json.dump(doc, f, indent=1)
    with open(os.path.join(pdir, "placement.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    def pt(p):
        return [r2(p[0]), r2(p[1])]

    floors = []
    for fl in L.FLOORS:
        if fl["kind"] == "circle" and fl["r"] <= 1:
            continue
        d = {k: v for k, v in fl.items() if k not in ("pts",)}
        if "c" in d:
            d["c"] = pt(d["c"])
        if "pts" in fl:
            d["pts"] = [pt(q) for q in fl["pts"]]
        d["top_y"] = round(GROUND + 0.2 + 0.04 * fl["layer"], 2)
        floors.append(d)
    islands = {}
    for k, isl in L.ISLANDS.items():
        e = {kk: vv for kk, vv in isl.items() if kk not in ("coast", "parts", "areas")}
        if "coast" in isl:
            e["coast"] = [pt(q) for q in isl["coast"]]
        if "parts" in isl:
            e["zones"] = {zid: dict(name=zp["name"], centre=pt(zp["c"]), radius=zp["r"], ground=zp["ground"],
                                    level=zp["level"], coast=[pt(q) for q in zp["coast"]])
                          for zid, zp in isl["parts"].items()}
        if "areas" in isl:
            e["areas"] = isl["areas"]
        if "centre" in e:
            e["centre"] = pt(e["centre"])
        islands[k] = e
    with open(os.path.join(pdir, "floors.json"), "w") as f:
        json.dump(dict(about="Island outlines (coast polygons, x/z) and paved floors. Floors are flat slabs "
                             "0.2 above the ground with a 1-stud darker trim (material Slab / trim SlabDark, see "
                             "the style guide). top_y is the slab's top, from its layer: 4.20 lab lanes and the "
                             "Wilds ring, 4.24 avenues, lab front paths and paths, 4.28 round plazas. Floors that "
                             "touch are never on the same layer, so the higher one covers the other and nothing "
                             "flickers. path = polyline with width w; ring = arc around c from compass "
                             "a0 to a1 with width w.",
                       ground_y=GROUND, islands=islands, floors=floors), f, indent=1)
    zones = []
    for z in L.ZONES:
        d = dict(z)
        if "c" in d:
            d["c"] = pt(d["c"])
        zones.append(d)
    with open(os.path.join(pdir, "zones.json"), "w") as f:
        json.dump(dict(about="Gameplay areas: garden (mutants wander), breakables (where crystals spawn), "
                             "enemies (where wild mutants wander), meteor (where meteors may land). Circles: c, r. "
                             "Rects: centre c, w x d, turned to yaw.", zones=zones), f, indent=1)

    # ---------------------------------------------------------------- model table
    man = json.load(open(manifest_path))
    used = Counter(p["model"] for p in L.PLACE)
    where = defaultdict(set)
    for p in L.PLACE:
        where[p["model"]].add(ISLAND_NAME[p["island"]].split(" (")[0])
    lines = ["# World models", "",
             "Every model in the world redesign kit. Sizes are in studs (width x depth x height, the front is "
             "the depth side facing -Z). **Parts** lists the named parts the game code can reach (each is a "
             "separate MeshPart in the import); everything else is one mesh per material.", "",
             "Total: **%d models**, placed **%d** times on the three islands (plus the lab add-ons, which "
             "players place)." % (len(man), sum(used.values())), ""]
    cats = []
    for e in man:
        if e["category"] not in cats:
            cats.append(e["category"])
    for cat in cats:
        lines += ["## %s" % cat, "", "| Model | Size | Triangles | Placed | Parts for code | What it is |",
                  "|---|---|---|---|---|---|"]
        for e in [e for e in man if e["category"] == cat]:
            groups = sorted({p["name"].split("__")[0] for p in e["parts"]} - {e["name"]})
            groups = [g[len(e["name"]) + 1:] if g.startswith(e["name"] + "_") else g for g in groups]
            dims = " x ".join("%g" % round(d, 1) for d in e["dims"][:2]) + " x %g" % round(e["dims"][2], 1)
            lines.append("| `%s` | %s | %d | %s | %s | %s |" % (
                e["name"], dims, e["tris"], used.get(e["name"], 0) or "-",
                ", ".join("`_%s`" % g for g in groups) or "-", e["desc"].replace("|", "/")))
        lines.append("")
    os.makedirs(os.path.join(out, "3_Models"), exist_ok=True)
    with open(os.path.join(out, "3_Models", "MODELS.md"), "w") as f:
        f.write("\n".join(lines) + "\n")
    print("placements %d, floors %d, zones %d, models %d" % (len(rows), len(floors), len(zones), len(man)))


if __name__ == "__main__":
    main()
