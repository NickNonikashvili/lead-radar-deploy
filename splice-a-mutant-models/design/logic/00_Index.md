# Splice a Mutant v0.2 — Game Logic Documentation

These documents explain exactly how the game works, written from the v0.2.0 source code (the
installer that came with the handoff). They are for the game owner and for any developer who joins
later. Every number comes from the code; tables were computed from the formulas in `Config` and the
modules. Where the code and the handoff text disagree there is a line starting **Code vs handoff**;
where something looks like a bug, an unreachable value or a balance risk there is a line starting
**Check**. No code was changed.

Presentation note: mutants placed in "tanks" now live free and walk around in the Mutant Zone of
the player's lab. The documents call them **zone slots (tank slots in code)**; code names such as
`TANK_INCOME_PER_POWER` and `data.tanks` are kept as they are.

---

## The documents

**[01 — Core Loop](01_Core_Loop.md).** What the player does minute to minute, the starting save,
the first 15 minutes step by step, mid-term and long-term goals, the handoff's simulated pacing
table, and the three islands (Splice Lab, Mutant Simulator, Feral Wilds): where they are, what is on
them, which hit game each borrows from and why each exists.

**[02 — Mutants](02_Mutants.md).** The DNA record field by field, the power formula, rarity bands,
the six bodies, all 12 traits (mult, rarity weight, equip buff), the six auras (mult, glow,
particles), the four elements and their cycle with the 1.5 / 0.75 advantage table, equip buff kinds
and caps (and which caps can be reached), income per mutant, display names and number formatting,
the 80-mutant inventory limit, dissolving and DNA Shards, and the collection record.

**[03 — Splicing](03_Splicing.md).** Every splice rule in the order the code applies them: body,
trait union and overflow, new-trait chance, Catalyst, aura that never drops and may climb, element
and essences, the duration formula with example times. Also: results rolled at the start, claiming,
Rush and Instant Splice, the Rainbow Serum, splicer slots and the Triple Splicer pass, the panel's
overflow warning, three worked examples and how long a Cosmic aura really takes.

**[04 — Progression](04_Progression.md).** The XP curve with a full Lv 1–40 table (XP to next,
total, stat points, health, punch, equip slots, what unlocks), what a level-up does, the three stats
and every multiplier formula, health, regeneration, walk speed and double jump, equip slots by
level, every XP source with its limits, and every level gate (enforced or label only).

**[05 — Economy](05_Economy.md).** All currencies and resources, the coin multiplier, every coin
source and sink, zone slots (start, the nine purchase prices, the pass, the maximum of 16), income,
the pending cap and offline earnings, the specimens table with payback times, the Mutant Dealer
(clock-seeded rotation, weights, price formula with examples, one buy per slot per rotation),
crafting, zone gate prices, the spin coin price table and the simulated pacing.

**[06 — Spin](06_Spin.md).** The Mutant Wheel: payment order (free, credit, coins), the six tiers and
their templates, how luck changes the odds (with a table for six luck values), pity at 40, the
24-hour free spin, Robux credits and the coin price, how a rolled tier becomes a mutant by
rejection sampling (with measured hit rates), and how the odds are disclosed.

**[07 — Pets and the Mutant Simulator](07_Pets_and_Mutant_Simulator.md).** Equipping, how pets are
drawn on every client from two player attributes while the server does the damage maths, damage per
hit, targeting (click, tap, F, Attack button, Auto Target), the three zones and their gates, all six
breakables, respawn, the damage-share reward rules, and the XP cutoff at Lv 10.

**[08 — Combat](08_Combat.md).** The Feral Wilds areas, punching (formula, cooldown, reach, inputs),
the enemy stat formulas and a table for all 9 enemies, enemy AI (aggro, chase, bite, leash, wander,
respawn), the two bosses (timers, lifetime, multipliers, drops), element advantage in combat, the
kill-share rule, essence drops, and what happens when the player dies.

**[09 — Quests](09_Quests.md).** The quest rules (one active, repeatable, abandon), what counts as
progress, where quests are offered, the reward formulas, all 16 quests with computed counts,
rewards and share of a level, recommended quests by level, and examples with multipliers.

**[10 — Monetization](10_Monetization.md).** The 8 game passes and 8 developer products with price,
exact effect in code and where they are offered, the three codes, the policy rules (odds
disclosure, no top mutants for Robux, no wagering, free paths) and step-by-step receipt handling.

**[11 — Server, Data and Security](11_Server_Data_and_Security.md).** Module layout, the ctx
pattern, start-up order and loops, the `Request` remote and all 25 actions (checks and changes), the
five events and the player attributes, state batching, the rate limit, the save schema field by
field, `migrate()`, session locking, failed loads, the server-authority rules, and the balance
numbers that live outside `Config`.

---

## How to read the numbers

