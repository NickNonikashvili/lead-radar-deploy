"""Grow a Mutant, update v0.5: every number of the new design in one place.

Run:  python3 update_data.py
Writes ../1_Data/update_v05.json, ../1_Data/UpdateV05Data.lua and
../1_Data/tables.md (the tables the developer MD quotes).

Everything the game needs (rarity "1 in X", income, damage, prices, stands,
splice rolls, luck items, drops, levels, rebirth) is derived here from a few
constants, so a later re-tune changes one number and re-runs this script.
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "1_Data")
ROSTER = os.path.join(os.path.dirname(ROOT), "Roster_Expansion_v0.4", "1_Data", "roster_v04.json")

# ----------------------------------------------------------------- numbers
SUFFIX = ["", "K", "M", "B", "T", "Qa", "Qi", "Sx", "Sp", "Oc", "No", "Dc"]


def short(v, sig=3):
    """1234 -> 1.23K, 7.3e15 -> 7.3Qa (the game's own K/M/B/T/Qa/Qi)."""
    if v is None:
        return "-"
    if v < 1000:
        if abs(v - round(v)) < 1e-9:
            return f"{int(round(v)):,}"
        return f"{v:.{sig}g}"
    e = min(int(math.log10(v) // 3), len(SUFFIX) - 1)
    m = v / 10 ** (3 * e)
    txt = f"{m:.{sig}g}"
    if "e" in txt:
        txt = f"{m:.0f}"
    return txt + SUFFIX[e]


def nice(v, sig=2):
    """Round to `sig` significant digits (prices and incomes look clean)."""
    if v <= 0:
        return 0
    p = 10 ** (math.floor(math.log10(v)) - sig + 1)
    r = round(v / p) * p
    return int(r) if r >= 10 else round(r, 2)


# ----------------------------------------------------------------- tiers
# x_from      : the "1 in X" where the tier starts
# splice_E    : splice source luck = splice_E * X of the stronger parent
# splice_s    : seconds a splice takes (by the stronger parent's tier)
# fee_s       : splice fee = fee_s seconds of the stronger parent's income
TIERS = [
    # name, shown, main, second, x_from, splice_E, splice_s, fee_s
    ("Common", "Common", "#9EA3B8", "#6E7488", 1, 0.060, 15, 20),
    ("Uncommon", "Uncommon", "#5CC23A", "#3A8F22", 10, 0.050, 25, 30),
    ("Rare", "Rare", "#4FA8FF", "#2C74D6", 100, 0.040, 40, 45),
    ("Epic", "Epic", "#A27BFF", "#6F45E0", 1e3, 0.030, 60, 60),
    ("Legendary", "Legendary", "#FFB020", "#E07A00", 1e4, 0.022, 90, 90),
    ("Mythic", "Mythic", "#FF4F7B", "#C21F4E", 1e5, 0.016, 150, 120),
    ("Chromatic", "Chromatic", "#78FFEB", "#FF7AC8", 1e6, 0.012, 240, 150),
    ("Divine", "Divine", "#FFD54A", "#FFF6D6", 1e7, 0.009, 360, 180),
    ("Celestial", "Celestial", "#8FE3FF", "#B9A2FF", 1e8, 0.0065, 540, 240),
    ("Cosmic", "Cosmic", "#FF4FD8", "#1B1446", 1e10, 0.0045, 780, 300),
    ("Eternal", "Eternal", "#FF2E4D", "#FFB020", 1e12, 0.003, 1200, 360),
    ("Glitched", "?@$73.gndkx!", "#00F0FF", "#FF00D4", 1e15, 0.002, 1800, 420),
]
TIER_INDEX = {t[0]: i for i, t in enumerate(TIERS)}

# ----------------------------------------------------------------- species
# The "1 in X" of each of the 64 species, in v0.4 order (rarer = later).
SPECIES_X = {
    "Blob": 2, "Ant": 3, "Beetle": 4, "Gecko": 5, "Rat": 6, "Slug": 7, "Mole": 8,
    "Scorpion": 12, "Hornet": 18, "Crab": 25, "Piranha": 35, "Spider": 50, "Porcupine": 75,
    "Frog": 120, "Owl": 160, "Mantis": 220, "Cobra": 300, "Shark": 420, "Raptor": 600, "Bat": 800,
    "Jellyfish": 1.2e3, "Wolf": 1.6e3, "Panther": 2.2e3, "Angel": 3e3, "Demon": 3e3, "Worm": 4.2e3,
    "Mammoth": 6e3, "Axolotl": 8.5e3,
    "Yeti": 12e3, "Basilisk": 16e3, "Kraken": 22e3, "Minotaur": 30e3, "Griffin": 42e3,
    "Hydra": 55e3, "Kitsune": 72e3, "Manticore": 90e3,
    "Dragon": 125e3, "Unicorn": 180e3, "Phoenix": 260e3, "Cerberus": 380e3, "Thunderbird": 550e3,
    "Wyvern": 800e3,
    "Reaper": 1.25e6, "Prismstag": 1.9e6, "Shardback": 2.9e6, "Golem": 4.4e6, "Glasswing": 6.6e6,
    "Qilin": 12e6, "Haloray": 28e6, "Sunscarab": 65e6,
    "Orbweaver": 150e6, "Moonmoth": 400e6, "Skyserpent": 1e9, "Starwhale": 2.5e9, "Moonbear": 6.5e9,
    "Leviathan": 15e9, "Singularity": 50e9, "Sentinel": 160e9, "Quasar": 500e9,
    "Ouroboros": 1.5e12, "Chronowyrm": 20e12, "Worldroot": 250e12,
    "Null": 1.1e15, "Glitch": 7.3e15,
}

INCOME_A, INCOME_EXP = 1.0, 0.62      # base income/s = A * X^exp
DAMAGE_A, DAMAGE_EXP = 10.0, 0.36     # pet damage per hit = A * X^exp
# A new mutant should pay for itself in this many seconds of its own income (by tier, with a smooth
# step inside each tier). Shop prices and stand prices both come from this table.
PAYBACK_S = {"Common": 30, "Uncommon": 70, "Rare": 180, "Epic": 480, "Legendary": 1500, "Mythic": 4500,
             "Chromatic": 13000, "Divine": 35000, "Celestial": 80000, "Cosmic": 180000, "Eternal": 400000,
             "Glitched": 800000}
STAND_LUCK_FOR_PRICE = 8.0     # stands are priced for a player with luck x8 (typical mid-game luck in the simulator)

# Special ways to get a species (everything else: shop up to Legendary, then rolls)
SPECIAL_HOW = {
    "Angel": "Shop, only during the Celestial Clash event",
    "Demon": "Shop, only during the Celestial Clash event",
    "Axolotl": "VIP Lab owners (free one a day from the VIP Daily Vault)",
}
SHOP_STOCK = {  # chance a species of this tier is in one 5-minute restock
    "Common": 1.0, "Uncommon": 0.9, "Rare": 0.7, "Epic": 0.4, "Legendary": 0.15}
NOT_IN_SHOP = {"Hydra", "Manticore", "Wyvern", "Angel", "Demon", "Axolotl"}


def tier_of_x(x):
    t = 0
    for i, row in enumerate(TIERS):
        if x >= row[4]:
            t = i
    return t


def income_of(x):
    return nice(INCOME_A * x ** INCOME_EXP, 2)


def damage_of(x):
    return nice(DAMAGE_A * x ** DAMAGE_EXP, 2)


def payback_s(x):
    """Seconds of its own income a mutant of rarity X costs (log-smooth between tier starts)."""
    t = tier_of_x(x)
    a = PAYBACK_S[TIERS[t][0]]
    if t + 1 >= len(TIERS):
        return a
    b = PAYBACK_S[TIERS[t + 1][0]]
    lo, hi = math.log(TIERS[t][4]), math.log(TIERS[t + 1][4])
    f = min(1.0, max(0.0, (math.log(x) - lo) / (hi - lo)))
    return a * (b / a) ** f


def shop_price(x):
    return nice(INCOME_A * x ** INCOME_EXP * payback_s(x), 2)


# ----------------------------------------------------------------- rolls
def roll_odds(pool, luck, fallback=None):
    """Rarest-first roll. pool = [(name, X)], each hit chance min(1, luck/X).
    Returns [(name, probability)] (rarest first, then the fallback)."""
    out, miss = [], 1.0
    for name, x in sorted(pool, key=lambda p: -p[1]):
        q = min(1.0, luck / x)
        out.append((name, miss * q))
        miss *= 1 - q
    if fallback:
        out.append((fallback, miss))
    return out


# ----------------------------------------------------------------- stands
# name, where, unlock level, top-prize odds at luck 1, pool (fallback first)
STANDS = [  # unlock levels above 30 need rebirths, so the best stands come with rebirths
    ("Sprout", "Main island", 2, ["Ant", "Beetle", "Scorpion", "Crab", "Frog"]),
    ("Bloom", "Main island", 6, ["Crab", "Piranha", "Porcupine", "Owl", "Bat"]),
    ("Toxic", "Main island", 10, ["Owl", "Mantis", "Shark", "Jellyfish", "Mammoth"]),
    ("Gilded", "Treasure Vault", 14, ["Raptor", "Bat", "Wolf", "Worm", "Kraken"]),
    ("Glacier", "Frozen Mine", 18, ["Wolf", "Panther", "Mammoth", "Basilisk", "Kitsune"]),
    ("Void", "Cosmic Rift", 23, ["Mammoth", "Yeti", "Kraken", "Hydra", "Phoenix"]),
    ("Treasure", "Chest Island", 28, ["Hydra", "Kitsune", "Unicorn", "Cerberus", "Prismstag"]),
    ("Magma", "Lava Falls", 34, ["Dragon", "Unicorn", "Cerberus", "Wyvern", "Golem"]),
    ("Thunder", "Thunder Peak", 40, ["Wyvern", "Reaper", "Prismstag", "Glasswing", "Haloray"]),
    ("Candy", "Candy Cove", 47, ["Golem", "Glasswing", "Qilin", "Haloray", "Orbweaver"]),
    ("Glowshroom", "Glowshroom Grove", 55, ["Qilin", "Haloray", "Sunscarab", "Orbweaver", "Skyserpent"]),
    ("Pearl", "Coral Kingdom", 66, ["Sunscarab", "Orbweaver", "Moonmoth", "Skyserpent", "Moonbear"]),
    ("Neon", "Neon City", 80, ["Skyserpent", "Starwhale", "Moonbear", "Leviathan", "Singularity"]),
    ("Black Hole", "Black Hole", 100, ["Moonbear", "Leviathan", "Singularity", "Sentinel", "Quasar"]),
]
STAND_TOP_ODDS = 0.002         # the top prize is 1 in 500 at luck x1
STAND_MARKUP = 1.5             # a hatch costs 1.5 x what its expected result would cost in the shop


def build_stands():
    rows = []
    for name, where, lvl, pool in STANDS:
        top = pool[-1]
        luck_src = STAND_TOP_ODDS * SPECIES_X[top]
        odds = roll_odds([(p, SPECIES_X[p]) for p in pool[1:]], luck_src, pool[0])
        odds3 = roll_odds([(p, SPECIES_X[p]) for p in pool[1:]], luck_src * STAND_LUCK_FOR_PRICE, pool[0])
        value = sum(pr * INCOME_A * SPECIES_X[k] ** INCOME_EXP * payback_s(SPECIES_X[k]) for k, pr in odds3)
        price = nice(value * STAND_MARKUP, 2)
        rows.append({
            "name": name, "where": where, "unlock_level": lvl, "price": price,
            "stand_luck": luck_src, "pool": pool,
            "odds_luck1": {k: round(v, 5) for k, v in odds},
            "odds_luck5": {k: round(v, 5) for k, v in roll_odds(
                [(p, SPECIES_X[p]) for p in pool[1:]], luck_src * 5, pool[0])},
        })
    return rows


# ----------------------------------------------------------------- splicing
SPLICE_REACH = 2               # a splice can climb at most 2 tiers above the stronger parent ...
SPLICE_REACH_EARLY = {"Common": 1, "Uncommon": 1, "Rare": 1}   # ... but only 1 tier from the first three tiers,
                                                                # so the early game climbs tier by tier


def reach_of(tier_index):
    return SPLICE_REACH_EARLY.get(TIERS[tier_index][0], SPLICE_REACH)
# Design knob: how many splices it takes on average to climb out of each tier
# (from its first species into the next tier) for a player with luck x4
# (a typical mid-game player: a charm, some rebirths and a potion now and then).
# splice_E per tier is solved from these numbers by calibrate_splice_E().
SPLICES_TO_CLIMB = {   # tuned with the simulator (2_Simulator) for the pacing targets in the developer MD
    "Common": 2, "Uncommon": 4, "Rare": 5, "Epic": 70, "Legendary": 330, "Mythic": 500,
    "Chromatic": 1000, "Divine": 2000, "Celestial": 3200, "Cosmic": 5500, "Eternal": 13000, "Glitched": 6500}
CALIBRATE_LUCK = 4.0
PARTNER_MAX_BELOW = 2          # the weaker parent may be at most 2 tiers below the stronger one
SAME_SPECIES_BONUS = 1.5       # both parents the same species
SAME_TIER_BONUS = 1.0          # (kept for the code; no bonus for the same tier)


NO_SPLICE = {"Angel", "Demon", "Axolotl"}   # event / VIP species: never the result of a splice (they can still be parents)


def splice_candidates(f_name, keep_special=False):
    xf = SPECIES_X[f_name]
    tf = tier_of_x(xf)
    return [(n, x) for n, x in SPECIES_X.items()
            if x > xf and tier_of_x(x) <= tf + reach_of(tf) and (keep_special or n not in NO_SPLICE)]


def splice_odds(f_name, luck=1.0, partner_bonus=1.0):
    xf = SPECIES_X[f_name]
    E = TIERS[tier_of_x(xf)][5]
    src = E * xf * partner_bonus
    return roll_odds(splice_candidates(f_name), src * luck, f_name), src


def _climb_splices(tier, E, luck, trials=500, seed=7):
    """Average splices from the first species of `tier` until the child is in a higher tier."""
    import random
    rng = random.Random(seed)
    names = sorted(SPECIES_X, key=lambda n: SPECIES_X[n])
    first = [n for n in names if tier_of_x(SPECIES_X[n]) == tier][0]
    goal = tier + 1
    if TIERS[tier][0] == "Glitched":      # Null -> Glitch
        first, goal = "Null", None
    total = 0
    cap = 200000
    for _ in range(trials):
        cur, n = first, 0
        while n < cap:
            n += 1
            xf = SPECIES_X[cur]
            src = E * xf * luck
            for c, x in sorted(splice_candidates(cur), key=lambda p: -p[1]):
                if rng.random() < min(1.0, src / x):
                    cur = c
                    break
            if goal is None and cur == "Glitch":
                break
            if goal is not None and tier_of_x(SPECIES_X[cur]) >= goal:
                break
        total += n
    return total / trials


def calibrate_splice_E():
    """Solve splice_E per tier from SPLICES_TO_CLIMB (cached per tier in _splice_E_cache.json)."""
    cache_path = os.path.join(HERE, "_splice_E_cache.json")
    base = json.dumps([CALIBRATE_LUCK, SPLICE_REACH, SPECIES_X, [t[4] for t in TIERS]], sort_keys=True)
    cache = {}
    if os.path.exists(cache_path):
        c = json.load(open(cache_path))
        if c.get("base") == base:
            cache = c.get("per_tier", {})
    out = {}
    for i, t in enumerate(TIERS):
        target = SPLICES_TO_CLIMB[t[0]]
        key = "%s:%s" % (t[0], target)
        if any(c in NO_SPLICE for n in SPECIES_X if tier_of_x(SPECIES_X[n]) == i
               for c, _ in splice_candidates(n, keep_special=True)):
            key += ":no-splice=" + ",".join(sorted(NO_SPLICE))
        if reach_of(i) != SPLICE_REACH:
            key += ":reach=%d" % reach_of(i)
        if key in cache:
            out[t[0]] = cache[key]
            continue
        # Splices needed scale almost exactly with 1/E (chances are small), so a few
        # Newton-like steps E <- E * measured / target converge fast. Start from any cached E of this tier.
        E = next((v for k, v in cache.items() if k.split(":")[0] == t[0]), 0.003)
        for step, trials in enumerate((120, 200, 400)):
            n = _climb_splices(i, E, CALIBRATE_LUCK, trials=trials, seed=7 + step)
            E = min(1.0, E * n / target)
        out[t[0]] = cache[key] = float(f"{E:.3g}")
    json.dump({"base": base, "per_tier": cache}, open(cache_path, "w"))
    return out


# ----------------------------------------------------------------- variants
AURAS = [  # id, shown, colour, income x, damage x, base chance per roll (rarest first)
    ("Normal", "Normal", "#E6E6E6", 1.0, 1.0, None),
    ("Gold", "Gold", "#FFC832", 1.5, 1.25, 1 / 20),
    ("Diamond", "Diamond", "#96E1FF", 2.0, 1.5, 1 / 80),
    ("Rainbow", "Rainbow", "#FF78DC", 3.0, 2.0, 1 / 350),
    ("Shadow", "Shadow", "#9646FF", 4.5, 2.6, 1 / 1500),
    ("Cosmic", "Nebula", "#5AB4FF", 7.0, 3.5, 1 / 7000),
]
SIZES = [  # id, income x, base chance (rarest first), splice only?
    ("Tiny", 0.9, 1 / 12, False), ("Normal", 1.0, None, False), ("Big", 1.1, 1 / 8, False),
    ("Huge", 1.25, 1 / 30, False), ("Massive", 1.5, 1 / 120, False), ("Colossal", 2.0, 1 / 600, False),
    ("Titan", 3.0, 1 / 5000, True), ("Worldbreaker", 5.0, 1 / 60000, True),
]
AGES = [("Baby", 1.0), ("Young", 1.05, "30 min"), ("Adult", 1.1, "3 h"), ("Mature", 1.2, "12 h"),
        ("Elder", 1.3, "2 days"), ("Ancient", 1.4, "7 days"), ("Primordial", 1.5, "30 days")]
EVOLUTIONS = [("Evolved", 1.25), ("Ascended", 1.5), ("Transcendent", 2.0)]
TRAIT_BONUS = {"common": 5, "uncommon": 10, "rare": 15, "epic": 25, "legendary": 40, "limited": 30}
COMBO_BONUS = 20
MUTATION_BONUS = {  # v0.4 mutations: now additive percent, max 3 per mutant
    "Frozen": 25, "Overgrown": 20, "Fossilized": 35, "Shocked": 40, "Moonlit": 50, "Molten": 60,
    "Crystallized": 75, "Ghostly": 100, "Cursed": 150, "Radiant": 200, "Galactic": 250, "Corrupted": 400}
MARK_BONUS = {"Irradiated": 25, "Drenched": 15, "Blooming": 20, "Starlit": 50}

# ----------------------------------------------------------------- luck items
POTIONS = [  # id, shown, luck x, minutes, colour, how to get
    ("LuckPotion2", "Luck Potion x2", 2, 10, "#7ED957",
     "Feral Wilds drops (all areas), daily reward day 2, quests"),
    ("LuckPotion5", "Luck Potion x5", 5, 10, "#4FA8FF",
     "Feral Wilds drops (Jungle and up), Big Goo, Potion Mixer (3 x2)"),
    ("LuckPotion10", "Luck Potion x10", 10, 10, "#A27BFF",
     "Feral Wilds drops (Lava rocks and up), bosses, Potion Mixer (3 x5)"),
    ("LuckPotion25", "Luck Potion x25", 25, 5, "#FFB020",
     "Bosses (Abomination, Colossus, Storm Tyrant), Potion Mixer (3 x10 + 1 Clover Leaf)"),
    ("LuckPotion100", "Luck Potion x100", 100, 3, "#00F0FF",
     "Storm Tyrant 1 in 50, Feral Colossus 1 in 100, never sold"),
]
TOTEMS = [  # id, shown, luck x, minutes, radius (0 = whole server), how
    ("LuckTotem", "Luck Totem", 2, 15, 0, "Bosses, Arena Shop, Potion Mixer (2 x5 + 2 Clover Leaves)"),
    ("GoldenTotem", "Golden Totem", 3, 15, 0, "Feral Colossus, Storm Tyrant, 30-day login"),
    ("GlitchTotem", "Glitch Totem", 5, 10, 0, "Storm Tyrant 1 in 200; given to the server when someone breaks reality"),
]
CHARMS = [  # id, shown, luck x, how
    ("CloverCharmBronze", "Bronze Clover", 1.1, "Craft: 10 Clover Leaves"),
    ("CloverCharmSilver", "Silver Clover", 1.25, "Craft: Bronze Clover + 40 Clover Leaves + 500 DNA Shards"),
    ("CloverCharmGold", "Gold Clover", 1.5, "Craft: Silver Clover + 150 Clover Leaves + 5K DNA Shards"),
    ("CloverCharmRainbow", "Rainbow Clover", 2.0, "Craft: Gold Clover + 500 Clover Leaves + 1 Luck Potion x100"),
]
PERMANENT_LUCK = {  # additive percent inside the permanent bucket
    "per_rebirth": 5, "per_fortune_point": 0.2, "per_dex_species": 0.25, "lucky_pass": 50}
BEGINNER_LUCK = {"start": 5.0, "end": 1.0, "minutes": 10}
LUCK_CAP = 1000

# Drop table per calmed monster (chance per monster, before Fortune)
DROPS = {
    "Shore": {"LuckPotion2": 0.012, "CloverLeaf": 0.004},
    "Jungle": {"LuckPotion2": 0.015, "LuckPotion5": 0.003, "CloverLeaf": 0.008},
    "Lava rocks": {"LuckPotion2": 0.018, "LuckPotion5": 0.006, "LuckPotion10": 0.0008, "CloverLeaf": 0.012},
    "Mushroom bog": {"LuckPotion5": 0.010, "LuckPotion10": 0.0015, "CloverLeaf": 0.02},
    "Storm rocks": {"LuckPotion5": 0.012, "LuckPotion10": 0.003, "LuckPotion25": 0.0002, "CloverLeaf": 0.03},
}
GOLDEN_MONSTER = {"chance": 0.03, "drop_x": 3}
BOSS_DROPS = {
    "Big Goo": {"always": ["LuckPotion2 x2"], "chance": {"LuckPotion5": 0.35, "LuckTotem": 0.02}},
    "Feral Colossus": {"always": ["LuckPotion5 x2", "Clover Leaf x5"],
                       "chance": {"LuckPotion10": 0.4, "LuckPotion25": 0.05, "GoldenTotem": 0.03,
                                  "LuckPotion100": 0.01}},
    "The Abomination": {"always": ["LuckPotion10", "Clover Leaf x8"],
                        "chance": {"LuckPotion25": 0.12, "LuckTotem": 0.15}},
    "The Storm Tyrant": {"always": ["LuckPotion10 x2", "Clover Leaf x12"],
                         "chance": {"LuckPotion25": 0.25, "GoldenTotem": 0.06, "LuckPotion100": 0.02,
                                    "GlitchTotem": 0.005}},
}
MIXER = [  # Potion Mixer recipes (DNA Shards are the fee)
    ("3 x Luck Potion x2", "Luck Potion x5", 25),
    ("3 x Luck Potion x5", "Luck Potion x10", 120),
    ("3 x Luck Potion x10 + 1 Clover Leaf", "Luck Potion x25", 600),
    ("2 x Luck Potion x5 + 2 Clover Leaves", "Luck Totem", 200),
]

# ----------------------------------------------------------------- levels and rebirth
BASE_MAX_LEVEL = 30
MAX_LEVEL_PER_REBIRTH = 10
MAX_REBIRTH = 20
XP_A, XP_EXP, XP_GROW = 40.0, 1.75, 1.035   # xp to go from level n to n+1


def xp_to_next(n):
    return nice(XP_A * n ** XP_EXP * XP_GROW ** n, 2)


REBIRTH_COST_0 = 25e6       # Biomass for the first rebirth (about 10 minutes of a typical player's income at level 30)
# each rebirth costs this much more than the last one. Set from the simulator so the cost is about 10 minutes of
# a typical player's income at Rebirth 1, rising to about 4 hours late; early growth is steep, late growth gentle
# because income grows slower late. The gaps between rebirths still grow every time (levels need more XP too).
REBIRTH_COST_GROW = [9, 8, 7.5, 6.5, 6, 5.5, 4, 3.5, 2.5, 2.2, 2, 1.8, 1.7, 1.6, 1.5, 1.5, 1.5, 1.5, 1.5]
REBIRTH_INCOME_PER = 0.5    # +50% Biomass per rebirth (added, not multiplied)
REBIRTH_PERKS = {           # one-time unlocks (each rebirth also raises max level by 10, which opens new places)
    1: "2nd Splicer slot free. Opens (Lv 31-40): Mushroom bog, Magma stand, Candy Cove, Thunder stand, The Abomination",
    2: "Auto-Hatch at stands; +2 garden slots. Opens (Lv 41-50): Storm rocks, The Storm Tyrant, Candy stand, Glowshroom Grove",
    3: "4th pet slot. Opens (Lv 51-60): Glowshroom stand, Coral Kingdom",
    4: "Potion Mixer recipe: Luck Totem; +2 garden slots. Opens (Lv 61-70): Pearl stand",
    5: "3rd Splicer slot free; Rebirth hat: Helix Halo. Opens (Lv 71-80): Neon City, Neon stand",
    6: "+2 garden slots",
    7: "Stands hatch 3 at once. Opens (Lv 91-100): Black Hole zone and Black Hole stand",
    10: "Gold name tag; 5th pet slot",
    15: "Rainbow name tag; +2 garden slots",
    20: "Max rebirth: title 'Mad Scientist' and the Helix Crown hat",
}


def rebirth_row(r):
    """Row for reaching rebirth r (1-based): what it costs and what it gives."""
    need_level = BASE_MAX_LEVEL + MAX_LEVEL_PER_REBIRTH * (r - 1)
    return {
        "rebirth": r, "need_level": need_level,
        "cost": nice(REBIRTH_COST_0 * math.prod(REBIRTH_COST_GROW[:r - 1]), 2),
        "cost_vs_last": REBIRTH_COST_GROW[r - 2] if r > 1 else None,
        "new_max_level": need_level + MAX_LEVEL_PER_REBIRTH,
        "income_mult_after": round(1 + REBIRTH_INCOME_PER * r, 2),
        "luck_bonus_pct_after": PERMANENT_LUCK["per_rebirth"] * r,
        "perk": REBIRTH_PERKS.get(r, ""),
    }


# ----------------------------------------------------------------- world gates
ZONES = [  # name, level, price (Biomass), colour.  Levels above 30 need rebirths (max level = 30 + 10 per rebirth)
    ("Crystal Field", 1, 0, "#96E1FF"), ("Goo Marsh", 4, 600, "#8CF06E"),
    ("Treasure Vault", 8, 9e3, "#FFD25A"), ("Frozen Mine", 13, 120e3, "#AAE1FF"),
    ("Cosmic Rift", 18, 1.2e6, "#BE78FF"), ("Lava Falls", 24, 12e6, "#FF7832"),
    ("Thunder Peak", 30, 150e6, "#FFDE46"), ("Candy Cove", 38, 2.5e9, "#FF82CD"),
    ("Glowshroom Grove", 48, 50e9, "#46F0BE"), ("Coral Kingdom", 60, 1.2e12, "#FF8A76"),
    ("Neon City", 75, 40e12, "#FF3CDC"), ("Black Hole", 95, 2e15, "#FFB040"),
]
WILDS = [  # area, level, price, monster levels, boss
    ("Shore", 5, 0, "2-8", "Big Goo (Lv 10)"), ("Jungle", 12, 40e3, "10-20", ""),
    ("Lava rocks", 20, 2e6, "20-30", "The Abomination (Lv 40, needs Rebirth 1)"),
    ("Mushroom bog", 32, 1e9, "30-45", ""),
    ("Storm rocks", 45, 200e9, "45-65", "The Storm Tyrant (Lv 65, needs Rebirth 2)"),
]
GARDEN = {"start": 6, "buyable": 24, "first_price": 250, "grow": 1.42, "pass": 12, "rebirth_extra": 8}


def garden_slot_price(k):  # k = 1 for the 1st bought slot
    return nice(GARDEN["first_price"] * GARDEN["grow"] ** (k - 1), 2)


# ----------------------------------------------------------------- build
def build():
    global TIERS
    cal = calibrate_splice_E()
    TIERS = [t[:5] + (cal[t[0]],) + t[6:] for t in TIERS]
    roster = json.load(open(ROSTER))
    rows = []
    for b in roster["bodies"]:
        n = b["name"]
        x = SPECIES_X[n]
        t = tier_of_x(x)
        assert TIERS[t][0] == b["tier"], (n, TIERS[t][0], b["tier"])
        sold = t <= TIER_INDEX["Legendary"] and n not in NOT_IN_SHOP
        if n in SPECIAL_HOW:
            how = SPECIAL_HOW[n]
        elif sold:
            how = "Specimen Shop, stands, splices"
        else:
            how = "Stands and splices only" if any(n in s[3] for s in STANDS) else "Splices only"
        rows.append({
            "name": n, "new_in_v04": b["new"], "tier": TIERS[t][0], "tier_shown": TIERS[t][1],
            "one_in": x, "one_in_text": "1 in " + short(x), "income": income_of(x),
            "damage": damage_of(x), "shop_price": shop_price(x) if (sold or n in SPECIAL_HOW) else None,
            "shop_stock_chance": SHOP_STOCK.get(TIERS[t][0]) if sold else None,
            "how": how, "color": b["color"],
        })
    xs = [r["one_in"] for r in rows]
    assert xs == sorted(xs), "X must rise in roster order"

    tiers = [{"name": t[0], "shown": t[1], "color": t[2], "color2": t[3], "one_in_from": t[4],
              "one_in_from_text": "1 in " + short(t[4]), "splice_E": t[5], "splice_seconds": t[6],
              "splice_fee_seconds_of_income": t[7]} for t in TIERS]

    splice_rows = []
    for r in rows:
        odds, src = splice_odds(r["name"])
        up = 1 - dict(odds)[r["name"]]
        odds5, _ = splice_odds(r["name"], 5)
        up5 = 1 - dict(odds5)[r["name"]]
        nxt = [o for o in odds if o[0] != r["name"]]
        best = sorted(nxt, key=lambda o: SPECIES_X[o[0]])[:1]
        splice_rows.append({
            "species": r["name"], "source_luck": src, "upgrade_chance_luck1": round(up, 5),
            "upgrade_chance_luck5": round(up5, 5),
            "next_species": best[0][0] if best else None,
            "next_species_chance_luck1": round(best[0][1], 6) if best else None,
            "fee": nice(TIERS[tier_of_x(r["one_in"])][7] * r["income"], 2),
            "seconds": TIERS[tier_of_x(r["one_in"])][6],
        })

    data = {
        "version": "0.5",
        "formulas": {
            "income": f"{INCOME_A} * X^{INCOME_EXP}", "damage": f"{DAMAGE_A} * X^{DAMAGE_EXP}",
            "shop_price": "income * payback seconds of its tier (table payback_seconds)",
            "stand_price": f"{STAND_MARKUP} * shop value of the average hatch for a player with luck x{STAND_LUCK_FOR_PRICE}",
            "roll": "rarest first: each candidate hits with min(1, SourceLuck * PlayerLuck / X)",
            "splice_source_luck": "tier splice_E * X(stronger parent) * partner bonus",
            "player_luck": "Potion x Totem x Charm x Event x (1 + permanent percent / 100) x Beginner, max x" + str(LUCK_CAP),
            "income_total": "sum(garden base * mutant multiplier) * (1 + player bonuses) * rebirth * paid",
            "mutant_multiplier": "aura * size * age * evolution * (1 + traits% + combos% + mutations% + marks%)",
        },
        "tiers": tiers,
        "payback_seconds": PAYBACK_S,
        "species": rows,
        "shop_stock_chance": SHOP_STOCK,
        "stands": build_stands(),
        "splice": {"splices_to_climb_at_luck4": SPLICES_TO_CLIMB, "reach_tiers": SPLICE_REACH,
                   "reach_by_tier": {t[0]: reach_of(i) for i, t in enumerate(TIERS)}, "partner_max_tiers_below": PARTNER_MAX_BELOW,
                   "same_species_bonus": SAME_SPECIES_BONUS, "same_tier_bonus": SAME_TIER_BONUS,
                   "per_species": splice_rows},
        "auras": [{"id": a[0], "shown": a[1], "color": a[2], "income_mult": a[3], "damage_mult": a[4],
                   "base_chance": a[5]} for a in AURAS],
        "sizes": [{"id": s[0], "income_mult": s[1], "base_chance": s[2], "splice_only": s[3]} for s in SIZES],
        "ages": [{"id": a[0], "income_mult": a[1], "after": a[2] if len(a) > 2 else "birth"} for a in AGES],
        "evolutions": [{"id": e[0], "income_mult": e[1]} for e in EVOLUTIONS],
        "trait_bonus_pct_by_rarity": TRAIT_BONUS, "combo_bonus_pct": COMBO_BONUS,
        "mutation_bonus_pct": MUTATION_BONUS, "mark_bonus_pct": MARK_BONUS,
        "potions": [{"id": p[0], "shown": p[1], "luck": p[2], "minutes": p[3], "color": p[4], "how": p[5]}
                    for p in POTIONS],
        "totems": [{"id": t[0], "shown": t[1], "luck": t[2], "minutes": t[3], "how": t[5]} for t in TOTEMS],
        "charms": [{"id": c[0], "shown": c[1], "luck": c[2], "how": c[3]} for c in CHARMS],
        "permanent_luck_pct": PERMANENT_LUCK, "beginner_luck": BEGINNER_LUCK, "luck_cap": LUCK_CAP,
        "drops_per_monster": DROPS, "golden_monster": GOLDEN_MONSTER, "boss_drops": BOSS_DROPS,
        "potion_mixer": [{"in": m[0], "out": m[1], "dna_shards": m[2]} for m in MIXER],
        "levels": {"base_max": BASE_MAX_LEVEL, "per_rebirth": MAX_LEVEL_PER_REBIRTH,
                   "xp_to_next": {str(n): xp_to_next(n) for n in range(1, BASE_MAX_LEVEL
                                                                      + MAX_LEVEL_PER_REBIRTH * MAX_REBIRTH)}},
        "rebirths": [rebirth_row(r) for r in range(1, MAX_REBIRTH + 1)],
        "zones": [{"name": z[0], "level": z[1], "price": z[2], "color": z[3]} for z in ZONES],
        "wilds": [{"area": w[0], "level": w[1], "price": w[2], "monster_levels": w[3], "boss": w[4]}
                  for w in WILDS],
        "garden": dict(GARDEN, slot_prices=[garden_slot_price(k) for k in range(1, GARDEN["buyable"] + 1)]),
    }
    return data


# ----------------------------------------------------------------- writers
LUA_KEYWORDS = {"and", "break", "do", "else", "elseif", "end", "false", "for", "function", "goto", "if", "in",
                "local", "nil", "not", "or", "repeat", "return", "then", "true", "until", "while", "continue"}


def lua(v, ind=0):
    pad = "\t" * ind
    if isinstance(v, dict):
        if not v:
            return "{}"
        items = []
        for k, val in v.items():
            key = k if (isinstance(k, str) and k.isidentifier() and k not in LUA_KEYWORDS) else f'["{k}"]'
            items.append(f"{pad}\t{key} = {lua(val, ind + 1)},")
        return "{\n" + "\n".join(items) + f"\n{pad}}}"
    if isinstance(v, list):
        if not v:
            return "{}"
        return "{\n" + "\n".join(f"{pad}\t{lua(x, ind + 1)}," for x in v) + f"\n{pad}}}"
    if isinstance(v, bool):
        return "true" if v else "false"
    if v is None:
        return "nil"
    if isinstance(v, float) and (v != v or v in (float("inf"), float("-inf"))):
        raise ValueError("no NaN or infinity in the data")
    if isinstance(v, (int, float)):
        return repr(v) if isinstance(v, int) or not float(v).is_integer() else str(int(v)) if abs(v) < 2**53 else repr(v)
    return json.dumps(v)


def md_tables(d):
    L = []
    A = L.append
    A("<!-- generated by tools/update_data.py -->")
    A("### Tiers\n")
    A("| # | Tier | Shown as | From | Colour | Second | Splice time | Splice luck factor |")
    A("|---|---|---|---|---|---|---|---|")
    for i, t in enumerate(d["tiers"], 1):
        A(f"| {i} | {t['name']} | `{t['shown']}` | {t['one_in_from_text']} | `{t['color']}` | `{t['color2']}` "
          f"| {fmt_s(t['splice_seconds'])} | {t['splice_E']} |")
    A("\n### Species\n")
    A("| Species | Tier | Rarity | Income /s | Damage | Shop price | How to get |")
    A("|---|---|---|---|---|---|---|")
    for s in d["species"]:
        name = s["name"] + (" *(new)*" if s["new_in_v04"] else "")
        A(f"| {name} | {s['tier_shown']} | {s['one_in_text']} | {short(s['income'])} | {short(s['damage'])} "
          f"| {short(s['shop_price']) if s['shop_price'] else '-'} | {s['how']} |")
    A("\n### Stands\n")
    A("| Stand | Where | Level | Price | Stand luck | Odds at luck x1 (rarest first) |")
    A("|---|---|---|---|---|---|")
    for s in d["stands"]:
        odds = ", ".join(f"{k} {pct(v)}" for k, v in s["odds_luck1"].items())
        A(f"| {s['name']} | {s['where']} | {s['unlock_level']} | {short(s['price'])} | x{short(s['stand_luck'])} | {odds} |")
    A("\n### Splice climb per species (luck x1 and x5)\n")
    A("| Stronger parent | Splice luck | Upgrade chance x1 | x5 | Next species (chance x1) | Fee | Time |")
    A("|---|---|---|---|---|---|---|")
    for r in d["splice"]["per_species"]:
        nx = f"{r['next_species']} ({pct(r['next_species_chance_luck1'])})" if r["next_species"] else "-"
        A(f"| {r['species']} | x{short(r['source_luck'])} | {pct(r['upgrade_chance_luck1'])} "
          f"| {pct(r['upgrade_chance_luck5'])} | {nx} | {short(r['fee'])} | {fmt_s(r['seconds'])} |")
    A("\n### Rebirths\n")
    A("| Rebirth | Needs level | Costs Biomass | New max level | Income after | Luck after | Unlock |")
    A("|---|---|---|---|---|---|---|")
    for r in d["rebirths"]:
        A(f"| {r['rebirth']} | {r['need_level']} | {short(r['cost'])} | {r['new_max_level']} | x{r['income_mult_after']} "
          f"| +{r['luck_bonus_pct_after']}% | {r['perk']} |")
    A("\n### Zones (Simulator)\n")
    A("| Zone | Level | Price | Needs rebirth |")
    A("|---|---|---|---|")
    for z in d["zones"]:
        rb = max(0, -(-(z["level"] - d["levels"]["base_max"]) // d["levels"]["per_rebirth"]))
        A(f"| {z['name']} | {z['level']} | {short(z['price']) if z['price'] else 'free'} | {rb if rb else '-'} |")
    A("\n### Feral Wilds areas\n")
    A("| Area | Level | Price | Monster levels | Boss | Drops per calmed monster |")
    A("|---|---|---|---|---|---|")
    for w in d["wilds"]:
        dr = ", ".join(f"{k.replace('LuckPotion', 'Potion x')} {pct(v)}" for k, v in d["drops_per_monster"][w["area"]].items())
        A(f"| {w['area']} | {w['level']} | {short(w['price']) if w['price'] else 'free'} | {w['monster_levels']} "
          f"| {w['boss'] or '-'} | {dr} |")
    g = d["golden_monster"]
    A(f"\nGolden monster: {pct(g['chance'])} of monsters, drops x{g['drop_x']}.\n")
    A("| Boss | Always drops | Chance drops |")
    A("|---|---|---|")
    for b, v in d["boss_drops"].items():
        ch = ", ".join(f"{k.replace('LuckPotion', 'Potion x')} {pct(x)}" for k, x in v["chance"].items())
        A(f"| {b} | {', '.join(v['always']).replace('LuckPotion', 'Potion x')} | {ch} |")
    A("\n### Luck items\n")
    A("| Item | Luck | Lasts | How to get |")
    A("|---|---|---|---|")
    for x in d["potions"]:
        A(f"| {x['shown']} | x{short(x['luck'])} | {x['minutes']} min | {x['how']} |")
    for x in d["totems"]:
        A(f"| {x['shown']} (whole server) | x{short(x['luck'])} | {x['minutes']} min | {x['how']} |")
    for x in d["charms"]:
        A(f"| {x['shown']} (worn, 1 at a time) | x{x['luck']} | always | {x['how']} |")
    A("\n| Potion Mixer: put in | Get | DNA Shards |")
    A("|---|---|---|")
    for x in d["potion_mixer"]:
        A(f"| {x['in']} | {x['out']} | {short(x['dna_shards'])} |")
    A("\n### Variants (badges: they change income, never the \"1 in X\")\n")
    A("| Aura | Income | Damage | Chance per roll |")
    A("|---|---|---|---|")
    for a in d["auras"]:
        A(f"| {a['shown']} | x{a['income_mult']} | x{a['damage_mult']} | {('1 in ' + short(1 / a['base_chance'])) if a['base_chance'] else 'default'} |")
    A("\n| Size | Income | Chance per roll |")
    A("|---|---|---|")
    for z in d["sizes"]:
        A(f"| {z['id']} | x{z['income_mult']} | {('1 in ' + short(1 / z['base_chance'])) if z['base_chance'] else 'default'}"
          f"{' (splices only)' if z['splice_only'] else ''} |")
    A("\n### Garden slot prices\n")
    gp = d["garden"]["slot_prices"]
    A("| Slot | " + " | ".join(str(6 + k) for k in range(1, len(gp) + 1)) + " |")
    A("|---" * (len(gp) + 1) + "|")
    A("| Price | " + " | ".join(short(p) for p in gp) + " |")
    A("\n### XP to the next level (selected)\n")
    xs = d["levels"]["xp_to_next"]
    pick = [1, 2, 5, 10, 15, 20, 25, 29, 35, 39, 49, 59, 79, 99, 149, 199, 229]
    A("| Level | " + " | ".join(str(p) for p in pick) + " |")
    A("|---" * (len(pick) + 1) + "|")
    A("| XP to next | " + " | ".join(short(xs[str(p)]) for p in pick) + " |")
    return "\n".join(L) + "\n"


def pct(p):
    if p is None:
        return "-"
    if p >= 0.995:
        return "100%"
    if p >= 0.1:
        return f"{p * 100:.0f}%"
    if p >= 0.01:
        return f"{p * 100:.1f}%"
    if p >= 0.0001:
        return f"{p * 100:.2f}%"
    if p <= 0:
        return "0%"
    return "1 in " + short(1 / p)


def fmt_s(s):
    def r(v):
        return f"{v:.0f}" if v >= 10 or abs(v - round(v)) < 0.05 else f"{v:.1f}"
    if s < 60:
        return f"{r(s)} s"
    if s < 3600:
        return f"{r(s / 60)} min"
    return f"{r(s / 3600)} h"


if __name__ == "__main__":
    d = build()
    os.makedirs(OUT, exist_ok=True)
    json.dump(d, open(os.path.join(OUT, "update_v05.json"), "w"), indent=1)
    with open(os.path.join(OUT, "UpdateV05Data.lua"), "w") as f:
        f.write("-- Grow a Mutant v0.5 design data (generated by tools/update_data.py). Numbers only, no logic.\n")
        f.write("return " + lua(d) + "\n")
    open(os.path.join(OUT, "tables.md"), "w").write(md_tables(d))
    print("species", len(d["species"]), "stands", len(d["stands"]))
