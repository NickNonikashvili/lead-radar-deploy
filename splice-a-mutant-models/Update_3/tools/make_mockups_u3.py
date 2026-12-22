"""Write the Update 3 UI mockups as HTML (the v0.5 UI kit, 844 x 390 phone points) and screenshot them.

    python3 Update_3/tools/make_mockups_u3.py      # writes 7_UI/html/*.html and 7_UI/*.png

Numbers come from tools/data_u3.py (the same source as the config modules). Weapon, ability and essence icons
come from 5_Weapons_and_Props/icons and 4_VFX when they exist; otherwise a plain stand-in is drawn.
"""
import glob
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                       # Update_3
MODELS = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(MODELS, "Big_Update_v0.5", "tools"))
sys.path.insert(0, HERE)
import make_mockups as M                            # noqa: E402  (v0.5 kit)
import data_u3 as D                                 # noqa: E402
import json                                         # noqa: E402

RES = json.load(open(os.path.join(ROOT, "8_Balance", "balance_results.json")))
D.MASTERY_COST_A = RES["constants"]["MasteryCostA"]
OUT = os.path.join(ROOT, "7_UI")
HTML = os.path.join(OUT, "html")
M.OUT, M.HTML, M.IMG = OUT, HTML, os.path.join(HTML, "img")
icon, btn, window, page, copy_img, body = M.icon, M.btn, M.window, M.page, M.copy_img, M.body
short = D.short
RC = D.RARITY_COLOUR

M.SVG.update({
    "sword": '<path d="M14 4h6v6L9 21l-3-3z"/><path d="M5 14l5 5M3 21l3-3"/>',
    "pistol": '<path d="M3 8h16v4h-6l-1 3h-3l-1 4H4l1-7H3z"/><path d="M19 8v-2"/>',
    "fire": '<path d="M12 3c1 4 6 6 6 11a6 6 0 0 1-12 0c0-3 2-4 2-7 2 1 3 3 3 3s0-4 1-7z"/>',
    "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    "drop": '<path d="M12 3c3 5 6 8 6 12a6 6 0 0 1-12 0c0-4 3-7 6-12z"/>',
    "acid": '<path d="M9 3h6M10 3v5l-5 9a3 3 0 0 0 3 4h8a3 3 0 0 0 3-4l-5-9V3"/><circle cx="10" cy="15" r="1"/><circle cx="14" cy="17" r="1"/>',
    "portal": '<ellipse cx="12" cy="12" rx="6" ry="9"/><ellipse cx="12" cy="12" rx="2.5" ry="5"/>',
    "skull": '<circle cx="12" cy="11" r="7"/><path d="M9 21v-3M15 21v-3M12 21v-3"/><circle cx="9.5" cy="11" r="1.5"/><circle cx="14.5" cy="11" r="1.5"/>',
    "wave": '<path d="M2 9c3 0 3-3 5-3s3 3 5 3 3-3 5-3 3 3 5 3M2 16c3 0 3-3 5-3s3 3 5 3 3-3 5-3 3 3 5 3"/>',
    "trophy": '<path d="M7 4h10v4a5 5 0 0 1-10 0z"/><path d="M7 6H4a3 3 0 0 0 3 4M17 6h3a3 3 0 0 1-3 4M12 13v4M8 21h8M9 17h6"/>',
    "heart": '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>',
    "up": '<path d="M12 20V5M5 11l7-7 7 7"/>',
    "skip": '<path d="M4 6l7 6-7 6zM12 6l7 6-7 6z"/><path d="M20 5v14"/>',
    "eye": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
})
ESS_IC = {"Fire": "fire", "Lightning": "bolt", "Water": "drop", "Acid": "acid"}
ESS_COL = {"Fire": ("#FF7A1A", "#FFD23F"), "Lightning": ("#E6C800", "#7FDBFF"), "Water": ("#3DA9FF", "#BDF4FF"),
           "Acid": ("#4FC21E", "#86FF3D")}
BG_HUB = os.path.join(MODELS, "World_Redesign", "1_Concept", "Concept_main_hub.png")
BG_SIM = os.path.join(MODELS, "World_Redesign", "1_Concept", "Concept_sim_crystal.png")
BG_WILDS = os.path.join(MODELS, "World_Redesign", "1_Concept", "Concept_wilds_overview.png")
BG_CRATER = os.path.join(MODELS, "World_Redesign", "1_Concept", "Concept_wilds_crater.png")
BG_FROZEN = os.path.join(MODELS, "Update_v0.6", "2_Islands", "1_Concept", "Concept_frozen_peak.png")
BG_UPG = os.path.join(MODELS, "Update_v0.6", "3_Upgrader_and_Props", "concept", "Concept_Upgrader_Close.png")
BG_LABS = os.path.join(MODELS, "World_Redesign", "1_Concept", "Concept_main_labs.png")


def bg(path, name):
    return copy_img(path, name, 1688)


def find_art(patterns):
    for pat in patterns:
        hits = sorted(glob.glob(os.path.join(ROOT, pat), recursive=True))
        if hits:
            return hits[0]
    return None


def weapon_img(wid):
    p = find_art([f"5_Weapons_and_Props/icons/Icon_{wid}.png", f"5_Weapons_and_Props/**/Icon_{wid}.png"])
    return copy_img(p, f"Icon_{wid}.png", 200) if p else None


def ability_img(aid):
    p = find_art([f"4_VFX/icons/**/Icon_{aid}.png", f"4_VFX/**/Icon_{aid}.png", f"4_VFX/**/{aid}.png",
                  f"4_VFX/**/*{aid}*.png"])
    return copy_img(p, f"Icon_{aid}.png", 160) if p else None


def essence_img(ess):
    p = find_art([f"4_VFX/icons/**/Icon_Essence_{ess}.png", f"4_VFX/**/Icon_Essence_{ess}.png",
                  f"4_VFX/**/*Essence*{ess}*.png", f"4_VFX/**/Orb_{ess}*.png"])
    return copy_img(p, f"Icon_Essence_{ess}.png", 200) if p else None


def wtile(w, size=54, lvl=None, extra=""):
    """A weapon picture (helper B icon, or a stand-in)."""
    img = weapon_img(w["Id"])
    kind = "sword" if w["Id"].startswith("Sword") else "pistol"
    inner = (f'<img src="{img}" style="width:{size}px;height:{size}px;object-fit:contain">' if img else
             f'<div style="width:{size}px;height:{size}px;display:grid;place-items:center">'
             f'{icon(kind, int(size * .7), RC[w["Rarity"]], 2.4)}</div>')
    pips = ""
    if lvl:
        pips = '<div style="display:flex;gap:2px;justify-content:center">' + "".join(
            f'<i style="width:7px;height:7px;border-radius:2px;border:1.5px solid #302858;'
            f'background:{"#FFD23F" if i < lvl else "#E8D9B5"}"></i>' for i in range(5)) + "</div>"
    return inner + pips + extra


