"""Write the v0.5 UI mockups as HTML (game UI kit, 844 x 390 phone points) and screenshot them.

    python3 make_mockups.py          # writes ../4_UI_Mockups/html/*.html and runs shoot.js -> ../4_UI_Mockups/*.png

Numbers come from ../1_Data/update_v05.json and update_data.py, so the screens match the spec.
"""
import json, os, shutil, subprocess, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MODELS = os.path.dirname(ROOT)
OUT = os.path.join(ROOT, "4_UI_Mockups")
HTML = os.path.join(OUT, "html")
IMG = os.path.join(HTML, "img")
sys.path.insert(0, HERE)
import update_data as U  # noqa: E402

D = json.load(open(os.path.join(ROOT, "1_Data", "update_v05.json")))
SP = {s["name"]: s for s in D["species"]}
TIER = {t["name"]: t for t in D["tiers"]}
U.TIERS = [(t["name"], t["shown"], t["color"], t["color2"], t["one_in_from"], t["splice_E"],
            t["splice_seconds"], t["splice_fee_seconds_of_income"]) for t in D["tiers"]]

FONT_DIR = os.path.join(MODELS, "Mutant_Reveal", "tools", "fonts")
BODY_ICONS = os.path.join(MODELS, "Roster_Expansion_v0.4", "2_Icons", "Bodies")
ITEM_ICONS = [os.path.join(ROOT, "3_Luck_Items", "icons"), os.path.join(MODELS, "previews", "icons"),
              "/tmp/claude-0/s/617443534539/scratchpad/luck_out/previews/icons"]  # last one: draft icons, only if the final ones are missing
BG = os.path.join(MODELS, "World_Redesign", "1_Concept", "Concept_main_hub.png")
BG2 = os.path.join(MODELS, "World_Redesign", "1_Concept", "Concept_main_labs.png")

INK, CREAM = "#302858", "#FFF6DF"
BTN = {"green": ("#7ED957", "#4FA83A"), "blue": ("#4FA8FF", "#2F74C9"), "purple": ("#A27BFF", "#6E4FC9"),
       "gold": ("#FFD23F", "#E0A21B"), "pink": ("#FF7AC8", "#D94A9C"), "red": ("#FF6B6B", "#C94545"),
       "orange": ("#FF9A46", "#D46B20"), "teal": ("#46C2C6", "#2A8E9B"), "white": ("#FFFFFF", "#D9DCE8"),
       "cream": ("#FFF6DF", "#E8D9B5"), "disabled": ("#D9DCE8", "#A9AEC2")}


def copy_img(src, name, size=160):
    dst = os.path.join(IMG, name)
    if not os.path.exists(dst):
        im = Image.open(src).convert("RGB" if name.endswith(".jpg") else "RGBA")
        im.thumbnail((size, size))
        im.save(dst, quality=88) if name.endswith(".jpg") else im.save(dst)
    return "img/" + name


def body(n):
    return copy_img(os.path.join(BODY_ICONS, "Body_%s.png" % n), "Body_%s.png" % n)


def item(n):
    for d in ITEM_ICONS:
        p = os.path.join(d, n + ".png")
        if os.path.exists(p):
            return copy_img(p, n + ".png")
    raise FileNotFoundError(n)


# ---------------------------------------------------------------- icons (white line icons, 24 px grid)
SVG = {
    "bag": '<path d="M6 8h12l-1 12H7z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
    "quest": '<rect x="6" y="4" width="12" height="16" rx="2"/><path d="M9 9h6M9 13h6M9 17h3"/>',
    "gift": '<rect x="4" y="9" width="16" height="11" rx="1"/><path d="M4 13h16M12 9v11M12 9c-2-4-6-4-5-1s5 1 5 1c2-4 6-4 5-1s-5 1-5 1"/>',
    "store": '<path d="M5 9h14l-1 11H6z"/><path d="M8 9V7a4 4 0 0 1 8 0v2"/><path d="M10 14h4"/>',
    "rebirth": '<path d="M19 12a7 7 0 1 1-2-5"/><path d="M19 4v4h-4"/><path d="M12 9v3l2 2"/>',
    "home": '<path d="M4 11l8-7 8 7"/><path d="M6 10v10h12V10"/><path d="M10 20v-5h4v5"/>',
    "clover": '<circle cx="9" cy="9" r="3.2"/><circle cx="15" cy="9" r="3.2"/><circle cx="9" cy="15" r="3.2"/><circle cx="15" cy="15" r="3.2"/><path d="M14 16l5 5"/>',
    "dna": '<path d="M7 3c0 6 10 6 10 12s-10 6-10 6"/><path d="M17 3c0 6-10 6-10 12s10 6 10 6"/><path d="M8 7h8M8 17h8"/>',
    "close": '<path d="M6 6l12 12M18 6L6 18"/>',
    "star": '<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.5 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>',
    "lock": '<rect x="6" y="11" width="12" height="9" rx="2"/><path d="M9 11V8a3 3 0 0 1 6 0v3"/>',
    "check": '<path d="M5 12l4 4 10-10"/>',
    "flask": '<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3"/><path d="M7 15h10"/>',
    "swords": '<path d="M5 19L19 5M14 5h5v5M5 5l14 14M10 5H5v5"/>',
    "egg": '<path d="M12 3c4 0 7 6 7 11a7 7 0 0 1-14 0c0-5 3-11 7-11z"/>',
    "food": '<path d="M7 21V11M5 3v5a2 2 0 0 0 4 0V3M7 8v0M17 21V3c-2 1-4 4-4 8h4"/>',
    "hat": '<path d="M4 18h16M7 18V9a5 5 0 0 1 10 0v9"/><path d="M7 13h10"/>',
    "box": '<path d="M4 8l8-4 8 4v8l-8 4-8-4z"/><path d="M4 8l8 4 8-4M12 12v8"/>',
    "smash": '<path d="M12 2l2 6 6-2-4 5 5 3-6 1 1 6-4-4-4 4 1-6-6-1 5-3-4-5 6 2z"/>',
    "sound": '<path d="M5 9h4l5-4v14l-5-4H5z"/><path d="M17 9a4 4 0 0 1 0 6"/>',
    "music": '<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
    "invite": '<circle cx="10" cy="8" r="4"/><path d="M3 20a7 7 0 0 1 14 0M19 8v6M16 11h6"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "give": '<path d="M3 13h4l3 3h4a2 2 0 0 0 0-4h-3"/><path d="M7 13l5-4h5l4 4"/><path d="M15 4l2-2 2 2-2 2z"/>',
    "mix": '<path d="M6 4h12l-2 6H8z"/><path d="M8 10l-2 10h12l-2-10"/><path d="M10 14h4"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7v1"/>',
    "timer": '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2M9 2h6"/>',
    "totem": '<path d="M9 21h6M10 21V9h4v12"/><circle cx="12" cy="6" r="3"/>',
}