- Code locations are written as `Module.function` or `Config.NAME`. Shared modules live in
  `ReplicatedStorage/MutantShared`, server modules in `ServerScriptService/MutantServer`, client
  modules in `StarterPlayerScripts/MutantClient` (`11_Server_Data_and_Security.md`, section 1).
- Prices and rewards are **before multipliers** unless a table says otherwise. The coin and XP
  multipliers are in `04_Progression.md`, section 4.
- "Lv" is the player level (1 to 40). Times are real time unless marked "non-stop".
- Tables with "typical" values come from 40,000 generated samples; all other numbers come straight
  from the formulas.

## All notes at a glance

Every **Code vs handoff** (CvH) and **Check** line in these documents, in order:

| Doc | Type | Short version |
|---|---|---|
| 01 | Check | Simulated Lv 10 at 39 min is just under its 40–75 min target. |
| 02 | Check | The luck, coins, XP and health buff caps cannot be reached (best 0.36 / 0.96 / 0.32 / 160). |
| 03 | CvH | "Stronger parent" means the higher *body* power, not total power. |
| 03 | Check | Trait overflow keeps 4 random traits, not the best 4, so a child can be weaker. |
| 03 | Check | A Catalyst on a full mutant swaps uniformly, making Void 12.5% instead of under 1%. |
| 03 | CvH | Splice time is 38 s to 10 min, not 30 s to 10 min. |
| 03 | Check | `UseSerum` does not block mutants that are in the Splicer. |
| 03 | Check | The Rainbow Serum climbs to Cosmic for 400 shards, skipping the 0.03% climb. |
| 03 | Check | The splice preview's new-trait chance is wrong when parents share traits or use a Catalyst. |
| 03 | Check | "Cosmic in about 3 weeks" assumes splicing non-stop around the clock. |
| 04 | Check | Roblox's default health regeneration runs on top of the regen buff. |
| 05 | CvH | "Buy up to 12" zone slots means 12 in total, so 9 purchases (16 with the pass). |
| 05 | CvH | The 8 h cap on uncollected coins also applies while online. |
| 05 | Check | The offline toast can overstate the coins actually added when the cap cuts in. |
| 05 | Check | Dealer stock matches only between servers on the same code and Config version. |
| 06 | CvH | The "daily" free spin is a 24 h cooldown from the last use. |
| 06 | CvH | The coin spin price is also rounded down to 2 significant digits. |
| 06, 10 | Check | The Store panel sells spins without showing the odds. |
| 07 | Check | Later Simulator zones pay fewer coins per HP; the Vault wins only at about 1,000 damage per hit. |
| 07 | Check | Break-quest progress needs 50% damage share, so in groups nobody may progress. |
| 07 | CvH | Simulator break quests keep paying XP after Lv 10. |
| 08 | Check | Pets reach 75 studs but enemies notice players at 38 (53 for bosses). |
| 08 | Check | The boss Legendary drop is lost silently when the inventory is full. |
| 08 | Check | Big Goo's aggro radius covers the Wilds arrival point and the travel pads. |
| 09 | Check | Accepting a quest silently replaces the active quest and its progress. |
| 10 | Check | The VIP "VIP tag" is not implemented. |
| 10 | Check | A failed pass-ownership check is cached as "not owned" for the session. |
| 10 | Check | "10 Spins, 20% off" is really 18.6% off. |
| 10 | Check | The Essence Pack is a paid random item with no odds shown. |
| 10 | Check | Robux spins can give a Mythic, and their shards can become Rainbow Serums. |
| 10 | CvH | Purchases are confirmed without saving when the profile failed to load. |
| 10 | Check | `save()` reports success even when another server's lock made it skip the write. |
| 11 | CvH | `PlayerData` has no `init(ctx)`. |
| 11 | CvH | The handoff's save list misses `schema`, `receiptLog` and `created`. |
| 11 | Check | The forced lock takeover after about 10 s can load stale data. |
| 11 | CvH | Many balance numbers are hard-coded in modules, not in `Config`. |

---

## Glossary

