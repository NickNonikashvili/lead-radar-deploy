#!/usr/bin/env python3
"""Grow a Mutant v0.6 player simulator.

Built from the v0.5 simulator (Big_Update_v0.5/2_Simulator/simulate.py) with the owner's v0.6 changes:
- no Splicer (rarity comes from the shop, stands, new island stands and the Static Egg, all luck-driven),
- the Upgrader (level 50+, on Glowshroom Grove, 1 upgrade an hour, +10% per star, 10 stars),
- doors (zones and island areas) re-lock on rebirth and must be bought again; portals re-lock too,
- max level by rebirth up to 300, XP curve extended,
- Frozen Wild and Abyss Wild (areas, drops, bosses that open the next portal),
- the 1.5 s post-break cooldown (smashing income x0.78).
Numbers come from Big_Update_v0.5/1_Data/update_v05.json and Update_v0.6/1_Config/update_v06.json.
"""
import argparse
import json
import math
import os
import random
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
D5 = json.load(open(os.path.join(os.path.dirname(ROOT), "Big_Update_v0.5", "1_Data", "update_v05.json")))
D6 = json.load(open(os.path.join(ROOT, "1_Config", "update_v06.json")))

TIERS = D5["tiers"]
TIER_NAMES = [t["name"] for t in TIERS]
SPECIES = D5["species"]
SX = {s["name"]: s["one_in"] for s in SPECIES}
SINC = {s["name"]: s["income"] for s in SPECIES}
SPRICE = {s["name"]: s["shop_price"] for s in SPECIES}
SOLD = [s["name"] for s in SPECIES if s["shop_price"] and s["how"].startswith("Specimen Shop")]
TIER_FROM = [t["one_in_from"] for t in TIERS]


def tier_of(name):
    x, t = SX[name], 0
    for i, f in enumerate(TIER_FROM):
        if x >= f:
            t = i
    return t


STIER = {n: tier_of(n) for n in SX}
POT = {p["id"]: p for p in D5["potions"]}
STANDS = D5["stands"] + D6["stands_new"]
STATIC = D6["static_egg"]
ZONES = D5["zones"]
XPN = {int(k): v for k, v in D6["levels"]["xp_to_next"].items()}
MAXLV = D6["levels"]["max_level_by_rebirth"]
REB = D6["rebirth"]["rows"]
DOORS = D6["doors"]
GARDEN = D5["garden"]
AURAS = D5["auras"]
SIZES = [s for s in D5["sizes"] if s["base_chance"]]
UPG = D6["upgrader"]
COMBAT = D6["combat"]
ISL = {i["id"]: i for i in D6["islands"]}
REWARD_F = {k: v["rewards"] for k, v in D6["island_factors"].items()}
DROPS = dict(D5["drops_per_monster"])
for isl in D6["islands"]:
    for a in isl["areas"]:
        DROPS[a["name"]] = a["drops"]
BOSS_DROPS = dict(D5["boss_drops"], **D6["boss_drops_new"])
GOLDEN = D5["golden_monster"]
EVO_MULT = [1.0] + [e["income_mult"] for e in D5["evolutions"]]

PROFILES = {
    "typical": dict(smash=0.45, wilds=0.35, pass_2x=False, pass_slots=False, lucky_pass=False, efficiency=1.0,
                    boss_per_h=1.0, upgrades_per_h=1.0),
    "payer": dict(smash=0.45, wilds=0.35, pass_2x=True, pass_slots=True, lucky_pass=True, efficiency=1.0,
                  boss_per_h=1.2, upgrades_per_h=1.5),      # buys an Upgrader skip about every second hour
    "casual": dict(smash=0.5, wilds=0.2, pass_2x=False, pass_slots=False, lucky_pass=False, efficiency=0.7,
                   boss_per_h=0.4, upgrades_per_h=0.5),
}

SMASH_BASE, SMASH_GROW = 2.5, 4.6
XP_SMASH_BASE, XP_GROW = 4.0, 1.55
KILLS_PER_MIN = 6
SHOP_RESTOCK_S = 300
SHOP_SLOTS = 6
SHOP_TIER_WEIGHTS = [32, 27, 21, 13, 7]
DECIDE_EVERY = 5
SMASH_COOLDOWN = COMBAT["SmashIncomeEffect"]
ZONE_LEVELS = [z["level"] for z in ZONES]