def icon(name, size=18, color="#fff", stroke=2.6):
    return ('<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="%s" stroke-width="%s" '
            'stroke-linecap="round" stroke-linejoin="round">%s</svg>' % (size, size, color, stroke, SVG[name]))


CSS = """
@font-face { font-family: Fredoka; src: url(fonts/Fredoka.ttf); font-weight: 300 700; }
@font-face { font-family: Nunito; src: url(fonts/Nunito.ttf); font-weight: 200 1000; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: 844px; height: 390px; overflow: hidden; }
body { font-family: Nunito, sans-serif; font-weight: 900; color: #302858; position: relative;
       background: #8fd3f0 center/cover; }
.title { font-family: Fredoka; font-weight: 600; }
.num { font-family: Fredoka; font-weight: 600; }
.dim { position: absolute; inset: 0; background: rgba(32, 24, 64, .45); }
.blur { position: absolute; inset: 0; background: inherit; filter: blur(3px) saturate(.9); }
/* HUD */
.pill { background: #302858; color: #fff; border: 2.5px solid #1d1838; border-radius: 999px;
        display: flex; align-items: center; gap: 6px; padding: 0 10px 0 4px; height: 34px;
        box-shadow: 0 2px 0 rgba(0,0,0,.25); }
.pill .big { font-family: Fredoka; font-weight: 600; font-size: 15px; line-height: 1; }
.pill .small { font-size: 9px; color: #9be66b; line-height: 1.1; }
.badge-ic { width: 26px; height: 26px; border-radius: 50%; display: grid; place-items: center; }
.chip { height: 20px; border-radius: 999px; border: 2px solid #1d1838; color: #fff; font-size: 10px;
        display: inline-flex; align-items: center; gap: 4px; padding: 0 8px; box-shadow: 0 2px 0 rgba(0,0,0,.25); }
.tile { width: 54px; height: 50px; border-radius: 12px; border: 2.5px solid #302858; color: #fff;
        display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 1px;
        font-size: 10px; position: relative; text-shadow: 0 1px 0 rgba(0,0,0,.25); }
.tile .lab { font-family: Fredoka; font-weight: 600; font-size: 10.5px; }
.dot { position: absolute; top: -7px; right: -7px; min-width: 18px; height: 18px; border-radius: 9px;
       background: #FF3B5C; border: 2px solid #fff; color: #fff; font-size: 10px; display: grid; place-items: center;
       font-family: Fredoka; padding: 0 3px; }
.newtag { position: absolute; top: -8px; left: -6px; background: #FFD23F; color: #302858; border: 2px solid #302858;
          border-radius: 6px; font-size: 8px; padding: 0 3px; font-family: Fredoka; }
/* windows */
.win { position: absolute; background: #FFF6DF; border: 3.5px solid #302858; border-radius: 20px;
       box-shadow: 0 6px 0 rgba(48,40,88,.35); overflow: visible; }
.win .head { height: 44px; border-radius: 16px 16px 0 0; display: flex; align-items: center; padding-left: 64px;
             gap: 8px; border-bottom: 3px solid #302858; position: relative; }
.win .head .t { font-family: Fredoka; font-weight: 600; font-size: 22px; color: #fff;
                text-shadow: 0 2px 0 rgba(48,40,88,.45); }
.win .corner { position: absolute; left: -12px; top: -14px; width: 66px; height: 66px; border-radius: 50%;
               background: #FFF6DF; border: 3.5px solid #302858; display: grid; place-items: center; }
.x { position: absolute; right: 8px; top: 6px; width: 32px; height: 30px; border-radius: 10px; background: #FF6B6B;
     border: 2.5px solid #302858; box-shadow: 0 3px 0 #C94545; display: grid; place-items: center; }
.btn { border: 2.5px solid #302858; border-radius: 12px; color: #fff; font-family: Fredoka; font-weight: 600;
       display: inline-flex; align-items: center; justify-content: center; gap: 5px; height: 30px; padding: 0 10px;
       font-size: 13px; text-shadow: 0 1px 0 rgba(0,0,0,.25); }
.tab { border: 2.5px solid #302858; border-radius: 12px 12px 0 0; height: 28px; padding: 0 9px; display: inline-flex;
       align-items: center; gap: 4px; font-family: Fredoka; font-weight: 600; font-size: 12.5px; background: #FAEDCE;
       color: #302858; border-bottom: none; }
.tab.on { background: #fff; height: 32px; }
.panel { background: #FAEDCE; border-radius: 14px; }
.card { width: 98px; height: 104px; border-radius: 12px; border: 3px solid; position: relative; background: #fff;
        overflow: hidden; display: flex; flex-direction: column; align-items: center; }
.card img { width: 54px; height: 54px; object-fit: contain; margin-top: 4px; }
.card .nm { font-family: Fredoka; font-weight: 600; font-size: 11px; line-height: 1.05; text-align: center; }
.card .odds { font-size: 9.5px; color: #706894; }
.card .rib { position: absolute; bottom: 0; left: 0; right: 0; height: 16px; color: #fff; font-family: Fredoka;
             font-size: 9.5px; display: grid; place-items: center; letter-spacing: .3px; }
.tag { position: absolute; top: 3px; left: 3px; background: #302858; color: #fff; font-size: 7.5px; border-radius: 5px;
       padding: 1px 4px; font-family: Fredoka; }
.row { display: flex; align-items: center; }
.sec { color: #706894; }
.note { position: absolute; background: #fff; border: 2px dashed #A27BFF; color: #302858; border-radius: 10px;
        font-size: 9.5px; padding: 4px 7px; font-weight: 800; line-height: 1.25; }
.note b { color: #6E4FC9; }
.bar { height: 12px; border-radius: 6px; background: #E8D9B5; border: 2px solid #302858; overflow: hidden; }
.bar > i { display: block; height: 100%; }
"""


