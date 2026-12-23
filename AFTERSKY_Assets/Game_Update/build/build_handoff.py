"""Assemble the hand-off folder AFTERSKY_Game_Update from the asset pack, and optionally zip it in parts.
   python3 build_handoff.py OUT_DIR [--zip MAX_MB]
Files are hard-linked where possible, so the folder costs almost no disk space. Old documents get their paths updated."""
import os, re, sys, shutil, subprocess, json, zipfile
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); G = os.path.dirname(H); A = os.path.dirname(G)
OUT = os.path.join(os.path.abspath(sys.argv[1]), "AFTERSKY_Game_Update")
if os.path.exists(OUT): shutil.rmtree(OUT)
MODELS = ["Weapons", "Wearables", "Accessories", "Items", "Monsters", "NPCs", "Environment", "Missions", "Constellations", "_ContactSheets"]
CONTENT = ["Redesign_v3", "UI", "Story", "World_Build", "Location_Designs", "Reference"]
REELS = {"Musashi_Showcase.mp4", "The_Big_Bad_Wolf_Showcase.mp4", "World_Serpent_Showcase.mp4", "Outer_God_Showcase.mp4"}
GUIDES = ["BUILD_ORDER.md", "BUG_FIXES.md", "BUILD_POWER_ANIMATIONS.md", "BUILDER_PROMPT_HUD.md"]
REPLACED = {"Redesign_v3/Luau/Client/InputController.client.lua", "UI/Luau/Menus/SettingsMenu.lua", "UI/LoadingScreen/AFTERSKY_LoadingScreen.rbxmx",
            "UI/LoadingScreen/AfterskyLoading.client.lua", "UI/LoadingScreen/LoadingConfig.lua", "Redesign_v3/START_HERE.md"}
