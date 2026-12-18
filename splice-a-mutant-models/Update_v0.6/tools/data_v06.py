#!/usr/bin/env python3
"""Grow a Mutant v0.6: the owner's update spec (0_Spec/GrowAMutant_Update_Spec.md) fitted onto the v0.5 numbers.

Single source of numbers for v0.6. Writes 1_Config/update_v06.json, 1_Config/GameConfigV06.lua and
1_Config/tables_v06.md. Reads the v0.5 data (Big_Update_v0.5/1_Data/update_v05.json) and only changes or adds
what v0.6 needs. Door prices are set from the simulator (6_Simulator) when its results exist.
"""
import copy
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                                   # Update_v0.6
V05 = os.path.join(os.path.dirname(ROOT), "Big_Update_v0.5")
sys.path.insert(0, os.path.join(V05, "tools"))
import update_data as U                                         # noqa: E402  (v0.5 helpers: nice, short, roll_odds ...)

D5 = json.load(open(os.path.join(V05, "1_Data", "update_v05.json")))
OUT = os.path.join(ROOT, "1_Config")
SIM_INCOME_LIVE = os.path.join(ROOT, "6_Simulator", "results", "income_first_reach.json")
# Door prices come from this frozen copy of the simulator's income, so re-running the simulator does not move them.
# To re-price the doors after an economy change: python3 tools/data_v06.py --refresh-doors (then re-run the simulator).
SIM_INCOME = os.path.join(ROOT, "1_Config", "door_price_income_basis.json")
if "--refresh-doors" in sys.argv or not os.path.exists(SIM_INCOME):
    if os.path.exists(SIM_INCOME_LIVE):
        import shutil
        shutil.copy(SIM_INCOME_LIVE, SIM_INCOME)
SX = {s["name"]: s["one_in"] for s in D5["species"]}
nice, short = U.nice, U.short

# =============================================================== feature flags (spec rule 6)
FEATURES = {
    "LevelCap300": True,            # Change 1
    "FrozenWild": True,             # Change 2
    "AbyssWild": True,              # Change 2
    "UpgraderReplacesSplicer": True,  # Changes 3 + 8
    "LegacySplicer": False,         # Change 3 rollback (old splicer code kept, off)
    "RebirthRelocksDoors": True,    # Change 4
    "HideEggOddsInInventory": True,  # Change 5
    "PerformanceLOD": True,         # Change 6
    "PerformanceModeToggle": True,  # Change 6
    "PostBreakCooldown": True,      # Change 7
    "AutoAttackEnabled": True,      # Change 7 (owner can turn auto off completely)
}

# =============================================================== Change 1: levels
LEVEL_CAP = 300
REBIRTHS = 20
# v0.5 rule kept ("max level rises with rebirths"): +10 per rebirth up to Rebirth 10 (unchanged for every live
# player), then +17 per rebirth so Rebirth 20 reaches the new cap of 300.
MAX_LEVEL_BY_REBIRTH = [30 + 10 * r for r in range(11)] + [130 + 17 * (r - 10) for r in range(11, REBIRTHS + 1)]
assert MAX_LEVEL_BY_REBIRTH[-1] == LEVEL_CAP
XP_KEEP_UPTO = 130          # the v0.5 curve is unchanged up to this level (nobody can be above ~L60 today)
XP_G = 1.03                 # above it: X(L) = X(130) * g^(L - 130)  (spec Change 1, smooth and monotonic)


def xp_to_next(n):
    if n <= XP_KEEP_UPTO:
        return U.xp_to_next(n)
    return nice(U.XP_A * XP_KEEP_UPTO ** U.XP_EXP * U.XP_GROW ** XP_KEEP_UPTO * XP_G ** (n - XP_KEEP_UPTO), 2)