def btn(text, color="green", ic=None, w=None, h=30, fs=13, extra=""):
    c, lip = BTN[color]
    tc = "#302858" if color in ("white", "cream", "gold", "disabled") else "#fff"
    shadow = "text-shadow:none;" if tc == "#302858" else ""
    st = "background:%s;box-shadow:0 3px 0 %s;color:%s;height:%dpx;font-size:%dpx;%s%s" % (
        c, lip, tc, h, fs, ("width:%dpx;" % w) if w else "", shadow)
    return '<div class="btn" style="%s%s">%s%s</div>' % (st, extra, icon(ic, 15, tc) if ic else "", text)


def tier_bg(t):
    """CSS background for a tier ribbon (gradients from Legendary up, as in the game)."""
    T = TIER[t]
    if t in ("Common", "Uncommon", "Rare", "Epic"):
        return T["color"]
    if t == "Glitched":
        return "linear-gradient(90deg,#000,#00F0FF 30%,#000 50%,#FF00D4 75%,#000)"
    if t == "Chromatic":
        return "linear-gradient(90deg,#78FFEB,#FFD54A,#FF7AC8,#A27BFF,#78FFEB)"
    return "linear-gradient(90deg,%s,%s)" % (T["color2"], T["color"])


def tier_text(t):
    return TIER[t]["shown"].upper()


def page(name, inner, bg=None, dim=False, blur=False):
    bgcss = ""
    if bg:
        bgcss = "background-image:url(%s);" % bg
    html = ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>%s</title><style>%s</style></head>"
            "<body style='%s'>%s%s%s</body></html>") % (
        name, CSS, bgcss, '<div class="blur"></div>' if blur else "", '<div class="dim"></div>' if dim else "", inner)
    open(os.path.join(HTML, name + ".html"), "w").write(html)


# ---------------------------------------------------------------- shared HUD pieces
def hud_top(luck="x12.5", potion=("x5", "9:41"), rarest="Prismstag"):
    s = SP[rarest]
    t = s["tier"]
    lvl = '''<div class="pill" style="padding-left:2px;width:148px">
      <div class="badge-ic" style="background:#FFD23F;border:2px solid #E0A21B;width:30px;height:30px;color:#302858">
        <div class="num" style="font-size:8px;line-height:.8;text-align:center">Lv<br><span style="font-size:14px">24</span></div></div>
      <div style="flex:1"><div class="bar" style="height:11px;border-color:#1d1838;background:#1d1838">
        <i style="width:62%;background:linear-gradient(90deg,#4FA8FF,#8fd0ff)"></i></div>
      <div style="font-size:8px;color:#c9c3ee;margin-top:1px">Max Lv 40 · Rebirth 1</div></div></div>'''
    bio = '''<div class="pill" style="width:124px"><div class="badge-ic" style="background:#7ED957">%s</div>
      <div><div class="big">1.24B</div><div class="small">+3.4M/s</div></div></div>''' % icon("dna", 16)
    sh = '''<div class="pill" style="width:100px"><div class="badge-ic" style="background:#A27BFF">%s</div>
      <div><div class="big">5,040</div><div class="small" style="color:#c9b6ff">Shards</div></div></div>''' % icon("star", 15)
    rar = '''<div class="pill" style="width:124px;padding-left:3px"><img src="%s" style="width:30px;height:30px;object-fit:contain">
      <div><div class="big" style="font-size:13px">1 in %s</div><div class="small" style="color:%s">Rarest: %s</div></div></div>''' % (
        body(rarest), U.short(s["one_in"]), TIER[t]["color"], rarest)
    chips = '''<div class="chip" style="background:#4FA83A">%s Biomass +65%%</div>
      <div class="chip" style="background:linear-gradient(90deg,#2FA352,#7ED957);font-size:11px">%s Luck %s</div>
      <div class="chip" style="background:#2F74C9">%s %s · %s</div>''' % (
        icon("arrow", 11), icon("clover", 12), luck, icon("flask", 11), potion[0], potion[1])
    return '''<div style="position:absolute;top:6px;left:132px;display:flex;gap:5px">%s%s%s%s</div>
      <div style="position:absolute;top:46px;left:236px;display:flex;gap:6px">%s</div>''' % (lvl, bio, sh, rar, chips)


