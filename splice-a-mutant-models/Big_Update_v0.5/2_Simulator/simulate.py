"""Grow a Mutant v0.5 progression simulator.

Plays a model player through the new economy (income, shop, stands, splice
rolls, luck potions from the Feral Wilds, levels, rebirths) and reports when
each milestone is reached. It reads ../1_Data/update_v05.json, so re-run
tools/update_data.py first after changing a number.

    python3 simulate.py                # all profiles, 5 seeds each
    python3 simulate.py --hours 300 --seeds 3 --profile typical

It is a model, not the game: it is there to compare designs and to show the
shape of the curve. The assumptions are listed in PROFILES and in the notes at
the top of each step below.
"""
import argparse, json, math, os, random, statistics

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(os.path.dirname(HERE), "1_Data", "update_v05.json")))

TIERS = DATA["tiers"]
TIER_NAMES = [t["name"] for t in TIERS]
SPECIES = DATA["species"]
SX = {s["name"]: s["one_in"] for s in SPECIES}
SINC = {s["name"]: s["income"] for s in SPECIES}
SPRICE = {s["name"]: s["shop_price"] for s in SPECIES}
SDMG = {s["name"]: s["damage"] for s in SPECIES}
SOLD = [s["name"] for s in SPECIES if s["shop_price"] and s["how"].startswith("Specimen Shop")]
TIER_FROM = [t["one_in_from"] for t in TIERS]


def tier_of(name):
    x = SX[name]
    t = 0
    for i, f in enumerate(TIER_FROM):
        if x >= f:
            t = i
    return t


STIER = {n: tier_of(n) for n in SX}
SPL = DATA["splice"]
REACH = SPL["reach_tiers"]
NO_SPLICE = {"Angel", "Demon", "Axolotl"}   # event / VIP species are never a splice result
REACH_BY_TIER = SPL["reach_by_tier"]
CANDS = {f: [(n, SX[n]) for n in sorted(SX, key=lambda k: -SX[k]) if SX[n] > SX[f]
             and STIER[n] <= STIER[f] + REACH_BY_TIER[TIER_NAMES[STIER[f]]]
             and n not in NO_SPLICE]
         for f in SX}
POT = {p["id"]: p for p in DATA["potions"]}
STANDS = DATA["stands"]
ZONES = DATA["zones"]
WILDS = DATA["wilds"]
LEVELS = DATA["levels"]
XPN = {int(k): v for k, v in LEVELS["xp_to_next"].items()}
REB = DATA["rebirths"]
GARDEN = DATA["garden"]
AURAS = DATA["auras"]
SIZES = [s for s in DATA["sizes"] if s["base_chance"]]

PROFILES = {
    # share of play time: smashing / Feral Wilds / at the lab (shop, stands, splicing happen in the background)
    "typical": dict(smash=0.45, wilds=0.35, splicers_bought=2, pass_splicer=False, pass_2x=False,
                    pass_slots=False, lucky_pass=False, efficiency=1.0, boss_per_h=1.0),
    "payer": dict(smash=0.45, wilds=0.35, splicers_bought=2, pass_splicer=True, pass_2x=True,
                  pass_slots=True, lucky_pass=True, efficiency=1.0, boss_per_h=1.2),
    "casual": dict(smash=0.5, wilds=0.2, splicers_bought=2, pass_splicer=False, pass_2x=False,
                   pass_slots=False, lucky_pass=False, efficiency=0.7, boss_per_h=0.4),
}

# --------------------------------------------------------------- tuning knobs of the model
SMASH_BASE, SMASH_GROW = 2.5, 4.6        # Biomass/s while smashing in zone z = base * grow^z (with level-fit pets)
XP_SMASH_BASE, XP_GROW = 4.0, 1.55       # XP/s while smashing or fighting in zone/area z
XP_PER_SPLICE = 6                        # XP for starting a splice, times (tier + 1)
KILLS_PER_MIN = 6                        # monsters calmed per minute in the Wilds
SECOND_SPLICER_PRICE = 12e3
SHOP_RESTOCK_S = 300
SHOP_SLOTS = 6
SHOP_TIER_WEIGHTS = [32, 27, 21, 13, 7]   # chance a shop slot rolls Common..Legendary (no Mythic+ in the shop)
DECIDE_EVERY = 5                         # seconds between purchase decisions
GOLDEN = DATA["golden_monster"]


