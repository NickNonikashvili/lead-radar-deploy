"""Build the constellation abilities book from data/constellations_v3.json:
    Redesign_v3/AFTERSKY_Constellation_Abilities.pdf  (styled, one section per star, Living Sky glyphs)
    Redesign_v3/AFTERSKY_Constellation_Abilities.md   (plain text for the build session)
Usage: python3 make_abilities_pdf.py   (needs node + playwright, Pillow)
"""
import html
import json
import os
import subprocess

from PIL import Image, ImageChops

ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/"
R = ROOT + "Redesign_v3/"
GLYPHS = ROOT + "_Previews/Constellations/Living_Sky/"
WORK = os.environ.get("ABIL_WORK", "/tmp/aftersky_abilities")
os.makedirs(WORK, exist_ok=True)
PDF = R + "AFTERSKY_Constellation_Abilities.pdf"
MD = R + "AFTERSKY_Constellation_Abilities.md"

GRADE = {"Historical": ("#ffb347", "#3a2a14"), "Fable": ("#9cc7ff", "#16253d"), "God Tier": ("#fff1c1", "#3b3318"),
         "Outer God": ("#f0f0ff", "#000000")}
GRADES = ["Historical", "Fable", "God Tier", "Outer God"]
TIERS = {1: "x1.0", 2: "x1.8", 3: "x2.8", 4: "x4.0", 5: "x5.5", 6: "x7.5"}
UNLOCK = {"Z": "Mastery 1", "X": "Mastery 25", "C": "Mastery 75", "V": "Mastery 150", "F": "Mastery 300"}
e = html.escape


def glyph(name):
    """Living Sky glyph -> transparent PNG (glow kept, grey backdrop removed)."""
    src = GLYPHS + ("Unknown" if name == "???" else name.replace(" ", "_").replace("-", "_")) + ".png"
    if not os.path.exists(src):
        return ""
    dst = os.path.join(WORK, "g_" + os.path.basename(src))
    if not os.path.exists(dst):
        im = Image.open(src).convert("RGB")
        bg = Image.new("RGB", im.size, im.getpixel((4, 4)))
        diff = ImageChops.subtract(im, bg).convert("L")
        alpha = diff.point(lambda v: min(255, int(v * 2.4)))
        out = im.convert("RGBA")
        out.putalpha(alpha)
        out = out.resize((256, 256), Image.LANCZOS)
        out.save(dst, optimize=True)
    return "file://" + dst


def chip(text, cls=""):
    return '<span class="chip %s">%s</span>' % (cls, e(str(text)))


def ul(items):
    return "<ul>%s</ul>" % "".join("<li>%s</li>" % e(x) for x in items)


def acquisition_html(a):
    """The ??? has no missions: print how he is earned, held and lost instead."""
    return ('<div class="box acq"><div class="lbl">How he is earned &middot; one holder in the whole game</div><p>%s</p>'
            '<p>%s</p><div class="two"><div><h4>Hidden requirements (all at once)</h4>%s</div>'
            '<div><h4>Final Condition pool (one active, never shown)</h4>%s</div></div>'
            '<h4>The Last Night</h4><p>%s</p><div class="two"><div><h4>Succession</h4>%s</div>'
            '<div><h4>The burden</h4>%s<p class="story">Design option: %s</p></div></div></div>'
            % (e(a["summary"]), e(a.get("unlocks", "")), ul(a["requirements"]), ul(a["final_condition_pool"]),
               e(a["final_mission"]), ul(a["succession"]), ul(a["burden"]), e(a.get("design_option", ""))))


