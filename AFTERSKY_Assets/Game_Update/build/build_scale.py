"""python3 build_scale.py -> ../1_UPDATE_RULES/REAL_SCALE_TABLE.csv/.json and ../3_SCRIPTS/Shared/RealScale.lua"""
import csv, json, os, statistics
import scale_data as D

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(HERE, "..")
S = D.STUDS_PER_METRE
PLAYER = 1.75
assets = json.load(open(os.path.join(A, "manifest.json")))["assets"]
MIN_HITBOX = 2.5
# a creature this small is met in a group, so the fight keeps its weight
GROUPS = {"Rust_Rat": (3, 5), "Lantern_Moth": (4, 6), "Glass_Crow": (3, 5), "Tunnel_Rat_Swarm": (2, 3), "Echo_Bat": (3, 4), "Aurora_Fox": (2, 3)}

medians = {}
for c in D.WEAPONS:
    medians[c] = statistics.median(max(a["size_studs"]) for a in assets if a["category"] == "Weapons/" + c)

rows = []
for a in assets:
    n, cat = a["name"], a["category"]
    top, size = cat.split("/")[0], a["size_studs"]
    f, group, note = 1.0, "", ""
    # star maps share three names with mission models, so look names up by category
    entry = (D.CREATURES.get(n) or D.MISSIONS.get(n) or D.ENV_SCALE.get(n)) if top in ("Monsters", "NPCs", "Missions", "Environment") else None
    if entry:
        kind, ref, axis, cur, target = entry
        if target:
            f = round(target * S / cur, 3)
        real = target or round(cur / S, 2)
        if kind == "boss" or kind == "myth" or kind == "god":
            note = "Larger than life on purpose"
        if n in GROUPS:
            group = "%d-%d" % GROUPS[n]
    elif top == "Environment":
        axis = "H"
        kit = next(((p, v) for p, v in D.ENV_KITS.items() if n.startswith(p)), None)
        kind, ref = next((k, r) for p, k, r in D.ENV_KEEP if n.startswith(p)) if not kit else ("building", kit[1][1])
        cur = size[2]
        if kit:
            f, note = kit[1][0], "Whole kit: scale the finished building once, never single pieces"
        real = round(cur * f / S, 2)
    elif top == "Weapons":
        c = cat.split("/")[1]
        target, ref = D.WEAPONS[c]
        kind, axis, cur = "weapon", "L", max(size)
        real = round(cur / S, 2)
        if target:
            note = "Optional real length: factor %.3f (off by default)" % (target * S / medians[c])
        else:
            note = "Keep"
    elif top == "Items":
        kind, axis, cur = "pickup", "L", max(size)
        ref, real = "Small object, shown 1-2 times real size on the ground so it can be seen", round(cur / S, 2)
    elif top in ("Wearables", "Accessories"):
        kind, axis, cur = "worn", "H", size[2]
        ref, real, note = "Fitted to the avatar, scales with the avatar only", round(cur / S, 2), "Never scale from this table"
    else:
        kind, axis, cur = "sky", "H", size[2]
        ref, real, note = "Star map", round(cur / S, 2), "Never scale from this table"
    box = [round(v * f, 2) for v in size]
    pad = ""
    if top == "Monsters" and max(box) and min(sorted(box)[1:]) < MIN_HITBOX:
        pad = MIN_HITBOX
    rows.append({"name": n, "category": cat, "kind": kind, "action": "scale" if f != 1 else "keep", "factor": f,
                 "real_reference": ref, "measured": {"L": "length", "W": "width", "H": "height"}[axis],
                 "now_studs": cur, "real_metres": real, "times_player_height": round(real / PLAYER, 2),
                 "size_now_studs": size, "size_after_studs": box, "min_hitbox_studs": pad, "group_size": group, "note": note})

os.makedirs(OUT + "/1_UPDATE_RULES", exist_ok=True); os.makedirs(OUT + "/3_SCRIPTS/Shared", exist_ok=True)
json.dump({"studs_per_metre": S, "player_height_studs": PLAYER * S, "rows": rows}, open(OUT + "/1_UPDATE_RULES/REAL_SCALE_TABLE.json", "w"), indent=1)
with open(OUT + "/1_UPDATE_RULES/REAL_SCALE_TABLE.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    keys = [k for k in rows[0]]
    w.writerow(keys)
    for r in rows:
        w.writerow([" x ".join("%g" % v for v in r[k]) if isinstance(r[k], list) else r[k] for k in keys])

ambiguous = []
lua = ["-- AFTERSKY RealScale (ModuleScript, ReplicatedStorage.Shared.RealScale)",
    "-- Made together with 1_UPDATE_RULES/REAL_SCALE_TABLE.csv. If you change a size, change it in both.",
       "-- Size = the shipped model's box in Roblox axes (X width, Y height, Z length). Factor = what it is multiplied by.",
       "local R = {}", "", "R.StudsPerMetre = %g" % S, "R.PlayerHeight = %g" % (PLAYER * S), "R.MinHitbox = %g" % MIN_HITBOX,
       "-- Weapons keep Factor 1: the attack animations and trails were built around their length.", "",
       "-- [name] = { Kind, Factor, sizeX, sizeY, sizeZ, optional group min, group max }", "R.Models = {"]
seen = {}
for r in rows:
    if r["kind"] in ("worn", "sky"): continue
    if r["name"] in seen:  # a trophy and a weapon can share a name; both must agree on "keep"
        assert r["factor"] == seen[r["name"]] == 1, r["name"]
        ambiguous.append(r["name"]); continue
    seen[r["name"]] = r["factor"]
    x, y, z = r["size_now_studs"]
    f = r["factor"]
    g = GROUPS.get(r["name"])
    lua.append('\t["%s"] = { "%s", %g, %g, %g, %g%s },' % (r["name"], r["kind"], f, x, z, y, ", %d, %d" % g if g else ""))
lua += ["}", "", "-- two different models share these names, so the tool never resizes them", "R.Ambiguous = { %s }" % ", ".join("%s = true" % n for n in ambiguous),
        "", "function R.Get(name)", "\tlocal m = R.Models[name]", "\tif not m then", "\t\treturn nil", "\tend",
        "\treturn { Kind = m[1], Factor = m[2], Size = Vector3.new(m[3], m[4], m[5]), Target = Vector3.new(m[3], m[4], m[5]) * m[2],",
        "\t\tGroupMin = m[6] or 1, GroupMax = m[7] or 1 }", "end", "", "return R", ""]
open(OUT + "/3_SCRIPTS/Shared/RealScale.lua", "w").write("\n".join(lua))
from collections import Counter
print(Counter((r["category"].split("/")[0], r["action"]) for r in rows))
for r in rows:
    if r["action"] == "scale" and "Whole kit" not in r["note"]:
        print("%-30s x%-6g %s %.2f -> %.2f studs (%.2f m) box %s %s" % (r["name"], r["factor"], r["measured"], r["now_studs"], r["now_studs"] * r["factor"], r["real_metres"], r["size_after_studs"], r["group_size"]))
