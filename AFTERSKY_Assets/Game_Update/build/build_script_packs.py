"""Pack the Luau files into two Studio model files, checking that every require and every script.Parent name resolves."""
import os, re, sys, glob
from xml.sax.saxutils import escape
H = os.path.dirname(os.path.abspath(__file__)); G = os.path.dirname(H); A = os.path.dirname(G); S = G + "/3_SCRIPTS"; V = A + "/Redesign_v3/Luau"
n = [0]
def kind(f): return "LocalScript" if f.endswith(".client.lua") else "Script" if f.endswith(".server.lua") else "ModuleScript"
def base(f): return re.sub(r"(\.client|\.server)?\.lua$", "", os.path.basename(f))
def item(cls, name, kids="", src=None):
    n[0] += 1
    p = f'<string name="Name">{escape(name)}</string>'
    if src is not None: p += f'<ProtectedString name="Source">{escape(src)}</ProtectedString>'
    return f'<Item class="{cls}" referent="R{n[0]}"><Properties>{p}</Properties>{kids}</Item>\n'
def build(node, name):
    if isinstance(node, str): return item(kind(node), base(node), "", open(node, encoding="utf8").read())
    if "" in node: f = node[""]; return item(kind(f), base(f), "".join(build(v, k) for k, v in node.items() if k), open(f, encoding="utf8").read())
    return item("Folder", name, "".join(build(v, k) for k, v in node.items()))
def files(pat, skip=()): return {base(f): f for f in sorted(glob.glob(pat)) if base(f) not in skip}
C = S + "/Client"
top = ("InputController", "JumpFeel")
update = {
  "ReplicatedFirst": {"AfterskyLoading": {"": S + "/ReplicatedFirst/AfterskyLoading.client.lua", "LoadingConfig": S + "/ReplicatedFirst/LoadingConfig.lua"}},
  "ReplicatedStorage": {"Shared": {**files(S + "/Shared/*.lua"), "Theme": V + "/Shared/Theme.lua"}},
  "ServerScriptService": {"Services": {k: f"{S}/Server/{k}.lua" for k in ("SettingsService", "SessionService", "CodesService")}, "Tools": {"ScaleAudit": S + "/Server/ScaleAudit.lua"}, "AfterskyServer": S + "/Server/AfterskyServer.server.lua"},
  "StarterPlayerScripts": {"AfterskyUI": files(C + "/*.lua", top), "InputController": C + "/InputController.client.lua", "JumpFeel": C + "/JumpFeel.client.lua"},
}
W = A + "/World_Build/Luau"
v3 = {
  "ReplicatedStorage": {"Shared": {**files(V + "/Shared/*.lua", ("Theme",)), "Constellations": files(V + "/Shared/Constellations/*.lua")}, "AFTERSKY": {"WorldConfig": W + "/WorldConfig.lua"}},
  "ServerScriptService": {"Services": files(V + "/Server/*.lua"), "DayNightCycle": W + "/DayNightCycle.server.lua"},
  "StarterPlayerScripts": {"AfterskyUI": {"Hotbar": V + "/Client/Hotbar.lua", "MissionTracker": V + "/Client/MissionTracker.lua"}, "RegionLighting": V + "/Client/RegionLighting.client.lua", "SkyDome": W + "/SkyDome.client.lua"},
}
def merge(a, b):
    o = dict(a)
    for k, v in b.items(): o[k] = merge(o[k], v) if k in o and isinstance(v, dict) and isinstance(o[k], dict) else v
    return o
world, bad, count = merge(v3, update), 0, 0
def walk(node, path):
    global bad, count
    if isinstance(node, dict) and "" not in node:
        for k, v in node.items(): walk(v, path + [k])
        return
    src = node if isinstance(node, str) else node[""]; count += 1
    text = re.sub(r"--\[\[.*?\]\]", "", open(src, encoding="utf8").read(), flags=re.S); text = re.sub(r"--[^\n]*", "", text)
    for m in re.finditer(r"require\(((?:[^()]|\([^()]*\))*)\)", text):
        e = m.group(1); names = re.findall(r'WaitForChild\("(\w+)"\)|\.(?!Parent\b)([A-Z]\w+)', e); names = [a or b for a, b in names]
        if e.startswith("script"):
            at = path[:len(path) - e.count(".Parent")]
        elif e.startswith("Services."): at = ["ServerScriptService", "Services"]
        elif e.startswith("UI."): at = path[:-1]
        elif re.match(r"(RS|ReplicatedStorage|game:GetService\(\"ReplicatedStorage\"\))", e): at = ["ReplicatedStorage"]
        elif e.startswith("game."): at = []; names = [x for x in names]
        else: continue
        cur = world
        for k in at + names:
            cur = cur.get(k) if isinstance(cur, dict) else None
            if cur is None: bad += 1; print("cannot resolve", e, "in", "/".join(path)); break
walk(world, [])
head = '<roblox xmlns:xmime="http://www.w3.org/2005/05/xmlmime" version="4">\n'
for name, tree in (("AFTERSKY_Update", update), ("AFTERSKY_Base_v3", v3)):
    x = head + build(tree, name) + "</roblox>\n"
    open(f"{S}/{name}.rbxmx", "w", encoding="utf8").write(x); print(name, round(len(x) / 1e6, 2), "MB", x.count("<Item "), "items")
print(count, "scripts,", bad, "unresolved"); sys.exit(bad > 0)