# =============================================================== Change 2: islands
# area, unlock level (player), monsters [(name, body, level)], area boss or None
FROZEN = {
    "id": "FrozenWild", "shown": "Frozen Wild", "portal_from": "Feral Wilds (end of Storm rocks)",
    "unlock_boss": "The Storm Tyrant", "colour": "#AAE1FF", "lighting": "FrozenWild",
    "areas": [
        ("Frost Shore", 55, [("Frost Slime", "Blob", 52), ("Snow Crab", "Crab", 55), ("Ice Gecko", "Gecko", 58)],
         ("Snowball Goo", "Giant Blob", 60)),
        ("Pine Drifts", 65, [("Tundra Wolf", "Wolf", 63), ("Frost Owl", "Owl", 66), ("Rime Spider", "Spider", 69)],
         None),
        ("Ice Caverns", 75, [("Ice Bat", "Bat", 73), ("Glacier Mole", "Mole", 76),
                             ("Crystal Scorpion", "Scorpion", 79)], ("The Frostbite Hydra", "Giant Hydra", 85)),
        ("Aurora Fields", 85, [("Aurora Moth", "Moonmoth", 83), ("Frost Kitsune", "Kitsune", 86),
                               ("Ice Mantis", "Mantis", 89)], None),
        ("Blizzard Peak", 95, [("Blizzard Yeti", "Yeti", 93), ("Rime Griffin", "Griffin", 96),
                               ("Hailstorm Phoenix", "Phoenix", 99)], ("The Blizzard Wyrm", "Giant Wyvern", 105)),
    ],
    "server_boss": ("Frost Colossus", "Giant Mammoth", 80, "Frozen Crater"),
    "final_boss": "The Blizzard Wyrm",
}
ABYSS = {
    "id": "AbyssWild", "shown": "Abyss Wild", "portal_from": "Frozen Wild (Blizzard Peak)",
    "unlock_boss": "The Blizzard Wyrm", "colour": "#2EC4D6", "lighting": "AbyssWild",
    "areas": [
        ("Kelp Forest", 110, [("Kelp Slug", "Slug", 108), ("Reef Piranha", "Piranha", 112),
                              ("Bubble Frog", "Frog", 116)], ("Old Clamjaw", "Giant Crab", 120)),
        ("Coral Maze", 140, [("Coral Jellyfish", "Jellyfish", 138), ("Urchin Porcupine", "Porcupine", 143),
                             ("Reef Shark", "Shark", 148)], None),
        ("Sunken Wrecks", 175, [("Wreck Rat", "Rat", 172), ("Barnacle Basilisk", "Basilisk", 178),
                                ("Drowned Raptor", "Raptor", 184)], ("The Gloom Angler", "Giant Piranha", 185)),
        ("Glow Trench", 215, [("Lantern Worm", "Worm", 212), ("Sea Cobra", "Cobra", 218),
                              ("Glowray", "Haloray", 224)], None),
        ("Abyss Rift", 255, [("Abyss Kraken", "Kraken", 252), ("Deep Sentinel", "Sentinel", 260),
                             ("Void Starwhale", "Starwhale", 268)], ("The Abyss Sovereign", "Giant Kraken", 290)),
    ],
    "server_boss": ("Deep Leviathan", "Giant Leviathan", 200, "The Maw"),
    "final_boss": "The Abyss Sovereign",
}
ISLAND_FACTORS = {  # on top of the level formulas (6.7 of v0.5): the new islands hit a bit harder
    "FeralWild": {"hp": 1.0, "damage": 1.0, "rewards": 1.0},
    "FrozenWild": {"hp": 1.25, "damage": 1.25, "rewards": 1.3},
    "AbyssWild": {"hp": 1.5, "damage": 1.5, "rewards": 1.6},
}
BOSS_HP_X, SERVER_BOSS_HP_X = 30, 60
HP_SPLIT = 90                # monster HP grows x1.148 per level up to here (species keep getting rarer) ...
HP_LATE_G = 1.016            # ... then gently, because no rarer species exist past Glitch
MIN_DAMAGE_SHARE = 0.05      # boss kill credit (spec Change 2 rule 2)


def monster_hp(level, island="FeralWild"):
    base = 50 * 1.148 ** min(level, HP_SPLIT) * HP_LATE_G ** max(0, level - HP_SPLIT)
    return nice(base * ISLAND_FACTORS[island]["hp"], 2)


def monster_damage(level, island="FeralWild"):
    """Damage per hit to a player's pet team (abstract units: Vitality 0 pet has 100 HP per level)."""
    return nice(4 * level ** 1.15 * ISLAND_FACTORS[island]["damage"], 2)


# XP and Biomass per calm follow the v0.5 simulator's content curve: content step k for a level, 1.55x XP per step
ZONE_LEVELS = [z["level"] for z in D5["zones"]]


def content_step(level):
    """0..11 along the zone levels, then +1 per 20 levels past Black Hole (95)."""
    if level >= ZONE_LEVELS[-1]:
        return 11 + (level - ZONE_LEVELS[-1]) / 20
    for i in range(len(ZONE_LEVELS) - 1):
        a, b = ZONE_LEVELS[i], ZONE_LEVELS[i + 1]
        if a <= level < b:
            return i + (level - a) / (b - a)
    return 0.0


