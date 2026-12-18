"""Write the v0.6 UI mockups and icons as HTML (same UI kit as v0.5, 844 x 390 phone points) and screenshot them.

    python3 tools/make_mockups_v06.py     # writes 4_UI/html/*.html, 4_UI/*.png and 4_UI/icons/*.png

Reuses the v0.5 mockup kit (Big_Update_v0.5/tools/make_mockups.py: CSS, icons, buttons, windows, cards).
Numbers come from 1_Config/update_v06.json, so the screens match the config.
"""
import json, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                       # Update_v0.6
MODELS = os.path.dirname(ROOT)
V05T = os.path.join(MODELS, "Big_Update_v0.5", "tools")
sys.path.insert(0, V05T)
import make_mockups as M                            # noqa: E402  (v0.5 kit)
U = M.U

OUT = os.path.join(ROOT, "4_UI")
HTML = os.path.join(OUT, "html")
ICON_OUT = os.path.join(OUT, "icons")
M.OUT, M.HTML, M.IMG = OUT, HTML, os.path.join(HTML, "img")
D6 = json.load(open(os.path.join(ROOT, "1_Config", "update_v06.json")))
SP, TIER = M.SP, M.TIER
icon, btn, body, item, window, page, copy_img = M.icon, M.btn, M.body, M.item, M.window, M.page, M.copy_img

M.SVG.update({
    "up": '<path d="M12 20V5M5 11l7-7 7 7"/>',
    "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
    "portal": '<ellipse cx="12" cy="12" rx="6" ry="9"/><ellipse cx="12" cy="12" rx="2.5" ry="5"/>',
    "skip": '<path d="M4 6l7 6-7 6zM12 6l7 6-7 6z"/><path d="M20 5v14"/>',
    "door": '<rect x="6" y="3" width="12" height="18" rx="1.5"/><circle cx="15" cy="12" r="1"/>',
    "snow": '<path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7"/><path d="M9 4l3 2 3-2M9 20l3-2 3 2"/>',
    "wave": '<path d="M2 9c3 0 3-3 5-3s3 3 5 3 3-3 5-3 3 3 5 3M2 16c3 0 3-3 5-3s3 3 5 3 3-3 5-3 3 3 5 3"/>',
    "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    "eye": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
})

BG_HUB = os.path.join(MODELS, "World_Redesign", "1_Concept", "Concept_main_hub.png")
BG_WILDS = os.path.join(MODELS, "World_Redesign", "1_Concept", "Concept_wilds_overview.png")
BG_CRATER = os.path.join(MODELS, "World_Redesign", "1_Concept", "Concept_wilds_crater.png")
BG_UPG = os.path.join(ROOT, "3_Upgrader_and_Props", "concept", "Concept_Upgrader_Close.png")
ISL = os.path.join(ROOT, "2_Islands")


def first(*paths):
    for p in paths:
        if p and os.path.exists(p):
            return p
    raise FileNotFoundError(paths)


def bg(path, name):
    return copy_img(path, name, 1688)


STAR_Y, STAR_N = "#FFD23F", "#D9D3EE"


def stars(n, of=10, preview=0, size=15):
    """Star row: n gold, then `preview` glowing outline stars, then grey."""
    out = []
    for i in range(of):
        if i < n:
            out.append(icon("star", size, "#E0A21B", 2).replace('fill="none"', 'fill="%s"' % STAR_Y))
        elif i < n + preview:
            out.append('<span style="filter:drop-shadow(0 0 3px #7ED957)">%s</span>' %
                       icon("star", size, "#3A8F22", 2.4).replace('fill="none"', 'fill="#D8F7C6"'))
        else:
            out.append(icon("star", size, "#B8B0D8", 2).replace('fill="none"', 'fill="%s"' % STAR_N))
    return '<span style="display:inline-flex;gap:1px">%s</span>' % "".join(out)


def star_badge(n, size=22):
    col = "#FFD23F" if n < 10 else "linear-gradient(135deg,#78FFEB,#FFD54A,#FF7AC8)"
    return ('<div style="position:absolute;top:3px;right:3px;height:%dpx;padding:0 5px;border-radius:%dpx;background:%s;'
            'border:2px solid #302858;font-family:Fredoka;font-size:10.5px;display:flex;align-items:center;gap:1px">%s%d</div>') % (
        size - 4, size, col, icon("star", 10, "#302858", 3), n)


def robux(size=14, color="#fff"):
    # generic hexagon coin; in game use the real Robux glyph from Roblox's own font
    return ('<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="%s" stroke-width="2.6" stroke-linejoin="round">'
            '<path d="M12 2l8.7 5v10L12 22l-8.7-5V7z"/><rect x="8.5" y="8.5" width="7" height="7" rx="1"/></svg>') % (size, size, color)


def mini_card(n, stars_n, sel=False, lock=None):
    s = SP[n]
    t = s["tier"]
    ring = "box-shadow:0 0 0 3px #fff,0 0 0 6px #7ED957;" if sel else ""
    lk = ('<div style="position:absolute;inset:0;background:rgba(255,246,223,.92);display:grid;place-items:center;'
          'font-family:Fredoka;font-size:10px;color:#706894;text-align:center">%s<br>%s</div>' % (icon("check", 16, "#706894", 3), lock)) if lock else ""
    return '''<div class="card" style="width:92px;height:92px;border-color:%s;%s"><img src="%s" style="width:48px;height:48px">
      <div class="nm">%s</div><div class="odds">1 in %s</div>%s
      <div class="rib" style="background:%s;height:6px"></div>%s</div>''' % (
        TIER[t]["color"], ring, body(n), n, U.short(s["one_in"]), star_badge(stars_n), M.tier_bg(t), lk)


