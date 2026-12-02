"""Build Redesign_v3/AFTERSKY_v3_Handoff.pdf: START_HERE + the spec + build order + bug fixes + a visual appendix.

Markdown -> one styled HTML page -> PDF with Playwright/Chromium (node).
Usage: python3 make_handoff_pdf.py
"""
import html
import os
import re
import subprocess
import sys

import markdown
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.normpath(os.path.join(HERE, "..", "..", "Redesign_v3"))
WORK = os.environ.get("HANDOFF_WORK", "/tmp/aftersky_handoff")
os.makedirs(WORK, exist_ok=True)
OUT = os.path.join(KIT, "AFTERSKY_v3_Handoff.pdf")

DOCS = [
    ("START_HERE.md", "Start here"),
    ("AFTERSKY_v3_Design.md", "Design specification"),
    ("BUILD_ORDER.md", "Build order"),
    ("BUG_FIXES.md", "Bug fixes"),
]


def jpg(src, max_w=1700, q=84):
    """Downscale an image to a JPEG in WORK so the PDF stays small."""
    name = re.sub(r"[^A-Za-z0-9]+", "_", os.path.relpath(src, KIT)) + ".jpg"
    dst = os.path.join(WORK, name)
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        im = Image.open(src)
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA")
            bg = Image.new("RGB", im.size, (16, 18, 26))
            bg.paste(im, mask=im.split()[3])
            im = bg
        else:
            im = im.convert("RGB")
        if im.width > max_w:
            im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
        im.save(dst, "JPEG", quality=q, optimize=True, progressive=True)
    return "file://" + dst


def md_to_html(text):
    text = text.replace("- [ ] ", "- ☐ ").replace("- [x] ", "- ☑ ")
    # Python-Markdown needs a blank line between a paragraph and a list that follows it
    item = re.compile(r"\s*([-*]|\d+\.)\s")
    out = []
    for ln in text.split("\n"):
        prev = out[-1] if out else ""
        if item.match(ln) and prev.strip() and not item.match(prev) and not prev.startswith((" ", "|")):
            out.append("")
        out.append(ln)
    text = "\n".join(out)
    body = markdown.markdown(text, extensions=["tables", "sane_lists", "fenced_code"])
    # make tables wrap nicely
    return body.replace("<table>", '<table class="t">')


def pretty(name):
    return name.replace("The_", "The ").replace("_", " ")


def appendix():
    a = ['<section class="part appendix"><div class="part-head"><span class="part-no">Appendix</span>'
         "<h1>Visual reference</h1><p class=\"lede\">Everything here is in <code>Art/</code> and "
         "<code>UI_Mockups/</code> at full resolution.</p></div>"]

    a.append('<div class="fig full"><img src="%s"><div class="cap">The painted 2D world map '
             "(<code>Art/Map/AFTERSKY_World_Map_v3.png</code>; tiles and label data for the in-game map in "
             "<code>Art/Map/tiles</code> and <code>map_labels.json</code>)</div></div>"
             % jpg(os.path.join(KIT, "Art/Map/AFTERSKY_World_Map_v3.png"), 2200, 86))

    regions = sorted(os.listdir(os.path.join(KIT, "Art/Regions")))
    a.append('<h2 class="pb">Regions: the world beyond the ash</h2><p>Concept art made from the existing renders '
             "(same composition and models), recolored to the v3 palettes in <code>data/region_palettes.json</code>. "
             "Kindle and the Graveyard of Trucks stay grey.</p><div class=\"grid3\">")
    for r in regions:
        a.append('<div class="fig"><img src="%s"><div class="cap">%s</div></div>'
                 % (jpg(os.path.join(KIT, "Art/Regions", r), 1200), pretty(os.path.splitext(r)[0])))
    a.append("</div>")

    races = ["Human", "Elf", "Dwarf", "Wildkin", "Tideborn", "Sylph", "Ashen", "Starborn"]
    a.append('<h2 class="pb">Races</h2><p>Concept portraits (<code>Art/Races</code>; transparent cutouts for the UI '
             "in <code>Art/Races/cutout</code>). Odds and evolutions are in section 5.</p><div class=\"grid4\">")
    for r in races:
        a.append('<div class="fig"><img src="%s"><div class="cap">%s</div></div>'
                 % (jpg(os.path.join(KIT, "Art/Races", r + ".png"), 700), r))
    a.append("</div>")

    a.append('<div class="fig sheet"><img src="%s"><div class="cap">Consumable rarity cards rendered from the '
             "real models (<code>Art/Icons/cards</code>)</div></div>"
             % jpg(os.path.join(KIT, "Art/Icons/Consumable_Cards_Sheet.png"), 1220, 90))

    shots = sorted(os.listdir(os.path.join(KIT, "UI_Mockups/png")))
    titles = {"01_hud": "HUD", "02_inventory": "Bag (consumables as rarity cards)", "03_constellations":
              "Constellations: Pouch, Vault and kit", "04_star_seer": "The Star Seer (odds shown before buying)",
              "05_forge": "The Forge: heat, hammer, quench", "06_character": "Character: race, class, stats",
              "07_colosseum": "The Colosseum: duel and spectator betting", "08_map": "World map with rumor circles"}
    a.append('<h2 class="pb">UI mockups</h2><p>The visual spec for every screen. Build them with '
             "<code>Luau/Shared/Theme.lua</code>, which mirrors <code>UI_Mockups/html/ui.css</code>.</p>")
    for i, s in enumerate(shots):
        key = os.path.splitext(s)[0]
        a.append('<div class="fig ui%s"><img src="%s"><div class="cap">%s</div></div>'
                 % (" pb" if i and i % 2 == 0 else "", jpg(os.path.join(KIT, "UI_Mockups/png", s), 1600),
                    titles.get(key, key)))
    a.append("</section>")
    return "\n".join(a)