def kit_html(c):
    col, deep = GRADE[c["grade"]]
    og = c["grade"] == "Outer God"
    sig, pas, aw = c["signature"], c["passive"], c["awakening"]
    g = glyph(c["name"])
    h = ['<section class="kit%s" style="--rim:%s;--deep:%s">' % (" og" if og else "", col, deep)]
    h.append('<header class="kh">%s<div class="kt"><div class="pills">%s%s</div><h2>%s</h2>%s'
             '<div class="color">%s</div></div></header>'
             % ('<img class="glyph" src="%s">' % g if g else "", chip(c["grade"], "grade"), chip(c["type"], "type"),
                e(c["name"]), '<div class="epi">%s</div>' % e(c["epithet"]) if c.get("epithet") else "",
                e(c["signature_color"])))
    h.append('<p class="legend">%s</p><p class="fantasy">%s</p>' % (e(c["legend"]), e(c["fantasy"])))
    h.append('<div class="two"><div class="box sig"><div class="lbl">Signature mechanic</div><h4>%s</h4><p>%s</p>'
             '<p class="story">From the story: %s</p></div>'
             '<div class="box pas"><div class="lbl">Passive</div><h4>%s</h4><p>%s</p><p class="story">From the story: %s</p>'
             '<div class="lbl m1l">M1 combo</div><p>%s</p></div></div>'
             % (e(sig["name"]), e(sig["effect"]), e(sig["story_link"]), e(pas["name"]), e(pas["effect"]),
                e(pas["story_link"]), e(c["m1"])))
    for m in c["moves"]:
        stats = "".join([chip("Tier %s" % m["damage_tier"]), chip("%s s" % m["cooldown_s"]),
                         chip("%s studs" % m["range_studs"]), chip(m["kind"]),
                         chip("Unlocked" if og else UNLOCK[m["key"]], "dim")])
        hold = m.get("hold") or ""
        h.append('<div class="move"><div class="key">%s</div><div class="mb"><div class="mh"><h3>%s</h3>%s</div>'
                 '<p class="story">%s</p><p><b>Tap.</b> %s</p>%s<p class="small"><b>CC:</b> %s &nbsp;&middot;&nbsp; '
                 '<b>Counter:</b> %s</p><p class="small vfx"><b>Looks like:</b> %s</p></div></div>'
                 % (m["key"], e(m["name"]), stats, e(m["story_link"]), e(m["effect"]),
                    '<p><b>Hold.</b> %s</p>' % e(hold) if hold else "", e(m["cc"]), e(m["counter"]), e(m["vfx"])))
    h.append('<div class="box awk"><div class="lbl">Awakening &middot; Mastery 500</div><h4>%s</h4><p>%s</p>'
             '<p class="story">From the story: %s</p></div>' % (e(aw["name"]), e(aw["effect"]), e(aw["story_link"])))
    h.append('<p class="combo"><b>Sample combo:</b> %s</p>' % e(c["combo"]))
    if og:
        h.append(acquisition_html(c["acquisition"]))
    h.append("</section>")
    return "\n".join(h)