# ---------------------------------------------------------------- Upgrader
def upgrader_body(cooldown=False):
    picks = [("Wolf", 3, True, None), ("Phoenix", 0, False, None), ("Kitsune", 6, False, None),
             ("Prismstag", 10, False, "MAX"), ("Griffin", 1, False, None), ("Kraken", 2, False, None)]
    grid = "".join(mini_card(n, s_, sel, lk) for n, s_, sel, lk in picks)
    left = '''<div style="position:absolute;top:54px;left:12px;width:214px;height:300px">
      <div class="row" style="justify-content:space-between;margin-bottom:5px"><div class="title" style="font-size:13px">Pick a mutant</div>
      <div class="btn" style="background:#FAEDCE;color:#302858;height:20px;font-size:10px;text-shadow:none;padding:0 6px">Best first</div></div>
      <div style="display:grid;grid-template-columns:repeat(2,92px);gap:7px 10px">%s</div></div>''' % grid
    wolf = SP["Wolf"]
    ingr = [("Item_Catalyst", "Catalyst", 2, True, "New trait"), ("Item_RainbowSerum", "Rainbow Serum", 0, False, "Aura up"),
            ("Item_Essence_Water", "Water Essence", 3, True, "+1 star")]
    slots = []
    for ic, nm, cnt, on, eff in ingr:
        st = ("border:2.5px solid #4FA83A;background:#E9F9E0;" if on else
              "border:2.5px dashed #B8B0D8;background:#fff;")
        grey = "" if cnt else "filter:grayscale(1);opacity:.4;"
        tick = ('<div style="position:absolute;top:-6px;right:-6px;width:18px;height:18px;border-radius:50%%;background:#7ED957;'
                'border:2px solid #302858;display:grid;place-items:center">%s</div>' % icon("check", 11, "#fff", 4)) if on else ""
        slots.append('''<div style="position:relative;width:76px;height:84px;border-radius:12px;%s;display:flex;flex-direction:column;align-items:center">
          <img src="%s" style="width:40px;height:40px;margin-top:3px;%s"><div class="title" style="font-size:10px;line-height:1">%s</div>
          <div style="font-size:9px;color:%s">%s</div>
          <div style="position:absolute;top:2px;left:4px;font-family:Fredoka;font-size:10px">x%d</div>%s</div>''' % (
            st, item(ic), grey, nm, "#3A8F22" if on else "#706894", eff if cnt else "you have 0", cnt, tick))
    mid = '''<div style="position:absolute;top:54px;left:236px;width:250px;height:300px;text-align:center" class="panel">
      <div style="height:96px;display:grid;place-items:center;background:radial-gradient(circle,#ffffffcc,#ffffff00 70%%)">
        <img src="%s" style="width:96px;height:96px;object-fit:contain"></div>
      <div class="title" style="font-size:19px;line-height:1">Wolf</div>
      <div class="sec" style="font-size:10.5px">Epic · 1 in %s · Gold aura · 2 traits</div>
      <div style="margin-top:4px">%s</div>
      <div class="sec" style="font-size:10px;margin-top:1px">3 stars now · <b style="color:#3A8F22">5 after this upgrade</b></div>
      <div class="title" style="font-size:11.5px;margin:6px 0 4px;text-align:left;padding-left:10px">Add items (max 1 of each)</div>
      <div class="row" style="gap:6px;justify-content:center">%s</div></div>''' % (
        body("Wolf"), U.short(wolf["one_in"]), stars(3, preview=2, size=17), "".join(slots))
    inc_now = wolf["income"] * 1.5 * 1.3
    inc_new = wolf["income"] * 1.5 * 1.5
    rows = [("Stars", "3", "5", "#E0A21B"), ("Income", "+30%", "+50%", "#3A8F22"), ("Damage", "+30%", "+50%", "#C94545"),
            ("Biomass/s", U.short(inc_now), U.short(inc_new), "#3A8F22"), ("Element", "none", "Water", "#2F74C9")]
    rr = "".join('''<div class="row" style="gap:6px;background:#fff;border-radius:9px;padding:2px 8px;margin-bottom:3px">
        <div style="flex:1;font-size:11.5px">%s</div><span class="sec num" style="font-size:12px">%s</span>%s
        <span class="num" style="font-size:13.5px;color:%s;min-width:44px;text-align:right">%s</span></div>''' % (
        a, b, icon("arrow", 11, "#A27BFF"), c_, c) for a, b, c, c_ in rows)
    odds = [("Common trait", "52%"), ("Uncommon trait", "28%"), ("Rare trait", "14%"), ("Epic trait", "5%"), ("Legendary trait", "1%")]
    oo = "".join('<div class="row" style="font-size:9.5px;line-height:1.25"><span style="flex:1">%s</span><b>%s</b></div>' % o for o in odds)
    if cooldown:
        action = '''<div style="position:absolute;left:496px;top:286px;width:236px">
          <div class="btn" style="background:#D9DCE8;box-shadow:0 3px 0 #A9AEC2;color:#706894;text-shadow:none;height:32px;width:236px;font-size:14px">
            %s Ready in 42:17</div>
          <div class="btn" style="background:#7ED957;box-shadow:0 3px 0 #4FA83A;height:30px;width:236px;margin-top:6px;font-size:14px">
            %s Skip wait · %s 19</div></div>''' % (icon("timer", 15, "#706894"), icon("skip", 14), robux(14))
    else:
        action = '''<div style="position:absolute;left:496px;top:290px;width:236px">%s
          <div class="sec" style="font-size:9.5px;text-align:center;margin-top:3px">1 upgrade per hour · items are used only if it works</div></div>''' % (
            btn("UPGRADE", "green", "up", w=236, h=40, fs=19))
    right = '''<div style="position:absolute;top:54px;left:496px;width:236px">
      <div class="title" style="font-size:13px;margin-bottom:3px">After the upgrade</div>%s
      <div style="background:#F1EAFF;border:2px solid #A27BFF;border-radius:10px;padding:3px 8px;margin-top:4px">
        <div class="row" style="gap:5px"><img src="%s" style="width:18px;height:18px"><b style="font-size:10.5px;flex:1">Catalyst: 1 new trait</b>
        <span style="font-size:9px" class="sec">2 free slots</span></div>%s</div></div>%s''' % (
        rr, item("Item_Catalyst"), oo, action)
    return left + mid + right


def s01_upgrader():
    inner = window("Upgrader", "#46C2C6", "up", 50, 12, 744, 366, upgrader_body())
    inner += '''<div class="note" style="left:400px;top:7px;width:330px;z-index:3"><b>Odds before you press.</b> Only the Catalyst
      is random, so only it shows odds (use the game's real trait draw; these % are an example).</div>'''
    page("01_Upgrader", inner, bg=bg(BG_UPG, "bg_upgrader.jpg"), dim=True, blur=True)


