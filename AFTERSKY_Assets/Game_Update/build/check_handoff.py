"""Check the assembled folder: every path the three new documents name exists, every model is complete, zips match the folder."""
import os, re, sys, json, glob, zipfile
R = os.path.abspath(sys.argv[1]); O = R + "/AFTERSKY_Game_Update"; bad = []
allnames = {}
for d, ds, fs in os.walk(O):
    for x in fs + ds: allnames.setdefault(x, os.path.join(d, x))
n = 0
for doc in ("START_HERE.md", "1_UPDATE_RULES/UPDATE_RULES.md", "2_HOW_TO_BUILD/HOW_TO_BUILD.md"):
    for t in re.findall(r"`([^`\n]+)`", open(f"{O}/{doc}", encoding="utf8").read()):
        if not re.search(r"/|\.(md|lua|csv|json|rbxmx|png|pdf|txt)$", t) or re.search(r"[(){}=<>\s]", t) or t.startswith("_Source"): continue
        n += 1; c = t.rstrip("/")
        if not any(os.path.exists(os.path.join(b, c)) for b in (O, os.path.dirname(f"{O}/{doc}"), O + "/7_GAME_CONTENT", O + "/3_SCRIPTS")) and os.path.basename(c) not in allnames and not glob.glob(f"{O}/{c}*"):
            bad.append((doc, t))
print(n, "paths in the new documents; not found:", bad)
M = json.load(open(O + "/5_MODELS/manifest.json")); M = M["assets"] if isinstance(M, dict) else M; miss = 0; prev = 0
for a in M:
    d = f"{O}/5_MODELS/{a['folder']}"
    need = [a["name"] + ".fbx"] + list(a["textures"])
    miss += sum(not os.path.exists(f"{d}/{x}") or os.path.getsize(f"{d}/{x}") == 0 for x in need); prev += a["name"] + ".jpg" in allnames
print(len(M), "models, missing files:", miss, "| with a preview:", prev)
z = sorted(glob.glob(R + "/AFTERSKY_Game_Update_*_of_*.zip"))
if z:
    names = [x for f in z for x in zipfile.ZipFile(f).namelist()]; disk = {"AFTERSKY_Game_Update/" + os.path.relpath(os.path.join(d, f), O) for d, _, fs in os.walk(O) for f in fs}
    print(len(z), "zips,", len(names), "files, duplicates:", len(names) - len(set(names)), "| not in a zip:", len(disk - set(names)), "| largest", round(max(map(os.path.getsize, z)) / 1e6), "MB")