| Term | Meaning | Details in |
|---|---|---|
| **Mutant** | A creature the player owns: a body, 0–4 traits, an aura and maybe an element. | 02 |
| **Power** | A mutant's single strength number: body power × (1 + trait mults) × aura mult × 1.25 if it has an element. Drives damage, income, price, splice time and rarity. | 02 |
| **Rarity** | 12 tiers: Common, Uncommon, Rare, Epic, Legendary, Mythic, Secret, Divine, Celestial, Cosmic, Eternal and Glitched (shown as a scrambling `?@$73.gndkx!`). Always derived from power (3, 12, 45, 150, 500, 1.5K, 4.5K, 12K, 30K, 75K, 200K), so labels never lie. | 02 |
| **Body** | One of 32 creatures, from Blob (power 1) to Glitch (250,000). At least one per tier. Splices can mutate a body one tier up. | 02, 03 |
| **Trait** | One of 12 extras (Tiny … Void) that add +10% to +120% power and give an equip buff. Max 4. | 02 |
| **Aura** | Normal, Gold, Diamond, Rainbow, Shadow, Cosmic; power ×1 to ×13. Never drops in a splice. | 02, 03 |
| **Element** | Water, Fire, Acid or Lightning. +25% power, an equip buff, and ×1.5 / ×0.75 pet damage in the cycle Water > Fire > Acid > Lightning > Water. | 02, 08 |
| **Equip / pet** | An equipped mutant follows the player, attacks their target and gives buffs. 1–3 slots by level, +1 with a pass. | 07 |
| **Buff** | A bonus from an equipped mutant's traits and element: speed, luck, coins, XP, punch, health, regen, double jump. Each kind has a cap. | 02 |
| **Luck** | Raises the weight of Epic+ spin tiers, the essence drop chance and the boss Legendary chance. From Fortune, buffs and VIP. Does not affect splicing. | 04, 06 |
| **Power / Vitality / Fortune (stats)** | Where stat points go: punch and pet damage / max health / coins and luck. 3 points per level. | 04 |
| **Zone slot (tank slot in code)** | A place in the player's lab where a mutant lives and earns coins (power × 0.25 per second), offline too. 3 to start, 12 by buying, 16 with the pass. | 05 |
| **Pending** | Coins earned by zone slots but not collected yet. Capped at 8 h of income (24 h with a pass). | 05 |
| **Splice** | Combining two parents into one stronger child in the Splicer. Results are rolled at the start. | 03 |
| **Overflow** | When the two parents have more than 4 different traits together; only 4 random ones survive. The panel warns. | 03 |
| **Catalyst** | Guarantees a new trait in a splice (or a stronger swap on a full mutant). | 03 |
| **Essence** | An element item (one kind per element). Used in a splice, it forces the child's element. Dropped by enemies. | 03, 08 |
| **Rainbow Serum** | Raises a mutant's aura one step (up to Cosmic). Crafted from 400 DNA Shards. | 03 |
| **DNA Shard** | Material from dissolving mutants (power^0.6). Crafts Catalysts (150) and Serums (400). | 02, 05 |
| **Dissolve** | Destroying a mutant for DNA Shards. | 02 |
| **Rush / Instant Splice** | An item that finishes a running splice at once. Robux only. | 03, 10 |
| **Splicer slot** | How many splices can run at once: 1, or 3 with the Triple Splicer pass. | 03 |
| **Specimen** | A plain body sold in the Shop for coins, always in stock, unlocked by level. | 05 |
| **Mutant Dealer / rotation** | Four strong mutants for coins, the same on every server, new every hour (one rotation). One buy per slot per rotation. | 05 |
| **Spin / tier** | The Mutant Wheel; a tier is the rarity rolled before the mutant is built. | 06 |
| **Rejection sampling** | Building random mutants from a tier's template until one has exactly that rarity (up to 60 tries, then a nudge). | 06 |
| **Pity** | After 39 spins in a row without Epic or better, the 40th is guaranteed Epic or better. | 06 |
| **Spin credit** | A paid spin, bought with Robux (or from a code). | 06, 10 |
| **Free spin** | One free spin every 24 hours after the last one. | 06 |
| **Breakable** | A crystal, goo or treasure object on the Mutant Simulator that pets smash for coins. | 07 |
| **Zone / gate** | The three parts of the Mutant Simulator; Goo Marsh and Treasure Vault are behind gates bought with coins. | 07 |
| **Area** | The three parts of the Feral Wilds (Shore, Jungle, Crater), labelled with level ranges. | 08 |
| **Aggro / leash** | An enemy chases the nearest player within 38 studs; beyond 70 studs from home it walks back and heals. | 08 |
| **Boss** | Big Goo (Lv 12) and The Abomination (Lv 40): timed, server-wide enemies with big rewards. | 08 |
| **Kill share** | Anyone who dealt 10% of an enemy's health (2% for bosses), plus the top damager, gets the full reward. Breakables split rewards by share instead. | 07, 08 |
| **Quest** | A "Break N X", "Defeat N X" or "Complete 3 splices" task; one active at a time, repeatable. | 09 |
| **Boost** | A timed 2x Coins or 2x XP effect (30 min from Robux, 15 min XP from a code). | 10 |
| **Game pass / developer product** | A one-time permanent Robux purchase / a Robux item that can be bought again. | 10 |
| **Receipt** | Roblox's record of a product purchase; stored so a purchase is never granted twice. | 10 |
| **Dex** | The saved record of every body, trait, aura and element a player has owned. Not shown yet. | 02 |
| **Entity** | Anything that can be hit (a breakable or an enemy), with an id, health and a damage record. | 11 |
| **ctx** | The shared table through which the server modules call each other. | 11 |
| **markStats / markFull** | Flags that send a light or a full state update to the client within 0.2 s. | 11 |
| **Session lock** | A marker in the save that stops two servers from writing the same player's data. | 11 |