def hud_left(highlight=None):
    tiles = [("Inventory", "bag", "#7ED957", None, True), ("Quests", "quest", "#FFC83A", "3", False),
             ("Gifts", "gift", "#FF7AC8", None, False), ("Store", "store", "#4FA8FF", None, False),
             ("Rebirth", "rebirth", "#A27BFF", "!", False), ("My Lab", "home", "#46C2C6", None, False)]
    out = []
    for i, (lab, ic, col, dot, new) in enumerate(tiles):
        x, y = 8 + (i % 2) * 60, 62 + (i // 2) * 56
        ring = "box-shadow:0 0 0 3px #fff,0 0 0 6px #FFD23F;" if highlight == lab else ""
        out.append('<div class="tile" style="left:%dpx;top:%dpx;position:absolute;background:%s;%s">%s'
                   '<div class="lab">%s</div>%s%s</div>' % (
                       x, y, col, ring, icon(ic, 20), lab if lab != "Gifts" else "4:47",
                       '<div class="dot">%s</div>' % dot if dot else "", '<div class="newtag">NEW</div>' if new else ""))
    return "".join(out)


def hud_bottom():
    return '''
    <div style="position:absolute;left:8px;bottom:44px;height:26px;border-radius:13px;background:#7ED957;border:2.5px solid #302858;
      display:flex;align-items:center;gap:6px;padding:0 10px;color:#fff;font-size:11px;box-shadow:0 3px 0 #4FA83A">%s
      You have 3 Luck Potions. Drink one, then splice!</div>
    <div style="position:absolute;left:8px;bottom:8px;display:flex;gap:6px">
      <div class="tile" style="width:32px;height:30px;background:#302858;border-radius:15px">%s</div>
      <div class="tile" style="width:32px;height:30px;background:#302858;border-radius:15px">%s</div>
      %s</div>
    <div style="position:absolute;left:330px;bottom:6px;display:flex;gap:6px;background:#302858;border-radius:14px;padding:4px;border:2.5px solid #1d1838">
      <div style="background:#FFF6DF;border-radius:10px;width:74px;height:36px;display:grid;place-items:center;font-family:Fredoka;font-size:13px">
        <div style="line-height:1">2:06<div class="bar" style="width:56px;height:7px;border-width:1.5px;margin-top:2px"><i style="width:40%%;background:#A27BFF"></i></div></div></div>
      <div style="background:#FFD23F;border-radius:10px;width:74px;height:36px;display:grid;place-items:center;font-family:Fredoka;font-size:14px;border:2px solid #E0A21B">CLAIM!</div>
      %s</div>
    <div style="position:absolute;right:16px;bottom:14px;width:66px;height:66px;border-radius:50%%;background:#FF6B6B;border:3px solid #302858;
      box-shadow:0 4px 0 #C94545;display:grid;place-items:center;color:#fff;font-family:Fredoka;font-size:11px;text-align:center">%s<br>SMASH</div>
    <div style="position:absolute;right:20px;bottom:92px;width:46px;height:46px;border-radius:50%%;background:#4FA8FF;border:3px solid #302858;
      box-shadow:0 3px 0 #2F74C9;display:grid;place-items:center;color:#fff;font-family:Fredoka;font-size:9px;text-align:center">AUTO</div>
    <div style="position:absolute;right:8px;top:6px;width:170px;background:#FFF6DF;border:2.5px solid #302858;border-radius:12px;overflow:hidden">
      <div style="background:#A27BFF;color:#fff;font-family:Fredoka;font-size:11px;padding:2px 8px">BOARD QUEST · 2 of 3</div>
      <div style="padding:4px 8px;font-size:11px">Calm 20 monsters in the Jungle
      <div class="bar" style="height:9px;margin-top:3px"><i style="width:55%%;background:#7ED957"></i></div></div></div>
    ''' % (icon("flask", 14), icon("music", 15), icon("sound", 15),
           btn("Invite", "blue", "invite", h=30, fs=12), btn("Splice!", "purple", "dna", h=36, fs=14),
           icon("smash", 22))


# ---------------------------------------------------------------- screens
def s01_hud():
    inner = hud_top() + hud_left("Inventory") + hud_bottom()
    inner += '''<div class="note" style="left:132px;top:96px;width:150px"><b>Inventory</b> replaces the old Mutants tile:
      one bag for mutants, food, potions, eggs, items and hats.</div>
      <div class="note" style="left:410px;top:74px;width:200px"><b>Luck chip</b>: your total luck. Tap it to see where it
      comes from. Next to it: the potion that is working, with its time left.</div>
      <div class="note" style="left:636px;top:106px;width:150px;"><b>Rarest</b> replaces Best Rank: your rarest mutant as "1 in X".</div>'''
    page("01_HUD", inner, bg=copy_img(BG, "bg_hub.jpg", 1688))


def card(n, tag=None, sel=False, extra=""):
    s = SP[n]
    t = s["tier"]
    col = TIER[t]["color"] if t != "Glitched" else "#00F0FF"
    ring = "box-shadow:0 0 0 3px #fff,0 0 0 6px #7ED957;" if sel else ""
    return '''<div class="card" style="border-color:%s;%s">%s<img src="%s"><div class="nm">%s</div>
      <div class="odds">1 in %s · %s/s</div><div class="rib" style="background:%s;color:%s">%s</div>%s</div>''' % (
        col, ring, '<div class="tag">%s</div>' % tag if tag else "", body(n), n, U.short(s["one_in"]),
        U.short(s["income"]), tier_bg(t), "#302858" if t == "Chromatic" else "#fff", tier_text(t), extra)


def window(title, color, ic, x, y, w, h, body_html, tabs=None):
    tabs_html = ""
    if tabs:
        tabs_html = '<div style="position:absolute;top:50px;left:14px;display:flex;gap:4px">%s</div>' % "".join(
            '<div class="tab %s">%s%s%s</div>' % ("on" if on else "", icon(ti, 13, "#302858"), lab,
                                                ('<span style="background:#FF3B5C;color:#fff;border-radius:8px;padding:0 5px;font-size:10px">%s</span>' % cnt) if cnt else "")
            for lab, ti, on, cnt in tabs)
    return '''<div class="win" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx">
      <div class="head" style="background:%s"><div class="t">%s</div></div>
      <div class="corner">%s</div><div class="x">%s</div>%s%s</div>''' % (
        x, y, w, h, color, title, icon(ic, 34, color, 3), icon("close", 16), tabs_html, body_html)


INV_TABS = [("Mutants", "dna", False, None), ("Food", "food", False, None), ("Potions", "flask", False, "3"),
            ("Eggs", "egg", False, None), ("Items", "box", False, None), ("Hats", "hat", False, None)]


def tabs_with(on):
    return [(a, b, a == on, d) for a, b, c, d in INV_TABS]


def s02_inventory_mutants():
    names = ["Prismstag", "Phoenix", "Unicorn", "Kitsune", "Griffin", "Minotaur", "Kraken", "Yeti"]
    tags = ["PET", "GARDEN", "GARDEN", "PET", "GARDEN", "GARDEN", "STORAGE", "STORAGE"]
    grid = "".join(card(n, tg, sel=(i == 0)) for i, (n, tg) in enumerate(zip(names, tags)))
    s = SP["Prismstag"]
    filters = "".join('<div class="btn" style="background:%s;box-shadow:0 2px 0 %s;color:%s;height:22px;font-size:11px;text-shadow:none">%s</div>' % (
        (("#7ED957", "#4FA83A", "#fff") if i == 0 else ("#fff", "#E8D9B5", "#302858")) + (lab,))
        for i, lab in enumerate(["All 38", "Garden 30", "Storage 6", "Pets 2"]))
    detail = '''
      <div style="position:absolute;left:470px;top:84px;width:262px;height:226px" class="panel">
        <div style="height:92px;display:grid;place-items:center;background:radial-gradient(circle,#ffffffcc,#ffffff00 70%%)">
          <img src="%s" style="width:92px;height:92px;object-fit:contain"></div>
        <div style="padding:0 12px">
          <div class="row" style="justify-content:space-between"><div class="title" style="font-size:20px">Prismstag</div>
            <div style="background:%s;color:#302858;border:2px solid #302858;border-radius:8px;font-family:Fredoka;font-size:11px;padding:1px 6px">CHROMATIC</div></div>
          <div class="num" style="font-size:24px;line-height:1.05">1 in %s</div>
          <div class="row" style="gap:10px;font-size:12px;margin-top:2px">
            <span style="color:#3A8F22">+%s Biomass/s</span><span style="color:#C94545">%s %s damage</span></div>
          <div class="row" style="gap:4px;margin-top:5px;flex-wrap:wrap">
            <span class="chip" style="background:#FFC832;color:#302858">Gold</span>
            <span class="chip" style="background:#706894">Huge</span>
            <span class="chip" style="background:#5CC23A">Horns</span>
            <span class="chip" style="background:#4FA8FF">Frozen</span>
            <span class="chip" style="background:#FF823C">Fire</span></div>
        </div></div>
      <div style="position:absolute;left:470px;top:316px;display:flex;gap:6px">%s%s%s</div>''' % (
        body("Prismstag"), tier_bg("Chromatic"), U.short(s["one_in"]), U.short(s["income"] * 1.5 * 1.25),
        icon("swords", 12, "#C94545"), U.short(s["damage"] * 1.25),
        btn("Equip", "pink", "star", h=30, fs=12), btn("Splice", "purple", "dna", h=30, fs=12),
        btn("More", "white", None, h=30, fs=12))
    bodyh = '''<div style="position:absolute;top:80px;left:12px;width:450px;height:262px;background:#fff;border:2.5px solid #302858;border-radius:0 14px 14px 14px;padding:8px">
      <div class="row" style="gap:5px;margin-bottom:7px">%s<div style="flex:1"></div>
      <div class="btn" style="background:#FAEDCE;color:#302858;height:22px;font-size:11px;text-shadow:none">Sort: Rarest</div></div>
      <div style="display:grid;grid-template-columns:repeat(4,98px);gap:8px 12px">%s</div></div>%s''' % (filters, grid, detail)
    inner = window("Inventory", "#7ED957", "bag", 50, 12, 744, 366, bodyh, tabs_with("Mutants"))
    page("02_Inventory_Mutants", inner, bg=copy_img(BG, "bg_hub.jpg", 1688), dim=True, blur=True)


def s03_inventory_potions():
    pots = [("Item_LuckPotion_x2", "Luck Potion x2", 4, "10 min"), ("Item_LuckPotion_x5", "Luck Potion x5", 3, "10 min"),
            ("Item_LuckPotion_x10", "Luck Potion x10", 1, "10 min"), ("Item_LuckPotion_x25", "Luck Potion x25", 0, "5 min"),
            ("Item_LuckPotion_x100", "Luck Potion x100", 0, "3 min"), ("Lucky_LuckTotem", "Luck Totem", 1, "15 min"),
            ("Item_CloverLeaf", "Clover Leaf", 23, "craft"), ("Item_CloverCharm_Silver", "Silver Clover", 1, "worn")]
    cells = []
    for i, (ic, nm, cnt, dur) in enumerate(pots):
        sel = "box-shadow:0 0 0 3px #fff,0 0 0 6px #A27BFF;" if i == 2 else ""
        grey = "filter:grayscale(1);opacity:.45;" if cnt == 0 else ""
        cells.append('''<div class="card" style="border-color:#302858;height:98px;%s"><img src="%s" style="width:50px;height:50px;%s">
          <div class="nm">%s</div><div class="odds">%s</div>
          <div style="position:absolute;top:3px;right:4px;background:#302858;color:#fff;border-radius:8px;padding:0 6px;font-family:Fredoka;font-size:11px">x%d</div></div>''' % (
            sel, item(ic), grey, nm, dur if cnt else "get from bosses", cnt))
    active = '''<div style="position:absolute;top:80px;left:12px;width:450px;height:262px;background:#fff;border:2.5px solid #302858;border-radius:0 14px 14px 14px;padding:8px">
      <div class="row" style="gap:8px;background:#E9F9E0;border:2px solid #4FA83A;border-radius:10px;padding:1px 8px;margin-bottom:7px;font-size:11.5px">
        <img src="%s" style="width:22px;height:22px">Working now: <b>Luck Potion x5</b><div style="flex:1"></div>
        <span class="num" style="font-size:15px">9:41</span></div>
      <div style="display:grid;grid-template-columns:repeat(4,98px);gap:8px 12px">%s</div></div>''' % (
        item("Item_LuckPotion_x5"), "".join(cells))
    detail = '''<div style="position:absolute;left:470px;top:84px;width:262px;height:226px;padding:10px" class="panel">
      <div class="row" style="gap:8px"><img src="%s" style="width:72px;height:72px">
        <div><div class="title" style="font-size:19px">Luck Potion x10</div>
        <div style="font-size:12px" class="sec">You have 1</div></div></div>
      <div style="font-size:12.5px;line-height:1.35;margin-top:6px">Your luck <b>x10</b> for <b>10 minutes</b>.<br>
        Rarer mutants from splices, stands, eggs and the wheel.</div>
      <div style="font-size:11px;line-height:1.3;margin-top:6px;background:#fff;border-radius:10px;padding:6px 8px">
        Only your best potion works. The others wait and start when it ends.<br>
        <span class="sec">Right now: x5 has 9:41 left. Drink x10 and the x5 waits.</span></div></div>
      <div style="position:absolute;left:470px;top:316px;display:flex;gap:6px">%s%s%s</div>''' % (
        item("Item_LuckPotion_x10"), btn("Drink", "green", "flask", h=30, fs=12),
        btn("Give", "pink", "give", h=30, fs=12), btn("Mix", "purple", "mix", h=30, fs=12))
    inner = window("Inventory", "#7ED957", "bag", 50, 12, 744, 366, active + detail, tabs_with("Potions"))
    page("03_Inventory_Potions", inner, bg=copy_img(BG, "bg_hub.jpg", 1688), dim=True, blur=True)


def s04_luck_breakdown():
    rows = [("flask", "#2F74C9", "Potion", "Luck Potion x5 · 9:41 left", "x5"),
            ("totem", "#E0A21B", "Totem", "Golden Totem from Mira · 12:10", "x3"),
            ("clover", "#4FA83A", "Charm", "Silver Clover (worn)", "x1.25"),
            ("star", "#6E4FC9", "Event", "Lucky Moon (night) · 3:05", "x2"),
            ("rebirth", "#A27BFF", "Always", "Rebirths +5%  ·  Fortune +5%  ·  Dex +11%", "x1.21")]
    tot = 5 * 3 * 1.25 * 2 * 1.21
    rr = "".join('''<div class="row" style="gap:8px;background:#fff;border-radius:10px;padding:2px 8px;margin-bottom:4px;border:2px solid #E8D9B5">
        <div class="badge-ic" style="background:%s;width:24px;height:24px">%s</div>
        <div style="flex:1;line-height:1.1"><div class="title" style="font-size:13px">%s</div><div class="sec" style="font-size:10.5px">%s</div></div>
        <div class="num" style="font-size:16px">%s</div></div>''' % (c, icon(i, 15), a, b, v) for i, c, a, b, v in rows)
    body_html = '''<div style="position:absolute;top:52px;left:14px;right:14px">
      <div class="row" style="justify-content:center;gap:8px;margin-bottom:4px">
        <div class="num" style="font-size:26px;color:#3A8F22">x%s</div>
        <div style="font-size:11px;line-height:1.2" class="sec">all of these<br>multiply together</div></div>%s
      <div style="font-size:10px;text-align:center;line-height:1.2" class="sec">Luck makes rare results more likely in splices, stands,
      eggs and the wheel. Every chance you see in the game already counts your luck.</div></div>''' % (
        U.short(tot, 3), rr)
    inner = hud_top(luck="x" + U.short(tot, 3)) + hud_left() + window("Your Luck", "#4FA83A", "clover", 230, 70, 384, 314, body_html)
    inner += '<div style="position:absolute;left:418px;top:62px;width:0;height:0;border:8px solid transparent;border-bottom-color:#302858"></div>'
    page("04_Luck_Breakdown", inner, bg=copy_img(BG, "bg_hub.jpg", 1688), dim=True)


def s05_give():
    players = [("Mira", "Lv 31 · Rebirth 2", True), ("Theo_77", "Lv 12", False), ("PixelPanda", "Lv 44 · Rebirth 3", False),
               ("Zoe", "Lv 8", False)]
    pl = "".join('''<div class="row" style="gap:8px;background:%s;border:2.5px solid %s;border-radius:10px;padding:4px 8px;margin-bottom:5px">
       <div style="width:28px;height:28px;border-radius:50%%;background:#FFD3B4;border:2px solid #302858"></div>
       <div style="flex:1;line-height:1.1"><div class="title" style="font-size:13px">%s</div><div class="sec" style="font-size:10px">%s</div></div>
       %s</div>''' % ("#fff" if not on else "#FFF0FA", "#E8D9B5" if not on else "#FF7AC8", n, sub,
                      icon("check", 18, "#D94A9C", 3.5) if on else "") for n, sub, on in players)
    body_html = '''<div style="position:absolute;top:54px;left:14px;width:180px;text-align:center">
        <img src="%s" style="width:110px;height:110px"><div class="title" style="font-size:16px">Luck Potion x5</div>
        <div class="sec" style="font-size:11px">You have 3</div>
        <div class="row" style="justify-content:center;gap:8px;margin-top:8px">
          <div class="btn" style="background:#fff;color:#302858;text-shadow:none;height:28px;width:28px;padding:0">-</div>
          <div class="num" style="font-size:20px">1</div>
          <div class="btn" style="background:#fff;color:#302858;text-shadow:none;height:28px;width:28px;padding:0">+</div></div></div>
      <div style="position:absolute;top:54px;left:206px;right:14px">
        <div style="font-size:12px;margin-bottom:5px">Give to a player in this server:</div>%s</div>
      <div style="position:absolute;bottom:14px;left:206px;right:14px;display:flex;gap:6px">%s<div style="flex:1"></div>%s</div>''' % (
        item("Item_LuckPotion_x5"), pl, btn("Cancel", "white", None, h=32), btn("Give to Mira", "pink", "give", h=32, fs=14))
    inner = window("Give Luck", "#FF7AC8", "give", 206, 30, 430, 340, body_html)
    inner += '''<div style="position:absolute;left:250px;top:6px;background:#FFF6DF;border:2.5px solid #302858;border-radius:12px;padding:3px 10px;font-size:11.5px;display:flex;gap:6px;align-items:center">
       %s <b>PixelPanda</b> placed a Luck Totem: everyone here gets <b style="color:#3A8F22">Luck x2</b> for 15:00</div>''' % icon("totem", 14, "#3A8F22")
    page("05_Give_Luck", inner, bg=copy_img(BG2, "bg_labs.jpg", 1688), dim=True, blur=True)


def s06_rebirth():
    r = D["rebirths"][2]   # going from Rebirth 2 to 3
    prev = D["rebirths"][1]
    nxt = D["rebirths"][3]
    left = '''<div style="position:absolute;top:56px;left:16px;width:300px">
      <div class="title" style="font-size:15px;margin-bottom:4px">To rebirth you need</div>
      <div class="row" style="gap:8px;background:#fff;border-radius:10px;padding:5px 8px;margin-bottom:5px;border:2px solid #7ED957">
        %s<div style="flex:1">Level %d<span class="sec"> (your max)</span></div><span class="num">%d / %d</span></div>
      <div style="background:#fff;border-radius:10px;padding:5px 8px;border:2px solid #E8D9B5">
        <div class="row" style="gap:8px">%s<div style="flex:1">Pay Biomass</div><span class="num">%s / %s</span></div>
        <div class="bar" style="margin-top:4px"><i style="width:72%%;background:#7ED957"></i></div></div>
      <div class="title" style="font-size:15px;margin:9px 0 4px">You keep</div>
      <div style="font-size:11.5px;line-height:1.35" class="sec">All mutants · items and potions · Dex · garden slots ·
      zones you paid for · DNA Shards</div>
      <div class="title" style="font-size:15px;margin:7px 0 4px">You start again</div>
      <div style="font-size:11.5px;line-height:1.35" class="sec">Level 1 · Biomass 0 · stat points</div></div>''' % (
        icon("check", 16, "#3A8F22", 3.5), r["need_level"], r["need_level"], r["need_level"], icon("dna", 16, "#3A8F22"),
        U.short(r["cost"] * 0.72), U.short(r["cost"]))
    gets = [("Max level", "%d" % prev["new_max_level"], "%d" % r["new_max_level"]),
            ("Biomass", "x%s" % prev["income_mult_after"], "x%s" % r["income_mult_after"]),
            ("Luck", "+%d%%" % prev["luck_bonus_pct_after"], "+%d%%" % r["luck_bonus_pct_after"])]
    gg = "".join('''<div class="row" style="gap:8px;background:#fff;border-radius:10px;padding:5px 9px;margin-bottom:5px">
        <div style="flex:1" class="title">%s</div><span class="sec num" style="font-size:14px">%s</span>%s
        <span class="num" style="font-size:17px;color:#6E4FC9">%s</span></div>''' % (a, b, icon("arrow", 14, "#A27BFF"), c)
                 for a, b, c in gets)
    right = '''<div style="position:absolute;top:56px;left:330px;width:300px">
      <div class="title" style="font-size:15px;margin-bottom:4px">You get</div>%s
      <div style="background:#F1EAFF;border:2px dashed #A27BFF;border-radius:10px;padding:4px 9px;font-size:10.5px;line-height:1.25">
        <b>Unlock:</b> %s</div>
      <div style="font-size:10.5px;margin-top:6px;line-height:1.3" class="sec">Rebirth %d will cost %s Biomass and needs level %d.
      Each rebirth costs more than the last (this one x%s).</div></div>
      <div style="position:absolute;bottom:14px;left:16px;right:16px;display:flex;gap:8px">%s<div style="flex:1"></div>%s</div>''' % (
        gg, r["perk"], nxt["rebirth"], U.short(nxt["cost"]), nxt["need_level"], U.short(r["cost_vs_last"]),
        btn("Not yet", "white", None, h=34), btn("Rebirth for %s" % U.short(r["cost"]), "disabled", "rebirth", h=34, fs=14))
    inner = window("Rebirth %d" % r["rebirth"], "#A27BFF", "rebirth", 92, 18, 660, 356, left + right)
    page("06_Rebirth", inner, bg=copy_img(BG, "bg_hub.jpg", 1688), dim=True, blur=True)


def s07_splice_odds():
    luck = 5.0
    odds, src = U.splice_odds("Wolf", luck=luck, partner_bonus=D["splice"]["same_species_bonus"])
    rows = [(n, p) for n, p in odds if p > 0]
    stay = dict(rows)["Wolf"]
    ups = [r for r in rows if r[0] != "Wolf"]
    ups.sort(key=lambda r: SP[r[0]]["one_in"])
    show = ups[:4] + ([ups[-1]] if len(ups) > 4 else [])

    def odds_txt(p):
        return "1 in %s" % U.short(round(1 / p, 0 if 1 / p >= 10 else 1)) if p < 0.5 else "%d%%" % round(p * 100)

    lines = []
    for n, p in show:
        t = SP[n]["tier"]
        lines.append('''<div class="row" style="gap:7px;background:#fff;border-radius:10px;padding:3px 8px;margin-bottom:4px;border:2px solid %s">
          <img src="%s" style="width:28px;height:28px"><div style="flex:1;line-height:1.05"><div class="title" style="font-size:12.5px">%s</div>
          <div style="font-size:9.5px;color:%s">%s · 1 in %s</div></div><div class="num" style="font-size:14px">%s</div></div>''' % (
            TIER[t]["color"], body(n), n, TIER[t]["color2"] if t != "Common" else "#6E7488", TIER[t]["shown"],
            U.short(SP[n]["one_in"]), odds_txt(p)))
    up = 1 - stay
    left = '''<div style="position:absolute;top:58px;left:16px;width:250px;text-align:center">
      <div class="row" style="justify-content:center;gap:6px">
        <div class="card" style="border-color:#A27BFF;width:84px;height:104px"><img src="%s"><div class="nm">Wolf</div><div class="odds">1 in 1.6K</div>
          <div class="rib" style="background:#A27BFF">EPIC</div></div>
        <div class="num" style="font-size:22px">+</div>
        <div class="card" style="border-color:#A27BFF;width:84px;height:104px"><img src="%s"><div class="nm">Wolf</div><div class="odds">1 in 1.6K</div>
          <div class="rib" style="background:#A27BFF">EPIC</div></div></div>
      <div style="background:#E9F9E0;border:2px solid #4FA83A;border-radius:10px;padding:5px;margin-top:8px;font-size:11.5px;line-height:1.3">
        Same species: <b>splice luck x1.5</b><br>Your luck: <b>x%s</b> (Luck Potion x5)</div>
      <div style="margin-top:7px;font-size:11.5px;line-height:1.3">The child keeps the <b>Wolf</b> body.<br>Chance it becomes a rarer species:</div>
      <div class="num" style="font-size:28px;color:#6E4FC9">%d%%</div>
      <div class="sec" style="font-size:10px">Takes %s · costs %s Biomass</div>
      <div class="sec" style="font-size:9.5px;line-height:1.2;margin-top:5px">Luck counts when you press Splice. Rarer species are
      checked first. A splice can climb up to 2 tiers.</div></div>''' % (
        body("Wolf"), body("Wolf"), U.short(luck), round(up * 100), "1 min",
        U.short(next(r for r in D["splice"]["per_species"] if r["species"] == "Wolf")["fee"]))
    right = '''<div style="position:absolute;top:56px;left:280px;width:300px">
      <div class="title" style="font-size:14px;margin-bottom:4px">If it changes, it can become</div>%s</div>
      <div style="position:absolute;bottom:12px;right:14px;display:flex;gap:6px">%s%s</div>''' % (
        "".join(lines), btn("Back", "white", None, h=32), btn("Splice!", "purple", "dna", h=32, fs=15))
    inner = window("Splice Odds", "#A27BFF", "dna", 120, 12, 604, 368, left + right)
    page("07_Splice_Odds", inner, bg=copy_img(BG2, "bg_labs.jpg", 1688), dim=True, blur=True)


def s08_stand():
    st = next(s for s in D["stands"] if s["name"] == "Glacier")
    luck = 12.5
    pool = st["pool"]
    o1 = U.roll_odds([(p, U.SPECIES_X[p]) for p in pool[1:]], st["stand_luck"], pool[0])
    oL = dict(U.roll_odds([(p, U.SPECIES_X[p]) for p in pool[1:]], st["stand_luck"] * luck, pool[0]))

    def pc(p):
        if p < 0.001:
            return "<0.1%"
        return ("%.1f%%" % (p * 100)) if p < 0.1 else ("%d%%" % round(p * 100))

    rows = "".join('''<div class="row" style="gap:8px;background:#fff;border-radius:10px;padding:3px 8px;margin-bottom:4px;border:2px solid %s">
        <img src="%s" style="width:30px;height:30px"><div style="flex:1;line-height:1.05"><div class="title" style="font-size:12.5px">%s</div>
        <div style="font-size:9.5px" class="sec">%s · 1 in %s</div></div>
        <div class="num sec" style="width:52px;text-align:right;font-size:13px">%s</div>
        <div class="num" style="width:56px;text-align:right;font-size:15px;color:#3A8F22">%s</div></div>''' % (
        TIER[SP[n]["tier"]]["color"], body(n), n, TIER[SP[n]["tier"]]["shown"], U.short(SP[n]["one_in"]), pc(p), pc(oL[n]))
        for n, p in o1)
    body_html = '''<div style="position:absolute;top:54px;left:16px;right:16px">
      <div class="row" style="font-size:10.5px;margin-bottom:3px"><div style="flex:1" class="sec">Rarest first. Chances already count your luck.</div>
        <div class="sec" style="width:52px;text-align:right">luck x1</div>
        <div style="width:56px;text-align:right;color:#3A8F22">your x%s</div></div>%s</div>
      <div style="position:absolute;bottom:12px;left:16px;right:16px;display:flex;gap:6px;align-items:center">
        <div class="num" style="font-size:16px">%s %s</div><div style="flex:1"></div>%s%s%s</div>''' % (
        U.short(luck), rows, icon("dna", 16, "#3A8F22"), U.short(st["price"]),
        btn("Hatch x1", "green", "egg", h=32), btn("x3", "blue", None, h=32), btn("Auto", "purple", None, h=32))
    inner = window("Glacier Stand", "#46C2C6", "egg", 222, 14, 400, 364, body_html)
    page("08_Stand_Odds", inner, bg=copy_img(BG, "bg_hub.jpg", 1688), dim=True, blur=True)


def s09_navigation():
    groups = [("Inventory", "#7ED957", "bag", ["Mutants (garden, storage, pets)", "Food", "Potions & totems", "Eggs",
                                                "Items (Catalyst, Serum, Essences, Age Potions)", "Hats"]),
              ("Quests", "#FFC83A", "quest", ["Board quest", "Daily quests", "Achievements", "Next goals"]),
              ("Gifts", "#FF7AC8", "gift", ["Free gifts", "Daily reward", "Codes"]),
              ("Store", "#4FA8FF", "store", ["Passes", "Biomass & Shards", "Boosts", "Starter offers"]),
              ("Rebirth", "#A27BFF", "rebirth", ["Rebirth window", "Rebirth perks list"]),
              ("My Lab", "#46C2C6", "home", ["Walk home", "Lab upgrades (at the lab)", "Dex (at the lab)"])]
    cols = []
    for g, c, ic, items in groups:
        cols.append('''<div style="width:128px"><div class="tile" style="width:128px;height:40px;flex-direction:row;gap:6px;background:%s">%s
          <div class="lab" style="font-size:13px">%s</div></div>
          <div style="margin-top:6px;display:flex;flex-direction:column;gap:4px">%s</div></div>''' % (
            c, icon(ic, 18), g, "".join('<div style="background:#fff;border:2px solid %s;border-radius:8px;padding:3px 6px;font-size:10.5px;line-height:1.15">%s</div>' % (c, it) for it in items)))
    world = ["Splicers, Egg Nest, feeding boxes: at your lab", "Shop, Food Market, Dealer, Recycler, Potion Mixer: Market Hall",
             "Wheel, Codes, Gift & Trade: Lucky Pavilion", "Stands: next to each zone",
             "Arena Shop: Arena · Fishing: the dock"]
    body_html = '''<div style="position:absolute;top:8px;left:12px;right:12px">
      <div class="title" style="font-size:18px">Where everything lives</div>
      <div class="sec" style="font-size:11px;margin-bottom:8px">6 HUD tiles. Each opens one window with tabs. Everything else is in the world.</div>
      <div style="display:flex;gap:8px">%s</div>
      <div style="margin-top:10px;background:#FAEDCE;border-radius:10px;padding:6px 10px;font-size:10.5px;line-height:1.35">
      <b>In the world (walk up, press E):</b> %s</div></div>''' % ("".join(cols), " · ".join(world))
    inner = '<div style="position:absolute;inset:0;background:#FFF6DF"></div>' + body_html
    page("09_Navigation_Map", inner)


def main():
    shutil.rmtree(IMG, ignore_errors=True)
    os.makedirs(IMG, exist_ok=True)
    os.makedirs(os.path.join(HTML, "fonts"), exist_ok=True)
    for f in ("Fredoka.ttf", "Nunito.ttf", "OFL_Fredoka.txt", "OFL_Nunito.txt"):
        shutil.copy(os.path.join(FONT_DIR, f), os.path.join(HTML, "fonts", f))
    for fn in (s01_hud, s02_inventory_mutants, s03_inventory_potions, s04_luck_breakdown, s05_give, s06_rebirth,
               s07_splice_odds, s08_stand, s09_navigation):
        fn()
    subprocess.check_call(["node", os.path.join(HERE, "shoot.js"), HTML, OUT])


if __name__ == "__main__":
    main()
