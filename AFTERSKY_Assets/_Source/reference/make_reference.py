"""Extract every constellation (with its powers) and every item (with its effect) from the GDD PDF.
    python3 _Source/reference/make_reference.py [path/to/AFTERSKY_Game_Design_Document_v2.pdf]
Writes Reference/AFTERSKY_Constellations_and_Items.md, Reference/constellations.json, Reference/items.json.
Text is copied from the GDD as written. Secret mission triggers and walkthroughs are deliberately left out."""
import os, re, sys, json, subprocess, glob

ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/"
OUT = ROOT + "Reference/"
os.makedirs(OUT, exist_ok=True)
pdf = sys.argv[1] if len(sys.argv) > 1 else (glob.glob("/root/.claude/uploads/*/*AFTERSKY_Game_Design_Document*.pdf") or [""])[0]
raw = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True, check=True).stdout

# drop running headers and page numbers so blocks that cross a page join up
lines = []
for ln in raw.splitlines():
    if re.match(r"^\s*AFTERSKY\s+Game Design Document", ln) or re.match(r"^\s*\d{1,3}\s*$", ln) or "\f" in ln and not ln.strip("\f").strip():
        continue
    lines.append(ln.replace("\f", ""))


def find(pat, start=0):
    for i in range(start, len(lines)):
        if re.match(pat, lines[i]):
            return i
    raise ValueError(pat)


def segments(ln):
    """Split a layout line into (start column, text) runs separated by 2+ spaces."""
    return [(m.start(), m.group().strip()) for m in re.finditer(r"\S(?:.*?\S)?(?=\s{2,}|$)", ln)]


def join(parts):
    t = " ".join(p for p in parts if p)
    t = re.sub(r"\s+", " ", t).strip()
    return re.sub(r"(\w)- (\w)", r"\1-\2", t) if False else t