KILL_SECONDS = 10            # a level-fit team calms a monster in about 10 s (6 a minute)


def xp_per_calm(level, island="FeralWild"):
    return nice(4.0 * 1.55 ** content_step(level) * KILL_SECONDS * ISLAND_FACTORS[island]["rewards"], 2)


BIOMASS_LATE_G = 2.0         # Biomass per calm grows x4.6 per step like smashing, then x2 per step past Black Hole


def biomass_per_calm(level, island="FeralWild"):
    k = content_step(level)
    return nice(2.5 * 4.6 ** min(11, k) * BIOMASS_LATE_G ** max(0, k - 11) * KILL_SECONDS
                * ISLAND_FACTORS[island]["rewards"], 2)


AREA_DROPS = {   # per calmed monster (golden monsters x3, as v0.5)
    "Frost Shore": {"LuckPotion5": 0.012, "LuckPotion10": 0.003, "CloverLeaf": 0.03, "EssenceWater": 0.004},
    "Pine Drifts": {"LuckPotion5": 0.013, "LuckPotion10": 0.0035, "CloverLeaf": 0.032, "EssenceWater": 0.004},
    "Ice Caverns": {"LuckPotion5": 0.014, "LuckPotion10": 0.004, "LuckPotion25": 0.0003, "CloverLeaf": 0.035,
                    "EssenceWater": 0.005},
    "Aurora Fields": {"LuckPotion10": 0.005, "LuckPotion25": 0.0004, "CloverLeaf": 0.038, "EssenceLightning": 0.004},
    "Blizzard Peak": {"LuckPotion10": 0.006, "LuckPotion25": 0.0005, "CloverLeaf": 0.04, "EssenceLightning": 0.005,
                      "Catalyst": 0.0005},
    "Kelp Forest": {"LuckPotion10": 0.007, "LuckPotion25": 0.0006, "CloverLeaf": 0.045, "EssenceWater": 0.006},
    "Coral Maze": {"LuckPotion10": 0.008, "LuckPotion25": 0.0007, "CloverLeaf": 0.05, "EssenceAcid": 0.006},
    "Sunken Wrecks": {"LuckPotion10": 0.009, "LuckPotion25": 0.0008, "LuckPotion100": 0.00002, "CloverLeaf": 0.055,
                      "EssenceFire": 0.006, "Catalyst": 0.0008},
    "Glow Trench": {"LuckPotion25": 0.001, "LuckPotion100": 0.00003, "CloverLeaf": 0.06, "EssenceLightning": 0.007,
                    "Catalyst": 0.001},
    "Abyss Rift": {"LuckPotion25": 0.0012, "LuckPotion100": 0.00004, "CloverLeaf": 0.065, "EssenceFire": 0.007,
                   "Catalyst": 0.0012, "RainbowSerum": 0.0002},
}
NEW_BOSS_DROPS = {
    "Snowball Goo": {"always": ["LuckPotion5 x2", "CloverLeaf x6"], "chance": {"LuckPotion10": 0.4, "Catalyst": 0.05}},
    "Frost Colossus": {"always": ["LuckPotion10", "CloverLeaf x10"],
                       "chance": {"LuckPotion25": 0.2, "GoldenTotem": 0.05, "LuckPotion100": 0.02,
                                  "EssenceWater": 0.5}},
    "The Frostbite Hydra": {"always": ["LuckPotion10 x2", "CloverLeaf x12"],
                            "chance": {"LuckPotion25": 0.25, "LuckTotem": 0.2, "Catalyst": 0.1}},
    "The Blizzard Wyrm": {"always": ["LuckPotion10 x3", "CloverLeaf x20", "EssenceWater"],
                          "chance": {"LuckPotion25": 0.4, "LuckPotion100": 0.04, "GoldenTotem": 0.08,
                                     "GlitchTotem": 0.01, "RainbowSerum": 0.03, "Catalyst": 0.15}},
    "Old Clamjaw": {"always": ["LuckPotion10 x2", "CloverLeaf x15"], "chance": {"LuckPotion25": 0.35,
                                                                                 "Catalyst": 0.1}},
    "The Gloom Angler": {"always": ["LuckPotion25", "CloverLeaf x20"],
                         "chance": {"LuckPotion100": 0.05, "GoldenTotem": 0.1, "RainbowSerum": 0.03}},
    "Deep Leviathan": {"always": ["LuckPotion25", "CloverLeaf x25"],
                       "chance": {"LuckPotion100": 0.06, "GlitchTotem": 0.02, "RainbowSerum": 0.04,
                                  "StaticEgg": 0.15}},
    "The Abyss Sovereign": {"always": ["LuckPotion25 x2", "CloverLeaf x40", "EssenceFire", "EssenceLightning"],
                            "chance": {"LuckPotion100": 0.1, "GlitchTotem": 0.03, "RainbowSerum": 0.06,
                                       "Catalyst": 0.25, "StaticEgg": 0.3}},
}