def s02_upgrader_cooldown():
    inner = window("Upgrader", "#46C2C6", "up", 50, 12, 744, 366, upgrader_body(cooldown=True))
    inner += '''<div class="note" style="left:400px;top:7px;width:330px;z-index:3"><b>On cooldown.</b> The timer is the
      server's <i>readyAt</i>. Skip = Developer Product <b>UpgraderCooldownSkip</b>, 19 R$. You can still pick and preview.</div>'''
    page("02_Upgrader_Cooldown", inner, bg=bg(BG_UPG, "bg_upgrader.jpg"), dim=True, blur=True)


def s03_upgrade_result():
    body_html = '''<div style="position:absolute;top:50px;left:0;right:0;text-align:center">
      <div style="height:116px;display:grid;place-items:center;background:radial-gradient(circle,#FFF3B0,#ffffff00 65%%)">
        <img src="%s" style="width:110px;height:110px;object-fit:contain"></div>
      <div class="title" style="font-size:22px;line-height:1.1">Wolf is now %s 5</div>
      <div style="margin:4px 0">%s</div>
      <div class="row" style="justify-content:center;gap:8px;margin-top:4px">
        <span class="chip" style="background:#3A8F22;height:24px;font-size:12px">Income +50%%</span>
        <span class="chip" style="background:#C94545;height:24px;font-size:12px">Damage +50%%</span>
        <span class="chip" style="background:#2F74C9;height:24px;font-size:12px">%s Water</span></div>
      <div class="row" style="justify-content:center;gap:6px;margin-top:8px;background:#F1EAFF;border:2px solid #A27BFF;border-radius:10px;padding:4px 10px;width:300px;margin-left:auto;margin-right:auto">
        <img src="%s" style="width:30px;height:30px"><div style="text-align:left;line-height:1.1"><div class="title" style="font-size:13px">New trait: Tusks</div>
        <div class="sec" style="font-size:10px">Rare trait · it had a 14%% chance</div></div></div>
      <div class="row" style="justify-content:center;gap:8px;margin-top:10px">%s%s</div></div>''' % (
        body("Wolf"), icon("star", 18, "#E0A21B", 3), stars(5, size=19), icon("wave", 12),
        copy_img(os.path.join(MODELS, "Roster_Expansion_v0.4", "2_Icons", "Traits", "Trait_Tusks.png"), "Trait_Tusks.png"),
        btn("Nice!", "green", None, h=34, w=120, fs=16), btn("Inventory", "white", "bag", h=34))
    inner = window("Upgrade done!", "#FFB020", "star", 214, 14, 416, 362, body_html)
    inner += '''<div class="note" style="left:640px;top:70px;width:170px"><b>Animation:</b> the machine's stars light one by one,
      a beam goes up, the mutant bounces. <b>Reduced Motion:</b> stars appear at once, no beam, no bounce. No full-screen flash.</div>
      <div class="note" style="left:20px;top:250px;width:180px"><b>Items used:</b> Catalyst x1, Water Essence x1. They are taken
      only after the server saves the upgrade.</div>'''
    page("03_Upgrade_Result", inner, bg=bg(BG_UPG, "bg_upgrader.jpg"), dim=True)


def s04_inventory_mutant():
    names = ["Prismstag", "Phoenix", "Wolf", "Kitsune", "Griffin", "Minotaur", "Kraken", "Yeti"]
    st_ = [10, 0, 5, 6, 1, 0, 2, 0]
    cards = []
    for i, (n, s_) in enumerate(zip(names, st_)):
        c = M.card(n, None, sel=(n == "Wolf"))
        if s_:
            c = c[:-6] + star_badge(s_) + c[-6:]
        cards.append(c)
    s = SP["Wolf"]
    detail = '''
      <div style="position:absolute;left:470px;top:84px;width:262px;height:226px" class="panel">
        <div style="height:84px;display:grid;place-items:center;background:radial-gradient(circle,#ffffffcc,#ffffff00 70%%)">
          <img src="%s" style="width:84px;height:84px;object-fit:contain"></div>
        <div style="padding:0 12px">
          <div class="row" style="justify-content:space-between"><div class="title" style="font-size:20px">Wolf</div>
            <div style="background:#A27BFF;color:#fff;border:2px solid #302858;border-radius:8px;font-family:Fredoka;font-size:11px;padding:1px 6px">EPIC</div></div>
          <div class="num" style="font-size:22px;line-height:1.05">1 in %s</div>
          <div style="margin-top:2px">%s <span class="sec" style="font-size:10.5px">5 / 10 · +50%%</span></div>
          <div class="row" style="gap:10px;font-size:12px;margin-top:2px">
            <span style="color:#3A8F22">+%s Biomass/s</span><span style="color:#C94545">%s %s damage</span></div>
          <div class="row" style="gap:4px;margin-top:4px;flex-wrap:wrap">
            <span class="chip" style="background:#FFC832;color:#302858">Gold</span>
            <span class="chip" style="background:#706894">Tusks</span>
            <span class="chip" style="background:#5CC23A">Horns</span>
            <span class="chip" style="background:#4FA8FF">Water</span></div></div></div>
      <div style="position:absolute;left:470px;top:316px;display:flex;gap:6px">%s%s%s</div>''' % (
        body("Wolf"), U.short(s["one_in"]), stars(5, size=13), U.short(s["income"] * 1.5 * 1.5),
        icon("swords", 12, "#C94545"), U.short(s["damage"] * 1.25 * 1.5),
        btn("Equip", "pink", "star", h=30, fs=12), btn("Upgrader", "teal", "up", h=30, fs=12), btn("More", "white", None, h=30, fs=12))
    filters = "".join('<div class="btn" style="background:%s;box-shadow:0 2px 0 %s;color:%s;height:22px;font-size:11px;text-shadow:none">%s</div>' % (
        (("#7ED957", "#4FA83A", "#fff") if i == 0 else ("#fff", "#E8D9B5", "#302858")) + (lab,))
        for i, lab in enumerate(["All 38", "Garden 30", "Storage 6", "Pets 2"]))
    bodyh = '''<div style="position:absolute;top:80px;left:12px;width:450px;height:262px;background:#fff;border:2.5px solid #302858;border-radius:0 14px 14px 14px;padding:8px">
      <div class="row" style="gap:5px;margin-bottom:7px">%s<div style="flex:1"></div>
      <div class="btn" style="background:#FAEDCE;color:#302858;height:22px;font-size:11px;text-shadow:none">Sort: Rarest</div></div>
      <div style="display:grid;grid-template-columns:repeat(4,98px);gap:8px 12px">%s</div></div>%s''' % (filters, "".join(cards), detail)
    inner = window("Inventory", "#7ED957", "bag", 50, 12, 744, 366, bodyh, M.tabs_with("Mutants"))
    inner += '''<div class="note" style="left:640px;top:2px;width:170px;z-index:3"><b>Stars</b> show on every card and above the
      mutant in the garden. The <b>Splice</b> button is gone; <b>Upgrader</b> shows the way (or "Reach level 50").</div>'''
    page("04_Inventory_Mutant_Stars", inner, bg=bg(BG_HUB, "bg_hub.jpg"), dim=True, blur=True)


