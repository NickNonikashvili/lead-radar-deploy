"""
Build contact sheets (needs Pillow) and README.md from ../manifest.json.

    python make_docs.py
"""
import json
import os

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

CAT_ORDER = ["MutantBodies", "MutantTraits", "MutantAuras", "MutantKits", "Lab", "Shop", "Items", "PassIcons",
             "Plot", "Plaza", "Decor"]
CAT_TITLE = {
    "MutantBodies": "Mutant bodies", "MutantTraits": "Mutant traits", "MutantAuras": "Mutant auras",
    "MutantKits": "Mutant kits (body + every trait + every aura, pre-fitted)", "Lab": "Lab machines & lab decor",
    "Shop": "Specimen shop", "Items": "Items, currencies & developer products",
    "PassIcons": "Game-pass icon props", "Plot": "Player lab plot pieces", "Plaza": "Lobby / plaza / social",
    "Decor": "Environment decor",
}


def sheets(manifest):
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("Pillow not installed - skipping contact sheets")
        return {}
    icons = os.path.join(ROOT, "previews", "icons")
    out_dir = os.path.join(ROOT, "previews", "sheets")
    os.makedirs(out_dir, exist_ok=True)
    font = None
    for f in ("/usr/share/fonts/opentype/inter/Inter-Bold.otf", "C:/Windows/Fonts/arialbd.ttf"):
        if os.path.exists(f):
            font = ImageFont.truetype(f, 17)
            break
    font = font or ImageFont.load_default()
    made = {}
    for cat in CAT_ORDER:
        names = [e["name"] for e in manifest if e["category"] == cat]
        files = [os.path.join(icons, n + ".png") for n in names if os.path.exists(os.path.join(icons, n + ".png"))]
        if not files:
            continue
        cols = min(5, len(files))
        cell = 256
        rows = (len(files) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * cell, rows * (cell + 26)), (233, 244, 255))
        dr = ImageDraw.Draw(sheet)
        bg = Image.new("RGBA", (cell, cell))
        bd = ImageDraw.Draw(bg)
        for y in range(cell):
            t = y / cell
            bd.line([(0, y), (cell, y)], fill=(int(200 + 40 * t), int(228 + 20 * t), 255, 255))
        for i, f in enumerate(files):
            im = Image.open(f).convert("RGBA").resize((cell, cell), Image.LANCZOS)
            tile = bg.copy()
            tile.alpha_composite(im)
            x, y = (i % cols) * cell, (i // cols) * (cell + 26)
            sheet.paste(tile.convert("RGB"), (x, y))
            name = os.path.splitext(os.path.basename(f))[0]
            tw = dr.textlength(name, font=font)
            dr.text((x + (cell - tw) / 2, y + cell + 3), name, fill=(40, 50, 70), font=font)
        p = os.path.join(out_dir, cat + ".png")
        sheet.save(p, optimize=True)
        made[cat] = os.path.relpath(p, ROOT)
    return made


def main():
    with open(os.path.join(ROOT, "manifest.json")) as f:
        manifest = json.load(f)
    made = sheets(manifest)
    lines = []
    total_tris = 0
    for cat in CAT_ORDER:
        entries = [e for e in manifest if e["category"] == cat]
        if not entries:
            continue
        lines.append("### %s (%d)\n" % (CAT_TITLE[cat], len(entries)))
        if cat in made:
            lines.append("![%s](%s)\n" % (cat, made[cat]))
        lines.append("| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |")
        lines.append("|---|---|---|---|---|")
        for e in entries:
            total_tris += e["tris"]
            extra = [p["name"] for p in e["parts"] if p["name"] != e["name"]]
            if cat == "MutantKits":
                extra_txt = "%d parts: Body, Trait_*, Aura_*" % len(e["parts"])
            else:
                extra_txt = ", ".join("`%s`" % x for x in extra) if extra else "–"
            lines.append("| `%s` | %s | %s | %s | %s |" % (
                e["name"], " × ".join("%g" % d for d in e["dims"]), "{:,}".format(e["tris"]), extra_txt,
                e["desc"].replace("|", "/")))
        lines.append("")
    table = "\n".join(lines)
    tmpl_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "README_template.md")
    with open(tmpl_path) as f:
        tmpl = f.read()
    readme = tmpl.replace("%MODEL_TABLES%", table).replace("%MODEL_COUNT%", str(len(manifest)))
    with open(os.path.join(ROOT, "README.md"), "w") as f:
        f.write(readme)
    print("README.md written: %d models" % len(manifest))


if __name__ == "__main__":
    main()
