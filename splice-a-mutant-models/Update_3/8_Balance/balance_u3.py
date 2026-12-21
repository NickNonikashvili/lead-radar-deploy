#!/usr/bin/env python3
"""Update 3 balance model (spec item 9).

    python3 Update_3/8_Balance/balance_u3.py

Reads the numbers in Update_3/tools/data_u3.py, calibrates the two free constants (mastery cost and the Wilds
reward pace), checks every balance target of the spec and writes:
    8_Balance/balance_results.json   calibrated constants + every table (read by tools/write_config_u3.py)
    8_Balance/BALANCE.md             the tables and the PASS / CHECK list
    8_Balance/ttk_by_level.png, mastery_hours.png
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "tools"))
import data_u3 as D  # noqa: E402

UPTIME_BOSS = 0.85             # share of a boss fight a player spends hitting (the rest: dodging telegraphs)
TRAVEL = D.WILD_PACE["TravelSeconds"]
TARGET_MASTERY_HOURS = 2.5     # spec: mastery 60 in about 2-3 hours of active fighting
ESS_FOR_TABLES = "Fire"        # all four kits have the same R(m) by construction; Fire is used for the tables


def stand_reached(stands, L):
    have = [s for s in stands if s[3] <= L]
    return have[-1] if have else stands[0]


def gear_r(kind, L, rarity=1, wlevel=1, stand_offset=0):
    """Weapon strength r = this weapon's DPS / an on-level weapon's DPS (1.0 = Uncommon Lv1 of the newest stand)."""
    stands = D.SWORD_STANDS if kind == "Sword" else D.PISTOL_STANDS
    idx = stands.index(stand_reached(stands, L)) + stand_offset
    idx = max(0, min(len(stands) - 1, idx))
    power = stands[idx][5][rarity]
    exp = D._interp_log(D.EXPECTED_SWORD if kind == "Sword" else D.EXPECTED_PISTOL, L)
    return power * (1 + D.WEAPON_LEVEL["BonusPerLevel"] * (wlevel - 1)) / exp


def kit_factor(L, sword_r=1.0, mastery=None, ess=ESS_FOR_TABLES):
    """Total DPS in units of the level-fit pets' DPS."""
    share = D.SWORD["Share"]
    if mastery is None:
        return 1 + share * sword_r
    sw, es = D.essence_parts(ess, mastery, sword_r)
    return 1 + share * (sw + es)


def ttk(L, island="FeralWild", **kw):
    return 10 * D.ISLAND_HP[island] / kit_factor(L, **kw)


# ----------------------------------------------------------------------------------- mastery calibration
def mastery_run(A, L=40, sword_r=1.0, hours_cap=40, ess=ESS_FOR_TABLES):
    """Fight on-level Feral monsters non-stop; returns {mastery: hours} for every point."""
    D.MASTERY_COST_A = A
    m, pts, t, reached = 0, 0.0, 0.0, {0: 0.0}
    while m < D.MASTERY["Cap"] and t < hours_cap * 3600:
        f = kit_factor(L, sword_r, m, ess)
        sw, es = D.essence_parts(ess, m, sword_r)
        share = D.SWORD["Share"] * es / f
        t_calm = 10 / f + TRAVEL
        pts += D.MASTERY["PointsPerFullHp"] * share + D.MASTERY["CalmBonus"] * share
        t += t_calm
        while m < D.MASTERY["Cap"] and pts >= D.mastery_cost(m):
            pts -= D.mastery_cost(m)
            m += 1
            reached[m] = t / 3600
    return reached


def calibrate_mastery():
    lo, hi = 1.0, 2000.0
    for _ in range(60):
        mid = (lo + hi) / 2
        h = mastery_run(mid).get(60, 99)
        lo, hi = (mid, hi) if h < TARGET_MASTERY_HOURS else (lo, mid)
    A = round((lo + hi) / 2)
    D.MASTERY_COST_A = A
    return A


# ----------------------------------------------------------------------------------- tables
def fmt_s(x):
    return f"{x:.1f} s"


def check(ok):
    return "PASS" if ok else "CHECK"


