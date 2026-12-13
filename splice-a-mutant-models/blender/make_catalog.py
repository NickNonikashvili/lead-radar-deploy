"""
Write design/specs/Model_Catalog.md from ../manifest.json: every model grouped by where it is used in the
v0.2 game, with its status (needed now / optional / later), size, triangles and script parts.

    python make_catalog.py            (after build.py has written ../manifest.json)
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
OUT = os.path.join(ROOT, "design", "specs", "Model_Catalog.md")

# v0.3: all 32 bodies by tier (sam/models_mutants.py FULL_BODY_ORDER; this script runs without Blender)
BODY_TIERS = [
    ("Common", ["Blob", "Beetle", "Rat", "Slug"]),
    ("Uncommon", ["Scorpion", "Crab", "Axolotl", "Spider"]),
    ("Rare", ["Frog", "Mantis", "Shark", "Bat"]),
    ("Epic", ["Wolf", "Worm", "Yeti"]),
    ("Legendary", ["Kraken", "Griffin", "Hydra"]),
    ("Mythic", ["Kitsune", "Unicorn", "Dragon"]),
    ("Secret", ["Reaper", "Golem", "Demon"]),
    ("Divine", ["Angel", "Phoenix"]),
    ("Celestial", ["Moonmoth", "Starwhale"]),
    ("Cosmic", ["Leviathan", "Sentinel"]),
    ("Eternal", ["Ouroboros"]),
    ("Glitched", ["Glitch"]),
]
GAME_BODIES = [(b, t) for t, bs in BODY_TIERS for b in bs]
V02_TRAITS = ["Horns", "ExtraEyes", "Tail", "Slime", "Glow", "Spikes", "Fungus", "Wings", "Crystal", "Void"]
V02_AURAS = ["Gold", "Diamond", "Rainbow", "Shadow", "Cosmic"]

# (section title, intro, [(model, status, v0.2 use)])   status: "v0.2" | "optional" | "later"
SECTIONS = [
    ("Mutants", "One kit per body builds every mutant (`Integration_Spec.md` section 2). The 32 bodies and their "
     "tiers are in `Rarity_Tiers_and_Bodies.md`. The stand-alone body, trait and aura models are the same parts "
     "fitted to the Blob: use their renders as UI icons.",
     [("Kit_" + b, "v0.2", "builds every %s mutant (%s)" % (b, t)) for b, t in GAME_BODIES]
     + [("Body_" + b, "v0.2", "icon of the body (%s)" % t) for b, t in GAME_BODIES]
     + [("Trait_" + t, "v0.2", "icon of the trait") for t in V02_TRAITS]
     + [("Aura_" + a, "v0.2", "icon of the aura") for a in V02_AURAS]),
    ("Splice Lab island", "Placed by `WorldProps.placeAll` and `World.buildLab`.",
     [("Plot_Lab", "v0.2", "each player's lab: splicer room + Mutant Zone (6 per server, 3 each side of the street)"),
      ("Lab_Splicer", "v0.2", "two per lab, on the Splicer pads (pad 2 = Triple Splicer)"),
      ("Lab_SpinWheel", "v0.2", "Mutant Wheel, opens the Spin panel"),
      ("Shop_Stall", "v0.2", "Specimen Shop, opens the Shop panel"),
      ("Shop_DealerStall", "v0.2", "Mutant Dealer, 4 stock mutants on display"),
      ("Shop_StoreStall", "v0.2", "Robux Store booth in the Lucky Plaza, opens the Store panel"),
      ("Plaza_MarketArch", "v0.2", "arch at each end of the street: MUTANT MARKET / LUCKY PLAZA"),
      ("World_TravelPad", "v0.2", "travel pads on all three islands (6)"),
      ("World_QuestBoard", "v0.2", "quest boards on all three islands (3)"),
      ("Plaza_SpawnPad", "v0.2", "spawn point"),
      ("Plaza_Fountain", "optional", "decoration; the compact street has no room for it at the spawn"),
      ("Plaza_CodesTerminal", "v0.2", "opens the Codes panel"),
      ("Plaza_Leaderboard", "optional", "top coins / level on the server"),
      ("Shop_SpecimenJar", "optional", "jar for the Specimen Shop counter spots"),
      ("Lab_BeakerTable", "optional", "lab dressing along the splicer room walls"),
      ("Lab_GooBarrel", "optional", "lab dressing"),
      ("Lab_PipeSet", "optional", "lab dressing"),
      ("Lab_FloorLamp", "optional", "lab dressing"),
      ("Lab_Dissolver", "optional", "a machine for the Dissolve action (the panel works without it)"),
      ("Lab_ShardCrafter", "optional", "a machine for crafting Serums (the panel works without it)")]),
    ("Mutant Simulator island", "Gates, kiosks and breakables (`Integration_Spec.md` sections 5 and 6).",
     [("World_IslandSign", "v0.2", "island sign on the Sim and the Wilds"),
      ("Sim_ZoneGate", "v0.2", "arch at the start of Goo Marsh and Treasure Vault"),
      ("Sim_ZoneFence", "v0.2", "fence line either side of each arch"),
      ("Sim_UnlockKiosk", "v0.2", "zone price and unlock prompt"),
      ("Breakable_Crystal", "v0.2", "Crystal Field"),
      ("Breakable_BigCrystal", "v0.2", "Crystal Field"),
      ("Breakable_GooPod", "v0.2", "Goo Marsh"),
      ("Breakable_GooMound", "v0.2", "Goo Marsh"),
      ("Breakable_CoinPile", "v0.2", "Treasure Vault"),
      ("Breakable_VaultChest", "v0.2", "Treasure Vault")]),
    ("Feral Wilds island", "Signs and boss arenas (`Integration_Spec.md` section 7).",
     [("Wilds_AreaSign", "v0.2", "Shore / Jungle / Crater level signs"),
      ("Wilds_BossAltar_BigGoo", "v0.2", "Big Goo arena at the Shore anchor"),
      ("Wilds_BossAltar_Abomination", "v0.2", "Abomination arena at the Crater anchor")]),
    ("Story", "Characters from `Story_and_Intro.md`.",
     [("NPC_ProfessorHelix", "optional", "Professor Helix: intro and story toasts use his portrait "
       "(`marketing/intro/`); stand the 3D model by the Lab Quest Board")]),
    ("Decor", "Counts and places per island: `World_Layout.md`.",
     [("Decor_LampPost", "v0.2", "Lab: alley mouths"), ("Decor_Bench", "v0.2", "Lab: by the fountain"),
      ("Decor_TreeRound", "v0.2", "Lab: outer alleys"), ("Decor_Bush", "v0.2", "Lab alleys, Wilds Jungle"),
      ("Decor_Flowers", "v0.2", "Lab: plaza edge"),
      ("Decor_CrystalRock", "v0.2", "Sim: Crystal Field band"), ("Decor_GooLily", "v0.2", "Sim: Goo Marsh band"),
      ("Decor_SlimePuddle", "v0.2", "Sim: Goo Marsh band"),
      ("Decor_TreasurePillar", "v0.2", "Sim: Treasure Vault band"), ("Decor_GemPile", "v0.2", "Sim: Treasure Vault band"),
      ("Decor_PalmTree", "v0.2", "Wilds: Shore"), ("Decor_BeachShells", "v0.2", "Wilds: Shore"),
      ("Decor_Rocks", "v0.2", "Wilds: Shore"), ("Decor_JungleTree", "v0.2", "Wilds: Jungle"),
      ("Decor_Fern", "v0.2", "Wilds: Jungle"), ("Decor_VolcanicRock", "v0.2", "Wilds: Crater"),
      ("Decor_LavaPool", "v0.2", "Wilds: Crater"), ("Decor_SmokingVent", "v0.2", "Wilds: Crater"),
      ("Decor_TreePine", "optional", "variety"), ("Decor_MutantTree", "optional", "variety (Lab island)"),
      ("Decor_MushroomBig", "optional", "variety (Wilds Jungle)"), ("Decor_GrassTuft", "optional", "ground detail"),
      ("Decor_Signpost", "optional", "path signs"), ("Decor_Crate", "optional", "props"),
      ("Decor_PathTile", "optional", "paths"), ("Decor_Cloud", "optional", "sky decoration")]),
    ("Items and currencies (icons)", "Use the renders as 2D icons (`UI_Spec.md` section 22).",
     [("Item_Coin", "v0.2", "Coins"), ("Item_CoinBag", "v0.2", "coin rewards, Collect button"),
      ("Item_Essence_Water", "v0.2", "Water Essence"), ("Item_Essence_Fire", "v0.2", "Fire Essence"),
      ("Item_Essence_Acid", "v0.2", "Acid Essence"), ("Item_Essence_Lightning", "v0.2", "Lightning Essence"),
      ("Item_EssencePack", "v0.2", "product: Essence Pack"),
      ("Item_SpinTicket", "v0.2", "product: 1 Spin"), ("Item_SpinTicket10", "v0.2", "product: 10 Spins"),
      ("Item_Catalyst", "v0.2", "product: Catalyst"), ("Item_InstantSplice", "v0.2", "product: Instant Splice"),
      ("Item_StatReset", "v0.2", "product: Stat Reset"), ("Item_XPBoost", "v0.2", "product: 2x XP (30m)"),
      ("Item_Boost2x", "v0.2", "product: 2x Coins (30m)"),
      ("Item_RainbowSerum", "v0.2", "Rainbow Serum (crafted from shards)"),
      ("Item_DNAShard", "v0.2", "DNA Shards (from dissolving)"),
      ("Item_SpecimenCrate", "later", "not in v0.2"), ("Item_ShopReroll", "later", "not in v0.2"),
      ("Item_Biomass", "later", "first-design currency, not in v0.2"), ("Item_DNAHelix", "optional", "decoration")]),
    ("UI icons and game passes", "Stat and element icons for the HUD and panels; pass icons for the Store.",
     [("Icon_Stat_Power", "v0.2", "Power stat"), ("Icon_Stat_Vitality", "v0.2", "Vitality stat"),
      ("Icon_Stat_Fortune", "v0.2", "Fortune stat"),
      ("Icon_Element_Water", "v0.2", "element chip"), ("Icon_Element_Fire", "v0.2", "element chip"),
      ("Icon_Element_Acid", "v0.2", "element chip"), ("Icon_Element_Lightning", "v0.2", "element chip"),
      ("Icon_TripleSplicer", "v0.2", "pass: Triple Splicer"), ("Icon_AutoTarget", "v0.2", "pass: Auto Target"),
      ("Icon_ExtraEquip", "v0.2", "pass: +1 Equip Slot"), ("Icon_ExtraZoneSlots", "v0.2", "pass: +4 zone slots (\"+4 Tanks\" in code)"),
      ("Icon_OfflineStorage", "v0.2", "pass: 24h Offline"), ("Icon_2xCoins", "v0.2", "pass: 2x Coins"),
      ("Icon_2xXP", "v0.2", "pass: 2x XP"), ("Icon_VIP", "v0.2", "pass: VIP"),
      ("Icon_ExtraSplicer", "later", "replaced by Icon_TripleSplicer"),
      ("Icon_ExtraTanks", "later", "replaced by Icon_ExtraZoneSlots"),
      ("Icon_AutoCollect", "later", "first-design pass"), ("Icon_2xBiomass", "later", "first-design pass")]),
]

LATER_NOTES = {
    "MutantBodies": "body for a later update", "MutantTraits": "event / mythic trait for a later update",
    "MutantAuras": "spare aura (not in v0.2)", "MutantKits": "kit for a later body",
    "Plot": "modular pieces for other areas", "Plaza": "for a later social / VIP area", "Lab": "first-design machine",
}
STATUS_LABEL = {"v0.2": "**needed**", "optional": "optional", "later": "later"}


def main():
    manifest = json.load(open(os.path.join(ROOT, "manifest.json")))
    by = {e["name"]: e for e in manifest}
    used = set()
    lines = ["# Model catalog", "",
             "Every model in this folder, grouped by where the v0.2 game uses it. Generated by "
             "`blender/make_catalog.py` from `manifest.json`: run it again after a build.", "",
             "* **needed**: the v0.2 game uses it (`Integration_Spec.md` says where).",
             "* **optional**: fits v0.2, nice to have.",
             "* **later**: for a later update, or a spare from the first design.", "",
             "Sizes are W × D × H in studs at kit scale (mutants are scaled in game: see `Mutant_Visual_Spec.md`). "
             "Files: `fbx/<Category>/<Model>.fbx`, icons `previews/icons/<Model>.png`.", ""]
    rows_all = []
    counts = {"v0.2": 0, "optional": 0, "later": 0}

    def row(name, status, use):
        e = by[name]
        used.add(name)
        counts[status] += 1
        extra = [p["name"] for p in e["parts"] if p["name"] != name and "__" not in p["name"]]
        if e["category"] == "MutantKits":
            extra = ["Body, Trait_*, Aura_*, Element_*, Feral"]
        dims = " × ".join("%g" % d for d in e["dims"])
        icon = '<img src="../../previews/icons/%s.png" width="64">' % name
        return "| %s | `%s` | %s | %s | %s | %s | %s |" % (
            icon, name, STATUS_LABEL[status], use, dims, "{:,}".format(e["tris"]),
            ", ".join("`%s`" % x.replace(name, "…", 1) if x.startswith(name) else "`%s`" % x for x in extra) or "")

    head = ["| | Model | Status | Use in v0.2 | Size (studs) | Tris | Script parts |", "|---|---|---|---|---|---|---|"]
    for title, intro, items in SECTIONS:
        body = [row(n, s, u) for n, s, u in items if n in by]
        rows_all.append(("## " + title, intro, body))
    rest = [e for e in manifest if e["name"] not in used]
    later = [row(e["name"], "later", LATER_NOTES.get(e["category"], "not used by v0.2")) for e in rest]
    rows_all.append(("## Later and spare", "Ready for later updates (mythic bodies, event traits, trading and VIP "
                     "areas) or left over from the first design. Kept so nothing has to be remade.", later))

    total_tris = sum(e["tris"] for e in manifest)
    lines += ["| Status | Models |", "|---|---|"]
    lines += ["| needed for v0.2 | %d |" % counts["v0.2"], "| optional | %d |" % counts["optional"],
              "| later / spare | %d |" % counts["later"], "| **total** | **%d** (%s triangles) |"
              % (len(manifest), "{:,}".format(total_tris)), ""]
    for t, intro, body in rows_all:
        lines += [t, "", intro, ""] + head + body + [""]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        f.write("\n".join(lines))
    print("wrote", OUT, counts, "missing:", [n for _, _, it in SECTIONS for n, _, _ in it if n not in by])


if __name__ == "__main__":
    main()
