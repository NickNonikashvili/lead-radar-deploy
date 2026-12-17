"""
Build contact sheets (needs Pillow) and README.md from ../manifest.json.

    python make_docs.py
"""
import json
import os

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

CAT_ORDER = ["MutantBodies", "MutantTraits", "MutantAuras", "MutantMutations", "MutantKits", "Lab", "Shop", "Items", "PassIcons",
             "Plot", "Plaza", "LabIsland", "SimIsland", "Breakables", "Wilds", "UIIcons", "Decor"]
CAT_TITLE = {
    "MutantBodies": "Mutant bodies", "MutantTraits": "Mutant traits", "MutantAuras": "Mutant auras",
    "MutantMutations": "Mutant mutations (v0.4, fitted to the Blob; Overgrown to the Rat)",
    "MutantKits": "Mutant kits (body + every trait, aura and mutation, pre-fitted; the FBX ship rigged in Walk_Animations/2_Rigged_Kits)", "Lab": "Lab machines & lab decor",
    "Shop": "Specimen shop", "Items": "Items, currencies & developer products",
    "PassIcons": "Game-pass icon props", "Plot": "Player lab plot pieces", "Plaza": "Lobby / plaza / social",
    "Decor": "Environment decor",
    "LabIsland": "v0.2 Lab island plaza (spin wheel, dealer, travel pads, quest board, signs)",
    "SimIsland": "v0.2 Mutant Simulator island (zone gates, fences, unlock kiosks)",
    "Breakables": "v0.2 breakables (crystals, goo, coins, vault chest)",
    "Wilds": "v0.2 Wilds island (area signs, boss arenas)",
    "UIIcons": "v0.2 UI icon props (stats, elements)",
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


def mutant_tables():
    """Body / trait tables from sam.models_mutants (needs Blender's Python: bpy or the bpy module)."""
    try:
        import sys
        import bpy  # noqa: F401
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from sam import models_mutants as mm
    except ImportError:
        return "*(run make_docs.py with Blender's Python to fill in the body table)*", ""
    rows = ["| Body | Tier | How to get it (suggested) | Looks |", "|---|---|---|---|"]
    for b in mm.BODY_ORDER:
        how, _, looks = mm.BODY_DESC[b].partition(" - ")
        rows.append("| **%s** | %s | %s | %s |" % (b, mm.BODY_TIER.get(b, "?"), how, looks))
    trows = ["| Trait | Slot | Rarity | Bonus (suggested) | Looks |", "|---|---|---|---|---|"]
    order = sorted(mm.TRAIT_ORDER, key=lambda t: (mm.TRAIT_INFO[t][0], mm.trait_rank(t)))
    for t in order:
        slot, rarity, bonus = mm.TRAIT_INFO[t]
        looks = mm.TRAIT_DESC[t].partition(" - ")[2] or mm.TRAIT_DESC[t]
        trows.append("| **%s**%s | %s | %s | %s | %s |" % (
            t, " (mythic pack)" if t in mm.EXTRA_TRAITS else "", slot, rarity.capitalize(),
            ("+%d%%" % bonus) if bonus else "event", looks))
    return "\n".join(rows), "Traits sorted by slot; within a slot the last one listed wins.\n\n" + "\n".join(trows)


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
                extra_txt = "%d parts: Body, Trait_*, Aura_*, Mutation_*" % len(e["parts"])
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
    body_t, trait_t = mutant_tables()
    readme = (tmpl.replace("%MODEL_TABLES%", table).replace("%MODEL_COUNT%", str(len(manifest)))
              .replace("%BODY_TABLE%", body_t).replace("%TRAIT_TABLE%", trait_t))
    with open(os.path.join(ROOT, "README.md"), "w") as f:
        f.write(readme)
    print("README.md written: %d models" % len(manifest))


if __name__ == "__main__":
    main()