def ab_tile(ess, i, size=44, cd=None, locked=False, key=None, glow=False):
    aid = f"{ess}_{i + 1}"
    img = ability_img(aid)
    c1, c2 = ESS_COL[ess]
    inner = (f'<img src="{img}" style="width:{size - 6}px;height:{size - 6}px;object-fit:contain">' if img else
             icon(ESS_IC[ess], int(size * .55), "#fff", 2.6))
    cover = ""
    if cd:
        cover = (f'<div style="position:absolute;inset:0;border-radius:inherit;background:conic-gradient(rgba(20,16,40,.72) '
                 f'{cd[1]}%,transparent 0);display:grid;place-items:center;color:#fff;font-family:Fredoka;'
                 f'font-size:{int(size * .34)}px;text-shadow:0 1px 2px #000">{cd[0]}</div>')
    if locked:
        cover = (f'<div style="position:absolute;inset:0;border-radius:inherit;background:rgba(48,40,88,.75);'
                 f'display:grid;place-items:center;color:#fff;font-size:9px;text-align:center;line-height:1.05">'
                 f'{icon("lock", 14)}<span>{locked}</span></div>')
    k = (f'<div style="position:absolute;right:-5px;bottom:-5px;width:17px;height:17px;border-radius:5px;background:#fff;'
         f'border:2px solid #302858;font-family:Fredoka;font-size:10px;display:grid;place-items:center">{key}</div>'
         if key else "")
    g = "box-shadow:0 0 0 3px #fff,0 0 12px 4px " + c2 + ";" if glow else ""
    return (f'<div style="position:relative;width:{size}px;height:{size}px;border-radius:{size // 2}px;'
            f'background:radial-gradient(circle at 35% 30%,{c2},{c1});border:2.5px solid #302858;display:grid;'
            f'place-items:center;{g}">{inner}{cover}{k}</div>')


def chip(text, col="#302858", fs=10.5):
    return (f'<div class="chip" style="background:{col};font-size:{fs}px;height:22px">{text}</div>')


def stand_card(w, owned=None):
    col = RC[w["Rarity"]]
    o = (f'<div class="tag" style="background:#4FA83A">Lv {owned}</div>' if owned else "")
    return (f'<div class="card" style="border-color:{col};width:108px;height:132px">{o}'
            f'<div style="margin-top:2px">{wtile(w, 48)}</div><div class="nm" style="font-size:11.5px">{w["Name"]}</div>'
            f'<div class="odds" style="font-size:10px">Power <b style="color:#302858">{w["Power"]}</b></div>'
            f'<div class="num" style="font-size:13px;color:#302858;line-height:1.1">{w["Chance"] * 100:g}%</div>'
            f'<div class="rib" style="background:{col}">{w["Rarity"].upper()}</div></div>')


STANDS = {s["Id"]: s for s in D.weapons()}


# ------------------------------------------------------------------------------------------------ screens
def s01_sword_stand():
    s = STANDS["SwordStand1"]
    cards = "".join(stand_card(w, owned={"Rusty Blade": 3, "Bone Knife": 1}.get(w["Name"])) for w in s["Weapons"])
    body_html = f'''
    <div style="position:absolute;left:18px;top:56px;right:18px;display:flex;gap:8px;justify-content:center">{cards}</div>
    <div style="position:absolute;left:18px;top:200px;right:18px;display:flex;gap:10px;align-items:center;justify-content:center">
      {btn("Roll · " + short(s["Price"]) + " Biomass", "green", "dna", h=40, fs=15, w=230)}
      {btn("Claim free Rusty Blade", "gold", "gift", h=40, fs=14, w=230)}</div>
    <div style="position:absolute;left:24px;top:250px;right:24px;font-size:11px;color:#706894;text-align:center;line-height:1.35">
      Odds are shown before you pay. A weapon you already have goes up one level (max Lv 5, +8% damage each).<br>
      Swords work on every island. On main islands they break crystals; in the Wilds they hit monsters.</div>'''
    inner = window("Sword Stand · Crystal Field", "#FF9A46", "sword", 70, 14, 704, 300, body_html)
    inner += '''<div class="note" style="left:470px;top:322px;width:300px"><b>Same flow as an egg stand.</b> Pay, the reel
      spins (screen 02), the weapon drops into your bag. First visit: the free Rusty Blade button. Odds 60 / 28 / 9 / 2.7 / 0.3.</div>'''
    page("01_Sword_Stand", inner, bg=bg(BG_SIM, "bg_sim.jpg"), dim=True, blur=True)


def s02_weapon_roll():
    s = STANDS["SwordStand1"]
    ws = s["Weapons"]
    order = [0, 1, 0, 2, 0, 1, 3, 0, 1, 0]
    tiles = ""
    for k, i in enumerate(order):
        w = ws[i]
        sel = k == 6
        tiles += (f'<div style="flex:none;width:92px;height:104px;border-radius:14px;border:3px solid {RC[w["Rarity"]]};'
                  f'background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;'
                  f'{"transform:scale(1.12);box-shadow:0 0 0 4px #fff,0 0 22px 6px " + RC[w["Rarity"]] + ";z-index:2" if sel else "opacity:.85"}">'
                  f'{wtile(w, 56)}<div class="nm" style="font-family:Fredoka;font-size:10.5px">{w["Name"]}</div></div>')
    inner = f'''<div style="position:absolute;left:0;right:0;top:92px;height:150px;background:rgba(48,40,88,.82);
      border-top:3px solid #302858;border-bottom:3px solid #302858"></div>
    <div style="position:absolute;left:-150px;top:114px;display:flex;gap:10px">{tiles}</div>
    <div style="position:absolute;left:420px;top:78px;width:0;height:0;border-left:12px solid transparent;border-right:12px solid transparent;border-top:18px solid #FFD23F;transform:translateX(-12px)"></div>
    <div style="position:absolute;left:0;right:0;top:20px;text-align:center" class="title">
      <span style="font-size:30px;color:#fff;text-shadow:0 3px 0 #302858">Rolling...</span></div>
    <div style="position:absolute;left:0;right:0;top:262px;text-align:center">
      <div class="title" style="font-size:26px;color:{RC["Epic"]};text-shadow:0 2px 0 #302858">EPIC! Toxic Katana</div>
      <div style="color:#fff;font-size:13px;margin-top:2px;text-shadow:0 1px 0 #302858">Power 22 · hits for {short(22 * D.weapon_scale("Sword", 9))} at your level (Lv 9)</div>
      <div style="display:flex;gap:8px;justify-content:center;margin-top:8px">{btn("Equip", "green", "check", h=32)}{btn("Roll again", "blue", "dna", h=32)}</div></div>'''
    inner += '''<div class="note" style="left:604px;top:300px;width:220px"><b>Reel</b> like the Upgrader and Splicer reels
      (screen 17): 3.4 s, eases out, ticks per tile, a flash in the rarity colour behind the tile only.
      Reduced Motion: 0.8 s, no scale-up.</div>'''
    page("02_Weapon_Roll", inner, bg=bg(BG_SIM, "bg_sim.jpg"), dim=True, blur=True)


