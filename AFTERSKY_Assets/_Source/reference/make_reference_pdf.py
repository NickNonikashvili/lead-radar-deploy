"""PDF of every constellation and item (the ??? constellation is left out).
    python3 _Source/reference/make_reference.py       (first: extracts the JSON from the GDD)
    python3 _Source/reference/make_reference_pdf.py
Writes Reference/AFTERSKY_Constellations_and_Items.pdf"""
import json, os
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                KeepTogether, PageBreak, NextPageTemplate, Image, CondPageBreak)
from reportlab.platypus.tableofcontents import TableOfContents

ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/"
REF = ROOT + "Reference/"
OUT = REF + "AFTERSKY_Constellations_and_Items.pdf"
FD = "/usr/share/fonts/truetype/dejavu/"
for name, f in [("Sans", "DejaVuSans.ttf"), ("Sans-B", "DejaVuSans-Bold.ttf"), ("Sans-I", "DejaVuSans-Oblique.ttf"),
                ("Sans-BI", "DejaVuSans-BoldOblique.ttf"), ("Serif-B", "DejaVuSerif-Bold.ttf"), ("Cond", "DejaVuSansCondensed.ttf"),
                ("Cond-B", "DejaVuSansCondensed-Bold.ttf")]:
    pdfmetrics.registerFont(TTFont(name, FD + f))
pdfmetrics.registerFontFamily("Sans", normal="Sans", bold="Sans-B", italic="Sans-I", boldItalic="Sans-BI")

CONS = [c for c in json.load(open(REF + "constellations.json")) if c["grade"] != "???"]
ITEMS = json.load(open(REF + "items.json"))

INK = colors.HexColor("#0E0F13")
GREY = colors.HexColor("#6B6760")
LIGHT = colors.HexColor("#F3F1EC")
RULE = colors.HexColor("#D9D4CA")
GRADE = {"Historical": colors.HexColor("#C2700F"), "Fable": colors.HexColor("#3D6EA8"), "God Tier": colors.HexColor("#A3841F")}
GRADE_NOTE = {"Historical": "x1.0 power · a passive and 3 abilities · the only grade sold in the Star Shop",
              "Fable": "x1.6 power · a passive and 4 abilities",
              "God Tier": "x2.5 power · a passive, 4 abilities and an ultimate"}
RARITY = {"Common": "#7A7A7A", "Uncommon": "#3E8E41", "Rare": "#2F6FBF", "Epic": "#7E3FB0", "Legendary": "#D2730A",
          "Mythic": "#C0322B", "Celestial": "#B08D2E"}

S = {
    "h1": ParagraphStyle("h1", fontName="Serif-B", fontSize=22, leading=26, textColor=INK, spaceBefore=4, spaceAfter=6),
    "h2": ParagraphStyle("h2", fontName="Serif-B", fontSize=15, leading=19, textColor=INK, spaceBefore=10, spaceAfter=2),
    "note": ParagraphStyle("note", fontName="Sans-I", fontSize=8.5, leading=11, textColor=GREY, spaceAfter=6),
    "body": ParagraphStyle("body", fontName="Sans", fontSize=8.8, leading=11.6, textColor=INK),
    "name": ParagraphStyle("name", fontName="Sans-B", fontSize=11.5, leading=14, textColor=INK),
    "meta": ParagraphStyle("meta", fontName="Sans", fontSize=7.8, leading=10, textColor=GREY),
    "blurb": ParagraphStyle("blurb", fontName="Sans-I", fontSize=8.3, leading=10.8, textColor=colors.HexColor("#4A4741")),
    "slot": ParagraphStyle("slot", fontName="Cond-B", fontSize=7.6, leading=9.6),
    "pname": ParagraphStyle("pname", fontName="Sans-B", fontSize=8.6, leading=11, textColor=INK),
    "eff": ParagraphStyle("eff", fontName="Sans", fontSize=8.4, leading=10.9, textColor=INK),
    "cp": ParagraphStyle("cp", fontName="Sans-I", fontSize=7.9, leading=10.2, textColor=GREY),
    "th": ParagraphStyle("th", fontName="Cond-B", fontSize=7.8, leading=9.5, textColor=colors.white),
    "td": ParagraphStyle("td", fontName="Sans", fontSize=7.9, leading=9.9, textColor=INK),
    "tdb": ParagraphStyle("tdb", fontName="Sans-B", fontSize=7.9, leading=9.9, textColor=INK),
    "toc1": ParagraphStyle("toc1", fontName="Sans-B", fontSize=10.5, leading=15, leftIndent=0),
    "toc2": ParagraphStyle("toc2", fontName="Sans", fontSize=9, leading=12.5, leftIndent=14, textColor=colors.HexColor("#3A3832")),
}
e = lambda t: escape(t or "")
W, H = A4
M = 17 * mm