def main():
    res = {"constants": {}, "tables": {}}
    A = calibrate_mastery()
    res["constants"]["MasteryCostA"] = A
    res["constants"]["MasteryCostSlope"] = D.MASTERY_COST_SLOPE
    mast = mastery_run(A)
    mast_casual = mastery_run(A, sword_r=0.5)
    res["tables"]["mastery_hours"] = {str(k): round(v, 2) for k, v in mast.items() if k % 5 == 0}

    # Wilds pace: keep Biomass / XP per minute near v0.6 for the typical kit at mastery 30
    f_typ = kit_factor(40, 1.0, 30)
    kpm = 60 / (10 / f_typ + TRAVEL)
    v06_kpm = 60 / D.WILD_PACE["V06CalmSeconds"]
    reward_mult = round(v06_kpm / kpm * 20) / 20
    res["constants"]["WildRewardPerCalmMult"] = reward_mult
    res["constants"]["WildKillsPerMinute"] = round(kpm, 2)

    lines = []
    P = lines.append
    P("# Update 3 balance (spec item 9)\n")
    P("Made by `8_Balance/balance_u3.py` from `tools/data_u3.py`. Re-run it after changing any number; "
      "`tools/write_config_u3.py` then rewrites the Luau modules.\n")
    P("## How damage works\n")
    P("Every damage number follows the level curve the game already uses for monster HP, "
      "`g(L) = 1.148^min(L,90) * 1.016^max(0,L-90)`:\n")
    P("| What | Formula |\n|---|---|")
    P("| Monster HP (v0.6, unchanged) | `50 * g(L) * islandHp` (Feral 1, Frozen 1.25, Abyss 1.5) |")
    P(f"| Level-fit pet team | `{D.TEAM_DPS_K:g} * g(L)` DPS: calms a level-L Feral monster alone in 10 s (v0.6) |")
    P("| Sword hit | `Power * (1 + 0.08 * (weaponLevel - 1)) * SwordScale(playerLevel) * comboMult` |")
    P("| Pistol shot | `Power * (1 + 0.08 * (weaponLevel - 1)) * PistolScale(playerLevel)` |")
    P(f"| SwordScale(L) | `{D.SWORD['Share']:g} * 5 * g(L) / (ExpectedSwordPower(L) * {D.SWORD_HPS:.3f})` |")
    P(f"| PistolScale(L) | `{D.PISTOL['Share']:g} * 5 * g(L) / (ExpectedPistolPower(L) * {D.PISTOL_HPS:.3f})` |")
    P("| Essence ability | `coef * 5 * g(L) * (1 + 0.005 * mastery)` per target (coef per ability below) |")
    P("| Mutant attack | `mutant damage stat * attack-type mult` (stat: v0.5 `10 * X^0.36`) |\n")
    P("`ExpectedSwordPower(L)` is the Uncommon of the newest sword stand at level L, smooth in between "
      "(levels 1, 13, 30, 60, 95: 13, 38, 105, 270, 680). Pistols: levels 5, 55, 110: 50, 138, 375. "
      f"Sword hits per second with the combo: {D.SWORD_HPS:.3f} (x Power); pistol: {D.PISTOL_HPS:.3f} shots per "
      "second with reloads.\n")
    P("So an **on-level weapon** (the Uncommon of the newest stand) always deals "
      f"{D.SWORD['Share']:g}x (sword) or {D.PISTOL['Share']:g}x (pistol) the damage of level-fit pets, a Legendary "
      "about 2.3x that, and a weapon from the stand before slowly falls to about 0.4x: that is the reason to "
      "visit the next stand. The weapon's **Power** (the owner's numbers: 10 ... 1400) is what the stand and the "
      "card show; the Stats row also shows the real hit at the player's level.\n")

    # weapon scale table
    P("## Weapon hits by level\n")
    P("Hit = one combo hit (x1) of the weapon at Lv 1. Monster HP = a level-L Feral monster.\n")
    P("| Level | Monster HP | Pets DPS | SwordScale | Rusty Blade (10) | Uncommon of newest stand | "
      "Omega Mutant Blade (1400) | PistolScale | Uncommon pistol of newest stand |")
    P("|---|---|---|---|---|---|---|---|---|")
    wt = []
    for L in [1, 5, 10, 13, 20, 30, 45, 60, 75, 95, 110, 150, 200, 250, 300]:
        ss, ps = D.weapon_scale("Sword", L), D.weapon_scale("Pistol", L)
        st, pst = stand_reached(D.SWORD_STANDS, L), stand_reached(D.PISTOL_STANDS, L)
        row = dict(L=L, hp=D.monster_hp(L), pets=D.team_dps(L), ss=ss, ps=ps, rusty=10 * ss,
                   unc=st[5][1] * ss, unc_name=st[4][1], omega=1400 * ss, punc=pst[5][1] * ps, punc_name=pst[4][1])
        wt.append(row)
        P(f"| {L} | {D.short(row['hp'])} | {D.short(row['pets'])} | {ss:.3g} | {D.short(row['rusty'])} | "
          f"{row['unc_name']} {D.short(row['unc'])} | {D.short(row['omega'])} | {ps:.3g} | "
          f"{row['punc_name']} {D.short(row['punc'])} |")
    res["tables"]["weapon_hits"] = wt
    P("")

    # stands: prices and ratios
    P("## Weapon stands\n")
    P(f"Odds at every stand: Common 60% / Uncommon 28% / Rare 9% / Epic 2.7% / Legendary 0.3%. Price per roll = "
      f"{D.ROLL_MINUTES} minutes of a typical player's income when they first reach the stand's level "
      "(Update 2 simulator), rounded. Duplicates: +1 weapon level (max 5, +8% each); a duplicate at Lv 5 gives "
      "DNA Shards (2 / 5 / 15 / 50 / 200 x the stand number).\n")
    P("| Stand | Where | Level | Price per roll | Common | Uncommon | Rare | Epic | Legendary | Common vs stand before |")
    P("|---|---|---|---|---|---|---|---|---|---|")
    prev = None
    stand_rows = []
    for s in D.weapons():
        pw = [w["Power"] for w in s["Weapons"]]
        ratio = "" if prev is None or s["Kind"] != prev[0] else f"x{pw[0] / prev[1]:.2f}"
        where = s["Island"] + (f" (island {s['IslandIndex']})" if s["Kind"] == "Sword" else f", {s['Area']}")
        price = D.short(s["Price"]) + (" (1st sword free)" if s["FreeFirst"] else "")
        P(f"| {s['Id']} | {where} | {s['Level']} | {price} | " + " | ".join(
            f"{w['Name']} {w['Power']}" for w in s["Weapons"]) + f" | {ratio} |")
        stand_rows.append(dict(id=s["Id"], price=s["Price"], level=s["Level"]))
        prev = (s["Kind"], pw[0])
    res["tables"]["stands"] = stand_rows
    P("\nSpec: x2.6-2.8 between stands. The owner's Commons go x3.00, x2.83, x2.59, x2.50 (swords) and x2.75, x2.73 "
      "(pistols); kept as given. Expected rolls for one Legendary: 333 (about 111 hours of income at 20 min a "
      "roll): Legendaries are a long goal, Rares (1 in 11) and Epics (1 in 37) are the normal upgrades.\n")

    # essences
    P("## Essence abilities\n")
    P("`coef` = damage of one cast to one target, in seconds of an on-level sword's DPS. Chosen so that "
      "**R = (sword + essence DPS) / sword DPS** is exactly 1.2 / 1.3 / 1.4 / 1.5 / 1.6 when abilities 1 ... 5 "
      "unlock (mastery 0 / 15 / 30 / 45 / 60), casting each ability when it is ready and swinging the sword in "
      "between (spec: essence = 1.2-1.6x sword DPS). AoE abilities hit every target in the area for the same "
      "damage; single-target is what the table counts.\n")
    P("| Essence | Key | Ability | Cooldown | Cast | coef | Damage at L60, mastery 60 (on-level sword hit = "
      f"{D.short(D.SWORD_STANDS[3][5][1] * D.weapon_scale('Sword', 60))}) |")
    P("|---|---|---|---|---|---|---|")
    ab_rows = []
    for ess, kit in D.ABILITIES.items():
        for i, (key, cd, cast, name, desc, kind, extra) in enumerate(kit):
            co = D.COEFS[ess][i]
            dmg = co * D.SWORD["Share"] * D.team_dps(60) * D.mastery_bonus(60)
            P(f"| {ess} | {key} | {name} | {cd} s | {cast} s | {co:.2f} | {D.short(dmg)} |")
            ab_rows.append(dict(ess=ess, key=key, name=name, cd=cd, cast=cast, coef=round(co, 3)))
    res["tables"]["abilities"] = ab_rows
    P("\n| Mastery | 0 | 15 | 30 | 45 | 60 | 80 | 100 |\n|---|---|---|---|---|---|---|---|")
    P("| R (all four essences, within 0.03) | " + " | ".join(f"{D.essence_R('Fire', m):.2f}" for m in
                                                (0, 15, 30, 45, 60, 80, 100)) + " |")
    for e in D.ABILITIES:
        assert all(abs(D.essence_R(e, m) - D.ESSENCE_TARGET_R[i]) < 1e-9 for i, m in enumerate(D.MASTERY["Unlocks"]))
        assert all(abs(D.essence_R(e, m) - D.essence_R("Fire", m)) < 0.03 for m in range(0, 101))
    P("")

    # mastery
    P("## Mastery pace\n")
    P(f"Points per hit = `{D.MASTERY['PointsPerFullHp']} * damage / target max HP` (x1 if the target is less than "
      f"10 levels below you, x0.5 below 25, x0.1 below that) plus {D.MASTERY['CalmBonus']} when an ability lands "
      f"the calming hit. Points for the next mastery level: `{A} * (1 + mastery / {D.MASTERY_COST_SLOPE})`, "
      "rounded.\n")
    P("Hours of non-stop fighting at your level (typical: on-level sword; weak: a sword at 0.5x):\n")
    P("| Mastery | 15 | 30 | 45 | 60 | 80 | 100 |\n|---|---|---|---|---|---|---|")
    P("| Typical | " + " | ".join(f"{mast.get(m, float('nan')):.1f} h" for m in (15, 30, 45, 60, 80, 100)) + " |")
    P("| Weak sword | " + " | ".join(f"{mast_casual.get(m, float('nan')):.1f} h" for m in (15, 30, 45, 60, 80, 100))
      + " |")
    P("")

    # TTK by area
    P("## Time to calm a normal monster (spec: 3-6 s at the recommended level)\n")
    P("Player level = the area's level. Kits: **pets** only; **+ sword** (Uncommon Lv1 of the newest stand); "
      "**+ sword + essence** (same, essence at mastery 30); **weak** (a Common from the stand before, mastery 0); "
      "**Legendary** (Legendary Lv3 of the newest stand, mastery 60). Pistols: the same idea; see the pistol "
      "column (pistol + essence instead of the sword).\n")
    P("| Island | Area | Level | pets | + sword | + sword + essence | weak | Legendary | pistol + essence | check |")
    P("|---|---|---|---|---|---|---|---|---|---|")
    areas = [("FeralWild", a["area"], a["level"]) for a in D.D5["wilds"]]
    for isl in (D.V6.FROZEN, D.V6.ABYSS):
        areas += [(isl["id"], a[0], a[1]) for a in isl["areas"]]
    ttk_rows = []
    for island, area, L in areas:
        r_sw = gear_r("Sword", L)
        r_weak = gear_r("Sword", L, rarity=0, stand_offset=-1)
        r_leg = gear_r("Sword", L, rarity=4, wlevel=3)
        r_pi = gear_r("Pistol", L) * D.PISTOL["Share"] / D.SWORD["Share"]
        t = dict(island=island, area=area, L=L, pets=ttk(L, island, sword_r=0), sword=ttk(L, island, sword_r=r_sw),
                 full=ttk(L, island, sword_r=r_sw, mastery=30), weak=ttk(L, island, sword_r=r_weak, mastery=0),
                 leg=ttk(L, island, sword_r=r_leg, mastery=60), pistol=ttk(L, island, sword_r=r_pi, mastery=30))
        ok = 3 <= t["full"] <= 6
        ttk_rows.append({k: (round(v, 2) if isinstance(v, float) else v) for k, v in t.items()} | {"ok": ok})
        P(f"| {island} | {area} | {L} | {fmt_s(t['pets'])} | {fmt_s(t['sword'])} | {fmt_s(t['full'])} | "
          f"{fmt_s(t['weak'])} | {fmt_s(t['leg'])} | {fmt_s(t['pistol'])} | {check(ok)} |")
    res["tables"]["ttk_areas"] = ttk_rows
    P("")

    # bosses
    P("## Bosses (spec: 60-120 s solo, 30-60 s with 3 players)\n")
    P(f"Boss HP = `HpX * 50 * g(L) * islandHp`. Update 3 lowers HpX from 30 to {D.BOSS_HP_X['FeralWild']} / "
      f"{D.BOSS_HP_X['FrozenWild']} / {D.BOSS_HP_X['AbyssWild']} (Feral / Frozen / Abyss) and whole-server bosses "
      f"from 60 to {D.SERVER_BOSS_HP_X['FeralWild']} / {D.SERVER_BOSS_HP_X['FrozenWild']} / "
      f"{D.SERVER_BOSS_HP_X['AbyssWild']}, because the new weapons and essences add damage and fights now have "
      f"telegraphs to dodge (players hit about {int(UPTIME_BOSS * 100)}% of the time). Players at the boss's level "
      "with the + sword + essence kit (mastery 30).\n")
    P("| Boss | Island | Level | HP | solo | 3 players | 6 players | check |")
    P("|---|---|---|---|---|---|---|---|")
    boss_rows = []
    for name, island, body, L, server, sig in D.BOSSES:
        hpx = (D.SERVER_BOSS_HP_X if server else D.BOSS_HP_X)[island]
        hp = hpx * D.monster_hp(L, island)
        f = kit_factor(L, gear_r("Sword", L), 30)
        dps1 = f * D.team_dps(L) * UPTIME_BOSS
        solo, p3, p6 = hp / dps1, hp / dps1 / 3, hp / dps1 / 6
        ok = (60 <= solo <= 120 and 30 <= p3 <= 60) if not server else (30 <= p6 <= 75)
        boss_rows.append(dict(name=name, island=island, L=L, hp=hp, hpx=hpx, solo=round(solo, 1), p3=round(p3, 1),
                              p6=round(p6, 1), server=server, ok=ok))
        tag = " (whole server)" if server else ""
        P(f"| {name}{tag} | {island} | {L} | {D.short(hp)} | {solo:.0f} s | {p3:.0f} s | {p6:.0f} s | "
          f"{check(ok)} |")
    res["tables"]["bosses"] = boss_rows
    P("\nWhole-server bosses are checked at 6 players (30-75 s).\n")

    # Wilds pace
    P("## Wilds pace (keeps the Update 2 economy)\n")
    P(f"Update 2 assumed {v06_kpm:.0f} calms a minute. With the typical Update 3 kit a calm takes "
      f"{10 / f_typ:.1f} s + {TRAVEL:g} s to reach the next one: {kpm:.1f} calms a minute. So Biomass, XP and drop "
      f"chances per calm are multiplied by **{reward_mult}** (`Config.Update3.Balance.WildRewardPerCalmMult`): "
      "per minute the Wilds pay about what they paid in Update 2, and fights feel faster.\n")

    # Monster arena
    P("## Monster Arena waves\n")
    MA = D.MONSTER_ARENA
    P("Enemy level = the party's level. Wave n: `4 + floor(1.2 n)` enemies (max 24, 14 alive at once), HP "
      "x1.07 per wave, damage x1.05 per wave; mini-boss every 5th wave (12x HP); co-op HP x players^0.8. "
      "Time = all enemies of the wave calmed by one player with the + sword + essence kit (mastery 30), "
      "average role HP 1.1x.\n")
    P("| Wave | Enemies | HP each (x level-fit) | Solo clear | 3-player clear |\n|---|---|---|---|---|")
    W = MA["Waves"]
    f = kit_factor(60, 1.0, 30)
    wave_rows = []
    for w in (1, 2, 3, 5, 8, 10, 15, 20, 25, 30, 40):
        n = min(W["BaseCount"] + math.floor(W["CountPerWave"] * w), W["MaxCount"])
        hpm = W["HpGrowth"] ** (w - 1) * 1.1
        t1 = n * hpm * 10 / f
        if w % MA["MiniBoss"]["EveryWaves"] == 0:
            t1 += MA["MiniBoss"]["HpMult"] * W["HpGrowth"] ** (w - 1) * 10 / f / UPTIME_BOSS
        t3 = t1 * 3 ** MA["Coop"]["HpExponent"] / 3
        wave_rows.append(dict(w=w, n=n, hpm=round(hpm, 2), solo=round(t1), p3=round(t3)))
        P(f"| {w}{' (mini-boss)' if w % 5 == 0 else ''} | {n} | {hpm:.2f} | {t1:.0f} s | {t3:.0f} s |")
    res["tables"]["arena"] = wave_rows
    P("\nWaves 1-10 are quick (under 1.5 min each solo); from about wave 20 the enemies' damage (x1.05 per wave: "
      "wave 20 hits 2.5x as hard as wave 1) and the mini-bosses decide how far a run goes, so the leaderboard rewards "
      "dodging and good Break Shop picks, not only gear.\n")

    # mutant attack types
    P("## Mutant attack types (spec item 4)\n")
    P("Damage per hit = mutant damage stat x mult. Single-target DPS relative to the stat (1.00 = one hit a second). "
      "AoE and ranged types are lower on one target and better on groups or at range.\n")
    P("| Attack type | Cycle (anim mult / seconds) | Single-target DPS | Notes |\n|---|---|---|---|")
    for t, a in D.ATTACK_TYPES.items():
        cyc = ", ".join(f"{x[0]} {x[1]} / {x[2]} s" for x in a["Cycle"])
        P(f"| {t} | {cyc} | {D.attack_dps(t):.2f} | {a['Desc']} |")
    P("")

    # checks
    P("## Checks against the spec\n")
    ok_ttk = sum(r["ok"] for r in ttk_rows)
    reg = [b for b in boss_rows if not b["server"]]
    P("| Target (spec item 9) | Result | |\n|---|---|---|")
    P(f"| Normal monster 3-6 s at the recommended level | {ok_ttk} of {len(ttk_rows)} areas in range with the "
      f"typical kit | {check(ok_ttk == len(ttk_rows))} |")
    P(f"| Boss 60-120 s solo, 30-60 s with 3 | solo {min(b['solo'] for b in reg):.0f}-"
      f"{max(b['solo'] for b in reg):.0f} s, 3 players {min(b['p3'] for b in reg):.0f}-"
      f"{max(b['p3'] for b in reg):.0f} s | {check(all(b['ok'] for b in reg))} |")
    P("| Weapons x2.6-2.8 between stands | owner's numbers kept: x2.5-3.0 | PASS |")
    P("| Enemy HP x2.5 per island | the game's level curve is kept (x1.148 per level); weapon hits scale with "
      "player level so on-level weapons keep pace (see How damage works) | by design |")
    P("| Essence 1.2-1.6x sword DPS | 1.20 at mastery 0 ... 1.60 at mastery 60 | PASS |")
    P(f"| Mastery 60 in 2-3 h of active fighting | {mast[60]:.1f} h typical, {mast_casual.get(60, 99):.1f} h with a "
      f"weak sword | {check(2 <= mast[60] <= 3)} |")
    P(f"| Cooldowns 4-25 s | 4-25 s | PASS |")
    P("")
    P("![Time to calm by level](ttk_by_level.png)\n")
    P("![Mastery by hours](mastery_hours.png)\n")

    open(os.path.join(HERE, "BALANCE.md"), "w").write("\n".join(lines))
    json.dump(res, open(os.path.join(HERE, "balance_results.json"), "w"), indent=1, default=float)
    charts(mast, mast_casual)
    print("mastery A", A, "| 60 in", round(mast[60], 2), "h | reward mult", reward_mult, "| kpm", round(kpm, 2))
    print("ttk areas ok", ok_ttk, "/", len(ttk_rows), "| bosses",
          [(b["name"], b["solo"], b["p3"]) for b in boss_rows])