def s03_duplicate():
    w = STANDS["SwordStand1"]["Weapons"][0]
    inner = f'''<div class="win" style="left:262px;top:70px;width:320px;height:230px;text-align:center">
      <div class="title" style="font-size:22px;margin-top:14px">Duplicate!</div>
      <div style="display:flex;justify-content:center;margin-top:4px">{wtile(w, 76)}</div>
      <div class="title" style="font-size:16px">Rusty Blade</div>
      <div style="display:flex;gap:10px;justify-content:center;align-items:center;margin:6px 0">
        <div class="num" style="font-size:20px;color:#706894">Lv 3</div>{icon("arrow", 22, "#302858")}
        <div class="num" style="font-size:24px;color:#4FA83A">Lv 4</div></div>
      <div style="font-size:12px;color:#706894">+8% damage (now +24%)</div>
      <div style="margin-top:10px">{btn("Nice!", "green", h=32, w=120)}</div></div>
    <div class="note" style="left:600px;top:150px;width:200px"><b>At Lv 5</b> a duplicate gives DNA Shards instead:
      2 / 5 / 15 / 50 / 200 by rarity, x the stand number. Toast: "Max level! +10 DNA Shards".</div>'''
    page("03_Weapon_Duplicate", inner, bg=bg(BG_SIM, "bg_sim.jpg"), dim=True, blur=True)


def stat_row(ic, col, label, main, sub, right, h=58):
    return f'''<div style="display:flex;align-items:center;gap:10px;background:#fff;border:2.5px solid #302858;border-radius:14px;
      height:{h}px;padding:0 10px;margin-bottom:7px">
      <div style="width:40px;height:40px;border-radius:12px;background:{col};border:2.5px solid #302858;display:grid;place-items:center">{ic}</div>
      <div style="width:70px;font-family:Fredoka;font-size:14px">{label}</div>
      <div style="flex:1"><div class="title" style="font-size:15px">{main}</div><div style="font-size:10.5px;color:#706894">{sub}</div></div>
      <div style="text-align:right">{right}</div></div>'''


def s04_stats():
    L = 62
    sw = STANDS["SwordStand4"]["Weapons"][2]
    pi = STANDS["PistolStand2"]["Weapons"][1]
    swh = D.weapon_scale("Sword", L) * sw["Power"] * (1 + 0.08 * 1)
    pih = D.weapon_scale("Pistol", L) * pi["Power"]
    m = 37
    rows = stat_row(icon("sword", 24), RC["Rare"], "Sword", f'{sw["Name"]} <span style="color:{RC["Rare"]}">· Rare · Lv 2</span>',
                    f'Power {sw["Power"]} (+8%) · hits for {short(swh)}', f'<div class="num" style="font-size:18px">{short(swh * D.SWORD_HPS)}</div><div style="font-size:9px;color:#706894">damage / s</div>')
    rows += stat_row(icon("pistol", 24), RC["Uncommon"], "Pistol", f'{pi["Name"]} <span style="color:{RC["Uncommon"]}">· Uncommon · Lv 1</span>',
                     f'Power {pi["Power"]} · {short(pih)} a shot · 12 shots, 1.2 s reload', f'<div class="num" style="font-size:18px">{short(pih * D.PISTOL_HPS)}</div><div style="font-size:9px;color:#706894">damage / s</div>')
    bar = f'<div class="bar" style="width:150px;margin-top:3px"><i style="width:{(m - 30) / 15 * 100:.0f}%;background:linear-gradient(90deg,#FF7A1A,#FFD23F)"></i></div>'
    rows += stat_row(icon("fire", 24), "#FF7A1A", "Essence", f'Fire · Mastery {m}',
                     f'Next: Blaze Barrage (V) at 45 · +{m * 0.5:g}% ability damage{bar}',
                     '<div style="display:flex;gap:3px">' + "".join(ab_tile("Fire", i, 26, locked="" if i >= 3 else False) for i in range(5)) + '</div>', h=70)
    body_html = f'<div style="position:absolute;left:16px;right:16px;top:56px">{rows}</div>'
    inner = window("Stats", "#4FA8FF", "info", 150, 12, 544, 268, body_html)
    inner += f'''<div class="note" style="left:150px;top:296px;width:540px"><b>New rows</b> under the old stats: Sword, Pistol
      (Wild islands only: shows "Wilds only" on main islands) and Essence. "Hits for" = the real hit at your level
      (Balance.WeaponHit), so it grows when you level up. Player level here: {L}.</div>'''
    page("04_Stats_Weapons_Essence", inner, bg=bg(BG_HUB, "bg_hub.jpg"), dim=True, blur=True)


def s05_portal_loadout():
    owned_sw = [(STANDS["SwordStand3"]["Weapons"][1], 2, True), (STANDS["SwordStand3"]["Weapons"][0], 5, False),
                (STANDS["SwordStand2"]["Weapons"][3], 1, False), (STANDS["SwordStand1"]["Weapons"][0], 5, False)]
    owned_pi = [(STANDS["PistolStand1"]["Weapons"][2], 3, True), (STANDS["PistolStand1"]["Weapons"][0], 5, False)]

    def lst(items):
        out = ""
        for w, lv, eq in items:
            ring = "box-shadow:0 0 0 3px #fff,0 0 0 6px #7ED957;" if eq else ""
            out += (f'<div style="width:86px;height:96px;border-radius:12px;border:3px solid {RC[w["Rarity"]]};background:#fff;'
                    f'display:flex;flex-direction:column;align-items:center;position:relative;{ring}">'
                    f'{"<div class=tag style=background:#4FA83A>ON</div>" if eq else ""}{wtile(w, 46, lv)}'
                    f'<div class="nm" style="font-family:Fredoka;font-size:10px;text-align:center;line-height:1.05;margin-top:2px">{w["Name"]}</div></div>')
        return out
    body_html = f'''
    <div style="position:absolute;left:18px;top:54px;font-family:Fredoka;font-size:14px">{icon("sword", 16, "#302858")} Sword</div>
    <div style="position:absolute;left:18px;top:76px;display:flex;gap:7px">{lst(owned_sw)}</div>
    <div style="position:absolute;left:400px;top:54px;font-family:Fredoka;font-size:14px">{icon("pistol", 16, "#302858")} Pistol</div>
    <div style="position:absolute;left:400px;top:76px;display:flex;gap:7px">{lst(owned_pi)}</div>
    <div style="position:absolute;left:18px;top:186px;right:18px;display:flex;align-items:center;gap:10px">
      <div style="flex:1;font-size:11px;color:#706894;line-height:1.35">Your sword and pistol are equipped when you go through.
      Tap one to switch. Back on the main islands your old loadout returns.</div>
      {btn("Enter Frozen Wild", "teal", "portal", h=40, fs=15, w=220)}</div>'''
    inner = window("Portal · Frozen Wild", "#46C2C6", "portal", 96, 40, 652, 250, body_html)
    inner += '''<div class="note" style="left:96px;top:306px;width:330px"><b>Portal screen</b> gets a loadout strip. Best weapon
      is pre-selected the first time; the last choice is kept (profile.weapons.equippedSword / equippedPistol).</div>'''
    page("05_Portal_Loadout", inner, bg=bg(BG_FROZEN, "bg_frozen.jpg"), dim=True, blur=True)