def egg_svg(c1, c2, size=54):
    return ('<svg width="%d" height="%d" viewBox="0 0 24 24"><defs><linearGradient id="g%s" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>'
            '<path d="M12 2.5c4 0 7.2 6 7.2 11a7.2 7.2 0 0 1-14.4 0c0-5 3.2-11 7.2-11z" fill="url(#g%s)" stroke="#302858" stroke-width="1.4"/>'
            '<path d="M8.4 9.5c.8-2 2-3.4 3-3.8" stroke="#fff" stroke-width="1.4" stroke-linecap="round" fill="none" opacity=".8"/></svg>') % (
        size, size, c1[1:], c1, c2, c1[1:])


EGGS = [("Glacier Egg", "#8FE3FF", "#2F74C9", 3, "Glacier"), ("Magma Egg", "#FF9A46", "#C94545", 1, "Magma"),
        ("Frost Egg", "#E6F6FF", "#5AB4FF", 2, "Frost Egg"), ("Abyss Egg", "#46C2C6", "#1B1446", 1, "Abyss Egg"),
        ("Static Egg", "#00F0FF", "#FF00D4", 1, None), ("Helix Gift Egg", "#7ED957", "#A27BFF", 0, None)]


def egg_top(name):
    st = next((s for s in D6["stands_new"] if s["name"] == name), None) or next(
        (s for s in M.D["stands"] if s["name"] + " Egg" == name), None)
    if not st:
        return None
    top, p = sorted(st["odds_luck1"].items(), key=lambda kv: kv[1])[0]
    return top, p


def egg_card(e, show_odds):
    nm, c1, c2, cnt, _ = e
    t = egg_top(nm)
    if nm == "Static Egg":
        sub = "top 1 in 3.3K" if show_odds else "boss egg"
    elif nm == "Helix Gift Egg":
        sub = "Epic for sure" if show_odds else "gift"
    else:
        sub = ("top 1 in %s" % U.short(round(1 / t[1]))) if show_odds else "from a stand"
    grey = "filter:grayscale(1);opacity:.45;" if not cnt else ""
    oddscol = "#C94545" if show_odds else "#706894"
    return '''<div class="card" style="border-color:#302858;height:98px"><div style="margin-top:4px;%s">%s</div>
      <div class="nm">%s</div><div class="odds" style="color:%s">%s</div>
      <div style="position:absolute;top:3px;right:4px;background:#302858;color:#fff;border-radius:8px;padding:0 6px;font-family:Fredoka;font-size:11px">x%d</div></div>''' % (
        grey, egg_svg(c1, c2, 48), nm, oddscol, sub, cnt)


def s05_eggs_before_after():
    def panel(x, title, col, show):
        cells = "".join(egg_card(e, show) for e in EGGS)
        return '''<div style="position:absolute;left:%dpx;top:30px;width:404px;height:330px;background:#FFF6DF;border:3px solid #302858;border-radius:16px">
          <div style="height:34px;background:%s;border-radius:12px 12px 0 0;border-bottom:3px solid #302858;color:#fff;font-family:Fredoka;font-size:16px;display:flex;align-items:center;padding-left:12px;gap:6px">%s</div>
          <div style="padding:8px 10px"><div class="row" style="gap:4px;margin-bottom:6px">
            <div class="tab on" style="height:24px;font-size:11px;border-radius:8px;border-bottom:2.5px solid #302858">%s Eggs</div>
            <div class="sec" style="font-size:10px;margin-left:6px">Inventory · Eggs tab</div></div>
          <div style="display:grid;grid-template-columns:repeat(3,112px);gap:8px 14px;padding-left:6px">%s</div>
          <div style="margin-top:8px;font-size:10.5px;line-height:1.3;background:#fff;border-radius:10px;padding:5px 8px">%s</div></div></div>''' % (
            x, col, title, icon("egg", 12, "#302858"),
            cells.replace('class="card"', 'class="card" style2').replace('style2 style="', 'style="width:112px;'),
            ("<b>Before:</b> every egg card said \"1 in X\". Owner: remove it here." if show else
             "<b>After:</b> name, count and where it is from. <b>Odds stay</b> on the stand (before you buy), in the hatch reveal and in the Store."))
    inner = '<div style="position:absolute;inset:0;background:#E9E3F7"></div>'
    inner += panel(14, "BEFORE (v0.5)", "#C94545", True) + panel(426, "AFTER (v0.6)", "#3A8F22", False)
    page("05_Eggs_Tab_Before_After", inner)


def prompt_bubble(x, y, title, lines, key=None, locked=True, w=230):
    col = "#706894" if locked else "#3A8F22"
    k = ('<div style="width:30px;height:30px;border-radius:8px;background:#fff;color:#302858;border:2.5px solid #302858;'
         'display:grid;place-items:center;font-family:Fredoka;font-size:15px;box-shadow:0 3px 0 #A9AEC2">%s</div>' % key) if key else \
        '<div style="width:30px;height:30px;border-radius:50%%;background:#302858;display:grid;place-items:center">%s</div>' % icon("lock", 16)
    return '''<div style="position:absolute;left:%dpx;top:%dpx;width:%dpx;background:rgba(29,24,56,.88);border:2.5px solid %s;border-radius:14px;color:#fff;padding:7px 10px">
      <div class="row" style="gap:8px">%s<div style="line-height:1.1"><div class="title" style="font-size:15px">%s</div>
      <div style="font-size:10.5px;color:%s">%s</div></div></div>%s</div>''' % (
        x, y, w, "#B8B0D8" if locked else "#7ED957", k, title, "#C9C3EE" if locked else "#9be66b",
        "Locked" if locked else "Open", "".join('<div style="font-size:11px;margin-top:4px;line-height:1.25;color:#E8E4FF">%s</div>' % l for l in lines))