CSS = """
@page { size: A4; margin: 13mm 13mm 14mm 13mm; }
@page cover { margin: 0; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: 'Inter', sans-serif; font-size: 8.4pt; line-height: 1.42; color: #1f2029; margin: 0; }
h1, h2, h3, h4 { font-family: 'Caladea', serif; margin: 0; line-height: 1.15; }
p { margin: 0 0 3pt; }
.cover { page: cover; width: 210mm; height: 297mm; background: radial-gradient(ellipse at 50% 35%, #26304d 0%, #0d1020 60%, #07080f 100%);
  color: #fff; position: relative; overflow: hidden; break-after: page; }
.cover .sky { position: absolute; inset: 18mm 10mm 70mm; display: grid; grid-template-columns: repeat(7, 1fr); gap: 2mm; opacity: 0.95; }
.cover .sky img { width: 100%; }
.cover .t { position: absolute; left: 16mm; right: 16mm; bottom: 22mm; }
.cover .k { color: #f3c46e; letter-spacing: 4pt; font-size: 9pt; font-weight: 700; text-transform: uppercase; }
.cover h1 { font-size: 40pt; letter-spacing: 3pt; color: #fff6e2; margin: 4pt 0; }
.cover .s { font-size: 13pt; color: #e3dccd; font-family: 'Caladea', serif; }
.intro { break-after: page; }
.intro h2 { font-size: 18pt; margin-bottom: 6pt; }
.intro h3 { font-size: 12pt; margin: 10pt 0 4pt; color: #6b4a12; }
table.t { width: 100%; border-collapse: separate; border-spacing: 0; font-size: 8pt; border: 0.6pt solid #e2d8c4;
  border-radius: 6pt; overflow: hidden; margin: 2pt 0 8pt; }
table.t th { background: #1d1f2b; color: #f6e2b4; text-align: left; padding: 3pt 6pt; font-weight: 600; }
table.t td { padding: 2.6pt 6pt; border-top: 0.5pt solid #ece4d4; vertical-align: top; }
table.t tr:nth-child(even) td { background: #fbf8f2; }
.idx { columns: 2; column-gap: 10mm; font-size: 7.8pt; }
.idx .gh { font-weight: 700; color: #6b4a12; margin: 5pt 0 2pt; break-after: avoid; }
.idx div.r { break-inside: avoid; padding: 1pt 0; border-bottom: 0.4pt dotted #ddd3bf; }
.idx .r b { color: #191a24; }
.kit { break-before: page; }
.kh { display: flex; align-items: center; gap: 10pt; padding: 8pt 12pt; border-radius: 12pt; color: #fff;
  background: linear-gradient(120deg, #11131d 0%, var(--deep) 100%); border: 1pt solid var(--rim); margin-bottom: 7pt; }
.kh .glyph { width: 70pt; height: 70pt; flex: none; filter: drop-shadow(0 0 6pt rgba(255,220,160,0.35)); }
.kh h2 { font-size: 22pt; color: #fff7e8; margin: 2pt 0 1pt; }
.kh .color { font-size: 7.6pt; color: #d8d0c0; }
.pills { display: flex; gap: 4pt; }
.chip { display: inline-block; font-size: 6.9pt; font-weight: 600; padding: 1pt 5pt; border-radius: 20pt;
  background: #f1ece2; color: #4a3b22; margin-right: 3pt; white-space: nowrap; }
.chip.grade { background: var(--rim); color: #1b1610; }
.chip.type { background: rgba(255,255,255,0.15); color: #fff; }
.chip.dim { background: transparent; border: 0.5pt solid #d8cdb6; color: #8a7d64; }
.legend { font-family: 'Caladea', serif; font-style: italic; font-size: 9.6pt; color: #3b3326; margin-bottom: 2pt; }
.fantasy { color: #5a5348; margin-bottom: 6pt; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 6pt; margin-bottom: 6pt; }
.box { border-radius: 9pt; padding: 6pt 8pt; background: #faf7f1; border: 0.6pt solid #e8dfcd; break-inside: avoid; }
.box.sig { background: linear-gradient(160deg, #fff8e8, #fbf2dd); border-color: #e9c77f; }
.box h4 { font-size: 10.5pt; margin: 1pt 0 2pt; color: #1b1c26; }
.lbl { font-size: 6.6pt; letter-spacing: 1.5pt; text-transform: uppercase; color: #9a7a3a; font-weight: 700; }
.m1l { margin-top: 4pt; }
.story { color: #7a6a50; font-style: italic; font-size: 7.8pt; }
.move { display: flex; gap: 7pt; padding: 5pt 0 5pt; border-top: 0.6pt solid #ece4d4; break-inside: avoid; }
.key { flex: none; width: 22pt; height: 22pt; border-radius: 7pt; background: #1d1f2b; color: #f6e2b4; font-weight: 800;
  font-size: 11pt; display: flex; align-items: center; justify-content: center; border: 1pt solid var(--rim); margin-top: 1pt; }
.mb { flex: 1; }
.mh { display: flex; align-items: baseline; flex-wrap: wrap; gap: 2pt 6pt; margin-bottom: 1pt; }
.mh h3 { font-size: 11pt; color: #15161f; margin-right: 4pt; }
.small { font-size: 7.4pt; color: #4e4a43; }
.vfx { color: #6d675d; }
.box.awk { margin-top: 5pt; background: linear-gradient(160deg, #f4f1ff, #ece8fb); border-color: #c8bdf0; }
.box.awk .lbl { color: #6a55b5; }
.combo { margin-top: 5pt; font-size: 8pt; color: #3d3a33; }
/* The ??? (Outer God): a hole cut in the page. Starless black, hairline white rim, no warm tones. */
.og .kh { background: radial-gradient(ellipse at 18% 50%, #15151c 0%, #000 55%); border: 0.8pt solid #f0f0ff;
  box-shadow: 0 0 0 2.5pt #000, 0 0 0 3.2pt #d9d9e6; padding: 14pt 14pt; }
.og .kh h2 { font-size: 34pt; letter-spacing: 6pt; color: #fff; }
.og .kh .epi { font-family: 'Caladea', serif; font-style: italic; font-size: 12pt; color: #e6e6f2; margin-bottom: 2pt; }
.og .kh .glyph { width: 84pt; height: 84pt; filter: drop-shadow(0 0 8pt rgba(255,255,255,0.45)); }
.og .chip.grade { background: #fff; color: #000; }
.og .legend { color: #22222b; }
.og .box { background: #f6f6f9; border-color: #cfd0db; }
.og .box.sig { background: #0b0b10; border-color: #f0f0ff; color: #e9e9f2; }
.og .box.sig h4 { color: #fff; } .og .box.sig .lbl { color: #b9b9cc; } .og .box.sig .story { color: #a5a5b8; }
.og .lbl { color: #55556a; } .og .story { color: #6b6b7d; }
.og .key { background: #000; color: #fff; border-color: #f0f0ff; }
.og .move:first-of-type .mh h3 { letter-spacing: 1pt; }
.og .box.awk { background: linear-gradient(160deg, #f2f2f6, #e6e6ee); border-color: #b9b9c9; }
.og .box.awk .lbl { color: #3d3d52; }
.box.acq { margin-top: 7pt; break-inside: auto; }
.box.acq h4 { font-size: 9pt; margin-top: 4pt; }
.box.acq ul { margin: 1pt 0 3pt; padding-left: 12pt; } .box.acq li { margin-bottom: 1.5pt; }
.box.acq .two { margin: 0; }
"""