# =============================================================== new egg sources (the Splicer is gone)
# Without splicing, rarity comes from stands, eggs and the wheel (all luck-driven). Eternal and tier 12 were
# splice-only in v0.5, so the new islands bring them back: two stands and one boss egg.
NEW_STANDS = [  # name, where, unlock level, pool (fallback first), top-prize odds at luck 1, needs
    ("Frost Egg", "Frozen Wild · Blizzard Peak", 95, ["Starwhale", "Moonbear", "Leviathan", "Sentinel", "Ouroboros"],
     0.0005, "FrozenWild"),
    ("Abyss Egg", "Abyss Wild · Coral Maze", 140, ["Leviathan", "Sentinel", "Quasar", "Ouroboros", "Chronowyrm"],
     0.0007, "AbyssWild"),
    ("Trench Egg", "Abyss Wild · Glow Trench", 215, ["Sentinel", "Quasar", "Ouroboros", "Chronowyrm", "Worldroot"],
     0.0007, "AbyssWild"),
]
# First 10 minutes without a Splicer: stronger Beginner's Luck and one guaranteed Epic at the end of the tutorial
BEGINNER_LUCK = {"start": 10.0, "end": 1.0, "minutes": 10}       # v0.5: x5
HELIX_GIFT_EGG = {"name": "Helix Gift Egg", "when": "end of the tutorial (about minute 5-7), once per account",
                  "pool": ["Wolf", "Jellyfish", "Panther"], "odds": [1 / 3, 1 / 3, 1 / 3],
                  "note": "always an Epic; the reveal shows the species' real 1 in X"}
STATIC_EGG = {  # dropped by The Abyss Sovereign (30%) and Deep Leviathan (15%); hatches like a stand egg
    "name": "Static Egg", "pool": ["Worldroot", "Null", "Glitch"], "glitch_odds_luck1": 1 / 3300,
}


# Three species were "Splices only" in v0.5 and have no other source. Each joins one live stand between its
# neighbours in rarity. The stand's top prize and price do not change (rarest first: the new species only takes
# chance from the commoner ones below it).
STAND_ADDITIONS = {"Treasure": "Manticore", "Magma": "Thunderbird", "Thunder": "Shardback"}


def changed_stands():
    out = []
    for st in D5["stands"]:
        add = STAND_ADDITIONS.get(st["name"])
        if not add:
            continue
        pool = sorted(st["pool"] + [add], key=lambda n: SX[n])
        old = U.roll_odds([(p, SX[p]) for p in st["pool"][1:]], st["stand_luck"], st["pool"][0])
        new = U.roll_odds([(p, SX[p]) for p in pool[1:]], st["stand_luck"], pool[0])
        out.append({"name": st["name"], "where": st["where"], "added": add, "pool": pool, "price": st["price"],
                    "stand_luck": st["stand_luck"], "odds_luck1_old": {k: round(v, 6) for k, v in old},
                    "odds_luck1": {k: round(v, 6) for k, v in new}})
    return out


def build_new_stand(name, where, lvl, pool, top, needs):
    luck_src = top * SX[pool[-1]]
    odds = U.roll_odds([(p, SX[p]) for p in pool[1:]], luck_src, pool[0])
    odds8 = U.roll_odds([(p, SX[p]) for p in pool[1:]], luck_src * U.STAND_LUCK_FOR_PRICE, pool[0])
    value = sum(pr * U.INCOME_A * SX[k] ** U.INCOME_EXP * U.payback_s(SX[k]) for k, pr in odds8)
    return {"name": name, "where": where, "unlock_level": lvl, "needs_island": needs,
            "price": nice(value * U.STAND_MARKUP, 2), "stand_luck": luck_src, "pool": pool,
            "odds_luck1": {k: round(v, 6) for k, v in odds},
            "odds_luck5": {k: round(v, 6) for k, v in U.roll_odds([(p, SX[p]) for p in pool[1:]], luck_src * 5,
                                                                   pool[0])}}


