"""Finalise the AFTERSKY asset pack (run with normal python3 + Pillow, not Blender).
  python3 _Source/tools/package.py            -> manifest, optimised PNGs, contact sheets, stats
  python3 _Source/tools/package.py --zip DIR   -> also write zip archives into DIR
"""
import os, sys, json, glob, csv, zipfile
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SKIP_TOP = {"_Source", "_Previews", "_ContactSheets", "_Examples"}


def collect_manifest():
    recs = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "_Source", "manifest_parts", "*.jsonl"))):
        for line in open(f):
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            if r.get("category", "").startswith("_"):
                continue
            recs[r["folder"]] = r
    out = []
    for folder, r in sorted(recs.items()):
        d = os.path.join(ROOT, folder)
        fbx = os.path.join(d, r["name"] + ".fbx")
        if not os.path.exists(fbx):
            continue
        r["textures"] = sorted(p for p in os.listdir(d) if p.endswith(".png"))
        out.append(r)
    # orphan folders (fbx with no manifest record)
    known = {r["folder"] for r in out}
    orphans = []
    for fbx in glob.glob(os.path.join(ROOT, "**", "*.fbx"), recursive=True):
        rel = os.path.relpath(os.path.dirname(fbx), ROOT)
        if rel.split(os.sep)[0] in SKIP_TOP:
            continue
        if rel not in known:
            orphans.append(rel)
    return out, orphans


def _opt(path):
    try:
        im = Image.open(path)
        before = os.path.getsize(path)
        if path.endswith(("_Roughness.png", "_Metalness.png")):
            im = im.convert("L")
        else:
            im = im.convert("RGB")
        im.save(path, optimize=True)
        return before - os.path.getsize(path)
    except Exception as e:
        print("optimise failed", path, e)
        return 0


def optimise_pngs():
    suffixes = ("_Color.png", "_Normal.png", "_Roughness.png", "_Metalness.png")
    files = [p for p in glob.glob(os.path.join(ROOT, "**", "*.png"), recursive=True)
             if os.path.relpath(p, ROOT).split(os.sep)[0] not in SKIP_TOP | {"UI", "Animations"}
             and p.endswith(suffixes)]
    with ProcessPoolExecutor(4) as ex:
        saved = sum(ex.map(_opt, files, chunksize=16))
    print(f"optimised {len(files)} textures, saved {saved / 1e6:.1f} MB")


def contact_sheets(records):
    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    font = ImageFont.truetype(font_path, 13) if os.path.exists(font_path) else ImageFont.load_default()
    big = ImageFont.truetype(font_path, 26) if os.path.exists(font_path) else ImageFont.load_default()
    by_cat = {}
    for r in records:
        by_cat.setdefault(r["category"], []).append(r)
    outdir = os.path.join(ROOT, "_ContactSheets")
    os.makedirs(outdir, exist_ok=True)
    th, lab, cols = 256, 34, 6
    for cat, rs in sorted(by_cat.items()):
        rows = (len(rs) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * th, 50 + rows * (th + lab)), (20, 20, 24))
        d = ImageDraw.Draw(sheet)
        d.text((12, 10), f"AFTERSKY  /  {cat}  ({len(rs)})", fill=(235, 225, 200), font=big)
        for i, r in enumerate(sorted(rs, key=lambda x: x["name"])):
            p = os.path.join(ROOT, "_Previews", cat, r["name"] + ".png")
            x, y = (i % cols) * th, 50 + (i // cols) * (th + lab)
            if os.path.exists(p):
                sheet.paste(Image.open(p).convert("RGB").resize((th, th)), (x, y))
            d.text((x + 5, y + th + 3), r["name"][:36], fill=(230, 230, 230), font=font)
            d.text((x + 5, y + th + 18), f'{r["triangles"]} tris  {"x".join(str(round(v, 1)) for v in r["size_studs"])}',
                   fill=(150, 150, 150), font=font)
        sheet.save(os.path.join(outdir, cat.replace("/", "__") + ".jpg"), quality=88)
    print(f"{len(by_cat)} contact sheets -> {outdir}")


def write_manifest(records, orphans):
    with open(os.path.join(ROOT, "manifest.json"), "w") as f:
        json.dump({"assets": records, "count": len(records)}, f, indent=1)
    with open(os.path.join(ROOT, "ASSET_LIST.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Category", "Name", "Folder", "Triangles", "Size X (studs)", "Size Y", "Size Z", "Rigged",
                    "Glow meshes (set Neon)", "Glass meshes (set Glass)", "Textures", "Roblox usage", "Notes"])
        for r in records:
            sx, sy, sz = r["size_studs"]
            w.writerow([r["category"], r["name"], r["folder"], r["triangles"], sx, sy, sz,
                        "yes" if r["rigged"] else "",
                        "; ".join(f"{k} {v}" for k, v in r.get("glow_meshes", {}).items()),
                        "; ".join(str(x) for x in (r.get("glass_meshes") or [])) if not isinstance(r.get("glass_meshes"), dict)
                        else "; ".join(f"{k} {v}" for k, v in r["glass_meshes"].items()),
                        len(r["textures"]), r.get("roblox", ""), r.get("notes", "")])
    by_top = {}
    for r in records:
        by_top.setdefault(r["category"], 0)
        by_top[r["category"]] += 1
    print(f"manifest: {len(records)} assets")
    for k, v in sorted(by_top.items()):
        print(f"  {k}: {v}")
    if orphans:
        print(f"WARNING {len(orphans)} folders with an FBX but no manifest record:", orphans[:20])
    return by_top


def make_zips(dest):
    os.makedirs(dest, exist_ok=True)
    tops = sorted(d for d in os.listdir(ROOT) if os.path.isdir(os.path.join(ROOT, d)) and d not in {"_Examples", "_Previews"})
    paths = []
    full = os.path.join(dest, "AFTERSKY_Assets_ALL.zip")
    with zipfile.ZipFile(full, "w", zipfile.ZIP_STORED) as zf:
        for base, dirs, files in os.walk(ROOT):
            rel = os.path.relpath(base, ROOT)
            if rel.split(os.sep)[0] in {"_Examples"} or "__pycache__" in rel:
                continue
            for fn in files:
                p = os.path.join(base, fn)
                zf.write(p, os.path.join("AFTERSKY_Assets", os.path.relpath(p, ROOT)))
    paths.append(full)
    print("zip ->", full, f"{os.path.getsize(full) / 1e6:.0f} MB")
    return paths


if __name__ == "__main__":
    recs, orphans = collect_manifest()
    write_manifest(recs, orphans)
    if "--no-opt" not in sys.argv:
        optimise_pngs()
    recs, orphans = collect_manifest()
    write_manifest(recs, orphans)
    contact_sheets(recs)
    if "--zip" in sys.argv:
        make_zips(sys.argv[sys.argv.index("--zip") + 1])