EVO_MULT = [1.0] + [e["income_mult"] for e in DATA["evolutions"]]   # none, Evolved, Ascended, Transcendent


class Mutant:
    __slots__ = ("name", "var", "evo", "mult")

    def __init__(self, name, var=1.0, evo=0):
        self.name = name
        self.var = var          # aura x size x traits
        self.evo = evo          # 0..3
        self.mult = var * EVO_MULT[evo]

    @property
    def income(self):
        return SINC[self.name] * self.mult


class Player:
    def __init__(self, profile, seed):
        self.p = PROFILES[profile]
        self.rng = random.Random(seed)
        self.t = 0.0
        self.biomass = 250.0
        self.level = 1
        self.xp = 0.0
        self.reb = 0
        self.garden = [Mutant("Blob"), Mutant("Slug")]
        self.spare = []
        self.slots = GARDEN["start"] + (GARDEN["pass"] if self.p["pass_slots"] else 0)
        self.slots_bought = 0
        self.splicers = 1 + (1 if self.p["pass_splicer"] else 0)
        self.splicer_bought = False
        self.jobs = []               # (end_t, child Mutant)
        self.zones = 1
        self.potions = {k: 0 for k in POT}
        self.potion_until = 0.0
        self.potion_mult = 1.0
        self.leaves = 0
        self.charm = 1.0
        self.shards = 0
        self.dex = {"Blob", "Slug"}
        self.shop = []
        self.next_restock = 0.0
        self.log = {}                # milestone -> time
        self.track = []              # (t, income, level, reb, best tier)
        self.best_x = 0
        self.income_cache = None
        self.splices = 0
        self.hatches = 0

    # ----------------------------------------------------------- derived numbers
    def max_level(self):
        return LEVELS["base_max"] + LEVELS["per_rebirth"] * self.reb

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
        return m * 1.15                     # average player bonuses (night, decor, friends)

    def luck(self):
        P = DATA["permanent_luck_pct"]
        perm = 1 + (P["per_rebirth"] * self.reb + P["per_fortune_point"] * self.level   # 1 of 3 points in Fortune
                    + P["per_dex_species"] * len(self.dex) + (P["lucky_pass"] if self.p["lucky_pass"] else 0)) / 100
        pot = self.potion_mult if self.t < self.potion_until else 1.0
        B = DATA["beginner_luck"]
        beginner = max(B["end"], B["start"] - (B["start"] - B["end"]) * self.t / (B["minutes"] * 60))
        return min(DATA["luck_cap"], pot * self.charm * perm * beginner)

    def zone_index(self):
        z = 0
        for i, zn in enumerate(ZONES):
            if i < self.zones and self.level >= zn["level"]:
                z = i
        return z

    def wilds_index(self):
        a = -1
        for i, w in enumerate(WILDS):
            if self.level >= w["level"]:
                a = i
        return a

    # ----------------------------------------------------------- mutants
    def roll_variant(self, luck):
        mult = 1.0
        for a in reversed(AURAS[1:]):
            if self.rng.random() < min(0.5, a["base_chance"] * luck ** 0.5):   # variants use sqrt(luck)
                mult *= a["income_mult"]
                break
        for s in reversed(SIZES):
            if s["splice_only"]:
                continue
            if self.rng.random() < min(1, s["base_chance"] * luck ** 0.5):
                mult *= s["income_mult"]
                break
        mult *= 1 + 0.12 * self.rng.random()   # traits on average
        return mult

    def add_mutant(self, m):
        self.dex.add(m.name)
        if SX[m.name] > self.best_x:
            self.best_x = SX[m.name]
            for ti in range(1, STIER[m.name] + 1):      # skipping a tier counts as reaching it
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
        if len(self.spare) > 60:           # dissolve the weakest spares for DNA Shards
            self.spare.sort(key=lambda q: SX[q.name])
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

    def hatch(self, st):
        self.biomass -= st["price"]
        self.hatches += 1
        L = st["stand_luck"] * self.luck()
        got = st["pool"][0]
        for n in sorted(st["pool"][1:], key=lambda k: -SX[k]):
            if self.rng.random() < min(1, L / SX[n]):
                got = n
                break
        self.add_mutant(Mutant(got, self.roll_variant(self.luck())))

    def saving_for_rebirth(self):
        return self.reb < len(REB) and self.level >= REB[self.reb]["need_level"]

    def decide(self):
        if self.saving_for_rebirth():      # at the level cap: save everything for the rebirth
            return
        inc = self.garden_income() * self.income_mult()
        options = []
        # zones
        if self.zones < len(ZONES):
            z = ZONES[self.zones]
            if self.level >= z["level"]:
                gain = SMASH_BASE * SMASH_GROW ** (self.zones - 1) * (SMASH_GROW - 1) * self.p["smash"] * 3
                options.append((gain / max(z["price"], 1), z["price"], ("zone", self.zones)))
        # wilds gates are free in this model (cheap compared to zones)
        # garden slot
        if self.slots < self.max_slots() and self.slots_bought < GARDEN["buyable"]:
            price = GARDEN["slot_prices"][self.slots_bought]
            gain = max([m.income for m in self.spare], default=SINC["Blob"])
            options.append((gain / price, price, ("slot",)))
        elif self.slots < self.max_slots():
            self.slots = self.max_slots()
        # second splicer
        if not self.splicer_bought and self.biomass >= SECOND_SPLICER_PRICE:
            self.biomass -= SECOND_SPLICER_PRICE
            self.splicers += 1
            self.splicer_bought = True
            self.log.setdefault("2nd splicer", self.t)
        worst = self.worst_garden_income()
        # shop
        for i, n in enumerate(self.shop):
            if n is None:
                continue
            gain = SINC[n] * 1.05 - worst
            if gain > 0:
                options.append((gain / SPRICE[n], SPRICE[n], ("shop", i)))
        # stands
        L = self.luck()
        for st in STANDS:
            if self.level < st["unlock_level"]:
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
            # take a cheaper good option if the best is far away (more than 3 min of income)
            wait = (best[1] - self.biomass) / max(inc, 1e-9)
            if wait > 180:
                for o in options[1:]:
                    if o[1] <= self.biomass and o[0] > 0.35 * best[0]:
                        pick = o
                        break
        if not pick:
            return False
        kind = pick[2]
        if kind[0] == "zone":
            self.biomass -= pick[1]
            self.zones = kind[1] + 1
            self.log.setdefault("zone:" + ZONES[kind[1]]["name"], self.t)
        elif kind[0] == "slot":
            self.biomass -= pick[1]
            self.slots += 1
            self.slots_bought += 1
            if self.spare:
                self.spare.sort(key=lambda q: q.income)
                self.add_mutant(self.spare.pop())
        elif kind[0] == "splicer":
            self.biomass -= pick[1]
            self.splicers += 1
            self.splicer_bought = True
        elif kind[0] == "shop":
            n = self.shop[kind[1]]
            self.biomass -= SPRICE[n]
            self.shop[kind[1]] = None
            self.add_mutant(Mutant(n, self.roll_variant(self.luck())))
        elif kind[0] == "stand":
            st = next(s for s in STANDS if s["name"] == kind[1])
            self.hatch(st)
        return True

    # ----------------------------------------------------------- splicing
    def try_splice(self):
        if len(self.jobs) >= self.splicers:
            return
        pool = self.garden + self.spare
        if len(pool) < 3:
            return
        pool.sort(key=lambda m: -SX[m.name])
        for f in pool:
            tf = STIER[f.name]
            ok = lambda m: m is not f and STIER[m.name] >= tf - SPL["partner_max_tiers_below"] and SX[m.name] <= SX[f.name]
            partners = [m for m in self.spare if ok(m)]
            if not partners and len(self.garden) > max(3, int(self.slots * 0.7)):
                partners = [m for m in self.garden if ok(m)]
            if not partners:
                continue
            same = [m for m in partners if m.name == f.name]
            if same:
                partner, bonus = same[0], SPL["same_species_bonus"]
            else:
                partners.sort(key=lambda m: m.income)
                partner = partners[0]
                bonus = SPL["same_tier_bonus"] if STIER[partner.name] == tf else 1.0
            fee = TIERS[tf]["splice_fee_seconds_of_income"] * SINC[f.name]
            if self.biomass < fee:
                return
            # keep at least the garden full of something: only splice when we still keep 2 mutants
            self.biomass -= fee
            for m in (f, partner):
                if m in self.garden:
                    self.garden.remove(m)
                else:
                    self.spare.remove(m)
            self.income_cache = None
            L = self.luck()
            self.use_potion_if_good()
            L = self.luck()
            src = TIERS[tf]["splice_E"] * SX[f.name] * bonus
            child = f.name
            for n, x in CANDS[f.name]:
                if self.rng.random() < min(1, src * L / x):
                    child = n
                    break
            # the child keeps the better variant and the higher evolution; a lucky splice evolves it one step
            # (capped at Transcendent x2 - an earlier version compounded x1.25 forever, which broke late income)
            var = max(f.var, partner.var)
            evo = max(f.evo, partner.evo)
            if self.rng.random() < min(0.5, 0.06 * L):
                evo = min(len(EVO_MULT) - 1, evo + 1)
            end = self.t + TIERS[tf]["splice_seconds"]
            self.jobs.append((end, Mutant(child, var, evo)))
            self.splices += 1
            self.gain_xp(XP_PER_SPLICE * (tf + 1))
            # refill the garden from spares while the parents are away
            self.spare.sort(key=lambda q: -q.income)
            while len(self.garden) < self.slots and self.spare:
                self.garden.append(self.spare.pop(0))
            return

    def use_potion_if_good(self):
        if self.t < self.potion_until:
            return
        for pid in sorted(POT, key=lambda k: -POT[k]["luck"]):
            if self.potions[pid] > 0:
                self.potions[pid] -= 1
                self.potion_mult = POT[pid]["luck"]
                self.potion_until = self.t + POT[pid]["minutes"] * 60
                return

    def finish_jobs(self):
        done = [j for j in self.jobs if j[0] <= self.t]
        if done:
            self.jobs = [j for j in self.jobs if j[0] > self.t]
            for _, child in done:
                self.add_mutant(child)

    # ----------------------------------------------------------- xp, wilds, rebirth
    def gain_xp(self, amount):
        if self.level >= self.max_level():
            return
        self.xp += amount
        while self.level < self.max_level() and self.xp >= XPN[self.level]:
            self.xp -= XPN[self.level]
            self.level += 1
            self.log.setdefault(f"level:{self.level}" if self.reb == 0 else f"r{self.reb}level:{self.level}", self.t)
        if self.level >= self.max_level():
            self.xp = 0

    def wilds_drops(self, dt):
        a = self.wilds_index()
        if a < 0:
            return
        kills = KILLS_PER_MIN / 60 * dt * self.p["wilds"] * self.p["efficiency"]
        table = DATA["drops_per_monster"][WILDS[a]["area"]]
        fortune = 1 + 0.01 * self.level / 3
        golden = 1 + GOLDEN["chance"] * (GOLDEN["drop_x"] - 1)
        for item, ch in table.items():
            exp = kills * ch * fortune * golden
            n = int(exp) + (1 if self.rng.random() < exp - int(exp) else 0)
            if not n:
                continue
            if item == "CloverLeaf":
                self.leaves += n
            else:
                self.potions[item] += n
        # bosses
        boss_rate = self.p["boss_per_h"] / 3600 * dt
        if self.rng.random() < boss_rate:
            bosses = ["Big Goo"]
            if self.level >= 30:
                bosses.append("Feral Colossus")
            if self.reb >= 1 and self.level >= 40:
                bosses.append("The Abomination")
            if self.reb >= 2 and self.level >= 55:
                bosses.append("The Storm Tyrant")
            b = DATA["boss_drops"][self.rng.choice(bosses)]
            for it in b["always"]:
                parts = it.split(" x")
                key = parts[0].replace(" ", "")
                cnt = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 1
                if key.startswith("CloverLeaf"):
                    self.leaves += cnt
                elif key in self.potions:
                    self.potions[key] += cnt
            for it, ch in b["chance"].items():
                if it in self.potions and self.rng.random() < ch:
                    self.potions[it] += 1
        # charms
        need = [(10, 1.1, 0), (40, 1.25, 500), (150, 1.5, 5000), (500, 2.0, 1e12)]
        for leaves, mult, shards in need:
            if self.charm < mult and self.leaves >= leaves and self.shards >= shards:
                self.leaves -= leaves
                self.shards -= shards
                self.charm = mult
                self.log.setdefault(f"charm:x{mult}", self.t)
                break
        # potion mixer: 3 x2 -> 1 x5, 3 x5 -> 1 x10 when we have plenty
        if self.potions["LuckPotion2"] >= 6:
            self.potions["LuckPotion2"] -= 3
            self.potions["LuckPotion5"] += 1

    def maybe_rebirth(self):
        if self.reb >= len(REB):
            return
        row = REB[self.reb]
        if self.level >= row["need_level"] and self.biomass >= row["cost"]:
            self.reb += 1
            self.biomass = 0
            self.level = 1
            self.xp = 0
            self.log[f"rebirth:{self.reb}"] = self.t
            self.slots = max(self.slots, min(self.slots, self.max_slots()))

    # ----------------------------------------------------------- main loop
    def run(self, hours):
        end = hours * 3600
        next_decide = 0.0
        next_track = 0.0
        while self.t < end:
            dt = 1.0 if self.t < 1800 else (5.0 if self.t < 36000 else 20.0)
            self.t += dt
            if self.t >= self.next_restock:
                self.restock()
                self.next_restock = self.t + SHOP_RESTOCK_S
            z = self.zone_index()
            smash = SMASH_BASE * SMASH_GROW ** z * self.p["smash"] * self.p["efficiency"]
            self.biomass += (self.garden_income() * self.income_mult() + smash * self.income_mult()) * dt
            xp_rate = XP_SMASH_BASE * XP_GROW ** max(z, self.wilds_index() + 1) * (
                self.p["smash"] + self.p["wilds"]) * self.p["efficiency"] * (1 + 0.5 * self.reb)
            self.gain_xp(xp_rate * dt)
            self.wilds_drops(dt)
            self.finish_jobs()
            self.try_splice()
            if self.t >= next_decide:
                for _ in range(4):
                    if not self.decide():
                        break
                next_decide = self.t + DECIDE_EVERY / self.p["efficiency"]
            self.maybe_rebirth()
            if self.t >= next_track:
                self.track.append((self.t, self.garden_income() * self.income_mult() + smash * self.income_mult(),
                                   self.level, self.reb, STIER[max(self.dex, key=lambda n: SX[n])], self.luck()))
                next_track = self.t + (30 if self.t < 3600 else 600)
        return self