def combat_hud(weapon="sword", ammo=None, ess="Fire", m=37, cds=None, boss=None, extra=""):
    cds = cds or {}
    unl = sum(1 for u in D.MASTERY["Unlocks"] if m >= u)
    keys = ["Z", "X", "C", "V", "F"]
    # ability buttons in an arc left of the attack button (mobile), keys shown for PC
    pos = [(642, 300), (630, 246), (660, 196), (716, 172), (770, 178)]
    abil = ""
    for i in range(5):
        lock = False if i < unl else f"{D.MASTERY['Unlocks'][i]}"
        abil += (f'<div style="position:absolute;left:{pos[i][0]}px;top:{pos[i][1]}px">'
                 f'{ab_tile(ess, i, 46, cd=cds.get(i), locked=lock, key=keys[i])}</div>')
    atk_ic = icon("sword" if weapon == "sword" else "pistol", 30)
    atk = f'''<div style="position:absolute;left:712px;top:242px;width:110px;height:110px;border-radius:50%;
      background:#FF6B6B;border:3px solid #302858;box-shadow:0 4px 0 #C94545;display:grid;place-items:center;color:#fff;
      font-family:Fredoka;font-size:12px;text-align:center;line-height:1.1">{atk_ic}<span>{"ATTACK<br><span style='font-size:9px'>hold = heavy</span>" if weapon == "sword" else "SHOOT"}</span></div>'''
    swap = f'''<div style="position:absolute;left:600px;top:350px;display:flex;gap:5px">
      <div class="tile" style="position:relative;width:44px;height:32px;background:{"#FF9A46" if weapon == "sword" else "#302858"};border-radius:10px">{icon("sword", 16)}</div>
      <div class="tile" style="position:relative;width:44px;height:32px;background:{"#4FA8FF" if weapon == "pistol" else "#302858"};border-radius:10px">{icon("pistol", 16)}</div></div>'''
    am = ""
    if ammo:
        am = f'''<div style="position:absolute;left:736px;top:356px;background:#302858;color:#fff;border-radius:10px;padding:1px 8px;
          font-family:Fredoka;font-size:13px;border:2px solid #1d1838">{ammo}</div>'''
    pets = "".join(f'''<div style="display:flex;align-items:center;gap:4px;margin-bottom:4px"><img src="{body(n)}" style="width:26px;height:26px;object-fit:contain">
      <div class="bar" style="width:70px;height:9px;border-width:1.5px"><i style="width:{h}%;background:#7ED957"></i></div></div>'''
                   for n, h in (("Griffin", 82), ("Wolf", 64), ("Frog", 91)))
    pets = f'<div style="position:absolute;left:10px;top:130px;background:rgba(48,40,88,.55);border-radius:10px;padding:5px">{pets}</div>'
    return abil + atk + swap + am + pets + extra


def dmg(x, y, t, big=False, col="#fff"):
    fs = 22 if big else 15
    return (f'<div class="num" style="position:absolute;left:{x}px;top:{y}px;font-size:{fs}px;color:{col};'
            f'-webkit-text-stroke:2px #302858;paint-order:stroke;text-shadow:0 2px 0 #302858">{t}</div>')


def s06_wilds_sword():
    L = 62
    hit = D.weapon_scale("Sword", L) * 270 * 1.08
    extra = dmg(330, 150, short(hit)) + dmg(372, 128, short(hit)) + dmg(350, 96, short(hit * 1.5), True, "#FFD23F")
    extra += '''<div class="note" style="left:150px;top:330px;width:420px"><b>Wilds HUD (phone).</b> Attack button: tap = combo
      (hit 3 is a wide arc), hold 0.6 s = heavy. Z X C V F abilities sit around it (5 touch buttons; keys on PC).
      Cooldown = dark sweep + seconds. Locked ones show the mastery they open at. Swap sword / pistol bottom left of the
      ring (Q on PC). Damage numbers are pooled; big hits are bigger and gold.</div>'''
    inner = combat_hud("sword", cds={1: ("5", 62), 2: ("9", 80)}, extra=extra)
    page("06_Wilds_HUD_Sword", inner, bg=bg(BG_FROZEN, "bg_frozen.jpg"))


def s07_wilds_pistol():
    L = 62
    shot = D.weapon_scale("Pistol", L) * 138
    ret = '''<div style="position:absolute;left:372px;top:120px;width:64px;height:64px;border-radius:50%;border:3px solid #FF3B5C;
      box-shadow:0 0 0 2px #fff"><div style="position:absolute;left:28px;top:-10px;width:3px;height:14px;background:#FF3B5C"></div>
      <div style="position:absolute;left:28px;bottom:-10px;width:3px;height:14px;background:#FF3B5C"></div>
      <div style="position:absolute;top:28px;left:-10px;height:3px;width:14px;background:#FF3B5C"></div>
      <div style="position:absolute;top:28px;right:-10px;height:3px;width:14px;background:#FF3B5C"></div></div>'''
    extra = ret + dmg(430, 110, short(shot)) + dmg(446, 88, short(shot))
    extra += '''<div style="position:absolute;left:700px;top:200px;width:0"></div>
      <div class="note" style="left:150px;top:300px;width:400px"><b>Pistol.</b> 3 shots a second, 12 in the magazine, 1.2 s
      reload (ring fills around the button). Touch: lock-on to the nearest enemy in front (14 degrees assist, 60 studs);
      the red ring marks the locked target. Only on Wild islands.</div>'''
    inner = combat_hud("pistol", ammo="7 / 12", ess="Water", m=48, cds={0: ("2", 40)}, extra=extra)
    page("07_Wilds_HUD_Pistol", inner, bg=bg(BG_FROZEN, "bg_frozen.jpg"))