class Doc(BaseDocTemplate):
    def afterFlowable(self, f):
        if isinstance(f, Paragraph) and getattr(f, "toc_level", None) is not None:
            key = "h%d" % id(f)
            self.canv.bookmarkPage(key)
            self.notify("TOCEntry", (f.toc_level, f.getPlainText(), self.page, key))
            self.canv.addOutlineEntry(f.getPlainText(), key, level=f.toc_level, closed=f.toc_level > 0)


def heading(text, level, style=None):
    p = Paragraph(e(text), style or S["h1" if level == 0 else "h2"])
    p.toc_level = level
    return p


def cover(c, d):
    c.saveState()
    c.setFillColor(INK)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    logo = ROOT + "UI/LoadingScreen/Loading_Logo.png"
    if os.path.exists(logo):
        lw = 150 * mm
        c.drawImage(logo, (W - lw) / 2, H * 0.56, width=lw, height=lw * 0.36, mask="auto", preserveAspectRatio=True)
    c.setFillColor(colors.HexColor("#E8E2D4"))
    c.setFont("Serif-B", 20)
    c.drawCentredString(W / 2, H * 0.47, "Constellations & Items")
    c.setFont("Sans", 10.5)
    c.setFillColor(colors.HexColor("#AAA498"))
    n_items = sum(len(x["items"]) for x in ITEMS["categories"])
    c.drawCentredString(W / 2, H * 0.43, "%d constellations · %d items · %d starstones · %d item sets · %d consumables" % (
        len(CONS), n_items, len(ITEMS["starstones"]), len(ITEMS["sets"]), len(ITEMS["consumables"])))
    c.setFont("Sans-I", 8.5)
    c.drawCentredString(W / 2, 22 * mm, "From the AFTERSKY Game Design Document v2.0 · secret mission triggers are not included")
    for i, (g, col) in enumerate(GRADE.items()):
        x = W / 2 + (i - 1) * 46 * mm
        c.setFillColor(col)
        c.circle(x, H * 0.36, 2.2 * mm, fill=1, stroke=0)
        c.setFillColor(colors.HexColor("#E8E2D4"))
        c.setFont("Cond-B", 8.5)
        c.drawCentredString(x, H * 0.36 - 7 * mm, g.upper())
    c.restoreState()


def page(c, d):
    c.saveState()
    c.setFont("Cond-B", 7.5)
    c.setFillColor(GREY)
    c.drawString(M, H - 11 * mm, "AFTERSKY  ·  CONSTELLATIONS & ITEMS")
    c.drawRightString(W - M, H - 11 * mm, str(d.page))
    c.setStrokeColor(RULE)
    c.setLineWidth(0.5)
    c.line(M, H - 12.5 * mm, W - M, H - 12.5 * mm)
    c.restoreState()


doc = Doc(OUT, pagesize=A4, leftMargin=M, rightMargin=M, topMargin=17 * mm, bottomMargin=14 * mm,
          title="AFTERSKY: Constellations & Items", author="AFTERSKY", subject="Every constellation and item from the GDD v2.0")