def portal_bg():
    for c in ("Concept_FeralWild_Portal.png", "Concept_Portals.png", "Concept_FrozenWild_Portal.png"):
        p = os.path.join(ISL, "concept", c)
        if os.path.exists(p):
            return p
    return BG_WILDS


def s06_portal_locked():
    inner = prompt_bubble(300, 120, "Portal to Frozen Wild",
                          ["Calm <b>The Storm Tyrant</b> to open it.",
                           "Last fight: you did <b style='color:#FFB020'>3%</b> of the damage. You need <b>5%</b>.",
                           "Monsters there: level 52 to 105."], locked=True, w=260)
    inner += '''<div class="note" style="left:20px;top:240px;width:220px"><b>Server checks</b> the flag
      <i>portals.FrozenWild</i> before it teleports anyone. A tapped prompt alone never moves the player.</div>
      <div class="note" style="left:600px;top:240px;width:220px"><b>Kill credit:</b> at least <b>5%</b> of the boss's damage.
      Everyone who has 5% gets the portal, not only the last hit.</div>'''
    page("06_Portal_Locked", inner, bg=bg(portal_bg(), "bg_portal.jpg"))


def s07_portal_open():
    inner = '''<div style="position:absolute;left:250px;top:24px;background:#FFF6DF;border:3px solid #302858;border-radius:14px;padding:6px 14px;display:flex;gap:10px;align-items:center;box-shadow:0 4px 0 rgba(48,40,88,.35)">
      <div class="badge-ic" style="background:#46C2C6;width:34px;height:34px">%s</div>
      <div style="line-height:1.15"><div class="title" style="font-size:16px">The Storm Tyrant is calmed!</div>
      <div style="font-size:11.5px">Your share: <b>18%%</b> · <b style="color:#3A8F22">Portal to Frozen Wild is open</b></div></div></div>''' % icon("portal", 22)
    inner += prompt_bubble(300, 150, "Portal to Frozen Wild", ["Lv 55 to 105 · snow island", "Press to travel"], key="E", locked=False, w=244)
    inner += '''<div class="note" style="left:20px;top:250px;width:220px"><b>Return portal</b> stands next to every island spawn
      and goes back to the Feral Wilds. Abyss Wild opens the same way after <b>The Blizzard Wyrm</b>.</div>
      <div class="note" style="left:600px;top:250px;width:220px"><b>Rebirth</b> locks the portals again (flag
      <i>Rebirth.ResetPortals</i>). The toast says so.</div>'''
    page("07_Portal_Open", inner, bg=bg(portal_bg(), "bg_portal.jpg"))


def s08_rebirth():
    rows = D6["rebirth"]["rows"]
    r, prev, nxt = rows[3], rows[2], rows[4]
    left = '''<div style="position:absolute;top:56px;left:16px;width:300px">
      <div class="title" style="font-size:15px;margin-bottom:4px">To rebirth you need</div>
      <div class="row" style="gap:8px;background:#fff;border-radius:10px;padding:5px 8px;margin-bottom:5px;border:2px solid #7ED957">
        %s<div style="flex:1">Level %d<span class="sec"> (your max)</span></div><span class="num">%d / %d</span></div>
      <div style="background:#fff;border-radius:10px;padding:5px 8px;border:2px solid #E8D9B5">
        <div class="row" style="gap:8px">%s<div style="flex:1">Pay Biomass</div><span class="num">%s / %s</span></div>
        <div class="bar" style="margin-top:4px"><i style="width:100%%;background:#7ED957"></i></div></div>
      <div class="title" style="font-size:15px;margin:8px 0 3px">You keep</div>
      <div style="font-size:11px;line-height:1.3" class="sec">All mutants and their stars · items and potions · Dex ·
      garden slots · DNA Shards · Upgrader timer</div>
      <div class="title" style="font-size:15px;margin:6px 0 3px">You start again</div>
      <div style="font-size:11px;line-height:1.3" class="sec">Level 1 · Biomass 0 · stat points ·
      <b style="color:#C94545">%s zone doors and island portals lock again</b></div></div>''' % (
        icon("check", 16, "#3A8F22", 3.5), r["need_level"], r["need_level"], r["need_level"], icon("dna", 16, "#3A8F22"),
        U.short(r["cost"]), U.short(r["cost"]), icon("lock", 11, "#C94545", 3))
    gets = [("Max level", "%d" % prev["new_max_level"], "%d" % r["new_max_level"]),
            ("Biomass", "x%s" % prev["income_mult_after"], "x%s" % r["income_mult_after"]),
            ("Luck", "+%d%%" % prev["luck_bonus_pct_after"], "+%d%%" % r["luck_bonus_pct_after"])]
    gg = "".join('''<div class="row" style="gap:8px;background:#fff;border-radius:10px;padding:5px 9px;margin-bottom:5px">
        <div style="flex:1" class="title">%s</div><span class="sec num" style="font-size:14px">%s</span>%s
        <span class="num" style="font-size:17px;color:#6E4FC9">%s</span></div>''' % (a, b, icon("arrow", 14, "#A27BFF"), c) for a, b, c in gets)
    right = '''<div style="position:absolute;top:56px;left:330px;width:300px">
      <div class="title" style="font-size:15px;margin-bottom:4px">You get</div>%s
      <div style="background:#F1EAFF;border:2px dashed #A27BFF;border-radius:10px;padding:4px 9px;font-size:10.5px;line-height:1.25">
        <b>Unlock:</b> %s</div>
      <div style="font-size:10.5px;margin-top:6px;line-height:1.3" class="sec">Door prices stay the same, and your income is
      higher now, so they open again quickly. Rebirth %d needs level %d and %s Biomass.</div></div>
      <div style="position:absolute;bottom:14px;left:16px;right:16px;display:flex;gap:8px">%s<div style="flex:1"></div>%s</div>''' % (
        gg, r["perk"], nxt["rebirth"], nxt["need_level"], U.short(nxt["cost"]),
        btn("Not yet", "white", None, h=34), btn("Rebirth for %s" % U.short(r["cost"]), "purple", "rebirth", h=34, fs=14))
    inner = window("Rebirth %d" % r["rebirth"], "#A27BFF", "rebirth", 92, 18, 660, 356, left + right)
    page("08_Rebirth", inner, bg=bg(BG_HUB, "bg_hub.jpg"), dim=True, blur=True)