moved = {}                                   # old path (from A) -> new path (from OUT)
def link(src, rel):
    dst = os.path.join(OUT, rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
    try: os.link(src, dst)
    except OSError: shutil.copy2(src, dst)
def tree(top, new, skip=lambda rel: False):
    for d, ds, fs in os.walk(os.path.join(A, top)):
        ds[:] = sorted(x for x in ds if x not in ("__pycache__", "node_modules", "_work", "_Legacy_v2"))
        for f in sorted(fs):
            rel = os.path.relpath(os.path.join(d, f), A)
            if skip(rel): continue
            to = os.path.join(new, os.path.relpath(rel, top)); moved[rel] = to; link(os.path.join(A, rel), to)
for n, d in (("1_UPDATE_RULES",) * 2, ("2_HOW_TO_BUILD",) * 2, ("3_SCRIPTS",) * 2, ("4_SCREENS",) * 2): tree("Game_Update/" + n, d)
for t in MODELS: tree(t, "5_MODELS/" + t)
for f in ("ASSET_LIST.csv", "manifest.json", "README.md"): moved[f] = "5_MODELS/" + f; link(os.path.join(A, f), moved[f])
def skip_anim(rel):
    n = os.path.basename(rel)
    return rel.startswith("Animations/Luau/") or (n.endswith(".mp4") and n not in REELS) or (rel.startswith("Animations/Previews/Constellations/") and n.endswith(".jpg"))
tree("Animations", "6_ANIMATIONS", skip_anim)
for t in CONTENT: tree(t, "7_GAME_CONTENT/" + t, lambda r: r in REPLACED or (r.startswith("Redesign_v3/") and os.path.basename(r) in GUIDES))
for g in GUIDES: moved["Redesign_v3/" + g] = "2_HOW_TO_BUILD/" + g; link(os.path.join(A, "Redesign_v3", g), "2_HOW_TO_BUILD/" + g)
# previews: 512 px is enough to recognise a model
from PIL import Image
def small(job):
    src, dst = job; os.makedirs(os.path.dirname(dst), exist_ok=True); im = Image.open(src)
    im = im.convert("RGBA"); im.thumbnail((512, 512)); bg = Image.new("RGB", im.size, (27, 28, 32)); bg.paste(im, mask=im.split()[3]); bg.save(dst, quality=84)
jobs = []
for d, _, fs in os.walk(A + "/_Previews"):
    for f in fs:
        if f.endswith(".png"): src = os.path.join(d, f); jobs.append((src, os.path.join(OUT, "5_MODELS", os.path.relpath(src, A))[:-4] + ".jpg"))
from multiprocessing import Pool
with Pool(4) as pool: pool.map(small, jobs, chunksize=16)

# ---- paths in the older documents
dirs_old = {}
for o, n in moved.items():
    while os.path.dirname(o) and os.path.dirname(n):
        o, n = os.path.dirname(o), os.path.dirname(n)
        if o in dirs_old or o == "Redesign_v3": break
        dirs_old[o] = n
dirs_old["Redesign_v3"] = "7_GAME_CONTENT/Redesign_v3"; dirs_old["_Previews"] = "5_MODELS/_Previews"
def where(old): return moved.get(old) or dirs_old.get(old)
fixed = dead = 0; deadlist = {}
def rewrite(olddoc, newdoc):
    global fixed, dead
    p = os.path.join(OUT, newdoc); s = open(p, encoding="utf8").read(); od, nd = os.path.dirname(olddoc), os.path.dirname(newdoc)
    def new(tok, islink):
        global fixed, dead
        m = re.match(r"[^\s*<>{}|]*", tok); head = m.group(0); tail = tok[len(head):]
        if tail and not head.endswith("/"): return tok
        path = head.split("#")[0]; anchor = head[len(path):]; bare = path.rstrip("/")
        if "/" not in path and not islink or not bare or "://" in path or os.path.exists(os.path.join(OUT, nd, bare)): return tok
        for base in (od, "", "Redesign_v3", os.path.dirname(od)):
            old = os.path.normpath(os.path.join(base, bare))
            if old.startswith("..") or not os.path.exists(os.path.join(A, old)): continue
            to = where(old)
            if not to: dead += 1; deadlist.setdefault(newdoc, set()).add(path); return tok
            fixed += 1
            return (os.path.relpath(to, nd or ".") if islink else to) + ("/" if path.endswith("/") else "") + anchor + tail
        return tok
    t = re.sub(r"`([^`\n]+)`", lambda m: "`" + new(m.group(1), False) + "`", s)
    t = re.sub(r"\]\(([^)\s]+)\)", lambda m: "](" + new(m.group(1), True) + ")", t)
    if t != s: os.remove(p); open(p, "w", encoding="utf8").write(t)
for o, n in list(moved.items()):
    if n.endswith(".md") and not o.startswith("Game_Update/"): rewrite(o, n)
print("old paths updated:", fixed, "| pointing at files that are not in this folder:", dead)
if "-v" in sys.argv: print(json.dumps({k: sorted(v) for k, v in deadlist.items()}, indent=1))

# ---- parts and START_HERE
RATIO = {".fbx": 0.79, ".json": 0.12, ".lua": 0.25, ".rbxmx": 0.12, ".wav": 0.9, ".csv": 0.25}      # how far each kind shrinks in a zip
def packed(p): return os.path.getsize(p) * RATIO.get(os.path.splitext(p)[1], 1)
def size(rel): return sum(packed(os.path.join(d, f)) for d, _, fs in os.walk(os.path.join(OUT, rel)) for f in fs)
limit = int(sys.argv[sys.argv.index("--zip") + 1]) * 1e6 if "--zip" in sys.argv else 190e6
units = []
def split(rel):
    p = os.path.join(OUT, rel)
    if os.path.isfile(p): return [(rel, packed(p))]
    n = size(rel)
    if n <= limit * 0.12: return [(rel, n)]
    return [u for c in sorted(os.listdir(p)) for u in split(rel + "/" + c)]
parts = []
def pack(rels):
    cur, tot = [], 0
    for u, n in [x for r in rels for x in split(r)]:
        if cur and tot + n > limit: parts.append(cur); cur, tot = [], 0
        cur.append(u); tot += n
    parts.append(cur)
pack(["1_UPDATE_RULES", "2_HOW_TO_BUILD", "3_SCRIPTS", "4_SCREENS", "7_GAME_CONTENT", "6_ANIMATIONS", "5_MODELS"])
def names(p):
    seen = []
    for u in p:
        a = u.split("/"); k = "/".join(a[:2]) if a[0] in ("5_MODELS", "7_GAME_CONTENT") else a[0]
        if k not in seen: seen.append(k)
    return seen
note = ["**It comes as " + str(len(parts)) + " zip files.** Unzip all of them in the same place; they join into this one folder. If something is missing, a part is missing:", "",
        "| Part | Contains |", "|---|---|"] + [f"| {i + 1:02d} | {', '.join('`' + x + '`' for x in names(p))} |" for i, p in enumerate(parts)]
note += ["", "**Old names.** Older documents were updated to this folder's paths, but PDFs and pictures still use the old ones: `Animations/` is now",
         "`6_ANIMATIONS/`; `Weapons/`, `Monsters/`, `Environment/` and the other model folders are in `5_MODELS/`; `Redesign_v3/`, `UI/`, `Story/`,",
         "`World_Build/` and `Location_Designs/` are in `7_GAME_CONTENT/`. Paths that begin with `_Source/` are the tools that made the files. They aren't included, and you don't need them.",
         "", "**Left out on purpose:** files this update replaces (the first loading screen, the v3 `InputController`, the v2 `SettingsMenu`): use the ones in `3_SCRIPTS/`.",
         "Showcase videos of the other 53 kits: every kit has an animated picture in `6_ANIMATIONS/Previews/Constellations/` instead."]
open(OUT + "/START_HERE.md", "w", encoding="utf8").write(open(H + "/START_HERE.src.md", encoding="utf8").read().replace("{NOTE}", "\n".join(note)))
shutil.copy(OUT + "/START_HERE.md", G + "/START_HERE.md")
json.dump(parts, open(os.path.join(os.path.dirname(OUT), "parts.json"), "w"), indent=1)
print(sum(len(f) for _, _, f in os.walk(OUT)), "files,", round(size(".") / 1e6), "MB zipped,", len(parts), "parts")
if "--zip" in sys.argv:
    def z(i):
        f = os.path.join(os.path.dirname(OUT), f"AFTERSKY_Game_Update_{i + 1:02d}_of_{len(parts):02d}.zip")
        if os.path.exists(f): os.remove(f)
        with zipfile.ZipFile(f, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as arc:
            if i == 0: arc.write(OUT + "/START_HERE.md", "AFTERSKY_Game_Update/START_HERE.md")
            for u in parts[i]:
                p = os.path.join(OUT, u)
                for q in ([p] if os.path.isfile(p) else sorted(os.path.join(d, x) for d, _, fs in os.walk(p) for x in fs)):
                    arc.write(q, "AFTERSKY_Game_Update/" + os.path.relpath(q, OUT), zipfile.ZIP_STORED if q.endswith((".png", ".jpg", ".mp4", ".ogg", ".gif")) else None)
        return os.path.basename(f), os.path.getsize(f)
    with Pool(4) as pool:
        for n, b in pool.imap(z, range(len(parts))): print(n, round(b / 1e6), "MB", flush=True)
