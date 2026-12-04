"""Validate a v3 constellation kit + mission file.  python3 validate_kits.py file.json [more.json ...]"""
import json, sys

ANCH = json.load(open("/workspace/lead-radar-deploy/AFTERSKY_Assets/Redesign_v3/_work/anchors.json"))["regions"]
OLD = {c["name"]: c for c in json.load(open("/workspace/lead-radar-deploy/AFTERSKY_Assets/Reference/constellations.json"))}
TEMPLATES = {"T1_TRIAL", "T2_GAUNTLET", "T3_HUNT", "T4_RITUAL", "T5_ESCORT", "T6_RUN", "T7_RIDDLE", "T8_RAID"}
KEYS = ["Z", "X", "C", "V", "F"]
TOP = ["name", "grade", "type", "signature_color", "fantasy", "passive", "m1", "moves", "awakening", "combo", "missions"]
MOVE = ["key", "name", "kind", "effect", "damage_tier", "cooldown_s", "range_studs", "cc", "vfx", "counter"]
MIS = ["variant", "template", "title", "region", "landmark", "min_level", "rumor", "clues", "trigger", "steps", "final", "fail", "minutes"]
LV = {"Historical": (30, 80), "Fable": (150, 400), "God Tier": (700, 1200)}

errors = 0


def err(msg):
    global errors
    errors += 1
    print("ERROR:", msg)


ACQ = ["summary", "requirements", "final_condition_pool", "final_mission", "succession", "burden"]


def check_outer_god(c):
    """The ??? (grade Outer God) has no missions: it is earned through the hidden ending (acquisition block)."""
    a = c.get("acquisition") or {}
    for k in ACQ:
        if not a.get(k):
            err("???: acquisition missing %s" % k)
    if c.get("missions"):
        err("???: the Outer God must not have Star Seer missions")


for path in sys.argv[1:]:
    data = json.load(open(path))
    if not isinstance(data, list):
        err("%s: top level must be a JSON array" % path)
        continue
    for c in data:
        n = c.get("name", "?")
        og = c.get("grade") == "Outer God"
        for k in TOP:
            if og and k == "missions":
                continue
            if k not in c or c[k] in ("", None, []):
                err("%s: missing %s" % (n, k))
        if n not in OLD:
            err("%s: not a known constellation name" % n)
        elif OLD[n]["grade"] != c.get("grade") and not (og and OLD[n]["grade"] == "???"):
            err("%s: grade should be %s" % (n, OLD[n]["grade"]))
        if c.get("type") not in ("Valor", "Element", "Form"):
            err("%s: type must be Valor, Element or Form" % n)
        if not isinstance(c.get("passive"), dict) or not c["passive"].get("name") or not c["passive"].get("effect"):
            err("%s: passive needs name and effect" % n)
        mv = c.get("moves", [])
        if [m.get("key") for m in mv] != KEYS:
            err("%s: moves must be exactly Z, X, C, V, F in that order" % n)
        for m in mv:
            for k in MOVE:
                if k not in m or m[k] in ("", None):
                    err("%s %s: move missing %s" % (n, m.get("key"), k))
            if not isinstance(m.get("damage_tier"), (int, float)) or not 0 <= m.get("damage_tier", -1) <= 6:
                err("%s %s: damage_tier must be 0-6" % (n, m.get("key")))
            if not isinstance(m.get("cooldown_s"), (int, float)) or m.get("cooldown_s", 0) <= 0:
                err("%s %s: cooldown_s must be a positive number" % (n, m.get("key")))
        if og:
            check_outer_god(c)
            continue
        ms = c.get("missions", [])
        if len(ms) != 4:
            err("%s: needs exactly 4 missions" % n)
        temps, regions = set(), set()
        for x in ms:
            for k in MIS:
                if k not in x or x[k] in ("", None, []):
                    err("%s mission %s: missing %s" % (n, x.get("variant"), k))
            if x.get("template") not in TEMPLATES:
                err("%s mission %s: bad template %s" % (n, x.get("variant"), x.get("template")))
            if x.get("template") == "T8_RAID" and c.get("grade") != "God Tier":
                err("%s: T8_RAID is God Tier only" % n)
            if x.get("region") not in ANCH:
                err("%s mission %s: region %r not in anchors.json" % (n, x.get("variant"), x.get("region")))
            if not isinstance(x.get("clues"), list) or len(x.get("clues", [])) != 3:
                err("%s mission %s: needs exactly 3 clues" % (n, x.get("variant")))
            g = c.get("grade")
            if g in LV and isinstance(x.get("min_level"), (int, float)) and x["min_level"] < LV[g][0]:
                err("%s mission %s: min_level below %d" % (n, x.get("variant"), LV[g][0]))
            temps.add(x.get("template"))
            regions.add(x.get("region"))
        if len(temps) < 3:
            err("%s: the 4 missions must use at least 3 different templates" % n)
        if len(regions) < 2:
            err("%s: missions must span at least 2 regions" % n)
        if n in OLD and OLD[n]["region"] and not any(r and r in OLD[n]["region"] for r in regions):
            err("%s: use the home region (%s) in at least one mission" % (n, OLD[n]["region"]))
        if sum(1 for x in ms if x.get("template") == "T8_RAID") > 1:
            err("%s: at most one T8_RAID" % n)
    print("%s: %d constellations checked" % (path, len(data)))
print("OK" if errors == 0 else "%d errors" % errors)
sys.exit(1 if errors else 0)