# ------------------------------------------------------------------------------------------------ constellations
GRADE_INFO = {
    "HISTORICAL": ("Historical", "x1.0 power, passive + 3 abilities. The only grade sold in the Star Shop."),
    "FABLE": ("Fable", "x1.6 power, passive + 4 abilities."),
    "GOD TIER": ("God Tier", "x2.5 power, passive + 4 abilities + an ultimate."),
    "???": ("???", "x5.0 power. One holder in the whole game."),
}
sec15 = find(r"^15\. Historical Grade\s*$")
sec19 = find(r"^19\. [A-Za-z ]+[a-z]\s*$", sec15)
LABEL = re.compile(r"^ {0,6}(PASSIVE|ABILITY \d|ULTIMATE|COUNTERPLAY)\s{2,}(.*)$")
HEAD = re.compile(r"^\s{1,8}(\S.*?)\s{4,}GRADE (HISTORICAL|FABLE|GOD TIER|\?\?\?)\s*$")
constellations = []
i = sec15
while i < sec19:
    m = HEAD.match(lines[i])
    if not m:
        i += 1
        continue
    name, grade = m.group(1).strip(), m.group(2)
    j = i + 1
    while not lines[j].strip():
        j += 1
    epithet = lines[j].strip()
    c = dict(name=name, epithet=epithet, grade=GRADE_INFO[grade][0], style="", region="", blurb="", powers=[], counterplay="")
    k = j + 1
    # blurb: the italic line(s) before the REGION header
    blurb = []
    while k < sec19 and not re.match(r"^\s*REGION\s{2,}STYLE", lines[k]) and not HEAD.match(lines[k]) and grade != "???":
        if lines[k].strip():
            blurb.append(lines[k].strip())
        k += 1
    c["blurb"] = join(blurb)
    if grade != "???" and re.match(r"^\s*REGION\s{2,}STYLE", lines[k]):
        hdr = lines[k]
        cs, ch = hdr.index("STYLE"), hdr.index("HARD TO FIND")
        reg, sty = [], []
        k += 1
        while lines[k].strip():
            ln = lines[k]
            reg.append(ln[:cs].strip())
            sty.append(ln[cs:ch].strip())
            k += 1
        c["region"], c["style"] = join(reg), join(sty)
    # power blocks until the secret mission, the next constellation or the end of the section
    cur = None
    while k < sec19:
        ln = lines[k]
        if HEAD.match(ln) or "SECRET MISSION" in ln or re.match(r"^\s*(THE TRIGGER|THE MISSION|FINAL TRIAL|PAGE |MARGIN NOTE)", ln):
            break
        lm = LABEL.match(ln)
        if lm:
            cur = [lm.group(1), [lm.group(2).strip()]]
            if lm.group(1) == "COUNTERPLAY":
                c["counterplay_parts"] = cur[1]
            else:
                c["powers"].append(cur)
        elif cur and ln.strip() and len(ln) - len(ln.lstrip()) >= 12:
            cur[1].append(ln.strip())
        elif not ln.strip():
            pass
        else:
            cur = None
        k += 1
    pw = []
    for kind, parts in c["powers"]:
        text = join(parts)
        mm = re.match(r"^(.{2,60}?)\.\s+(.*)$", text)
        title, desc = (mm.group(1), mm.group(2)) if mm else ("", text)
        pw.append(dict(slot=kind.title().replace("Ability", "Ability"), name=title, effect=desc))
    c["powers"] = pw
    c["counterplay"] = join(c.pop("counterplay_parts", []))
    if grade == "???":
        # bullet-list layout: Passives / Abilities / Ultimates / Counterplay
        k = j
        block, cur_b = None, None
        lim = find(r"^The Hiding Place", j)
        for ln in lines[j:lim]:
            s = ln.strip()
            if s in ("Passives", "Abilities", "Ultimates", "The Burden"):
                block = s
                continue
            if s.startswith("Counterplay:"):
                c["counterplay"] = s[len("Counterplay:"):].strip()
                block = "Counterplay"
                continue
            if block == "Counterplay" and s:
                c["counterplay"] += " " + s
                continue
            if block in ("Passives", "Abilities", "Ultimates", "The Burden"):
                if s.startswith("•"):
                    cur_b = [block, [s[1:].strip()]]
                    if block != "The Burden":
                        c["powers"].append(cur_b)
                    else:
                        c.setdefault("burden", []).append(cur_b)
                elif s and cur_b:
                    cur_b[1].append(s)
            mm = re.match(r"^\s*(Remembered as|Light|Power multiplier)\s{2,}(.*)$", ln)
            if mm and mm.group(1) == "Light":
                c["style"] = mm.group(2).strip()
        out = []
        for kind, parts in c["powers"]:
            text = join(parts)
            mm = re.match(r"^(.{2,60}?)\.\s+(.*)$", text)
            out.append(dict(slot={"Passives": "Passive", "Abilities": "Ability", "Ultimates": "Ultimate"}[kind],
                            name=mm.group(1) if mm else "", effect=mm.group(2) if mm else text))
        c["powers"] = out
        c["burden"] = [join(p) for _, p in c.get("burden", [])]
        c["region"] = "Nowhere on the map"
        c["blurb"] = "There is one holder at a time in the entire game, across every server. Its name, grade and holder show as ???."
        c["counterplay"] = c["counterplay"].strip()
    constellations.append(c)
    i = k if k > i else i + 1

# ------------------------------------------------------------------------------------------------ items
s9 = find(r"^9\. Items and Equipment\s*$")
s10 = find(r"^10\. Monsters, Drops and Forging\s*$", s9)
CAT = re.compile(r"^([A-Z][A-Za-z ,()]+?) \((\d+)\)\s*$")


