"""Validate reworked constellation abilities (rework 2).
    python3 validate_abilities.py [--merged] file.json [more.json ...]
--merged: the files are already merged into data/ (skips the "keep at most one old move name" rule).
The Outer God (???) has no earlier kit: it is checked against its own grade rules (Z fixed at 90 s, F tier 6).
Checks fields, tiers per slot and grade, cooldowns, PvP caps mentioned, unique names across all given files,
and the "keep at most one old move name" rule."""
import json
import os
import re
import sys

ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/"
OLD = {c["name"]: c for c in json.load(open(ROOT + "Redesign_v3/data/constellations_v3.json"))}
KEYS = ["Z", "X", "C", "V", "F"]
KINDS = {"projectile", "dash", "aoe", "grab", "buff", "summon", "counter", "transform", "zone", "construct", "trap",
         "swap", "stance"}
TOP = ["name", "type", "signature_color", "legend", "fantasy", "signature", "passive", "m1", "moves", "awakening", "combo"]
MOVE = ["key", "name", "kind", "story_link", "effect", "damage_tier", "cooldown_s", "range_studs", "cc", "vfx", "counter"]
TIER = {"Z": (2, 3), "X": (3, 4), "C": (3, 4), "V": (4, 5)}
FT = {"Historical": 5, "Fable": 5, "God Tier": 6, "Outer God": 6}
CD = {"Z": (4, 8), "X": (7, 12), "C": (9, 16), "V": (13, 22), "F": (55, 100)}
CD_GRADE = {"Outer God": {"Z": (90, 90)}}      # Emperor's Night: once every 90 s (designer's call)
MERGED = "--merged" in sys.argv
GODS = ["zeus", "odin", "anubis", "osiris", "jormungandr", "jörmungandr", "prometheus", "hades", "athena",
        "hephaestus", "quetzalcoatl", "loki", "ra ", "thor", "poseidon", "persephone"]

errors = 0
warnings = 0


def err(msg):
    global errors
    errors += 1
    print("ERROR:", msg)


def warn(msg):
    global warnings
    warnings += 1
    print("warn:", msg)


move_names, sig_names = {}, {}
for path in [a for a in sys.argv[1:] if not a.startswith("--")]:
    data = json.load(open(path))
    if not isinstance(data, list):
        err("%s: top level must be a JSON array" % path)
        continue
    for c in data:
        n = c.get("name", "?")
        old = OLD.get(n)
        if not old and c.get("grade") == "Outer God":
            old = {"grade": "Outer God", "type": c.get("type"), "moves": []}
        if not old:
            err("%s: unknown constellation" % n)
            continue
        g = old["grade"]
        if g == "Outer God" and not (c.get("acquisition") or {}).get("requirements"):
            err("%s: the Outer God needs an acquisition block with requirements" % n)
        for k in TOP:
            if k not in c or c[k] in ("", None, [], {}):
                err("%s: missing %s" % (n, k))
        if c.get("type") != old["type"]:
            err("%s: type must stay %s" % (n, old["type"]))
        for blk in ("signature", "passive"):
            b = c.get(blk) or {}
            for f in ("name", "effect", "story_link"):
                if not b.get(f):
                    err("%s: %s needs %s" % (n, blk, f))
        aw = c.get("awakening") or {}
        if not isinstance(aw, dict) or not all(aw.get(f) for f in ("name", "story_link", "effect")):
            err("%s: awakening needs name, story_link, effect" % n)
        sn = (c.get("signature") or {}).get("name", "").strip().lower()
        if sn:
            if sn in sig_names:
                err("%s: signature name %r also used by %s" % (n, sn, sig_names[sn]))
            sig_names[sn] = n
        mv = c.get("moves", [])
        if [m.get("key") for m in mv] != KEYS:
            err("%s: moves must be Z, X, C, V, F in order" % n)
        kept = 0
        old_names = {m["name"].strip().lower() for m in old["moves"]}
        for m in mv:
            k = m.get("key")
            for f in MOVE:
                if f not in m or m[f] in ("", None):
                    err("%s %s: missing %s" % (n, k, f))
            if k != "F" and not m.get("hold"):
                err("%s %s: needs a hold version" % (n, k))
            if m.get("kind") not in KINDS:
                err("%s %s: kind %r not allowed" % (n, k, m.get("kind")))
            t = m.get("damage_tier")
            if not isinstance(t, (int, float)):
                err("%s %s: damage_tier must be a number" % (n, k))
            elif k in TIER and not TIER[k][0] <= t <= TIER[k][1]:
                err("%s %s: tier %s outside %s" % (n, k, t, TIER[k]))
            elif k == "F" and t != FT[g]:
                err("%s F: tier must be %d for %s" % (n, FT[g], g))
            cd = m.get("cooldown_s")
            rng = CD_GRADE.get(g, {}).get(k, CD.get(k))
            if not isinstance(cd, (int, float)) or (rng and not rng[0] <= cd <= rng[1]):
                err("%s %s: cooldown %s outside %s" % (n, k, cd, rng))
            if not isinstance(m.get("range_studs"), (int, float)):
                err("%s %s: range_studs must be a number" % (n, k))
            nm = (m.get("name") or "").strip().lower()
            if nm in old_names:
                kept += 1
            if nm:
                if nm in move_names:
                    err("%s %s: move name %r already used by %s" % (n, k, m.get("name"), move_names[nm]))
                move_names[nm] = n
            for f in ("effect", "hold"):
                if len((m.get(f) or "").split()) > 75:
                    warn("%s %s: %s is long (%d words)" % (n, k, f, len(m[f].split())))
            cc = (m.get("cc") or "").lower()
            for num, unit in re.findall(r"(\d+(?:\.\d+)?)\s*s\s+(stun|hard stun)", cc):
                if float(num) > (1.5 if k == "F" else 1.2):
                    err("%s %s: stun %s s over the cap" % (n, k, num))
            for num in re.findall(r"root\s+(\d+(?:\.\d+)?)\s*s", cc):
                if float(num) > 2:
                    err("%s %s: root %s s over 2 s" % (n, k, num))
        if kept > 1 and not MERGED:
            err("%s: keeps %d old move names (max 1)" % (n, kept))
        if g == "God Tier":
            blob = json.dumps(c).lower()
            for god in GODS:
                if re.search(r"\b" + re.escape(god.strip()) + r"\b", blob):
                    err("%s: names a god directly (%r); use epithets" % (n, god.strip()))
    print("%s: %d constellations checked" % (path, len(data)))
print("OK" if errors == 0 else "%d errors" % errors, "(%d warnings)" % warnings)
sys.exit(1 if errors else 0)