def lvl_pill(lv, mx, pct, sub, gold=False, maxed=False, w=170):
    fill = "linear-gradient(90deg,#FFB020,#FFE27A)" if gold else ("linear-gradient(90deg,#A27BFF,#D4C2FF)" if maxed else
                                                                 "linear-gradient(90deg,#4FA8FF,#8fd0ff)")
    lab = ('<div style="position:absolute;inset:0;display:grid;place-items:center;font-family:Fredoka;font-size:8.5px;color:#302858">%s</div>' %
           ("MAX LEVEL" if gold else "MAX")) if (gold or maxed) else ""
    return '''<div class="pill" style="padding-left:2px;width:%dpx">
      <div class="badge-ic" style="background:%s;border:2px solid #E0A21B;width:32px;height:32px;color:#302858">
        <div class="num" style="font-size:8px;line-height:.8;text-align:center">Lv<br><span style="font-size:%dpx">%d</span></div></div>
      <div style="flex:1"><div class="bar" style="height:12px;border-color:#1d1838;background:#1d1838;position:relative">
        <i style="width:%d%%;background:%s"></i>%s</div>
      <div style="font-size:8px;color:#c9c3ee;margin-top:1px">%s</div></div></div>''' % (
        w, "#FFD23F" if not gold else "linear-gradient(135deg,#FFE27A,#FFB020)", 12 if lv > 99 else 14, lv, pct, fill, lab, sub)


def s09_rebirth_toast():
    inner = '''<div style="position:absolute;top:6px;left:132px;display:flex;gap:5px">%s</div>''' % lvl_pill(1, 70, 0, "Max Lv 70 · Rebirth 4")
    inner += M.hud_left("Rebirth")
    inner += '''<div style="position:absolute;left:222px;top:64px;width:400px;background:#FFF6DF;border:3px solid #302858;border-radius:16px;box-shadow:0 5px 0 rgba(48,40,88,.35);overflow:hidden">
      <div style="background:#A27BFF;color:#fff;font-family:Fredoka;font-size:20px;padding:5px 14px;display:flex;gap:8px;align-items:center">%s Rebirth 4 done!</div>
      <div style="padding:8px 14px;font-size:12.5px;line-height:1.4">
        <div class="row" style="gap:8px">%s<span>Max level is now <b>70</b> · Biomass <b>x%s</b></span></div>
        <div class="row" style="gap:8px">%s<span><b>Zone doors and portals are locked again.</b> Open them as you level.</span></div>
        <div class="row" style="gap:8px">%s<span>You are back at your lab. Your mutants and stars are safe.</span></div></div></div>''' % (
        icon("rebirth", 22), icon("arrow", 15, "#6E4FC9", 3), D6["rebirth"]["rows"][3]["income_mult_after"],
        icon("lock", 15, "#C94545", 3), icon("check", 15, "#3A8F22", 3.5))
    inner += '''<div class="note" style="left:222px;top:248px;width:400px">The toast stays 5 s (tap to close). The server already
      cleared <i>doorsUnlocked</i> and portals, so every door shows its lock and price right away. A player standing in a locked zone is
      sent to the lab (region check 2 to 4 times a second).</div>'''
    page("09_Rebirth_Toast", inner, bg=bg(BG_HUB, "bg_hub.jpg"))


def s10_xp_bar():
    rows = [("Normal", lvl_pill(152, 181, 61, "Max Lv 181 · Rebirth 13"), "Bar fills to the next level."),
            ("At your max", lvl_pill(181, 181, 100, "Rebirth to raise it", maxed=True),
             "Purple bar says MAX. Extra XP is not kept, as at 300 (spec Q1)."),
            ("Level 300", lvl_pill(300, 300, 100, "Rebirth 20 · the top", gold=True),
             "Gold bar, MAX LEVEL. Nothing more to reach.")]
    rr = "".join('''<div class="row" style="gap:14px;margin-bottom:14px"><div class="title" style="width:110px;font-size:14px;color:#fff;text-shadow:0 2px 0 #302858">%s</div>
      %s<div class="note" style="position:static;width:260px">%s</div></div>''' % r for r in rows)
    inner = '<div class="dim"></div><div style="position:absolute;left:40px;top:40px">%s</div>' % rr
    inner += '''<div class="note" style="left:40px;top:300px;width:760px">Levels above 99 need 3 digits: the badge font goes from
      14 to 12 px. Cap per rebirth: 30, 40 ... 130 at Rebirth 10, then +17 each rebirth up to 300 at Rebirth 20.</div>'''
    page("10_XP_Bar_Max", inner, bg=bg(BG_HUB, "bg_hub.jpg"))


def ring(pct, size=44):
    r = 17
    c = 2 * 3.14159 * r
    return '''<svg width="%d" height="%d" viewBox="0 0 44 44"><circle cx="22" cy="22" r="%d" fill="rgba(29,24,56,.55)" stroke="#fff" stroke-opacity=".35" stroke-width="5"/>
      <circle cx="22" cy="22" r="%d" fill="none" stroke="#FFD23F" stroke-width="5" stroke-linecap="round"
      stroke-dasharray="%.1f %.1f" transform="rotate(-90 22 22)"/></svg>''' % (size, size, r, r, c * pct, c)