def static_egg():
    s = STATIC_EGG["glitch_odds_luck1"] * SX["Glitch"]
    pool = STATIC_EGG["pool"]
    rows = {}
    for luck in (1, 10, 25, 100):
        rows[str(luck)] = {k: v for k, v in U.roll_odds([(p, SX[p]) for p in pool[1:]], s * luck, pool[0])}
    return {"name": STATIC_EGG["name"], "source": "The Abyss Sovereign 30%, Deep Leviathan 15% per credited kill", "pool": pool,
            "egg_luck": s, "odds_by_luck": rows}


# =============================================================== Change 3 + 8: Upgrader
UPGRADER = {
    "RequiredLevel": 50,
    "Island": "Glowshroom Grove",            # the zone whose band holds level 50 (v0.5: opens at L48, Rebirth 2)
    "Machines": 1,                           # start with 1 near the spawn; add a 2nd copy (30+ studs away) if crowded
    "MaxLevel": 10,                          # stars per mutant
    "StatBonusPerLevel": 0.10,               # +10% income and damage per star, added: 10 stars = x2.0
    "CooldownSeconds": 3600,                 # per player, survives rejoin and rebirth
    "UpgradeFeeShards": 0,                   # owner knob; the cooldown is the limit for now
    "Ingredients": {                          # max 1 of each per upgrade, used only on success
        "Catalyst": {"effect": "adds 1 random trait if the mutant has a free trait slot (odds shown first); "
                               "with no free slot this star gives +20% instead of +10%",
                     "old_splicer_effect": "guaranteed a new trait in the next splice",
                     "mode": "Trait"},    # owner knob: "Trait" (old Splicer effect, random, odds shown) or
                                          # "DoubleBonus" (spec default: this star gives +20%, no randomness)
        "RainbowSerum": {"effect": "moves the aura up one tier (Normal > Gold > Diamond > Rainbow > Shadow > "
                                   "Nebula); at Nebula this star gives +15% instead",
                         "old_splicer_effect": "moved an aura up one tier"},
        "Essence": {"effect": "+1 extra star (this upgrade gives +2, capped at MaxLevel); a Water/Fire/Acid/Lightning "
                              "Essence also sets the mutant's element if it has none",
                    "old_splicer_effect": "chose an element; needed to evolve (evolving still uses Essences)"},
    },
    "SkipProduct": {"name": "UpgraderCooldownSkip", "price_robux": 19},
}

# =============================================================== Change 4: rebirth
REBIRTH = {"ResetDoors": True, "ResetPortals": True, "KeepUpgraderCooldown": True, "TeleportToBase": True,
           "RegionCheckHz": 3}
# v0.5 growth for Rebirths 1-12 (unchanged for live players); smoothed after that so the Biomass wait never jumps
REBIRTH_COST_GROW_LATE = [9, 8, 7.5, 6.5, 6, 5.5, 4, 3.5, 2.5, 2.2, 2, 1.8, 1.5, 1.5, 1.7, 2.0, 2.0, 2.0, 2.0]
REBIRTH_PERKS = {   # v0.5 perks that named the Splicer are replaced
    1: "Auto-Hatch at stands",
    2: "+2 garden slots",
    3: "4th pet slot",
    4: "Potion Mixer recipe: Luck Totem; +2 garden slots",
    5: "Rebirth hat: Helix Halo; 1 Essence of each element",
    6: "+2 garden slots",
    7: "Stands hatch 3 at once",
    10: "Gold name tag; 5th pet slot",
    12: "Upgrader: preview shows the next 3 stars",
    15: "Rainbow name tag; +2 garden slots",
    18: "6th pet slot",
    20: "Max rebirth: title 'Mad Scientist' and the Helix Crown hat",
}

# =============================================================== Change 7: combat
COMBAT = {"PostBreakCooldown": 1.5, "AutoAttackEnabled": True, "CooldownAppliesTo": "every mutant that was hitting "
          "the broken object", "SmashIncomeEffect": 0.78}