def parse_table(a, b, headers):
    """Rows of a layout table between line a and b. headers: column names as printed in the header line."""
    rows, cols = [], None
    for ln in lines[a:b]:
        if all(h in ln for h in headers) and ln.strip().startswith(headers[0]):
            cols = [ln.index(h) for h in headers]
            continue
        if cols is None or not ln.strip():
            continue
        segs = segments(ln)
        if not segs:
            continue
        cells = [""] * len(cols)
        for st, tx in segs:
            ci = max(idx for idx, c0 in enumerate(cols) if c0 <= st + 2) if any(c0 <= st + 2 for c0 in cols) else 0
            cells[ci] = (cells[ci] + " " + tx).strip()
        # a new row starts with text in the first column AND the second (a wrapped long name has only the first)
        if cells[0] and cells[1] and (len(ln) - len(ln.lstrip())) <= cols[0] + 2:
            rows.append(cells)
        elif rows:
            for ci, tx in enumerate(cells):
                if tx:
                    rows[-1][ci] = (rows[-1][ci] + " " + tx).strip()
    return rows


cats = []
starts = [i for i in range(s9, s10) if CAT.match(lines[i]) and not lines[i].startswith(" ")]
for n, a in enumerate(starts):
    b = starts[n + 1] if n + 1 < len(starts) else s10
    m = CAT.match(lines[a])
    rows = parse_table(a + 1, b, ["Item", "Rarity", "Effect", "Source"])
    cats.append(dict(category=m.group(1), declared=int(m.group(2)),
                     items=[dict(name=r[0], rarity=r[1], effect=r[2], source=r[3]) for r in rows]))

g0 = find(r"^Starstones \(Gems\)", s9)
gems = [dict(name=r[0], bonus=r[1]) for r in parse_table(g0 + 1, find(r"^Starstones come in", g0), ["Starstone", "Socket bonus"])]
gem_note = join([lines[x].strip() for x in range(find(r"^Starstones come in", g0), find(r"^Starstones come in", g0) + 3) if lines[x].strip()])
st0 = find(r"^Item Sets", s9)
sets = [dict(name=r[0], pieces=r[1], two=r[2], four=r[3]) for r in parse_table(st0 + 1, find(r"^Item Level|^Item Catalog", st0), ["Set", "Pieces", "2 pieces", "4 pieces"])]
c0 = find(r"^Consumables \(always in stock\)\s*$")
consumables = [dict(name=r[0], effect=r[1], price=r[2]) for r in parse_table(c0 + 1, find(r"^Services", c0), ["Item", "Effect", "Price"])]

# ------------------------------------------------------------------------------------------------ checks
by_grade = {}
for c in constellations:
    by_grade.setdefault(c["grade"], []).append(c)
LISTED = [c for c in constellations if c["grade"] != "???"]   # the readable list leaves out the secret ??? constellation
total_items = sum(len(c["items"]) for c in cats)
problems = [(c["category"], c["declared"], len(c["items"])) for c in cats if c["declared"] != len(c["items"])]
bad_powers = [c["name"] for c in constellations if c["grade"] != "???" and len(c["powers"]) != {"Historical": 4, "Fable": 5, "God Tier": 6}[c["grade"]]]
print("constellations:", {g: len(v) for g, v in by_grade.items()}, "| power-count problems:", bad_powers)
print("items:", total_items, "in", len(cats), "categories | count mismatches:", problems)
print("starstones:", len(gems), "sets:", len(sets), "consumables:", len(consumables))

# ------------------------------------------------------------------------------------------------ write
by_grade = {g: v for g, v in by_grade.items() if g != "???"}
json.dump(constellations, open(OUT + "constellations.json", "w"), indent=1, ensure_ascii=False)
json.dump(dict(categories=cats, starstones=gems, sets=sets, consumables=consumables), open(OUT + "items.json", "w"), indent=1, ensure_ascii=False)


def esc(t):
    return t.replace("|", "\\|")