def s11_cooldown_ring():
    mons = [("Wolf", 290, 160, .35, "0.9 s"), ("Phoenix", 400, 185, .7, "0.4 s"), ("Kitsune", 515, 155, 1.0, "ready")]
    inner = ""
    for n, x, y, p, t in mons:
        inner += '''<div style="position:absolute;left:%dpx;top:%dpx;text-align:center;width:96px">
          <div style="position:relative;width:44px;height:44px;margin:0 auto">%s
            <div style="position:absolute;inset:0;display:grid;place-items:center;color:#fff;font-family:Fredoka;font-size:9.5px">%s</div></div>
          <img src="%s" style="width:92px;height:92px;object-fit:contain;filter:drop-shadow(0 3px 0 rgba(0,0,0,.25))"></div>''' % (
            x, y - 50, ring(p) if p < 1 else '<div style="width:44px;height:44px;border-radius:50%%;background:#7ED957;border:3px solid #fff;display:grid;place-items:center">%s</div>' % icon("check", 18, "#fff", 4),
            t if p < 1 else "", body(n))
    inner += '''<div style="position:absolute;left:340px;top:300px;background:#FFF6DF;border:2.5px solid #302858;border-radius:12px;padding:3px 10px;font-family:Fredoka;font-size:13px">
      Crystal broken! +%s Biomass</div>''' % U.short(3.2e6)
    inner += '''<div class="note" style="left:16px;top:20px;width:230px"><b>1.5 s rest after each break</b> for every mutant that was
      hitting it. A ring above the mutant fills; then it walks to the next target (auto mode stays on).</div>
      <div class="note" style="left:620px;top:20px;width:200px"><b>Reduced Motion:</b> no spinning ring, just a small
      pie that fills. Hidden in Performance mode beyond 60 studs.</div>
      <div class="note" style="left:620px;top:300px;width:200px"><b>Flag:</b> Combat.PostBreakCooldown = 1.5 (0 turns it off).
      Server times it; the ring is only a picture.</div>'''
    page("11_Cooldown_Ring", inner, bg=bg(BG_CRATER, "bg_crater.jpg"))


def toggle(on):
    return ('<div style="width:46px;height:24px;border-radius:12px;background:%s;border:2.5px solid #302858;position:relative">'
            '<div style="position:absolute;top:1px;%s:1px;width:18px;height:18px;border-radius:50%%;background:#fff;border:2px solid #302858"></div></div>') % (
        "#7ED957" if on else "#D9DCE8", "right" if on else "left")


def s12_settings():
    rows = [("music", "Music", "", False, None), ("sound", "Sounds", "", True, None),
            ("eye", "Reduced Motion", "No shakes, no spins, softer reveals.", False, None),
            ("bolt", "Performance mode", "Fewer effects, fewer moving mutants, shorter view. Use it on older phones.", True, "NEW")]
    rr = "".join('''<div class="row" style="gap:10px;background:%s;border:2px solid %s;border-radius:12px;padding:5px 10px;margin-bottom:6px">
        <div class="badge-ic" style="background:#302858;width:30px;height:30px">%s</div>
        <div style="flex:1;line-height:1.15"><div class="title" style="font-size:14px">%s %s</div><div class="sec" style="font-size:10.5px">%s</div></div>%s</div>''' % (
        "#E9F9E0" if new else "#fff", "#4FA83A" if new else "#E8D9B5", icon(ic, 17), lab,
        '<span style="background:#FFD23F;border:2px solid #302858;border-radius:6px;font-size:9px;padding:0 4px;font-family:Fredoka">NEW</span>' if new else "",
        sub, toggle(on)) for ic, lab, sub, on, new in rows)
    q = "".join('<div class="btn" style="background:%s;box-shadow:0 2px 0 %s;color:%s;text-shadow:none;height:26px;font-size:12px;width:80px">%s</div>' % (
        (("#4FA8FF", "#2F74C9", "#fff") if l == "Low" else ("#fff", "#E8D9B5", "#302858")) + (l,)) for l in ("Low", "Medium", "High"))
    body_html = '''<div style="position:absolute;top:56px;left:16px;width:330px">%s</div>
      <div style="position:absolute;top:56px;left:360px;width:240px">
        <div class="title" style="font-size:14px;margin-bottom:4px">Effects</div><div class="row" style="gap:6px">%s</div>
        <div class="sec" style="font-size:10px;margin-top:3px">Performance mode sets this to Low.</div>
        <div style="background:#fff;border-radius:10px;padding:6px 9px;margin-top:8px;font-size:10.5px;line-height:1.4">
          <b>Performance mode changes:</b><br>· moving mutants: 60 → 20<br>· full models within 120 → 60 studs<br>
          · effects: Low (10 particles per emitter)<br>· other players' garden mutants: hidden beyond 120 studs<br>
          · event effects: one per area, not per player</div></div>''' % (rr, q)
    inner = window("Settings", "#706894", "gear", 112, 20, 620, 352, body_html)
    inner += '''<div class="note" style="left:640px;top:330px;width:190px"><b>Saved per player.</b> First launch: on if their
      Roblox graphics level is 1 to 3 (they can turn it off).</div>'''
    page("12_Settings_Performance", inner, bg=bg(BG_HUB, "bg_hub.jpg"), dim=True, blur=True)


# ---------------------------------------------------------------- icons (transparent PNGs)
def icon_page(name, w, h, inner):
    html = ("<!DOCTYPE html><html><head><meta charset='utf-8'><meta name='shot' content='%d %d transparent'>"
            "<style>%s html,body{width:%dpx;height:%dpx;background:transparent!important}</style></head><body>%s</body></html>") % (
        w, h, M.CSS, w, h, inner.replace("%%", "%"))
    open(os.path.join(HTML, "icons", name + ".html"), "w").write(html)