# =============================================================== Change 6: performance
PERFORMANCE = {
    "LOD": {"FullModelStuds": 120, "LOD1Studs": 300, "MaxAnimatedPerClient": 60, "MaxAnimatedPerClientLow": 20},
    "Scheduler": {"GardenMutantHz": 8, "BatchSize": 40},
    "Network": {"RemoteTokensPerSecond": 20, "RemoteBurst": 40, "ReplicationHz": 10},
    "Events": {"MaxEventEntitiesPerServer": 60, "ParticleRateCap": {"Low": 10, "Medium": 40, "High": 120},
               "EmitterCullStuds": 200},
    "Targets": {"ServerHeartbeatHz": 55, "ClientFpsGarden": 60, "ClientFpsEvent": 45, "LowEndPerfModeFps": 30,
                "NetworkReceiveKBs": 50},
    "PerformanceMode": {   # what the Settings toggle changes on that client only
        "MaxAnimatedPerClient": 20, "FullModelStuds": 60, "LOD1Studs": 150, "OtherGardensStuds": 120,
        "Particles": "Low", "CooldownRingStuds": 60, "EventFx": "one per area, not per player",
        "DefaultOnIfQualityLevelAtMost": 3},   # first launch: on if the player's saved Roblox graphics level is 1-3
}

PRODUCTS = {"UpgraderSkip": {"name": "UpgraderCooldownSkip", "price_robux": 19, "id": 0}}

# =============================================================== doors (zones + island areas) and prices
DOOR_MINUTES_FIRST_REACH = 20   # a door costs this many minutes of a typical player's income when they first reach
                                # its level (from the simulator); re-buying after a rebirth is then much faster


def door_minutes(level):
    """Cheap at the start (the first 10 minutes stay fast), 20 minutes of income from level 45 on."""
    return min(DOOR_MINUTES_FIRST_REACH, 1.0 + level * 0.42)


def doors(sim_income=None):
    rows = []
    for z in D5["zones"]:
        rows.append({"id": "Zone_" + z["name"].replace(" ", ""), "shown": z["name"], "kind": "zone",
                     "island": "Simulator", "level": z["level"], "price_v05": z["price"]})
    for w in D5["wilds"]:
        rows.append({"id": "Feral_" + w["area"].title().replace(" ", ""), "shown": w["area"], "kind": "area",
                     "island": "FeralWild", "level": w["level"], "price_v05": w["price"]})
    for isl in (FROZEN, ABYSS):
        for a in isl["areas"]:
            rows.append({"id": isl["id"] + "_" + a[0].replace(" ", ""), "shown": a[0], "kind": "area",
                         "island": isl["id"], "level": a[1], "price_v05": None})
    for r in rows:
        if r["level"] <= 1:
            r["price"] = 0
        elif sim_income and str(r["level"]) in sim_income:
            r["price"] = nice(sim_income[str(r["level"])] * door_minutes(r["level"]) * 60, 2)
        else:
            r["price"] = r["price_v05"] if r["price_v05"] is not None else nice(1e9 * 2.0 ** ((r["level"] - 50) / 4), 2)
    # Feral Shore stays free (starter area)
    for r in rows:
        if r["id"] == "Feral_Shore":
            r["price"] = 0
    return rows


def rebirth_rows():
    rows = []
    for r in range(1, REBIRTHS + 1):
        grow = U.REBIRTH_COST_GROW if REBIRTH_COST_GROW_LATE is None else REBIRTH_COST_GROW_LATE
        cost = nice(U.REBIRTH_COST_0 * math.prod(grow[:r - 1]), 2)
        lo, hi = MAX_LEVEL_BY_REBIRTH[r - 1], MAX_LEVEL_BY_REBIRTH[r]
        rows.append({"rebirth": r, "need_level": lo, "cost": cost,
                     "cost_vs_last": grow[r - 2] if r > 1 else None, "new_max_level": hi,
                     "income_mult_after": round(1 + U.REBIRTH_INCOME_PER * r, 2),
                     "luck_bonus_pct_after": U.PERMANENT_LUCK["per_rebirth"] * r,
                     "perk": REBIRTH_PERKS.get(r, "")})
    return rows