def fmt_t(s):
    if s is None:
        return "-"
    if s < 3600:
        return f"{s / 60:.0f} min"
    return f"{s / 3600:.1f} h"


def run_profile(profile, hours, seeds):
    runs = [Player(profile, seed).run(hours) for seed in range(seeds)]
    keys = ["tier:" + t for t in TIER_NAMES[1:]] + [f"rebirth:{r}" for r in range(1, 21)] + \
           [f"level:{lv}" for lv in (5, 10, 15, 20, 25, 30)]
    med = {}
    for k in keys:
        vals = [r.log.get(k) for r in runs]
        got = [v for v in vals if v is not None]
        med[k] = (statistics.median(got) if len(got) * 2 > len(vals) else None, len(got), len(vals))
    return runs, med


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float, default=400)
    ap.add_argument("--seeds", type=int, default=5)
    ap.add_argument("--profile", default="all")
    ap.add_argument("--out", default=os.path.join(HERE, "results"))
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    profiles = list(PROFILES) if a.profile == "all" else [a.profile]
    summary = {}
    for pr in profiles:
        runs, med = run_profile(pr, a.hours, a.seeds)
        summary[pr] = {"median": {k: v[0] for k, v in med.items()}, "reached": {k: f"{v[1]}/{v[2]}" for k, v in med.items()},
                       "track": runs[0].track, "splices": [r.splices for r in runs], "hatches": [r.hatches for r in runs]}
        print(f"== {pr} ({a.seeds} runs, {a.hours:g} h of play)")
        for k, (v, n, m) in med.items():
            if n:
                print(f"  {k:22s} {fmt_t(v):>10s}   reached {n}/{m}")
        print("  splices", summary[pr]["splices"], "hatches", summary[pr]["hatches"])
    json.dump(summary, open(os.path.join(a.out, "summary.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