# boss name -> (island needed or None, min player level, min rebirths); bosses that open a portal come first
BOSSES = {
    "Big Goo": (None, 5, 0), "Feral Colossus": (None, 30, 0), "The Abomination": (None, 40, 1),
    "The Storm Tyrant": (None, 55, 2),
    "Snowball Goo": ("FrozenWild", 55, 0), "Frost Colossus": ("FrozenWild", 75, 0),
    "The Frostbite Hydra": ("FrozenWild", 80, 0), "The Blizzard Wyrm": ("FrozenWild", 98, 0),
    "Old Clamjaw": ("AbyssWild", 112, 0), "The Gloom Angler": ("AbyssWild", 178, 0),
    "Deep Leviathan": ("AbyssWild", 192, 0), "The Abyss Sovereign": ("AbyssWild", 280, 0),
}
PORTAL_BOSS = {"The Storm Tyrant": "FrozenWild", "The Blizzard Wyrm": "AbyssWild"}


def content_step(level):
    if level >= ZONE_LEVELS[-1]:
        return 11 + (level - ZONE_LEVELS[-1]) / 20
    for i in range(len(ZONE_LEVELS) - 1):
        a, b = ZONE_LEVELS[i], ZONE_LEVELS[i + 1]
        if a <= level < b:
            return i + (level - a) / (b - a)
    return 0.0


class Mutant:
    __slots__ = ("name", "var", "evo", "stars", "bonus", "serums", "mult")

    def __init__(self, name, var=1.0, evo=0):
        self.name, self.var, self.evo, self.stars, self.bonus, self.serums = name, var, evo, 0, 0.0, 0
        self.refresh()

    def refresh(self):
        self.mult = self.var * EVO_MULT[self.evo] * (1 + self.bonus)

    @property
    def income(self):
        return SINC[self.name] * self.mult