def island_rows(isl):
    iid = isl["id"]
    areas = []
    for name, lvl, mons, boss in isl["areas"]:
        areas.append({
            "name": name, "level": lvl, "drops": AREA_DROPS[name],
            "monsters": [{"name": m, "body": b, "level": L, "hp": monster_hp(L, iid), "damage": monster_damage(L, iid),
                          "xp": xp_per_calm(L, iid), "biomass": biomass_per_calm(L, iid)} for m, b, L in mons],
            "boss": None if not boss else {"name": boss[0], "body": boss[1], "level": boss[2],
                                           "hp": nice(monster_hp(boss[2], iid) * BOSS_HP_X, 2),
                                           "damage": nice(monster_damage(boss[2], iid) * 2.5, 2),
                                           "xp": nice(xp_per_calm(boss[2], iid) * 40, 2),
                                           "biomass": nice(biomass_per_calm(boss[2], iid) * 40, 2),
                                           "final": boss[0] == isl["final_boss"]},
        })
    sb = isl["server_boss"]
    return {"id": iid, "shown": isl["shown"], "portal_from": isl["portal_from"], "unlock_boss": isl["unlock_boss"],
            "colour": isl["colour"], "lighting_preset": isl["lighting"], "areas": areas,
            "server_boss": {"name": sb[0], "body": sb[1], "level": sb[2], "place": sb[3],
                            "hp": nice(monster_hp(sb[2], iid) * SERVER_BOSS_HP_X, 2),
                            "damage": nice(monster_damage(sb[2], iid) * 2.0, 2),
                            "xp": nice(xp_per_calm(sb[2], iid) * 60, 2),
                            "biomass": nice(biomass_per_calm(sb[2], iid) * 60, 2)},
            "final_boss": isl["final_boss"]}


def level_bands():
    return [
        {"band": "Starter zones (Simulator)", "levels": "1-47", "entry": "zone doors (level + Biomass)"},
        {"band": "Level-50 island: Glowshroom Grove (Upgrader)", "levels": "48-59", "entry": "zone door, Lv 48"},
        {"band": "Feral Wilds (existing)", "levels": "5-65", "entry": "area doors; final boss The Storm Tyrant Lv 65"},
        {"band": "Frozen Wild (new)", "levels": "55-105", "entry": "portal after The Storm Tyrant; area doors inside"},
        {"band": "Abyss Wild (new)", "levels": "110-300", "entry": "portal after The Blizzard Wyrm; area doors inside"},
    ]


def build():
    sim_income = json.load(open(SIM_INCOME)) if os.path.exists(SIM_INCOME) else None
    d = {
        "version": "0.6",
        "based_on": "update_v05.json (only the parts below change or are new)",
        "features": FEATURES,
        "levels": {"cap": LEVEL_CAP, "max_level_by_rebirth": MAX_LEVEL_BY_REBIRTH, "xp_keep_upto": XP_KEEP_UPTO,
                   "xp_growth_above": XP_G, "xp_to_next": {str(n): xp_to_next(n) for n in range(1, LEVEL_CAP)},
                   "bands": level_bands()},
        "rebirth": dict(REBIRTH, rows=rebirth_rows()),
        "doors": doors(sim_income),
        "door_price_rule": f"min({DOOR_MINUTES_FIRST_REACH}, 1 + 0.42 x level) minutes of a typical player's income "
                           f"when they first reach the door's level (simulator)" if sim_income else "v0.5 prices",
        "islands": [island_rows(FROZEN), island_rows(ABYSS)],
        "island_factors": ISLAND_FACTORS,
        "boss_rules": {"MinDamageShare": MIN_DAMAGE_SHARE, "boss_hp_x": BOSS_HP_X,
                       "server_boss_hp_x": SERVER_BOSS_HP_X},
        "formulas": {
            "monster_hp": f"50 * 1.148^min(L,{HP_SPLIT}) * {HP_LATE_G}^max(0,L-{HP_SPLIT}) * islandHp",
            "monster_damage": "4 * L^1.15 * islandDamage",
            "xp_per_calm": "4 * 1.55^step(L) * 10 * islandRewards  (step: 0..11 along the zone levels, then +1 per "
                           "20 levels past 95)",
            "biomass_per_calm": "2.5 * 4.6^min(11, step(L)) * 2^max(0, step(L)-11) * 10 * islandRewards",
            "xp_to_next": f"v0.5 curve up to L{XP_KEEP_UPTO}; then X(130) * {XP_G}^(L-130)",
        },
        "boss_drops_new": NEW_BOSS_DROPS,
        "stands_new": [build_new_stand(*s) for s in NEW_STANDS],
        "stands_changed": changed_stands(),
        "static_egg": static_egg(),
        "beginner_luck": BEGINNER_LUCK,
        "helix_gift_egg": HELIX_GIFT_EGG,
        "upgrader": UPGRADER,
        "combat": COMBAT,
        "performance": PERFORMANCE,
        "products": PRODUCTS,
    }
    return d