def intro(cons):
    rows = "".join("<tr><td>%d</td><td>%s</td></tr>" % (t, m) for t, m in TIERS.items())
    idx = []
    for g in GRADES:
        idx.append('<div class="gh">%s</div>' % g)
        for c in cons:
            if c["grade"] == g:
                idx.append('<div class="r"><b>%s</b> &middot; %s &middot; <i>%s</i></div>'
                           % (e(c["name"]), e(c["type"]), e(c["signature"]["name"])))
    return """<section class="intro"><h2>How to read a kit</h2>
<p>Every constellation is built around one <b>signature mechanic</b> that no other star has, taken straight from its
story. Each move says which moment of the legend it comes from. Every move has a <b>tap</b> and a <b>hold</b>
version (the hold is a charged or different form). Moves unlock with Mastery: Z 1, X 25, C 75, V 150, F 300, and
the kit <b>Awakens</b> at 500.</p>
<h3>Damage</h3><p><code>damage = BaseHit(level) x tier multiplier x grade multiplier</code>, BaseHit = 10 + level,
grade multiplier Historical x1.0, Fable x1.3, God Tier x1.7, Outer God x2.2. Tier 6 is reserved for God Tier and
Outer God ultimates.</p>
<table class="t"><tr><th>Tier</th><th>Multiplier</th></tr>%s</table>
<h3>PvP limits (stronger, still fair)</h3>
<p>Hard stun at most 1.2 s (an ultimate may reach 1.5 s), root at most 2 s, every big move has a telegraph that
matches its power, and an ultimate deals at most 55%% (Historical), 60%% (Fable), 65%% (God Tier) or 70%% (Outer God)
of a same-level player's max health in one cast. Nothing one-shots a same-level player at full health.</p>
<h3>Grade Outer God: the ???</h3>
<p>One star is not a star. The <b>???</b>, the Emperor of the Outer Night, is the darkness the sky was painted on. He
has no missions and is never sold or rumored: exactly one player in the whole game holds him, through the hidden
ending or a Throne Duel. His kit shares no mechanic with any other star. His page is the last in this book.</p>
<h3>The 56 stars, the ??? and their signature mechanics</h3><div class="idx">%s</div></section>""" % (rows, "".join(idx))