CSS = """
@page { size: A4; margin: 16mm 15mm 16mm 15mm; }
@page cover { margin: 0; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: 'Inter', 'DejaVu Sans', sans-serif; font-size: 9.6pt; line-height: 1.5; color: #22222a; margin: 0; }
h1, h2, h3 { font-family: 'Caladea', 'DejaVu Serif', serif; color: #191a24; line-height: 1.2; }
h1 { font-size: 22pt; margin: 0 0 6pt; }
h2 { font-size: 14.5pt; margin: 18pt 0 6pt; padding-bottom: 3pt; border-bottom: 1.5pt solid #e8c27a; break-after: avoid; }
h3 { font-size: 11.5pt; margin: 12pt 0 4pt; color: #6b4a12; break-after: avoid; }
p { margin: 0 0 6pt; }
ul, ol { margin: 0 0 7pt; padding-left: 15pt; }
li { margin: 1.5pt 0; }
code { font-family: 'JetBrains Mono', monospace; font-size: 8.2pt; background: #f4efe4; padding: 0.5pt 3pt;
       border-radius: 3pt; color: #5b3d0c; }
pre { background: #f6f2ea; padding: 7pt 9pt; border-radius: 6pt; font-size: 8pt; white-space: pre-wrap; }
pre code { background: none; padding: 0; }
hr { border: 0; border-top: 0.6pt solid #ddd5c6; margin: 12pt 0; }
strong { color: #121219; }
table.t { width: 100%; border-collapse: separate; border-spacing: 0; margin: 4pt 0 10pt; font-size: 8.4pt;
          border: 0.6pt solid #e2d8c4; border-radius: 6pt; overflow: hidden; break-inside: auto; }
table.t th { background: #1d1f2b; color: #f6e2b4; text-align: left; font-weight: 600; padding: 4pt 6pt; }
table.t td { padding: 3.5pt 6pt; border-top: 0.5pt solid #ece4d4; vertical-align: top; }
table.t tr:nth-child(even) td { background: #fbf8f2; }
tr { break-inside: avoid; }
.cover { page: cover; height: 297mm; width: 210mm; position: relative; overflow: hidden; color: #fff;
         background: #0d0f16; break-after: page; }
.cover img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: 0.9; }
.cover .shade { position: absolute; inset: 0;
  background: linear-gradient(180deg, rgba(8,9,14,0.88) 0%, rgba(8,9,14,0.35) 38%, rgba(8,9,14,0.25) 60%, rgba(8,9,14,0.92) 100%); }
.cover .top { position: absolute; top: 26mm; left: 18mm; right: 18mm; }
.cover .kicker { font-size: 10pt; letter-spacing: 4pt; text-transform: uppercase; color: #f3c46e; font-weight: 600; }
.cover h1 { font-size: 50pt; letter-spacing: 6pt; color: #fff7e6; margin: 6pt 0 4pt; }
.cover .sub { font-size: 15pt; color: #efe6d4; font-family: 'Caladea', serif; }
.cover .bottom { position: absolute; bottom: 20mm; left: 18mm; right: 18mm; font-size: 9.5pt; color: #e9e1d2; }
.cover .bottom b { color: #f3c46e; }
.cover .toc { display: grid; grid-template-columns: 1fr 1fr; gap: 3pt 14pt; margin-top: 8pt; }
.part { break-before: page; }
.part-head { background: linear-gradient(135deg, #1b1d29, #2b2436); color: #fff; border-radius: 12pt;
             padding: 14pt 16pt 12pt; margin-bottom: 12pt; position: relative; }
.part-head h1 { color: #fff4dc; margin: 2pt 0 0; font-size: 21pt; }
.part-head .part-no { font-size: 8pt; letter-spacing: 3pt; text-transform: uppercase; color: #f3c46e; font-weight: 700; }
.part-head .lede { color: #e2dacb; margin: 4pt 0 0; }
.part-head code { background: rgba(255,255,255,0.1); color: #f6e2b4; }
.doc > h1:first-child { display: none; }
.pb { break-before: page; }
.fig { break-inside: avoid; margin: 0 0 8pt; }
.fig img { width: 100%; display: block; border-radius: 8pt; }
.fig .cap { font-size: 8pt; color: #666; margin-top: 3pt; text-align: center; }
.fig.full img { border-radius: 6pt; }
.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 7pt; }
.grid3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 6pt; }
.grid3 .fig { margin: 0; }
.grid4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 7pt; }
.fig.sheet { margin-top: 10pt; }
.fig.sheet img { width: 85%; margin: 0 auto; }
.fig.ui img { border-radius: 6pt; }
"""