def md_tables(d):
    L = ["# v0.6 tables (generated by tools/data_v06.py)", ""]
    L += ["## Max level by rebirth", "", "| Rebirths | " + " | ".join(str(r) for r in range(0, 21)) + " |",
          "|---|" + "---|" * 21,
          "| Max level | " + " | ".join(str(v) for v in d["levels"]["max_level_by_rebirth"]) + " |", ""]
    L += ["## Rebirth", "", "| Rebirth | Needs level | Costs | Max level after | Perk |", "|---|---|---|---|---|"]
    for r in d["rebirth"]["rows"]:
        L.append(f"| {r['rebirth']} | {r['need_level']} | {short(r['cost'])} | {r['new_max_level']} | {r['perk'] or '-'} |")
    L += ["", "## Doors (relock on rebirth)", "", "| Door | Island | Level | Price | v0.5 price |", "|---|---|---|---|---|"]
    for r in d["doors"]:
        L.append(f"| {r['shown']} | {r['island']} | {r['level']} | {short(r['price']) if r['price'] else 'free'} | "
                 f"{short(r['price_v05']) if r['price_v05'] else ('free' if r['price_v05'] == 0 else 'new')} |")
    for isl in d["islands"]:
        L += ["", f"## {isl['shown']}", "", f"Portal from {isl['portal_from']}; opens after **{isl['unlock_boss']}**.",
              "", "| Area | Lv | Monster (body) | Lv | HP | Damage | XP | Biomass |", "|---|---|---|---|---|---|---|---|"]
        for a in isl["areas"]:
            for i, m in enumerate(a["monsters"]):
                L.append(f"| {a['name'] if i == 0 else ''} | {a['level'] if i == 0 else ''} | {m['name']} ({m['body']}) | "
                         f"{m['level']} | {short(m['hp'])} | {short(m['damage'])} | {short(m['xp'])} | {short(m['biomass'])} |")
        L += ["", "| Boss | Body | Lv | HP | Damage | XP | Biomass |", "|---|---|---|---|---|---|---|"]
        for a in isl["areas"]:
            b = a["boss"]
            if b:
                L.append(f"| {b['name']}{' (final)' if b['final'] else ''} | {b['body']} | {b['level']} | {short(b['hp'])} | "
                         f"{short(b['damage'])} | {short(b['xp'])} | {short(b['biomass'])} |")
        s = isl["server_boss"]
        L.append(f"| {s['name']} (whole server, {s['place']}) | {s['body']} | {s['level']} | {short(s['hp'])} | "
                 f"{short(s['damage'])} | {short(s['xp'])} | {short(s['biomass'])} |")
    L += ["", "## Live stands that gain a former splice-only species", "",
          "| Stand | Adds | Odds at luck x1 (new) |", "|---|---|---|"]
    for c in d["stands_changed"]:
        L.append("| %s | %s | %s |" % (c["name"], c["added"], ", ".join(
            "%s %s" % (k, U.pct(v)) for k, v in sorted(c["odds_luck1"].items(), key=lambda kv: kv[1]))))
    L += ["", "## New stands", "", "| Stand | Where | Lv | Price | Odds at luck x1 |", "|---|---|---|---|---|"]
    for s in d["stands_new"]:
        L.append(f"| {s['name']} | {s['where']} | {s['unlock_level']} | {short(s['price'])} | " +
                 ", ".join(f"{k} {U.pct(v)}" for k, v in s["odds_luck1"].items()) + " |")
    se = d["static_egg"]
    L += ["", f"## {se['name']} ({se['source']})", "", "| Luck | " + " | ".join(se["pool"][::-1]) + " |",
          "|---|---|---|---|"]
    for luck, row in se["odds_by_luck"].items():
        L.append(f"| x{luck} | " + " | ".join("-" if row[k] <= 0 else ("1 in " + short(round(1 / row[k]))) if row[k] < 0.2
                                             else U.pct(row[k]) for k in se["pool"][::-1]) + " |")
    L += ["", "## XP to next level (every 10th)", "", "| Level | XP | Level | XP | Level | XP |", "|---|---|---|---|---|---|"]
    lv = list(range(10, 300, 10))
    for i in range(0, len(lv), 3):
        L.append("| " + " | ".join(f"{n} | {short(d['levels']['xp_to_next'][str(n)])}" for n in lv[i:i + 3]) + " |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    d = build()
    os.makedirs(OUT, exist_ok=True)
    json.dump(d, open(os.path.join(OUT, "update_v06.json"), "w"), indent=1)
    open(os.path.join(OUT, "tables_v06.md"), "w").write(md_tables(d))
    print("doors", len(d["doors"]), "| price rule:", d["door_price_rule"])