def s08_essence_shop():
    bio, sh = 1.24e9, 5040
    cost_b, cost_s = max(bio * 0.25, D.ESSENCE_SPIN["MinBiomass"]), max(sh * 0.25, D.ESSENCE_SPIN["MinShards"])
    orbs = ""
    for e in D.ESSENCE_ODDS:
        img = essence_img(e)
        c1, c2 = ESS_COL[e]
        pic = (f'<img src="{img}" style="width:64px;height:64px;object-fit:contain">' if img else
               f'<div style="width:64px;height:64px;border-radius:50%;background:radial-gradient(circle at 35% 30%,{c2},{c1});'
               f'border:3px solid #302858;display:grid;place-items:center">{icon(ESS_IC[e], 32)}</div>')
        orbs += (f'<div style="width:118px;height:132px;border-radius:14px;border:3px solid {c1};background:#fff;display:flex;'
                 f'flex-direction:column;align-items:center;justify-content:center;gap:3px">{pic}'
                 f'<div class="title" style="font-size:15px">{e}</div><div class="num" style="font-size:13px;color:#706894">25%</div></div>')
    body_html = f'''
    <div style="position:absolute;left:18px;right:18px;top:56px;display:flex;gap:10px;justify-content:center">{orbs}</div>
    <div style="position:absolute;left:18px;right:18px;top:200px;display:flex;gap:12px;align-items:center;justify-content:center">
      <div style="background:#fff;border:2.5px solid #302858;border-radius:12px;padding:5px 10px;font-size:11.5px;line-height:1.35">
        Spin cost: <b>25% of your Biomass</b> and <b>25% of your DNA Shards</b><br>
        Now: <span class="num" style="font-size:14px;color:#4FA83A">{short(cost_b)}</span> Biomass +
        <span class="num" style="font-size:14px;color:#6E4FC9">{short(cost_s)}</span> DNA Shards
        <span style="color:#706894">(at least 10K and 50)</span></div>
      {btn("Spin", "purple", "dna", h=44, fs=17, w=130)}</div>
    <div style="position:absolute;left:18px;right:18px;top:262px;text-align:center;font-size:11px;color:#706894">
      You have: <b style="color:#FF7A1A">Fire</b> (mastery 37). Spinning can replace it: you will be asked first.</div>'''
    inner = window("Essence Shop · Mutant Arena", "#A27BFF", "flask", 96, 12, 652, 290, body_html)
    inner += '''<div class="note" style="left:96px;top:316px;width:500px"><b>Costs are live:</b> 25% of what you hold right now,
      so the button text updates when Biomass changes. Odds shown before paying. The server rolls, the client plays the
      reel (screen 17 style) over the 4 orbs.</div>'''
    page("08_Essence_Shop", inner, bg=bg(BG_CRATER, "bg_crater.jpg"), dim=True, blur=True)


def s09_essence_confirm():
    inner = f'''<div class="win" style="left:232px;top:60px;width:380px;height:250px;text-align:center">
      <div class="title" style="font-size:21px;margin-top:14px">Replace your Essence?</div>
      <div style="display:flex;gap:16px;justify-content:center;align-items:center;margin:10px 0">
        {ab_tile("Fire", 0, 64)}<div>{icon("arrow", 28, "#302858")}</div>
        <div style="width:64px;height:64px;border-radius:32px;background:#E8D9B5;border:2.5px dashed #706894;display:grid;place-items:center;font-family:Fredoka;font-size:26px;color:#706894">?</div></div>
      <div style="font-size:12px;line-height:1.4;padding:0 18px">If you get a <b>different</b> Essence, it replaces <b style="color:#FF7A1A">Fire</b>.
      Your Fire mastery (37) is kept for later. Get <b>Fire</b> again: you keep it and get +5 mastery.</div>
      <div style="display:flex;gap:10px;justify-content:center;margin-top:12px">{btn("Cancel", "white", h=34, w=120)}{btn("Spin", "purple", "dna", h=34, w=140)}</div></div>
    <div class="note" style="left:630px;top:140px;width:190px"><b>Default</b> (spec): 1 slot + confirm. Mastery per type is
      kept in profile.essence.masteryByType (Config: KeepMasteryPerType), so a re-spin is never a total loss.</div>'''
    page("09_Essence_Confirm", inner, bg=bg(BG_CRATER, "bg_crater.jpg"), dim=True, blur=True)


def s10_mastery_toast():
    inner = combat_hud("sword", ess="Water", m=45, extra="")
    inner += f'''<div style="position:absolute;left:222px;top:24px;width:400px;height:70px;border-radius:16px;background:#FFF6DF;
      border:3px solid #302858;box-shadow:0 4px 0 rgba(48,40,88,.35);display:flex;align-items:center;gap:12px;padding:0 12px">
      {ab_tile("Water", 3, 50, glow=True)}<div><div class="title" style="font-size:17px">Mastery 45! New: Water Orbs</div>
      <div style="font-size:11px;color:#706894">Press V (or the new button). 4 orbs circle you; let go to fire them.</div></div></div>
    <div class="note" style="left:222px;top:104px;width:400px"><b>Toast</b> 4 s, slides down, no flash. The new button
      pulses 3 times (Reduced Motion: a still glow ring).</div>'''
    page("10_Mastery_Unlock", inner, bg=bg(BG_FROZEN, "bg_frozen.jpg"))


def boss_bar(name, lvl, pct, phase, enrage=False, share=None):
    marks = "".join(f'<div style="position:absolute;left:{p}%;top:-3px;bottom:-3px;width:3px;background:#302858"></div>' for p in (60, 25))
    col = "#FF3B5C" if not enrage else "linear-gradient(90deg,#FF3B5C,#FF9A46,#FF3B5C)"
    sh = (f'<div class="chip" style="background:{"#4FA83A" if share >= 5 else "#706894"};position:absolute;right:0;top:-26px">'
          f'Your share {share}%{" · reward ✓" if share >= 5 else " · need 5%"}</div>') if share is not None else ""
    sh = sh.replace("right:0;top:-26px", "right:0;top:44px")
    return f'''<div style="position:absolute;left:182px;top:12px;width:480px">
      <div style="display:flex;justify-content:space-between;align-items:end">
        <div class="title" style="font-size:17px;color:#fff;text-shadow:0 2px 0 #302858">{name} <span style="font-size:12px">Lv {lvl}</span></div>
        <div class="num" style="color:#fff;font-size:13px;text-shadow:0 1px 0 #302858">Phase {phase} of 3{" · ENRAGED" if enrage else ""}</div></div>
      <div style="position:relative;height:18px;border-radius:9px;background:#302858;border:2.5px solid #1d1838;margin-top:2px">
        <div style="position:absolute;left:0;top:0;bottom:0;width:{pct}%;border-radius:7px;background:{col}"></div>{marks}</div>{sh}</div>'''


def s11_boss_intro():
    inner = f'''<div style="position:absolute;left:0;right:0;top:120px;height:120px;background:linear-gradient(90deg,transparent,rgba(48,40,88,.88) 20%,rgba(48,40,88,.88) 80%,transparent)"></div>
      <div style="position:absolute;left:0;right:0;top:132px;text-align:center">
        <div style="color:#FFD23F;font-family:Fredoka;font-size:13px;letter-spacing:3px">BOSS · FERAL WILDS · LV 65</div>
        <div class="title" style="font-size:52px;color:#fff;letter-spacing:2px;text-shadow:0 4px 0 #FF3B5C,0 6px 0 #302858">THE STORM TYRANT</div>
        <div style="color:#d8d2ff;font-size:12px">Watch the red marks on the ground!</div></div>
      <div class="note" style="left:20px;top:296px;width:520px"><b>Intro, 2.5 s</b> (boss can't be hit): banner slides in, roar,
      camera shake 0.6 s (none with Reduced Motion), then the health bar (screen 12) drops in. The camera never leaves the
      player. Big Goo, the Colossi and all 12 bosses use it.</div>'''
    page("11_Boss_Intro", inner, bg=bg(BG_WILDS, "bg_wilds.jpg"))