frame = Frame(M, 14 * mm, W - 2 * M, H - 31 * mm, id="f")
doc.addPageTemplates([PageTemplate(id="cover", frames=[frame], onPage=cover), PageTemplate(id="body", frames=[frame], onPage=page)])
CW = W - 2 * M
story = [NextPageTemplate("body"), PageBreak()]

toc = TableOfContents()
toc.levelStyles = [S["toc1"], S["toc2"]]
toc.dotsMinLevel = 0
story += [Paragraph("Contents", S["h1"]), Spacer(1, 4), toc, PageBreak()]

# ------------------------------------------------------------------------------------------------ constellations
story.append(heading("Constellations", 0))
story.append(Paragraph("You keep every constellation you earn, bond 3 at a time and channel one. Powers sit on Z, X, C and V, "
                       "and the ultimate on F. Grade scales damage, healing and shields, but never the length of stuns, roots "
                       "or silences. Every power has a counter, listed under each constellation.", S["body"]))
story.append(Spacer(1, 4))
for g, col in GRADE.items():
    group = [c for c in CONS if c["grade"] == g]
    hdr = heading("%s  (%d)" % (g, len(group)), 1)
    band = Table([[hdr]], colWidths=[CW], style=[("LINEBELOW", (0, 0), (-1, -1), 2, col), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                                                  ("BOTTOMPADDING", (0, 0), (-1, -1), 3)])
    story += [CondPageBreak(70 * mm), Spacer(1, 4), band, Paragraph(GRADE_NOTE[g], S["note"])]
    # the band wraps the heading in a table, so register the heading for the contents by hand
    story[-2]._toc_para = hdr
    for c in group:
        rows = []
        for p in c["powers"]:
            label = p["slot"].upper()
            rows.append([Paragraph('<font color="%s">%s</font>' % (col.hexval().replace("0x", "#"), e(label)), S["slot"]),
                         Paragraph("<b>%s.</b> %s" % (e(p["name"]), e(p["effect"])), S["eff"])])
        pt = Table(rows, colWidths=[22 * mm, CW - 22 * mm - 3 * mm])
        pt.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                                ("RIGHTPADDING", (0, 0), (-1, -1), 4), ("TOPPADDING", (0, 0), (-1, -1), 1.6),
                                ("BOTTOMPADDING", (0, 0), (-1, -1), 1.6), ("LINEBELOW", (0, 0), (-1, -2), 0.3, RULE)]))
        meta = " · ".join(x for x in ("Style: " + c["style"] if c["style"] else "", "Region: " + c["region"] if c["region"] else "") if x)
        inner = [Paragraph('%s <font name="Sans-I" size="9" color="#6B6760">%s</font>' % (e(c["name"]), e(c["epithet"])), S["name"]),
                 Paragraph(e(meta), S["meta"]), Spacer(1, 1.5)]
        if c["blurb"]:
            inner += [Paragraph(e(c["blurb"]), S["blurb"]), Spacer(1, 2.5)]
        inner += [pt, Spacer(1, 2), Paragraph("<b>Counterplay:</b> " + e(c["counterplay"]), S["cp"])]
        box = Table([["", inner]], colWidths=[1.6 * mm, CW - 1.6 * mm])
        box.setStyle(TableStyle([("BACKGROUND", (0, 0), (0, 0), col), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                                 ("LEFTPADDING", (1, 0), (1, 0), 7), ("LEFTPADDING", (0, 0), (0, 0), 0),
                                 ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 3),
                                 ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
        story += [KeepTogether([box]), Spacer(1, 7)]
    story.append(PageBreak())

# ------------------------------------------------------------------------------------------------ items
story.append(heading("Items", 0))
story.append(Paragraph("Every item can be tempered to any level and enhanced to +20; Epic and above can be socketed. "
                       "'Mission' sources are exclusive to that constellation's mission, even if the constellation was bought.", S["body"]))
leg = " ".join('<font name="Sans-B" color="%s">%s</font>' % (v, k) for k, v in RARITY.items())
story += [Spacer(1, 3), Paragraph("Rarity: " + leg, S["meta"]), Spacer(1, 4)]


def table(headers, rows, widths, bold_first=True):
    data = [[Paragraph(e(h), S["th"]) for h in headers]] + rows
    t = Table(data, colWidths=widths, repeatRows=1)
    st = [("BACKGROUND", (0, 0), (-1, 0), INK), ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("TOPPADDING", (0, 0), (-1, -1), 2.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6),
          ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
          ("LINEBELOW", (0, 1), (-1, -1), 0.3, RULE)]
    for r in range(1, len(data)):
        if r % 2 == 0:
            st.append(("BACKGROUND", (0, r), (-1, r), LIGHT))
    t.setStyle(TableStyle(st))
    return t


for cat in ITEMS["categories"]:
    rows = []
    for it in cat["items"]:
        rc = RARITY.get(it["rarity"], "#333333")
        rows.append([Paragraph(e(it["name"]), S["tdb"]), Paragraph('<font name="Cond-B" color="%s">%s</font>' % (rc, e(it["rarity"])), S["td"]),
                     Paragraph(e(it["effect"]), S["td"]), Paragraph(e(it["source"]), S["td"])])
    story += [CondPageBreak(45 * mm), heading("%s  (%d)" % (cat["category"], len(cat["items"])), 1), Spacer(1, 3),
              table(["ITEM", "RARITY", "EFFECT", "SOURCE"], rows, [40 * mm, 21 * mm, CW - 40 * mm - 21 * mm - 37 * mm, 37 * mm]), Spacer(1, 6)]

story += [CondPageBreak(60 * mm), heading("Starstones (gems)", 1)]
story.append(Spacer(1, 3))
story.append(table(["STARSTONE", "SOCKET BONUS (PERFECT QUALITY)"],
                   [[Paragraph(e(g_["name"]), S["tdb"]), Paragraph(e(g_["bonus"]), S["td"])] for g_ in ITEMS["starstones"]], [40 * mm, CW - 40 * mm]))
story += [Spacer(1, 3), Paragraph("Starstones come in six qualities: Chipped, Flawed, Clean, Flawless, Perfect and Stellar. Three of one "
                                  "quality fuse into one of the next. Stellar doubles the Perfect bonus and can only be fused, never dropped.", S["note"]), Spacer(1, 4)]
story += [CondPageBreak(60 * mm), heading("Item sets", 1)]
story.append(Spacer(1, 3))
story.append(table(["SET", "PIECES", "2 PIECES", "4 PIECES"],
                   [[Paragraph(e(s_["name"]), S["tdb"]), Paragraph(e(s_["pieces"]), S["td"]), Paragraph(e(s_["two"]), S["td"]),
                     Paragraph(e(s_["four"]), S["td"])] for s_ in ITEMS["sets"]], [26 * mm, 62 * mm, (CW - 88 * mm) / 2, (CW - 88 * mm) / 2]))
story += [Spacer(1, 6), CondPageBreak(60 * mm), heading("Consumables", 1), Paragraph("Sold in the Star Shop, always in stock. Prices in Star Dust.", S["note"])]
story.append(table(["ITEM", "EFFECT", "PRICE"],
                   [[Paragraph(e(x["name"]), S["tdb"]), Paragraph(e(x["effect"]), S["td"]), Paragraph(e(x["price"]), S["td"])]
                    for x in ITEMS["consumables"]], [48 * mm, CW - 48 * mm - 26 * mm, 26 * mm]))


# grade headings live inside band tables: tell the doc about them when the band is drawn
_orig_after = Doc.afterFlowable


def after(self, f):
    p = getattr(f, "_toc_para", None)
    if p is not None:
        key = "h%d" % id(p)
        self.canv.bookmarkPage(key)
        self.notify("TOCEntry", (1, p.getPlainText(), self.page, key))
        self.canv.addOutlineEntry(p.getPlainText(), key, level=1, closed=True)
        return
    _orig_after(self, f)


Doc.afterFlowable = after
doc.multiBuild(story)
print("wrote", OUT)