def write_md(cons):
    L = ["# AFTERSKY constellation abilities", "",
         "Generated from `data/constellations_v3.json` by `_Source/redesign/make_abilities_pdf.py`. Every star has a "
         "unique signature mechanic from its story; every move lists its story link, a tap and a hold version.", ""]
    for c in cons:
        s, p, a = c["signature"], c["passive"], c["awakening"]
        L += ["## %s%s (%s, %s)" % (c["name"], ": " + c["epithet"] if c.get("epithet") else "", c["grade"], c["type"]),
              "", "*%s*" % c["legend"], "", c["fantasy"], "",
              "**Signature: %s.** %s *(Story: %s)*" % (s["name"], s["effect"], s["story_link"]), "",
              "**Passive: %s.** %s *(Story: %s)*" % (p["name"], p["effect"], p["story_link"]), "",
              "**M1:** %s" % c["m1"], ""]
        for m in c["moves"]:
            L += ["- **%s: %s** (%s, tier %s, %s s, %s studs). *%s*" % (m["key"], m["name"], m["kind"], m["damage_tier"],
                                                                    m["cooldown_s"], m["range_studs"], m["story_link"]),
                  "  - Tap: %s" % m["effect"]]
            if m.get("hold"):
                L.append("  - Hold: %s" % m["hold"])
            L += ["  - CC: %s. Counter: %s" % (m["cc"], m["counter"]), "  - Looks like: %s" % m["vfx"]]
        L += ["", "**Awakening: %s.** %s *(Story: %s)*" % (a["name"], a["effect"], a["story_link"]), "",
              "**Combo:** %s" % c["combo"], ""]
        q = c.get("acquisition")
        if q:
            L += ["### How he is earned", "", q["summary"], "", q.get("unlocks", ""), "", "**Hidden requirements:**"]
            L += ["%d. %s" % (i + 1, x) for i, x in enumerate(q["requirements"])]
            L += ["", "**Final Condition pool** (one active, never shown):"] + ["- " + x for x in q["final_condition_pool"]]
            L += ["", "**The Last Night:** " + q["final_mission"], "", "**Succession:**"] + ["- " + x for x in q["succession"]]
            L += ["", "**The burden:**"] + ["- " + x for x in q["burden"]]
            L += ["", "*Design option:* " + q.get("design_option", ""), ""]
    open(MD, "w").write("\n".join(L))


def main():
    import sys
    cons = json.load(open(sys.argv[1] if len(sys.argv) > 1 else R + "data/constellations_v3.json"))
    sky = "".join('<img src="%s">' % glyph(c["name"]) for c in cons[:49])
    cover = ("<section class='cover'><div class='sky'>%s</div><div class='t'><div class='k'>AFTERSKY &middot; v3</div>"
             "<h1>Constellation Abilities</h1><div class='s'>56 stars, each with its own story-born mechanic, "
             "five moves with tap and hold versions, a passive and an awakening. And one Outer God: the ???.</div>"
             "</div></section>" % sky)
    body = cover + intro(cons) + "\n".join(kit_html(c) for c in cons)
    page = os.path.join(WORK, "abilities.html")
    open(page, "w").write("<!doctype html><html><head><meta charset='utf-8'><title>AFTERSKY Constellation Abilities"
                          "</title><style>%s</style></head><body>%s</body></html>" % (CSS, body))
    js = os.path.join(WORK, "print.js")
    open(js, "w").write("""
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + process.argv[2], { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: process.argv[3], format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true,
    headerTemplate: '<div></div>', footerTemplate: '<div style="font-size:7pt;color:#999;width:100%;text-align:center;font-family:Inter,sans-serif">AFTERSKY constellation abilities &middot; <span class="pageNumber"></span> / <span class="totalPages"></span></div>' });
  await b.close();
})();
""")
    subprocess.run(["node", js, page, PDF], check=True)
    write_md(cons)
    print(PDF, round(os.path.getsize(PDF) / 1e6, 1), "MB;", MD)


if __name__ == "__main__":
    main()