def s12_boss_fight():
    tel = '''<div style="position:absolute;left:300px;top:200px;width:180px;height:70px;border-radius:50%;border:3px solid #FF3B3B;
        background:radial-gradient(ellipse,rgba(255,59,59,.45) 55%,rgba(255,59,59,.15) 56%)"></div>
      <div style="position:absolute;left:470px;top:150px;width:240px;height:36px;transform:rotate(14deg);border:3px solid #FF3B3B;
        background:linear-gradient(90deg,rgba(255,59,59,.45) 62%,rgba(255,59,59,.12) 62%)"></div>'''
    inner = boss_bar("The Storm Tyrant", 65, 22, 3, enrage=True, share=14) + tel + combat_hud("sword", cds={0: ("1", 20)})
    inner += '''<div class="note" style="left:20px;top:320px;width:540px"><b>Phase marks</b> at 60% and 25%. At each mark:
      1.5 s roar + push-back (no damage), new attacks, faster. Phase 3 = ENRAGED (red-orange bar, enrage aura). Red ground
      marks fill from the centre over 0.8-1.2 s, then hit. Colour-blind option: striped marks. Share chip: 5% or more of the
      damage = full reward.</div>'''
    page("12_Boss_Fight", inner, bg=bg(BG_WILDS, "bg_wilds.jpg"))


def s13_arena_hud():
    inner = f'''<div style="position:absolute;left:250px;top:10px;width:344px;height:54px;border-radius:14px;background:rgba(48,40,88,.85);
      border:2.5px solid #1d1838;display:flex;align-items:center;justify-content:space-around;color:#fff">
      <div style="text-align:center"><div style="font-size:9px;color:#c9c3ee">WAVE</div><div class="num" style="font-size:24px;line-height:1">7</div></div>
      <div style="text-align:center"><div style="font-size:9px;color:#c9c3ee">LEFT</div><div class="num" style="font-size:20px;line-height:1">6 / 12</div></div>
      <div style="text-align:center"><div style="font-size:9px;color:#c9c3ee">BEST</div><div class="num" style="font-size:20px;line-height:1">14</div></div>
      <div style="text-align:center"><div style="font-size:9px;color:#c9c3ee">COINS</div><div class="num" style="font-size:20px;line-height:1;color:#FFD23F">23</div></div></div>
      <div style="position:absolute;left:330px;top:70px">{chip(icon("up", 12) + " Low gravity", "#7A6CF0", 11)}</div>
      <div style="position:absolute;right:8px;top:70px;background:rgba(48,40,88,.75);border-radius:10px;padding:5px 8px;color:#fff;font-size:10.5px;line-height:1.5">
        Party (3) · HP x2.4<br>{icon("heart", 10, "#FF6B6B")} You<br>{icon("heart", 10, "#FF6B6B")} Nika<br>{icon("heart", 10, "#706894")} Lasha (out)</div>'''
    inner += combat_hud("sword", ess="Lightning", m=22)
    inner += '''<div class="note" style="left:20px;top:320px;width:540px"><b>Monster Arena.</b> Waves from 4 gates. Every 5th
      wave a mini-boss. Event chip shows this wave's twist (low gravity, lava floor, double damage, fog). Co-op: enemy HP x
      players^0.8 (shown in the party box). A player at 0 HP is out until the run ends (unless a Second Wind card).</div>'''
    page("13_Monster_Arena_HUD", inner, bg=bg(BG_CRATER, "bg_crater.jpg"))


def s14_arena_break():
    cards = ""
    for nm, ic, col, txt, cost in (("Sharpen", "sword", "#FF9A46", "+10% damage this run", 10),
                                   ("Second Wind", "heart", "#FF6B6B", "Come back once at 50% HP", 18),
                                   ("Pet Frenzy", "dna", "#7ED957", "Pets +20% damage this run", 12)):
        cards += f'''<div style="width:150px;height:160px;border-radius:16px;border:3px solid #302858;background:#fff;display:flex;flex-direction:column;align-items:center;gap:5px;padding-top:10px">
          <div style="width:52px;height:52px;border-radius:14px;background:{col};border:2.5px solid #302858;display:grid;place-items:center">{icon(ic, 28)}</div>
          <div class="title" style="font-size:15px">{nm}</div><div style="font-size:10.5px;color:#706894;text-align:center;padding:0 8px">{txt}</div>
          {btn(f"{cost} coins", "gold", h=28, w=110)}</div>'''
    body_html = f'''<div style="position:absolute;left:0;right:0;top:56px;display:flex;gap:12px;justify-content:center">{cards}</div>
      <div style="position:absolute;left:0;right:0;top:228px;display:flex;gap:10px;justify-content:center;align-items:center">
        <div style="font-size:12px">You have <b class="num" style="color:#E0A21B;font-size:15px">23</b> coins · everyone healed 35%</div>
        {btn("Ready (7)", "green", "check", h=32, w=120)}</div>'''
    inner = window("Break · next: wave 8", "#46C2C6", "timer", 140, 30, 564, 280, body_html)
    inner += '''<div class="note" style="left:140px;top:322px;width:560px"><b>10 s break</b> between waves: heal 35%, 3 random
      cards (Heal, Sharpen, Swift, Tough, Second Wind, Pet Frenzy) bought with Arena Coins earned this run. Ready =
      skip the rest of the break when everyone is ready.</div>'''
    page("14_Arena_Break_Shop", inner, bg=bg(BG_CRATER, "bg_crater.jpg"), dim=True, blur=True)


def s15_arena_results():
    rows = "".join(f'''<div style="display:flex;align-items:center;gap:8px;height:24px;padding:0 8px;border-radius:8px;background:{"#FFF0B8" if i == 3 else "#fff"};margin-bottom:3px;font-size:12px">
      <div class="num" style="width:22px">{i + 1}</div><div style="flex:1">{n}</div><div class="num">wave {w}</div></div>'''
                   for i, (n, w) in enumerate((("ToxicTitan", 41), ("geneQueen", 38), ("Lukas_77", 33), ("You", 27),
                                               ("mutantmaker", 26), ("bloop", 24))))
    body_html = f'''<div style="position:absolute;left:18px;top:56px;width:260px">
        <div class="title" style="font-size:16px">Run over · wave 27</div>
        <div style="font-size:12px;line-height:1.6;margin-top:4px">New best! (was 14)<br>
        Biomass <b class="num" style="color:#4FA83A">+2.1B</b><br>DNA Shards <b class="num" style="color:#6E4FC9">+20</b><br>XP <b class="num">+86K</b></div>
        <div style="margin-top:10px;display:flex;gap:8px">{btn("Again", "green", h=32)}{btn("Leave", "white", h=32)}</div></div>
      <div style="position:absolute;left:300px;top:54px;right:16px">
        <div style="font-family:Fredoka;font-size:14px;margin-bottom:4px">{icon("trophy", 15, "#302858")} Best wave (all time)</div>{rows}</div>'''
    inner = window("Monster Arena", "#FF6B6B", "trophy", 120, 30, 604, 280, body_html)
    inner += '''<div class="note" style="left:120px;top:322px;width:600px"><b>Rewards</b> per wave cleared (paid at the end,
      also if you leave). Leaderboard = profile.monsterArena.bestWave (OrderedDataStore, top 50). Co-op runs count for
      every member.</div>'''
    page("15_Arena_Results", inner, bg=bg(BG_CRATER, "bg_crater.jpg"), dim=True, blur=True)


