"""Fill UPDATE_v0.5_TEMPLATE.md with the numbers from the data and the simulator -> ../UPDATE_v0.5_FOR_DEVELOPER.md

    python3 make_md.py
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import update_data as U  # noqa: E402

D = json.load(open(os.path.join(ROOT, "1_Data", "update_v05.json")))
SIM = json.load(open(os.path.join(ROOT, "2_Simulator", "results", "summary.json")))
U.TIERS = [(t["name"], t["shown"], t["color"], t["color2"], t["one_in_from"], t["splice_E"],
            t["splice_seconds"], t["splice_fee_seconds_of_income"]) for t in D["tiers"]]
short, pct, fmt_s = U.short, U.pct, U.fmt_s
TIER = {t["name"]: t for t in D["tiers"]}


def nice(k):
    for a, b in (("LuckPotion", "Potion x"), ("CloverLeaf", "Clover Leaf"), ("LuckTotem", "Luck Totem"),
                 ("GoldenTotem", "Golden Totem"), ("GlitchTotem", "Glitch Totem")):
        k = k.replace(a, b)
    return k


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def hours(s):
    if s is None:
        return "-"
    h = s / 3600
    return ("%d min" % round(h * 60)) if h < 1 else ("%.1f h" % h if h < 10 else "%d h" % round(h))


V = {}
V["LUCK_CAP"] = short(D["luck_cap"])
V["STAND_TOP"] = short(round(1 / U.STAND_TOP_ODDS))
V["STAND_TOP_ODDS"] = str(U.STAND_TOP_ODDS)
V["STAND_PRICE_LUCK"] = short(U.STAND_LUCK_FOR_PRICE)
V["MAX_LEVEL"] = str(D["levels"]["base_max"] + D["levels"]["per_rebirth"] * U.MAX_REBIRTH)
V["BASE_MAX"] = str(D["levels"]["base_max"])
V["PER_REB"] = str(D["levels"]["per_rebirth"])
P = D["permanent_luck_pct"]
V["PERM_REB"], V["PERM_FORT"], V["PERM_DEX"], V["PERM_PASS"] = (str(P["per_rebirth"]), str(P["per_fortune_point"]),
                                                                str(P["per_dex_species"]), str(P["lucky_pass"]))
V["PERM"] = "rebirths, Fortune points, Dex, Lucky Pass (4.4)"
B = D["beginner_luck"]
V["BEG_START"], V["BEG_MIN"] = short(B["start"]), str(B["minutes"])
V["SAME_SPECIES"] = str(D["splice"]["same_species_bonus"])
V["GOLDEN"], V["GOLDEN_X"] = pct(D["golden_monster"]["chance"]), str(D["golden_monster"]["drop_x"])
V["INCOME_FORMULA"] = D["formulas"]["income"]
V["DAMAGE_FORMULA"] = D["formulas"]["damage"]
V["XP_FORMULA"] = "%g * n^%g * %g^n" % (U.XP_A, U.XP_EXP, U.XP_GROW)
climb = D["splice"]["splices_to_climb_at_luck4"]
V["CLIMB_COMMON"], V["CLIMB_RARE"] = str(climb["Common"]), str(climb["Rare"])

V["TIERS"] = table(["#", "Tier", "Shown as", "From", "Colour", "Second colour"],
                   [(i, t["name"], "`%s`" % t["shown"], t["one_in_from_text"], "`%s`" % t["color"], "`%s`" % t["color2"])
                    for i, t in enumerate(D["tiers"], 1)])

by_tier = {}
for s in D["species"]:
    by_tier.setdefault(s["tier"], []).append(s)
V["SPECIES_SHORT"] = table(["Tier", "Species (rarity)"], [
    (t["shown"] if t["name"] != "Glitched" else "`?@$73.gndkx!`",
     ", ".join("%s%s %s" % (s["name"], "*" if s["new_in_v04"] else "", s["one_in_text"].replace("1 in ", "1/"))
               for s in by_tier.get(t["name"], [])))
    for t in D["tiers"]]) + "\n\n`*` = new in v0.4. `1/X` here is short for \"1 in X\"."

rows = [(x["shown"], "x" + short(x["luck"]), "%d min" % x["minutes"], x["how"]) for x in D["potions"]]
rows += [(x["shown"] + " (whole server)", "x" + short(x["luck"]), "%d min" % x["minutes"], x["how"]) for x in D["totems"]]
rows += [(x["shown"] + " (worn)", "x%s" % x["luck"], "always", x["how"]) for x in D["charms"]]
V["LUCK_ITEMS"] = table(["Item", "Luck", "Lasts", "How to get"], rows)

drows = []
for w in D["wilds"]:
    dr = ", ".join("%s %s" % (nice(k), pct(v))
                   for k, v in D["drops_per_monster"][w["area"]].items())
    drows.append((w["area"], w["level"], dr))
V["WILDS_DROPS"] = "Drop chance per calmed monster:\n\n" + table(["Area", "Level", "Drops"], drows) + "\n\nBosses:\n\n" + table(
    ["Boss", "Always", "Chance"],
    [(b, nice(", ".join(v["always"])),
      ", ".join("%s %s" % (nice(k), pct(x)) for k, x in v["chance"].items()))
     for b, v in D["boss_drops"].items()])
V["MIXER"] = table(["Put in", "Get", "DNA Shards"], [(x["in"], x["out"], short(x["dna_shards"])) for x in D["potion_mixer"]]) + \
    "\n\nCharms are crafted at the Mixer too (recipes in 4.3)."

srows = []
for s in D["stands"]:
    top = s["pool"][-1]
    odds = ", ".join("%s %s" % (k, pct(v)) for k, v in s["odds_luck1"].items())
    top_text = next(x["one_in_text"] for x in D["species"] if x["name"] == top)
    srows.append((s["name"], s["unlock_level"], short(s["price"]), "%s (%s)" % (top, top_text), odds))
V["STANDS"] = table(["Stand", "Level", "Price", "Top prize", "Odds at luck x1 (rarest first)"], srows)

V["SPLICE_CLIMB"] = table(["Climbing out of", "Splices at luck x4", "at luck x10", "at luck x25", "Splice luck factor"],
                          [(t["name"] if t["name"] != "Glitched" else "Null to Glitch", short(climb[t["name"]]),
                            short(max(1, round(climb[t["name"]] * 4 / 10))), short(max(1, round(climb[t["name"]] * 4 / 25))),
                            t["splice_E"]) for t in D["tiers"]])

odds, src = U.splice_odds("Wolf", luck=5.0, partner_bonus=D["splice"]["same_species_bonus"])
up = 1 - dict(odds)["Wolf"]
top = sorted([(n, p) for n, p in odds if n != "Wolf" and p > 0], key=lambda r: U.SPECIES_X[r[0]])
ex = ["- SourceLuck = %s (Epic factor) x 1,600 x 1.5 (same species) = **%s**" % (TIER["Epic"]["splice_E"], short(src, 3)),
      "- Times luck x5: **%s**. Each candidate, rarest first, hits with min(1, %s / X):" % (short(src * 5, 3), short(src * 5, 3))]
for n, p in top[:4] + top[-1:]:
    ex.append("  - %s (1 in %s): %s" % (n, short(U.SPECIES_X[n]), "1 in %s" % short(round(1 / p)) if p < 0.5 else pct(p)))
ex.append("- Chance the child becomes rarer than Wolf: **%s**; otherwise it is a Wolf." % pct(up))
V["WORKED_EXAMPLE"] = "\n".join(ex)

V["SPLICE_TIME"] = table(["Tier", "Splice time", "Fee (seconds of income)"],
                         [(t["name"] if t["name"] != "Glitched" else "`?@$73.gndkx!`", fmt_s(t["splice_seconds"]),
                           t["splice_fee_seconds_of_income"]) for t in D["tiers"]])
V["PAYBACK"] = table(["Tier"] + [t["name"] if t["name"] != "Glitched" else "12" for t in D["tiers"]],
                     [["Payback"] + [fmt_s(D["payback_seconds"][t["name"]]) for t in D["tiers"]]])

V["AURAS"] = ", ".join("%s x%s / x%s" % (a["shown"], a["income_mult"], a["damage_mult"]) for a in D["auras"])
V["SIZES"] = ", ".join("%s x%s" % (z["id"], z["income_mult"]) for z in D["sizes"])
V["AGES"] = ", ".join("%s x%s" % (a["id"], a["income_mult"]) for a in D["ages"])
V["EVOS"] = ", ".join("%s x%s" % (a["id"], a["income_mult"]) for a in D["evolutions"])
V["TRAITS"] = ", ".join("%s +%d%%" % (k, v) for k, v in D["trait_bonus_pct_by_rarity"].items())
V["COMBO"] = str(D["combo_bonus_pct"])
V["MUTS"] = ", ".join("%s +%d%%" % (k, v) for k, v in D["mutation_bonus_pct"].items())
V["MARKS"] = ", ".join("%s +%d%%" % (k, v) for k, v in D["mark_bonus_pct"].items())

G = D["garden"]
gp = G["slot_prices"]
V["GARDEN"] = ("%d slots at the start; %d more to buy (the first costs %s, each next one x%s, the last %s); +%d with the Extra Slots "
               "pass; +%d from rebirth perks.") % (G["start"], G["buyable"], short(gp[0]), G["grow"], short(gp[-1]), G["pass"],
                                                  G["rebirth_extra"])

zr = []
for z in D["zones"]:
    rb = max(0, -(-(z["level"] - D["levels"]["base_max"]) // D["levels"]["per_rebirth"]))
    zr.append((z["name"], z["level"], short(z["price"]) if z["price"] else "free", rb or "-"))
wr = []
for w in D["wilds"]:
    rb = max(0, -(-(w["level"] - D["levels"]["base_max"]) // D["levels"]["per_rebirth"]))
    wr.append((w["area"], w["level"], short(w["price"]) if w["price"] else "free", w["monster_levels"], w["boss"] or "-", rb or "-"))
st = [(s["name"], s["unlock_level"], max(0, -(-(s["unlock_level"] - D["levels"]["base_max"]) // D["levels"]["per_rebirth"])) or "-")
      for s in D["stands"]]
V["ZONES"] = ("Simulator zones:\n\n" + table(["Zone", "Level", "Price", "Rebirths needed"], zr) +
              "\n\nFeral Wilds:\n\n" + table(["Area", "Level", "Price", "Monsters", "Boss", "Rebirths needed"], wr) +
              "\n\nStands open at: " + ", ".join("%s L%d%s" % (a, b, (" (R%s)" % c) if c != "-" else "") for a, b, c in st) + ".")

V["REBIRTHS"] = table(["Rebirth", "Needs level", "Costs", "x last", "Max level after", "Biomass after", "Luck after", "Perk"],
                      [(r["rebirth"], r["need_level"], short(r["cost"]), ("x%s" % r["cost_vs_last"]) if r["cost_vs_last"] else "-",
                        r["new_max_level"], "x%s" % r["income_mult_after"], "+%d%%" % r["luck_bonus_pct_after"], r["perk"] or "-")
                       for r in D["rebirths"]])

TARGETS = [("tier:Rare", "a few min"), ("tier:Epic", "~10 min"), ("tier:Legendary", "~1 h"), ("tier:Mythic", "~3 h"),
           ("tier:Chromatic", "~8 h"), ("tier:Divine", "~16 h"), ("tier:Celestial", "20-35 h"), ("tier:Cosmic", "50-70 h"),
           ("tier:Eternal", "~140 h"), ("tier:Glitched", "400-500 h"),
           ("rebirth:1", "4-6 h"), ("rebirth:2", "9-13 h"), ("rebirth:3", "15-22 h"), ("rebirth:5", "35-50 h"),
           ("rebirth:10", "150-250 h"), ("rebirth:15", "500-900 h"), ("level:10", "~30 min"), ("level:30", "~5 h")]
LABEL = {"tier:Glitched": "first tier 12 (Null)"}
rows = []
for k, tgt in TARGETS:
    lab = LABEL.get(k, ("first " + k.split(":")[1]) if k.startswith("tier") else ("Rebirth " + k.split(":")[1]) if k.startswith("reb")
                    else ("Level " + k.split(":")[1]))
    rows.append([lab, tgt] + [hours(SIM[p]["median"].get(k)) for p in ("typical", "payer", "casual")])
V["SIM_TABLE"] = table(["Milestone", "Target", "typical", "payer", "casual"], rows)

models = json.load(open(os.path.join(ROOT, "3_Luck_Items", "manifest_luck.json")))
V["MODELS"] = table(["Model", "Folder", "Size (studs)", "Tris", "What"],
                    [("`%s`" % m["name"], m["category"], " x ".join("%.1f" % v for v in m["dims"]), m["tris"],
                      m["desc"].split(": ", 1)[-1].split(". Put in")[0].rstrip(".") + ".") for m in models]) + \
    "\n\nFBX: `3_Luck_Items/fbx/`. Icons (512 px, for the Inventory): `3_Luck_Items/icons/`. Sheet: `3_Luck_Items/Luck_Items_Sheet.jpg`."

reveal_path = os.path.join(ROOT, "tools", "reveal_section.md")
V["REVEAL"] = open(reveal_path).read().strip() if os.path.exists(reveal_path) else "(see `../Mutant_Reveal_v3/`)"

tpl = open(os.path.join(HERE, "UPDATE_v0.5_TEMPLATE.md")).read()
missing = set(re.findall(r"<<([A-Z_]+)>>", tpl)) - set(V)
if missing:
    raise SystemExit("missing values: %s" % sorted(missing))
out = re.sub(r"<<([A-Z_]+)>>", lambda m: V[m.group(1)], tpl)
open(os.path.join(ROOT, "UPDATE_v0.5_FOR_DEVELOPER.md"), "w").write(out)
print("wrote UPDATE_v0.5_FOR_DEVELOPER.md", len(out.splitlines()), "lines")