class Player:
    def __init__(self, profile, seed):
        self.p = PROFILES[profile]
        self.rng = random.Random(seed)
        self.t = 0.0
        self.biomass = 250.0
        self.level, self.xp, self.reb = 1, 0.0, 0
        self.garden = [Mutant("Blob"), Mutant("Slug")]
        self.spare = []
        self.slots = GARDEN["start"] + (GARDEN["pass"] if self.p["pass_slots"] else 0)
        self.slots_bought = 0
        self.owned = {d["id"] for d in DOORS if d["price"] == 0}
        self.portals = set()
        self.potions = {k: 0 for k in POT}
        self.items = {"Catalyst": 0, "RainbowSerum": 0, "Essence": 0, "StaticEgg": 0}
        self.potion_until, self.potion_mult = 0.0, 1.0
        self.leaves, self.charm, self.shards = 0, 1.0, 0
        self.dex = {"Blob", "Slug"}
        self.shop, self.next_restock = [], 0.0
        self.log, self.track = {}, []
        self.best_x = 0
        self.income_cache = None
        self.hatches = self.upgrades = self.static_hatched = 0
        self.next_upgrade = 0.0
        self.first_reach_income = {}
        self.door_buys = 0
        self.gift_given = False
        self.need_reached = {}

    # ----------------------------------------------------------- derived numbers
    def max_level(self):
        return MAXLV[min(self.reb, len(MAXLV) - 1)]

    def max_slots(self):
        extra = min(self.reb // 2, 4) * 2
        return GARDEN["start"] + GARDEN["buyable"] + extra + (GARDEN["pass"] if self.p["pass_slots"] else 0)

    def garden_income(self):
        if self.income_cache is None:
            self.income_cache = sum(m.income for m in self.garden)
        return self.income_cache

    def income_mult(self):
        m = 1 + 0.5 * self.reb
        if self.p["pass_2x"]:
            m *= 2
        return m * 1.15

    def luck(self):
        P = D5["permanent_luck_pct"]
        perm = 1 + (P["per_rebirth"] * self.reb + P["per_fortune_point"] * self.level
                    + P["per_dex_species"] * len(self.dex) + (P["lucky_pass"] if self.p["lucky_pass"] else 0)) / 100
        pot = self.potion_mult if self.t < self.potion_until else 1.0
        B = D6["beginner_luck"]
        beginner = max(B["end"], B["start"] - (B["start"] - B["end"]) * self.t / (B["minutes"] * 60))
        return min(D5["luck_cap"], pot * self.charm * perm * beginner)

    def has(self, door_id):
        return door_id in self.owned

    def zone_index(self):
        z = 0
        for i, zn in enumerate(ZONES):
            if self.has("Zone_" + zn["name"].replace(" ", "")) and self.level >= zn["level"]:
                z = i
        return z

    def island_open(self, iid):
        return iid is None or iid in self.portals

    def best_area(self):
        """(area name, island id, level) of the best area door the player owns and can use."""
        best = None
        for d in DOORS:
            if d["kind"] != "area" or not self.has(d["id"]) or self.level < d["level"]:
                continue
            if d["island"] != "FeralWild" and not self.island_open(d["island"]):
                continue
            best = (d["shown"], d["island"], d["level"])
        return best

    def xp_step(self):
        k = float(self.zone_index())
        a = self.best_area()
        if a:
            k = max(k, content_step(a[2]) + math.log(REWARD_F[a[1]]) / math.log(XP_GROW))
        return k

    # ----------------------------------------------------------- mutants
    def roll_variant(self, luck):
        mult = 1.0
        for a in reversed(AURAS[1:]):
            if self.rng.random() < min(0.5, a["base_chance"] * luck ** 0.5):
                mult *= a["income_mult"]
                break
        for s in reversed(SIZES):
            if s["splice_only"]:
                continue
            if self.rng.random() < min(1, s["base_chance"] * luck ** 0.5):
                mult *= s["income_mult"]
                break
        mult *= 1 + 0.12 * self.rng.random()
        return mult

    def add_mutant(self, m):
        self.dex.add(m.name)
        if SX[m.name] > self.best_x:
            self.best_x = SX[m.name]
            for ti in range(1, STIER[m.name] + 1):
                self.log.setdefault("tier:" + TIER_NAMES[ti], self.t)
        if len(self.garden) < self.slots:
            self.garden.append(m)
        else:
            worst = min(self.garden, key=lambda q: q.income)
            if m.income > worst.income:
                self.garden.remove(worst)
                self.garden.append(m)
                self.spare.append(worst)
            else:
                self.spare.append(m)
        self.income_cache = None
        if len(self.spare) > 60:
            self.spare.sort(key=lambda q: q.income)
            for q in self.spare[:-60]:
                self.shards += 2 + STIER[q.name] * 3
            self.spare = self.spare[-60:]

    def worst_garden_income(self):
        if len(self.garden) < self.slots:
            return 0.0
        return min(m.income for m in self.garden)

    # ----------------------------------------------------------- shop and stands
    def restock(self):
        self.shop = []
        for _ in range(SHOP_SLOTS):
            tier = self.rng.choices(range(len(SHOP_TIER_WEIGHTS)), SHOP_TIER_WEIGHTS)[0]
            pool = [n for n in SOLD if STIER[n] == tier]
            self.shop.append(self.rng.choice(pool))

    def stand_ok(self, st):
        return self.level >= st["unlock_level"] and self.island_open(st.get("needs_island"))

    def stand_expected_income(self, st, luck):
        pool = st["pool"]
        L = st["stand_luck"] * luck
        miss, ev = 1.0, 0.0
        for n in sorted(pool[1:], key=lambda k: -SX[k]):
            q = min(1, L / SX[n])
            ev += miss * q * SINC[n]
            miss *= 1 - q
        ev += miss * SINC[pool[0]]
        return ev * 1.1

    def roll(self, pool, src_luck):
        got = pool[0]
        for n in sorted(pool[1:], key=lambda k: -SX[k]):
            if self.rng.random() < min(1, src_luck / SX[n]):
                return n
        return got

    def hatch(self, st):
        self.biomass -= st["price"]
        self.hatches += 1
        self.use_potion_if_good()             # players drink a luck potion before a hatching session
        self.add_mutant(Mutant(self.roll(st["pool"], st["stand_luck"] * self.luck()), self.roll_variant(self.luck())))

    def saving_for_rebirth(self):
        return self.reb < len(REB) and self.level >= REB[self.reb]["need_level"]

    def buy_doors(self):
        """Area doors and zone doors are progress: buy the next one as soon as level and Biomass allow."""
        bought = False
        for d in DOORS:
            if self.has(d["id"]) or self.level < d["level"]:
                continue
            if d["island"] in ("FrozenWild", "AbyssWild") and not self.island_open(d["island"]):
                continue
            if d["price"] <= self.biomass:
                self.biomass -= d["price"]
                self.owned.add(d["id"])
                self.door_buys += 1
                self.log.setdefault("door:" + d["shown"], self.t)
                bought = True
        return bought

    def decide(self):
        if self.saving_for_rebirth():
            return False
        inc = self.garden_income() * self.income_mult()
        options = []
        if self.slots < self.max_slots() and self.slots_bought < GARDEN["buyable"]:
            price = GARDEN["slot_prices"][self.slots_bought]
            gain = max([m.income for m in self.spare], default=SINC["Blob"])
            options.append((gain / price, price, ("slot",)))
        elif self.slots < self.max_slots():
            self.slots = self.max_slots()
        worst = self.worst_garden_income()
        for i, n in enumerate(self.shop):
            if n is None:
                continue
            gain = SINC[n] * 1.05 - worst
            if gain > 0:
                options.append((gain / SPRICE[n], SPRICE[n], ("shop", i)))
        L = self.luck()
        for st in STANDS:
            if not self.stand_ok(st):
                continue
            ev = self.stand_expected_income(st, L) - worst
            if ev > 0:
                options.append((ev / st["price"] * 0.9, st["price"], ("stand", st["name"])))
        if not options:
            return False
        options.sort(key=lambda o: -o[0])
        best = options[0]
        pick = None
        if best[1] <= self.biomass:
            pick = best
        else:
            wait = (best[1] - self.biomass) / max(inc, 1e-9)
            if wait > 180:
                for o in options[1:]:
                    if o[1] <= self.biomass and o[0] > 0.35 * best[0]:
                        pick = o
                        break
        if not pick:
            return False
        kind = pick[2]
        if kind[0] == "slot":
            self.biomass -= pick[1]
            self.slots += 1
            self.slots_bought += 1
            if self.spare:
                self.spare.sort(key=lambda q: q.income)
                self.add_mutant(self.spare.pop())
        elif kind[0] == "shop":
            n = self.shop[kind[1]]
            self.biomass -= SPRICE[n]
            self.shop[kind[1]] = None
            self.add_mutant(Mutant(n, self.roll_variant(self.luck())))
        elif kind[0] == "stand":
            self.hatch(next(s for s in STANDS if s["name"] == kind[1]))
        return True

    def use_potion_if_good(self):
        if self.t < self.potion_until:
            return
        for pid in sorted(POT, key=lambda k: -POT[k]["luck"]):
            if self.potions[pid] > 0:
                self.potions[pid] -= 1
                self.potion_mult = POT[pid]["luck"]
                self.potion_until = self.t + POT[pid]["minutes"] * 60
                return

    # ----------------------------------------------------------- Upgrader (replaces the Splicer)
    def try_upgrade(self):
        if not UPG or self.t < self.next_upgrade or self.level < UPG["RequiredLevel"]:
            return
        if not self.has("Zone_GlowshroomGrove"):
            return
        cand = [m for m in self.garden if m.stars < UPG["MaxLevel"]]
        if not cand:
            return
        m = max(cand, key=lambda q: q.income)
        add = 1
        if self.items["Essence"] > 0 and m.stars <= UPG["MaxLevel"] - 2:
            self.items["Essence"] -= 1
            add = 2
        per = UPG["StatBonusPerLevel"]
        bonus = per * add
        if self.items["Catalyst"] > 0:
            self.items["Catalyst"] -= 1
            bonus += per                       # a new trait (or a double star) is worth about one more star
        if self.items["RainbowSerum"] > 0 and m.serums < 3:
            self.items["RainbowSerum"] -= 1
            m.serums += 1
            m.var *= 1.4                       # one aura tier up (Gold x1.5 ... Nebula x7, about x1.4 a step)
        m.stars = min(UPG["MaxLevel"], m.stars + add)
        m.bonus += bonus
        m.refresh()
        self.income_cache = None
        self.upgrades += 1
        self.log.setdefault("upgrader:first", self.t)
        self.next_upgrade = self.t + 3600 / self.p["upgrades_per_h"]

    # ----------------------------------------------------------- xp, wilds, bosses, rebirth
    def gain_xp(self, amount):
        if self.level >= self.max_level():
            return
        self.xp += amount
        while self.level < self.max_level() and self.xp >= XPN[self.level]:
            self.xp -= XPN[self.level]
            self.level += 1
            if f"level:{self.level}" not in self.log:
                self.log[f"level:{self.level}"] = self.t
                self.first_reach_income[self.level] = (self.garden_income() * self.income_mult() + self.smash_rate()
                                                       + self.wilds_biomass_rate())
        if self.level >= self.max_level():
            self.xp = 0

    def wilds_biomass_rate(self):
        """Frozen and Abyss monsters pay Biomass (v0.5's Feral Wilds pay is inside the smashing model)."""
        a = self.best_area()
        if not a or a[1] not in ("FrozenWild", "AbyssWild"):
            return 0.0
        k = content_step(a[2] + 3)
        per = 2.5 * 4.6 ** min(11, k) * 2.0 ** max(0, k - 11) * 10 * REWARD_F[a[1]]
        return per * KILLS_PER_MIN / 60 * self.p["wilds"] * self.p["efficiency"] * self.income_mult()

    def smash_rate(self):
        z = self.zone_index()
        return SMASH_BASE * SMASH_GROW ** z * self.p["smash"] * self.p["efficiency"] * SMASH_COOLDOWN * self.income_mult()

    def give(self, key, n=1):
        key = key.replace(" ", "")
        if key.startswith("CloverLeaf"):
            self.leaves += n
        elif key in self.potions:
            self.potions[key] += n
        elif key.startswith("Essence"):
            self.items["Essence"] += n
        elif key in self.items:
            self.items[key] += n

    def wilds_drops(self, dt):
        a = self.best_area()
        if not a:
            return
        kills = KILLS_PER_MIN / 60 * dt * self.p["wilds"] * self.p["efficiency"]
        fortune = 1 + 0.01 * self.level / 3
        golden = 1 + GOLDEN["chance"] * (GOLDEN["drop_x"] - 1)
        for item, ch in DROPS[a[0]].items():
            exp = kills * ch * fortune * golden
            n = int(exp) + (1 if self.rng.random() < exp - int(exp) else 0)
            if n:
                self.give(item, n)
        if self.rng.random() < self.p["boss_per_h"] / 3600 * dt:
            self.fight_boss()
        need = [(10, 1.1, 0), (40, 1.25, 500), (150, 1.5, 5000), (500, 2.0, 1e12)]
        for leaves, mult, shards in need:
            if self.charm < mult and self.leaves >= leaves and self.shards >= shards:
                self.leaves -= leaves
                self.shards -= shards
                self.charm = mult
                break
        if self.potions["LuckPotion2"] >= 6:
            self.potions["LuckPotion2"] -= 3
            self.potions["LuckPotion5"] += 1

    def fight_boss(self):
        ok = [b for b, (isl, lv, rb) in BOSSES.items()
              if self.island_open(isl) and self.level >= lv and self.reb >= rb]
        if not ok:
            return
        # a closed portal's boss is the one to beat
        target = next((b for b in ok if b in PORTAL_BOSS and PORTAL_BOSS[b] not in self.portals), None)
        b = target or self.rng.choice(ok)
        if b in PORTAL_BOSS and PORTAL_BOSS[b] not in self.portals:
            self.portals.add(PORTAL_BOSS[b])
            self.log.setdefault("portal:" + PORTAL_BOSS[b], self.t)
        self.log.setdefault("boss:" + b, self.t)
        bd = BOSS_DROPS[b]
        for it in bd["always"]:
            parts = it.split(" x")
            cnt = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 1
            self.give(parts[0], cnt)
        for it, ch in bd["chance"].items():
            if self.rng.random() < ch:
                self.give(it)
        if self.items["StaticEgg"]:
            self.hatch_static()

    def hatch_static(self):
        self.use_potion_if_good()
        while self.items["StaticEgg"]:
            self.items["StaticEgg"] -= 1
            self.static_hatched += 1
            self.log.setdefault("static:first", self.t)
            self.add_mutant(Mutant(self.roll(STATIC["pool"], STATIC["egg_luck"] * self.luck()), self.roll_variant(self.luck())))

    def maybe_rebirth(self):
        if self.reb >= len(REB):
            return
        row = REB[self.reb]
        if self.level >= row["need_level"] and self.biomass >= row["cost"]:
            self.reb += 1
            self.biomass = 0
            self.level = 1
            self.xp = 0
            self.owned = {d["id"] for d in DOORS if d["price"] == 0}     # Change 4: doors re-lock
            self.portals = set()                                         # and portals
            self.log[f"rebirth:{self.reb}"] = self.t
            self.log[f"wait:{self.reb}"] = self.t - self.need_reached.get(self.reb, self.t)

    # ----------------------------------------------------------- main loop
    def run(self, hours):
        end = hours * 3600
        next_decide = next_track = 0.0
        while self.t < end:
            dt = 1.0 if self.t < 1800 else (5.0 if self.t < 36000 else 20.0)
            self.t += dt
            if self.t >= self.next_restock:
                self.restock()
                self.next_restock = self.t + SHOP_RESTOCK_S
            smash = self.smash_rate() + self.wilds_biomass_rate()
            self.biomass += (self.garden_income() * self.income_mult() + smash) * dt
            xp_rate = XP_SMASH_BASE * XP_GROW ** self.xp_step() * (
                self.p["smash"] * SMASH_COOLDOWN + self.p["wilds"]) * self.p["efficiency"] * (1 + 0.5 * self.reb)
            self.gain_xp(xp_rate * dt)
            self.wilds_drops(dt)
            self.try_upgrade()
            if not self.gift_given and self.t >= 360:          # Helix Gift Egg at the end of the tutorial
                self.gift_given = True
                self.add_mutant(Mutant(self.rng.choice(D6["helix_gift_egg"]["pool"]), self.roll_variant(self.luck())))
            if self.reb < len(REB) and self.level >= REB[self.reb]["need_level"]:
                self.need_reached.setdefault(self.reb + 1, self.t)
            if self.t >= next_decide:
                self.buy_doors()
                for _ in range(4):
                    if not self.decide():
                        break
                next_decide = self.t + DECIDE_EVERY / self.p["efficiency"]
            self.maybe_rebirth()
            if self.t >= next_track:
                self.track.append((self.t, self.garden_income() * self.income_mult() + smash, self.level, self.reb,
                                   STIER[max(self.dex, key=lambda n: SX[n])], self.luck()))
                next_track = self.t + (30 if self.t < 3600 else 600)
        return self


def fmt_t(s):
    if s is None:
        return "-"
    if s < 3600:
        return f"{s / 60:.0f} min"
    return f"{s / 3600:.1f} h"


KEYS = (["tier:" + t for t in TIER_NAMES[1:]] + [f"rebirth:{r}" for r in range(1, 21)] +
        [f"level:{lv}" for lv in (10, 30, 50, 100, 150, 200, 250, 300)] +
        [f"wait:{r}" for r in range(1, 21)] + ["static:first", "tier:Glitched2",
         "upgrader:first", "portal:FrozenWild", "portal:AbyssWild", "boss:The Blizzard Wyrm",
         "boss:The Abyss Sovereign"])


def run_profile(profile, hours, seeds):
    runs = [Player(profile, seed).run(hours) for seed in range(seeds)]
    med = {}
    for k in KEYS:
        vals = [r.log.get(k) for r in runs]
        got = [v for v in vals if v is not None]
        med[k] = (statistics.median(got) if len(got) * 2 > len(vals) else None, len(got), len(vals))
    return runs, med


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float, default=900)
    ap.add_argument("--seeds", type=int, default=3)
    ap.add_argument("--profile", default="all")
    ap.add_argument("--out", default=os.path.join(HERE, "results"))
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    profiles = list(PROFILES) if a.profile == "all" else [a.profile]
    summary = {}
    for pr in profiles:
        runs, med = run_profile(pr, a.hours, a.seeds)
        summary[pr] = {"median": {k: v[0] for k, v in med.items()}, "reached": {k: f"{v[1]}/{v[2]}" for k, v in med.items()},
                       "track": runs[0].track, "hatches": [r.hatches for r in runs],
                       "upgrades": [r.upgrades for r in runs], "static_eggs": [r.static_hatched for r in runs],
                       "door_buys": [r.door_buys for r in runs]}
        print(f"== {pr} ({a.seeds} runs, {a.hours:g} h of play)")
        for k, (v, n, m) in med.items():
            if n:
                print(f"  {k:28s} {fmt_t(v):>10s}   reached {n}/{m}")
        print("  hatches", summary[pr]["hatches"], "upgrades", summary[pr]["upgrades"],
              "static eggs", summary[pr]["static_eggs"], "door buys", summary[pr]["door_buys"])
        if pr == "typical":
            inc = {}
            for lv in sorted({d["level"] for d in DOORS}):
                vals = [r.first_reach_income.get(lv) for r in runs if r.first_reach_income.get(lv)]
                if vals:
                    inc[str(lv)] = statistics.median(vals)
            json.dump(inc, open(os.path.join(a.out, "income_first_reach.json"), "w"), indent=1)
    json.dump(summary, open(os.path.join(a.out, "summary.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