REEL_COL = {"Common": "#9EA3B8", "Uncommon": "#5CC23A", "Rare": "#4FA8FF", "Epic": "#A27BFF", "Legendary": "#FFB020"}


def reel(outcomes, result, label_fn=lambda o: o.upper(), y=110, win_w=704):
    """A strip of rarity tiles; the result tile sits under the pointer in the middle of the window."""
    import random
    rnd = random.Random(3)
    seq = [rnd.choice(outcomes[:2] if len(outcomes) > 2 else outcomes) for _ in range(11)]
    mid = 5
    seq[mid] = result
    seq[3] = outcomes[min(2, len(outcomes) - 1)]
    step, tw = 104, 96
    centre = win_w // 2
    start = centre - (mid * step + tw // 2) - 30
    tiles = ""
    for k, o in enumerate(seq):
        sel = k == mid
        c = REEL_COL.get(o, "#46C2C6")
        tiles += (f'<div style="flex:none;width:{tw}px;height:84px;border-radius:14px;border:3px solid #302858;background:{c};'
                  f'display:grid;place-items:center;color:#fff;font-family:Fredoka;font-size:13px;text-shadow:0 1px 0 rgba(0,0,0,.3);'
                  f'{"transform:scale(1.1);box-shadow:0 0 0 4px #fff,0 0 22px 6px " + c + ";z-index:2" if sel else "opacity:.8"}">'
                  f'{label_fn(o)}</div>')
    return (f'<div style="position:absolute;left:30px;right:30px;top:{y}px;height:110px;border-radius:16px;background:#302858;overflow:hidden">'
            f'<div style="position:absolute;left:{start}px;top:13px;display:flex;gap:{step - tw}px">{tiles}</div></div>'
            f'<div style="position:absolute;left:{centre - 12}px;top:{y - 14}px;width:0;height:0;border-left:12px solid transparent;'
            f'border-right:12px solid transparent;border-top:18px solid #FFD23F;z-index:3"></div>')


def s16_upgrader_reel():
    ex = D.SPINS["Upgrader"]["Example"]
    odds = " · ".join(f'<span style="color:{REEL_COL[k]}">{k} {v * 100:g}%</span>' for k, v in ex.items())
    body_html = reel(list(ex), "Epic", y=80) + f'''
      <div style="position:absolute;left:0;right:0;top:204px;text-align:center;font-size:11.5px">{odds}
      <span style="color:#706894">(example: the reel uses the live Upgrader odds)</span></div>
      <div style="position:absolute;left:0;right:0;top:226px;text-align:center" class="title"><span style="font-size:22px;color:{REEL_COL["Epic"]};text-shadow:0 2px 0 #302858">EPIC upgrade!</span></div>'''
    inner = window("Upgrader", "#46C2C6", "up", 70, 20, 704, 290, body_html)
    inner += '''<div class="note" style="left:70px;top:322px;width:700px"><b>Reel spin (item 12).</b> Server rolls first, then
      the client builds 48 tiles with the same odds, puts the result at tile 42 and scrolls there in 3.4 s (Quint out, a
      small overshoot back), tick per tile with rising pitch, flash behind the result tile. Reduced Motion: 0.8 s.</div>'''
    page("16_Upgrader_Reel", inner, bg=bg(BG_UPG, "bg_upgrader.jpg"), dim=True, blur=True)


def s17_free_skips():
    body_html = f'''<div style="position:absolute;left:24px;right:24px;top:60px;text-align:center">
      <div style="font-size:13px;color:#706894">Upgrader cooling down</div>
      <div class="num" style="font-size:40px">42:17</div>
      <div style="display:flex;gap:10px;justify-content:center;margin-top:8px">
        {btn("Quick Skip · free", "green", "skip", h=40, fs=15, w=210)}
        {btn("Skip · 19", "white", "skip", h=40, fs=14, w=150, extra=";opacity:.55")}</div>
      <div style="margin-top:10px;display:inline-flex;gap:14px;background:#fff;border:2.5px solid #302858;border-radius:12px;padding:6px 14px;font-size:13px">
        <span>Free skips: <b class="num" style="font-size:16px;color:#4FA83A">2/3</b></span>
        <span style="color:#706894">Refills in <b class="num" style="color:#302858">14:22:05</b></span></div></div>'''
    inner = window("Upgrader", "#46C2C6", "up", 182, 30, 480, 270, body_html)
    inner += '''<div class="note" style="left:182px;top:316px;width:480px"><b>Item 13.</b> 3 free Quick Skips per 24 h, rolling
      from the first use (upgrader.freeSkips, upgrader.freeSkipsResetAt). Free first; the 19 R$ button is dimmed while a
      free skip is left. At 3/3 the refill line is hidden.</div>'''
    page("17_Upgrader_Free_Skips", inner, bg=bg(BG_UPG, "bg_upgrader.jpg"), dim=True, blur=True)


def s18_splicer_reel():
    panel = [("Rare", 52), ("Epic", 30), ("Legendary", 14), ("Mythic", 4)]
    col = {"Rare": "#4FA8FF", "Epic": "#A27BFF", "Legendary": "#FFB020", "Mythic": "#FF4F7B"}
    REEL_COL.update(col)
    side = "".join(f'<div style="display:flex;justify-content:space-between;font-size:12px;margin-bottom:3px"><span style="color:{col[n]}">{n}</span><b class="num">{p}%</b></div>' for n, p in panel)
    body_html = reel([p[0] for p in panel], "Legendary", y=70) + f'''
      <div style="position:absolute;left:30px;top:192px;width:200px;background:#fff;border:2.5px solid #302858;border-radius:12px;padding:4px 10px;line-height:1.05">
        <div style="font-family:Fredoka;font-size:12px;margin-bottom:3px">Side panel odds</div>{side}</div>
      <div style="position:absolute;left:260px;top:206px;width:400px;font-size:11.5px;line-height:1.4">The reel holds exactly the
      outcomes and odds of the side panel (example numbers here). The server rolls with that same table.
      <div class="title" style="font-size:20px;color:#FFB020;text-shadow:0 2px 0 #302858;margin-top:6px">LEGENDARY child!</div></div>'''
    inner = window("Splicer", "#A27BFF", "dna", 70, 20, 704, 290, body_html)
    inner += '''<div class="note" style="left:70px;top:322px;width:520px"><b>Item 14.</b> Same reel as the Upgrader. Note:
      Update 2 had planned to replace the Splicer; the owner's live game still has it, so this applies to the live Splicer.</div>'''
    page("18_Splicer_Reel", inner, bg=bg(BG_LABS, "bg_labs.jpg"), dim=True, blur=True)


def s19_garden_wander():
    import random
    random.seed(7)
    pts = []
    while len(pts) < 14:
        p = (random.uniform(70, 600), random.uniform(80, 320))
        if 210 < p[0] < 330 and 150 < p[1] < 230:
            continue
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 70 ** 2 for q in pts):
            pts.append(p)
    names = ["Wolf", "Frog", "Griffin", "Blob", "Crab", "Owl", "Spider", "Cobra", "Bat", "Mammoth", "Kitsune",
             "Jellyfish", "Rat", "Unicorn"]
    dots = "".join(f'''<img src="{body(n)}" style="position:absolute;left:{x - 18}px;top:{y - 18}px;width:36px;height:36px;object-fit:contain">
      <div style="position:absolute;left:{x - 34}px;top:{y - 34}px;width:68px;height:68px;border-radius:50%;border:1.5px dashed rgba(48,40,88,.35)"></div>'''
                   for (x, y), n in zip(pts, names))
    a = pts[0]
    path = f'''<svg style="position:absolute;left:0;top:0" width="844" height="390"><path d="M{a[0]} {a[1]} Q {a[0] + 60} {a[1] - 50} {a[0] + 110} {a[1] - 10}"
      stroke="#302858" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/><circle cx="{a[0] + 110}" cy="{a[1] - 10}" r="6" fill="#FFD23F" stroke="#302858" stroke-width="2"/></svg>'''
    inner = f'''<div style="position:absolute;left:40px;top:50px;width:600px;height:300px;border-radius:22px;background:#9BD47A;border:3px solid #302858"></div>
      <div style="position:absolute;left:210px;top:150px;width:120px;height:80px;border-radius:12px;background:#C9B48A;border:2.5px solid #302858;display:grid;place-items:center;font-size:11px">path / prop<br>(avoided)</div>
      {dots}{path}
      <div class="title" style="position:absolute;left:40px;top:12px;font-size:20px;color:#fff;text-shadow:0 2px 0 #302858">Garden wander (top view)</div>
      <div class="note" style="left:654px;top:52px;width:178px"><b>Spread:</b> spawn points by Poisson-disc over the whole garden,
      at least 6 studs apart (dashed rings). Never on paths, pedestals or walls (2-stud margin).</div>
      <div class="note" style="left:654px;top:146px;width:178px"><b>Loop:</b> pick a point 6-18 studs away, walk there (Walk,
      speed-matched), idle 2-6 s (Idle, 35% Fidget, 8% Happy; looks at a player within 14 studs), repeat.</div>
      <div class="note" style="left:654px;top:252px;width:178px"><b>No clumps:</b> steer away from any mutant closer than 4 studs.
      All client-side, 15 Hz, LOD0 animates fully.</div>'''
    page("19_Garden_Wander", inner, bg=bg(BG_LABS, "bg_labs.jpg"), dim=True)