def main():
    parts = []
    for i, (fn, label) in enumerate(DOCS, 1):
        with open(os.path.join(KIT, fn), encoding="utf-8") as fh:
            text = fh.read()
        m = re.match(r"#\s+(.+)\n", text)
        title = m.group(1).strip() if m else label
        title = re.sub(r"^AFTERSKY v3:?\s*", "", title)
        parts.append('<section class="part"><div class="part-head"><span class="part-no">Part %d &middot; %s</span>'
                     "<h1>%s</h1><p class=\"lede\"><code>%s</code></p></div><div class=\"doc\">%s</div></section>"
                     % (i, html.escape(label), html.escape(title[:1].upper() + title[1:]), fn, md_to_html(text)))

    cover_img = jpg(os.path.join(KIT, "Art/Regions/Old_Babel.png"), 1600, 86)
    cover = """<section class="cover"><img src="%s"><div class="shade"></div>
<div class="top"><div class="kicker">Game redesign &middot; build handoff</div><h1>AFTERSKY</h1>
<div class="sub">Version 3: constellations, races, the Star Seer, PvP and the Colosseum</div></div>
<div class="bottom"><b>For the Claude session building the game in Roblox Studio.</b> Read Part 1 first.
The full kit (data, Luau modules, art and mockups) is in <code style="background:rgba(255,255,255,.12);color:#f6e2b4">AFTERSKY_Assets/Redesign_v3/</code>.
<div class="toc"><div>1 &middot; Start here</div><div>3 &middot; Build order</div>
<div>2 &middot; Design specification</div><div>4 &middot; Bug fixes</div>
<div>Appendix &middot; Map, regions, races, icons, UI</div></div></div></section>""" % cover_img

    doc = ("<!doctype html><html><head><meta charset='utf-8'><title>AFTERSKY v3 Handoff</title><style>%s</style>"
           "</head><body>%s%s%s</body></html>" % (CSS, cover, "\n".join(parts), appendix()))
    page = os.path.join(WORK, "handoff.html")
    with open(page, "w", encoding="utf-8") as fh:
        fh.write(doc)

    js = os.path.join(WORK, "print.js")
    with open(js, "w") as fh:
        fh.write("""
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + process.argv[2], { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: process.argv[3], format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<div></div>',
    footerTemplate: '<div style="font-size:7pt;color:#999;width:100%;text-align:center;font-family:Inter,sans-serif">AFTERSKY v3 handoff &middot; <span class="pageNumber"></span> / <span class="totalPages"></span></div>' });
  await b.close();
})();
""")
    subprocess.run(["node", js, page, OUT], check=True)
    print(OUT, round(os.path.getsize(OUT) / 1e6, 1), "MB")


if __name__ == "__main__":
    sys.exit(main())