def make_icons():
    os.makedirs(os.path.join(HTML, "icons"), exist_ok=True)
    if not os.path.exists(os.path.join(HTML, "icons", "fonts")):
        shutil.copytree(os.path.join(HTML, "fonts"), os.path.join(HTML, "icons", "fonts"))
    # Developer Product icon, 512 x 512
    icon_page("DevProduct_UpgraderCooldownSkip", 512, 512, '''
      <div style="position:absolute;inset:16px;border-radius:96px;background:radial-gradient(circle at 50%% 35%%,#7FF0E0,#2A8E9B 70%%,#1B5E6A);
        border:14px solid #302858;box-shadow:inset 0 -18px 0 rgba(0,0,0,.18)"></div>
      <div style="position:absolute;left:106px;top:70px;width:300px;height:300px;border-radius:50%%;background:#FFF6DF;border:14px solid #302858;
        box-shadow:0 10px 0 rgba(0,0,0,.25)"></div>
      <svg style="position:absolute;left:106px;top:70px" width="300" height="300" viewBox="0 0 300 300">
        <path d="M150 150 L150 50 A100 100 0 0 1 236.6 200 Z" fill="#7ED957" stroke="#302858" stroke-width="8" stroke-linejoin="round"/>
        <g stroke="#302858" stroke-width="10" stroke-linecap="round"><path d="M150 32v18M150 250v18M32 150h18M250 150h18"/></g>
        <path d="M150 150 L150 80" stroke="#302858" stroke-width="14" stroke-linecap="round"/>
        <path d="M150 150 L205 180" stroke="#302858" stroke-width="14" stroke-linecap="round"/>
        <circle cx="150" cy="150" r="14" fill="#302858"/></svg>
      <svg style="position:absolute;left:300px;top:250px" width="180" height="150" viewBox="0 0 24 20">
        <path d="M1.5 2.5l9 7.5-9 7.5zM11 2.5l9 7.5-9 7.5z" fill="#FFD23F" stroke="#302858" stroke-width="1.6" stroke-linejoin="round"/></svg>
      <div style="position:absolute;left:0;right:0;bottom:40px;text-align:center;font-family:Fredoka;font-weight:600;font-size:92px;color:#fff;
        -webkit-text-stroke:12px #302858;paint-order:stroke fill;letter-spacing:2px">SKIP</div>''')
    # star badges 1..10 (128 px) for cards and the BillboardGui over garden mutants
    for n in range(1, 11):
        fill = ("#FFD23F", "#E0A21B") if n < 10 else ("url(#rb)", "#FF7AC8")
        icon_page("Badge_Star_%02d" % n, 128, 128, '''
          <svg style="position:absolute;inset:0" width="128" height="128" viewBox="0 0 24 24">
            <defs><linearGradient id="rb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#78FFEB"/><stop offset=".5" stop-color="#FFD54A"/>
              <stop offset="1" stop-color="#FF7AC8"/></linearGradient></defs>
            <path d="M12 1.6l3.1 6.6 7.1.8-5.3 4.9 1.4 7.1L12 17.5 5.7 21l1.4-7.1L1.8 9l7.1-.8z" fill="%s" stroke="#302858" stroke-width="1.5" stroke-linejoin="round"/>
            <path d="M12 4.6l2 4.3" stroke="#fff" stroke-width="1" stroke-linecap="round" opacity=".7"/></svg>
          <div style="position:absolute;left:0;right:0;top:44px;text-align:center;font-family:Fredoka;font-weight:600;font-size:%dpx;color:#fff;
            -webkit-text-stroke:7px #302858;paint-order:stroke fill">%d</div>''' % (fill[0], 40 if n < 10 else 34, n))
    # island icons for the map, portal prompts and the teleport menu (256 px)
    icon_page("Island_FrozenWild", 256, 256, '''
      <div style="position:absolute;inset:8px;border-radius:50%%;background:radial-gradient(circle at 50%% 30%%,#E6F6FF,#8FE3FF 55%%,#2F74C9);border:8px solid #302858"></div>
      <svg style="position:absolute;inset:0" width="256" height="256" viewBox="0 0 256 256">
        <path d="M40 190 L100 90 L130 135 L160 70 L218 190 Z" fill="#fff" stroke="#302858" stroke-width="8" stroke-linejoin="round"/>
        <path d="M100 90 L86 114 L104 110 L114 120 Z M160 70 L146 98 L162 92 L176 104 Z" fill="#B9E8FF"/>
        <path d="M30 190 Q128 214 226 190 L216 210 Q128 236 40 210 Z" fill="#B9E8FF" stroke="#302858" stroke-width="7" stroke-linejoin="round"/>
        <g stroke="#fff" stroke-width="7" stroke-linecap="round"><path d="M200 34v44M181 45l38 22M181 67l38-22"/></g></svg>''')
    icon_page("Island_AbyssWild", 256, 256, '''
      <div style="position:absolute;inset:8px;border-radius:50%%;background:radial-gradient(circle at 50%% 25%%,#46C2C6,#1D4E89 55%%,#1B1446);border:8px solid #302858"></div>
      <svg style="position:absolute;inset:0" width="256" height="256" viewBox="0 0 256 256">
        <path d="M70 205 Q60 150 84 120 Q78 160 98 205 Z M180 205 Q196 160 176 130 Q200 150 196 205 Z" fill="#7ED957" stroke="#302858" stroke-width="6" stroke-linejoin="round"/>
        <path d="M96 120 Q128 60 160 120 Q128 132 96 120 Z" fill="#FF7AC8" stroke="#302858" stroke-width="7" stroke-linejoin="round"/>
        <g fill="none" stroke="#FF7AC8" stroke-width="6" stroke-linecap="round"><path d="M108 126 q-6 20 4 40M128 128 q6 22-4 44M148 126 q8 20-2 38"/></g>
        <g fill="#fff" fill-opacity=".85" stroke="#302858" stroke-width="3"><circle cx="70" cy="80" r="9"/><circle cx="88" cy="58" r="6"/><circle cx="190" cy="74" r="8"/></g>
        <path d="M40 212 Q128 226 216 212 L210 222 Q128 240 46 222 Z" fill="#E0C48A" stroke="#302858" stroke-width="6" stroke-linejoin="round"/></svg>''')


def main():
    shutil.rmtree(HTML, ignore_errors=True)
    os.makedirs(M.IMG, exist_ok=True)
    os.makedirs(os.path.join(HTML, "fonts"), exist_ok=True)
    os.makedirs(ICON_OUT, exist_ok=True)
    for f in ("Fredoka.ttf", "Nunito.ttf", "OFL_Fredoka.txt", "OFL_Nunito.txt"):
        shutil.copy(os.path.join(M.FONT_DIR, f), os.path.join(HTML, "fonts", f))
    for fn in (s01_upgrader, s02_upgrader_cooldown, s03_upgrade_result, s04_inventory_mutant, s05_eggs_before_after,
               s06_portal_locked, s07_portal_open, s08_rebirth, s09_rebirth_toast, s10_xp_bar, s11_cooldown_ring, s12_settings):
        fn()
    make_icons()
    shoot = os.path.join(HERE, "shoot_v06.js")
    subprocess.check_call(["node", shoot, HTML, OUT])
    subprocess.check_call(["node", shoot, os.path.join(HTML, "icons"), ICON_OUT])


if __name__ == "__main__":
    main()