md = ["# AFTERSKY: every constellation and every item", "",
      "Copied from the Game Design Document v2.0 as written (sections 9, 11 and 15-17). Mission triggers and "
      "walkthroughs are left out. Generated by `_Source/reference/make_reference.py`; the same data is in "
      "`constellations.json` and `items.json`.", "",
      "**Constellations: %d** (%s) · **Items: %d** in %d categories · plus %d starstones, %d item sets and %d consumables." % (
          len(LISTED), ", ".join("%d %s" % (len(v), g) for g, v in by_grade.items()), total_items, len(cats), len(gems), len(sets), len(consumables)), "",
      "## Contents", "", "- [Constellations](#constellations)"]
for g in by_grade:
    md.append("  - [%s (%d)](#%s)" % (g, len(by_grade[g]), re.sub(r"[^a-z0-9 -]", "", g.lower()).replace(" ", "-") or "grade-"))
md += ["- [Items](#items)"] + ["  - [%s (%d)](#%s)" % (c["category"], len(c["items"]), re.sub(r"[^a-z0-9 -]", "", c["category"].lower()).replace(" ", "-")) for c in cats]
md += ["- [Starstones (gems)](#starstones-gems)", "- [Item sets](#item-sets)", "- [Consumables](#consumables)", "", "---", "", "## Constellations", "",
       "How powers work (GDD 12): you keep every constellation you earn, bond 3 at a time and channel one. Powers sit on "
       "Z, X, C, V and the ultimate on F. Grade scales damage, healing and shields, but never the length of stuns, roots "
       "or silences.", ""]
for g, items in by_grade.items():
    key = [k for k, v in GRADE_INFO.items() if v[0] == g][0]
    md += ["### %s" % g if g != "???" else "### Grade ???", "", "*%s*" % GRADE_INFO[key][1], ""]
    for c in items:
        md.append("#### %s, %s" % (c["name"], c["epithet"]))
        meta = []
        if c["style"]:
            meta.append("**Style:** %s" % c["style"] if g != "???" else "**Light:** %s" % c["style"])
        if c["region"]:
            meta.append("**Region:** %s" % c["region"])
        if meta:
            md.append(" · ".join(meta) + "  ")
        if c["blurb"]:
            md.append("*%s*" % c["blurb"])
        md.append("")
        for p in c["powers"]:
            md.append("- **%s%s.** %s" % (p["slot"], (": " + p["name"]) if p["name"] else "", p["effect"]))
        if c.get("burden"):
            md.append("- **The Burden:** " + " ".join(c["burden"]))
        if c["counterplay"]:
            md.append("- *Counterplay:* %s" % c["counterplay"])
        md.append("")
md += ["---", "", "## Items", "",
       "Every item can be tempered to any level and enhanced to +20; Epic and above can be socketed. 'Mission' sources "
       "are exclusive to that constellation's mission, even if the constellation was bought.", ""]
for c in cats:
    md += ["### %s (%d)" % (c["category"], len(c["items"])), "", "| Item | Rarity | Effect | Source |", "|---|---|---|---|"]
    for it in c["items"]:
        md.append("| %s | %s | %s | %s |" % (esc(it["name"]), it["rarity"], esc(it["effect"]), esc(it["source"])))
    md.append("")
md += ["### Starstones (gems)", "", "| Starstone | Socket bonus (Perfect quality) |", "|---|---|"]
md += ["| %s | %s |" % (g_["name"], g_["bonus"]) for g_ in gems] + ["", gem_note, ""]
md += ["### Item sets", "", "| Set | Pieces | 2 pieces | 4 pieces |", "|---|---|---|---|"]
md += ["| %s | %s | %s | %s |" % (esc(s_["name"]), esc(s_["pieces"]), esc(s_["two"]), esc(s_["four"])) for s_ in sets] + [""]
md += ["### Consumables", "", "Sold in the Star Shop, always in stock (prices in Star Dust).", "", "| Item | Effect | Price |", "|---|---|---|"]
md += ["| %s | %s | %s |" % (esc(x["name"]), esc(x["effect"]), x["price"]) for x in consumables] + [""]
open(OUT + "AFTERSKY_Constellations_and_Items.md", "w").write("\n".join(md))
print("wrote", OUT + "AFTERSKY_Constellations_and_Items.md")