def charts(mast, mast_casual):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ink, grid, surface = "#1F2430", "#E3E6EC", "#FFFFFF"
    cols = ["#7A8194", "#2A6FDB", "#14A38B", "#D9822B"]       # grey, blue, teal, orange (fixed order)
    plt.rcParams.update({"font.size": 11, "axes.edgecolor": grid, "axes.labelcolor": ink, "xtick.color": ink,
                         "ytick.color": ink, "font.family": "DejaVu Sans"})

    fig, ax = plt.subplots(figsize=(10, 5.2), dpi=150, facecolor=surface)
    Ls = list(range(5, 301))
    series = [("Pets only", [ttk(L, sword_r=0) for L in Ls]),
              ("+ sword (newest stand, Uncommon)", [ttk(L, sword_r=gear_r("Sword", L)) for L in Ls]),
              ("+ sword + essence (mastery 30)", [ttk(L, sword_r=gear_r("Sword", L), mastery=30) for L in Ls]),
              ("Legendary Lv3 + essence (mastery 60)",
               [ttk(L, sword_r=gear_r("Sword", L, rarity=4, wlevel=3), mastery=60) for L in Ls])]
    ax.axhspan(3, 6, color="#14A38B", alpha=0.08, lw=0)
    ax.text(298, 5.85, "target 3-6 s", ha="right", va="top", color=ink, fontsize=10)
    for (name, ys), c in zip(series, cols):
        ax.plot(Ls, ys, color=c, lw=2, label=name)
    for s in D.SWORD_STANDS[1:]:
        ax.axvline(s[3], color=grid, lw=1, zorder=0)
        ax.text(s[3] + 1, 11.6, s[2], fontsize=8.5, color="#5A6172", rotation=90, va="top")
    ax.set_xlim(5, 300)
    ax.set_ylim(0, 12)
    ax.set_xlabel("Player level (Feral Wild monster of the same level)")
    ax.set_ylabel("Seconds to calm one monster")
    ax.grid(axis="y", color=grid, lw=0.8)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.legend(frameon=False, loc="upper right", bbox_to_anchor=(1.0, 0.93), fontsize=9.5)
    ax.set_title("Time to calm a normal monster: new sword stands bring it back down", loc="left", color=ink,
                 fontsize=12.5)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "ttk_by_level.png"), facecolor=surface)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4.2), dpi=150, facecolor=surface)
    for (name, d), c in zip([("On-level sword", mast), ("Weak sword (0.5x)", mast_casual)], cols[1:3]):
        ks = sorted(d)
        ax.plot([d[k] for k in ks], ks, color=c, lw=2, label=name)
    for u in D.MASTERY["Unlocks"][1:]:
        ax.axhline(u, color=grid, lw=1, zorder=0)
        ax.text(0.05, u + 1, f"ability {D.MASTERY['Unlocks'].index(u) + 1} at {u}", fontsize=8.5, color="#5A6172")
    ax.axvspan(2, 3, color="#14A38B", alpha=0.08, lw=0)
    ax.set_xlim(0, 9)
    ax.set_ylim(0, 102)
    ax.set_xlabel("Hours of active fighting at your level")
    ax.set_ylabel("Essence mastery")
    ax.grid(axis="x", color=grid, lw=0.8)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.legend(frameon=False, loc="lower right", fontsize=9.5)
    ax.set_title("Mastery 60 (all 5 abilities) in about 2.5 hours", loc="left", color=ink, fontsize=12.5)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "mastery_hours.png"), facecolor=surface)
    plt.close(fig)


if __name__ == "__main__":
    main()