def s20_pet_follow():
    cx, cy = 300, 200
    import math
    rings = ""
    for n, angs in D.PET_FOLLOW["Slots"].items():
        pass
    angs = D.PET_FOLLOW["Slots"]["3"]
    pets = ["Wolf", "Griffin", "Frog"]
    for a, n in zip(angs, pets):
        r = 5 * 18
        x = cx + r * math.sin(math.radians(a))
        y = cy - r * math.cos(math.radians(a))
        rings += f'<img src="{body(n)}" style="position:absolute;left:{x - 22}px;top:{y - 22}px;width:44px;height:44px;object-fit:contain">'
    inner = f'''<div style="position:absolute;left:60px;top:40px;width:480px;height:320px;border-radius:22px;background:#BFE4F5;border:3px solid #302858"></div>
      <div style="position:absolute;left:{cx - 72}px;top:{cy - 72}px;width:144px;height:144px;border-radius:50%;border:2px dashed #302858"></div>
      <div style="position:absolute;left:{cx - 108}px;top:{cy - 108}px;width:216px;height:216px;border-radius:50%;border:2px dashed #706894"></div>
      <div style="position:absolute;left:{cx - 14}px;top:{cy - 14}px;width:28px;height:28px;border-radius:50%;background:#FF9A46;border:3px solid #302858"></div>
      <div style="position:absolute;left:{cx - 6}px;top:{cy - 60}px;width:0;height:0;border-left:8px solid transparent;border-right:8px solid transparent;border-bottom:26px solid #FF9A46"></div>
      <div style="position:absolute;left:{cx + 18}px;top:{cy - 66}px;font-size:10px">facing</div>
      {rings}
      <div class="title" style="position:absolute;left:60px;top:8px;font-size:20px;color:#fff;text-shadow:0 2px 0 #302858">Pets follow (top view, 3 pets)</div>
      <div class="note" style="left:560px;top:44px;width:268px"><b>Slots</b> 4-6 studs from the player: 1 pet behind (180°);
      2: 140° / 220°; 3: 180° / 125° / 235°; 4: 150° / 210° / 105° / 255°.</div>
      <div class="note" style="left:560px;top:118px;width:268px"><b>Moving:</b> spring to the slot (4 Hz), up to 1.25x the player's
      speed; Walk below 1.35x its walk speed, Run above, playback = speed / natural speed (0.6-1.6), 0.15 s blends.
      Turn at most 540°/s.</div>
      <div class="note" style="left:560px;top:214px;width:268px"><b>Stopped:</b> settle, face the player's way after 1.5 s, Idle
      with a small bob. Happy on equip and level-up, 20% every 6 s while idle. Jump 0.15 s after the player if within 8
      studs. More than 60 studs away: teleport to the slot.</div>'''
    page("20_Pet_Follow", inner, bg=bg(BG_HUB, "bg_hub.jpg"), dim=True)


def main():
    if os.path.isdir(HTML):
        shutil.rmtree(HTML)
    os.makedirs(M.IMG, exist_ok=True)
    fonts = os.path.join(HTML, "fonts")
    shutil.copytree(M.FONT_DIR, fonts)
    for f in (s01_sword_stand, s02_weapon_roll, s03_duplicate, s04_stats, s05_portal_loadout, s06_wilds_sword,
              s07_wilds_pistol, s08_essence_shop, s09_essence_confirm, s10_mastery_toast, s11_boss_intro,
              s12_boss_fight, s13_arena_hud, s14_arena_break, s15_arena_results, s16_upgrader_reel, s17_free_skips,
              s18_splicer_reel, s19_garden_wander, s20_pet_follow):
        f()
    shoot = os.path.join(MODELS, "Update_v0.6", "tools", "shoot_v06.js")
    subprocess.run(["node", shoot, HTML, OUT], check=True, stdout=subprocess.DEVNULL)
    print("mockups:", len([f for f in os.listdir(OUT) if f.endswith(".png")]))


if __name__ == "__main__":
    main()
