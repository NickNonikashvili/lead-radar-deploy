# Grow a Mutant: Big Update v0.5 (for the developer)

**To the game-code Claude session.** This is the design for the next big update, written from your own
Game Overview (place version 570, 2026-12-17). It changes six things and adds a few of my own ideas:

1. **Rarity "1 in X" replaces Power and Rank.** Every species has a fixed rarity, from Blob "1 in 2" to
   Glitch "1 in 7.3Qa" (7.3 quadrillion). A mutant's strength is now just two numbers you can see: the
   **damage** it does and the **Biomass** it makes.
2. **A luck system.** Luck Potions (x2 to x100), server-wide Totems, Clover Charms and permanent luck all
   multiply together. More luck means rarer results from stands, eggs, the wheel and, most of all, splices.
   Luck drops in the Feral Wilds, and players can **give** it to each other.
3. **A new economy and curve.** The first 10 minutes are very fast. After that every step takes longer, with
   something new to do at each one. Every price and timing comes from one table and was checked with a
   player simulator.
4. **A new rebirth.** It costs Biomass (more each time), needs your max level, and raises the max level by 10.
   **Prestige is removed.**
5. **One Inventory.** A new Inventory tile with tabs (Mutants, Food, Potions, Eggs, Items, Hats) replaces the
   Mutants tile, so nothing is hidden inside another window.
6. **A 3D obtain animation** (Mutant Reveal v3) that climbs the tiers slowly and counts "1 in X" up as it goes.

Every number lives in `1_Data/update_v05.json` and `1_Data/UpdateV05Data.lua` (same data). **Read numbers
from the data module; never type them by hand.** If the owner wants a number changed, change
`tools/update_data.py` and run it again: it rewrites the JSON, the Lua and `1_Data/tables.md`.

As before, this is a spec with art and numbers, not code patches. All the house rules still hold:
phone first, the UI kit, rarity colours only for rarity, Reduced Motion versions, honest odds, "POOF" not
"kill", and tier 12 always shown as `?@$73.gndkx!`, never by its real name.

---

## Contents

1. [What changes, at a glance](#1-what-changes-at-a-glance)
2. [Build order](#2-build-order)
3. [Rarity: "1 in X"](#3-rarity-1-in-x)
4. [Luck](#4-luck)
5. [Rolls: stands, splices, eggs, wheel](#5-rolls-stands-splices-eggs-wheel)
6. [Economy](#6-economy)
7. [Progression: the first 10 minutes, then the curve](#7-progression-the-first-10-minutes-then-the-curve)
8. [Rebirth (and no more Prestige)](#8-rebirth-and-no-more-prestige)
9. [Information hierarchy: HUD and Inventory](#9-information-hierarchy-hud-and-inventory)
10. [Mutant Reveal v3 (3D)](#10-mutant-reveal-v3-3d)
11. [New models](#11-new-models)
12. [Save migration](#12-save-migration)
13. [My extra ideas](#13-my-extra-ideas)
14. [Analytics and acceptance tests](#14-analytics-and-acceptance-tests)
15. [Decisions for the owner](#15-decisions-for-the-owner)
16. [Files in this folder](#16-files-in-this-folder)

---

## 1. What changes, at a glance

| Area | Now (v570) | After v0.5 |
|---|---|---|
| Mutant strength | Power (decides tier and damage) and Rank (worth) | **Rarity "1 in X"** per species; **Damage** and **Biomass/s** shown as plain numbers |
| Tier of a mutant | from its Power | from its species' X (12 fixed bands) |
| HUD "best Rank" | number | **"Rarest: 1 in X"** with the mutant's picture |
| Luck | none | potions, totems, charms, permanent luck, Beginner's Luck; one multiplier, capped at x1K |
| Feral Wilds | XP, Biomass, items | also **Luck Potions** and **Clover Leaves** (golden monsters drop x3) |
| Giving | trading only | **Give** button for potions; a placed totem gives luck to the whole server |
| Stands | 55/27/12/5/1 for every stand | rarest-first rolls; the top prize is 1 in 500 at luck x1; odds shown with your luck |
| Splicing | child keeps the stronger body; Glitch 1 in 250K | same body rule, plus a **species upgrade roll** that luck improves; can climb up to 2 tiers |
| Multipliers | aura up to x90, size x15, rebirth x6.3, prestige | **compressed**: aura up to x7, size up to x5; traits, mutations and marks are **added** % |
| Prices | grew faster than income in places | every price is "seconds of income" from one table |
| Levels | 1-40 | max level **30 + 10 per rebirth** (up to 230) |
| Rebirth | at L40, keeps mutants | costs Biomass (x9 at first, gentler later), needs your max level, +10 max level, +50% Biomass, +5% luck |
| Prestige | lose all, +25% | **removed** (old prestige converted, see 12) |
| HUD tiles | Mutants (with Food, Eggs, Decor, Feeders inside) | **Inventory** with tabs; Decor and Feeders move to the lab (in the world) |
| Obtain animation | 2D egg and ribbons | **3D**: the camera climbs the tiers and "1 in X" counts up |

---

## 2. Build order

Build in this order. Each step can ship on its own and is safe to test.

| Step | What | Depends on | Size |
|---|---|---|---|
| 1 | Load `UpdateV05Data` (ModuleScript). Add `oneIn`, `income`, `damage` to the species table. | - | S |
| 2 | Rarity: tier from X; cards, labels and the HUD show "1 in X"; remove Power and Rank from the UI. | 1 | M |
| 3 | New income and damage formulas; compressed variant multipliers (6.4); monster HP formula (6.7). | 1, 2 | M |
| 4 | Save migration (12). Ship 2-4 together. | 2, 3 | M |
| 5 | Inventory window with tabs; move Food, Eggs, Decor and Feeders (9). | - | L |
| 6 | Luck core: the luck function, Beginner's Luck, HUD chip and breakdown pop-up (4.1-4.3). | 1 | M |
| 7 | Luck items: potions (drink, queue), totems (place in the world), charms (wear), Inventory Potions tab. | 5, 6 | L |
| 8 | Wilds drops, golden monsters, boss tables, Potion Mixer in the Market Hall (4.7). | 7 | M |
| 9 | Rolls: stand pools and odds, splice upgrade roll, honest odds windows (5). | 6 | L |
| 10 | Economy tables: prices, zones, stands, garden, XP and level caps (6, 7). | 1 | M |
| 11 | Rebirth revamp, remove Prestige (8). | 10 | M |
| 12 | Give Luck and trading potions (4.8). | 7 | S |
| 13 | Mutant Reveal v3 (10). | 2 | L |
| 14 | Analytics events (14). | all | S |

---

## 3. Rarity: "1 in X"

### 3.1 The idea

Each **species** has a rarity X: "1 in X". It never changes. It tells the player how rare the species is,
and the game uses it for everything:

- the **tier** (the band X falls in, table below),
- the **Biomass** it makes, the **damage** it does and its **price** (all from X, section 6),
- the **odds** of rolling it (section 5).

Auras, sizes, traits, mutations and marks are **variants**. They show as badges and change income and
damage, but **never** the "1 in X". A Gold Huge Wolf is still "1 in 1.6K".

### 3.2 Tiers

Colours are the same as today. A species is in the highest tier whose "From" it reaches.

| # | Tier | Shown as | From | Colour | Second colour |
|---|---|---|---|---|---|
| 1 | Common | `Common` | 1 in 1 | `#9EA3B8` | `#6E7488` |
| 2 | Uncommon | `Uncommon` | 1 in 10 | `#5CC23A` | `#3A8F22` |
| 3 | Rare | `Rare` | 1 in 100 | `#4FA8FF` | `#2C74D6` |
| 4 | Epic | `Epic` | 1 in 1K | `#A27BFF` | `#6F45E0` |
| 5 | Legendary | `Legendary` | 1 in 10K | `#FFB020` | `#E07A00` |
| 6 | Mythic | `Mythic` | 1 in 100K | `#FF4F7B` | `#C21F4E` |
| 7 | Chromatic | `Chromatic` | 1 in 1M | `#78FFEB` | `#FF7AC8` |
| 8 | Divine | `Divine` | 1 in 10M | `#FFD54A` | `#FFF6D6` |
| 9 | Celestial | `Celestial` | 1 in 100M | `#8FE3FF` | `#B9A2FF` |
| 10 | Cosmic | `Cosmic` | 1 in 10B | `#FF4FD8` | `#1B1446` |
| 11 | Eternal | `Eternal` | 1 in 1T | `#FF2E4D` | `#FFB020` |
| 12 | Glitched | `?@$73.gndkx!` | 1 in 1Qa | `#00F0FF` | `#FF00D4` |

### 3.3 Species

All 64 species, rarest last. Full rows (income, damage, shop price, how to get) are in `1_Data/tables.md`.

| Tier | Species (rarity) |
|---|---|
| Common | Blob 1/2, Ant* 1/3, Beetle 1/4, Gecko* 1/5, Rat 1/6, Slug 1/7, Mole* 1/8 |
| Uncommon | Scorpion 1/12, Hornet* 1/18, Crab 1/25, Piranha* 1/35, Spider 1/50, Porcupine* 1/75 |
| Rare | Frog 1/120, Owl* 1/160, Mantis 1/220, Cobra* 1/300, Shark 1/420, Raptor* 1/600, Bat 1/800 |
| Epic | Jellyfish* 1/1.2K, Wolf 1/1.6K, Panther* 1/2.2K, Angel 1/3K, Demon 1/3K, Worm 1/4.2K, Mammoth* 1/6K, Axolotl 1/8.5K |
| Legendary | Yeti 1/12K, Basilisk* 1/16K, Kraken 1/22K, Minotaur* 1/30K, Griffin 1/42K, Hydra 1/55K, Kitsune 1/72K, Manticore* 1/90K |
| Mythic | Dragon 1/125K, Unicorn 1/180K, Phoenix 1/260K, Cerberus* 1/380K, Thunderbird* 1/550K, Wyvern* 1/800K |
| Chromatic | Reaper 1/1.25M, Prismstag* 1/1.9M, Shardback* 1/2.9M, Golem 1/4.4M, Glasswing* 1/6.6M |
| Divine | Qilin* 1/12M, Haloray* 1/28M, Sunscarab* 1/65M |
| Celestial | Orbweaver* 1/150M, Moonmoth 1/400M, Skyserpent* 1/1B, Starwhale 1/2.5B, Moonbear* 1/6.5B |
| Cosmic | Leviathan 1/15B, Singularity* 1/50B, Sentinel 1/160B, Quasar* 1/500B |
| Eternal | Ouroboros 1/1.5T, Chronowyrm* 1/20T, Worldroot* 1/250T |
| `?@$73.gndkx!` | Null* 1/1.1Qa, Glitch 1/7.3Qa |

`*` = new in v0.4. `1/X` here is short for "1 in X".

- **Glitch is "1 in 7.3Qa"** (7.3 quadrillion) and Null "1 in 1.1Qa". Both are tier 12 and only come from
  splices. The tier name shows as `?@$73.gndkx!` everywhere.
- Angel and Demon (Celestial Clash event) and Axolotl (VIP) keep their special ways to get them. They are
  never the result of a splice, but they can be parents.

### 3.4 How to write the numbers

| Rule | Example |
|---|---|
| Always "1 in " and a short number | 1 in 2, 1 in 75, 1 in 1.6K, 1 in 125K, 1 in 2.5B, 1 in 7.3Qa |
| Short suffixes, 3 significant digits | K, M, B, T, Qa, Qi (the same `short()` you use for Biomass) |
| Odds of a roll (a chance, not a rarity) | under 50%: "1 in N"; 50% and up: "N%". Never "0%": write "<0.1%" |
| Tier 12 | the number shows normally; only the tier **name** is scrambled |

### 3.5 What a mutant shows

| Place | Shows |
|---|---|
| Inventory card | picture, name, "1 in X", Biomass/s, tier ribbon, a small tag (PET, GARDEN, STORAGE) |
| Detail panel | name, tier, big "1 in X", "+N Biomass/s", "N damage", badges (aura, size, age, traits, mutations, marks) |
| Garden pad / nameplate | name and "+N/s" (unchanged), tier colour ring |
| Pet in a fight | damage number pop-ups only |
| Leaderboard | "Rarest" (best X owned) and Biomass/s |

### 3.6 Remove Power and Rank

- Delete the Power and Rank numbers from every UI, quest text and leaderboard.
- Tier comes from species X, not from Power.
- Anything that used Power (fight damage, matchmaking in the Arena, quest goals) uses **damage** now; anything
  that used Rank (sorting, "best Rank" on the HUD, worth) uses **X** or **Biomass/s**.
- Quests that said "Reach Power 1,000" become "Get a mutant rarer than 1 in 1K" or "Make 1K Biomass/s".

---

## 4. Luck

### 4.1 What luck does

Luck makes rare results more likely in every roll: **stands, Egg Nest eggs, the wheel and splices**.
It also gives a smaller boost to variant chances (auras and sizes, see 5.5). Luck never changes prices or
income.

Every roll works the same way, **rarest first**:

```
for each candidate, from the rarest to the most common:
    chance = min(1, SourceLuck * PlayerLuck / X)
    if random() < chance: this candidate wins, stop
if nothing won: the fallback (the stand's first species, or the splice's own species) wins
```

`SourceLuck` belongs to the stand or the splice (section 5). `PlayerLuck` is the player's total luck.
With luck x1 the odds are exactly the ones in the tables; with luck x10 every rare candidate is about 10
times more likely.

### 4.2 Total luck

```
PlayerLuck = Potion * Totem * Charm * Event * (1 + Permanent% / 100) * BeginnersLuck      (max x1K)
```

| Part | Where from | Stacks? |
|---|---|---|
| Potion | the best Luck Potion working now | only the best one works; the others wait their turn |
| Totem | the best Totem working in this server | only the best one; totems are server-wide |
| Charm | the Clover Charm the player wears | one charm slot |
| Event | Lucky Moon and other luck events (13) | only the best one |
| Permanent | rebirths, Fortune points, Dex, Lucky Pass (4.4) | all added together |
| Beginner's Luck | x5 when a new player first joins, fading to x1 over 10 minutes of play | new players only, once |

Show the total on the HUD as a green chip **"Luck x12.5"**. Tap it to open the **Your Luck** pop-up that
lists each part (mockup `4_UI_Mockups/04_Luck_Breakdown.png`). Hide the chip while luck is exactly x1.

### 4.3 Luck items

| Item | Luck | Lasts | How to get |
|---|---|---|---|
| Luck Potion x2 | x2 | 10 min | Feral Wilds drops (all areas), daily reward day 2, quests |
| Luck Potion x5 | x5 | 10 min | Feral Wilds drops (Jungle and up), Big Goo, Potion Mixer (3 x2) |
| Luck Potion x10 | x10 | 10 min | Feral Wilds drops (Lava rocks and up), bosses, Potion Mixer (3 x5) |
| Luck Potion x25 | x25 | 5 min | Bosses (Abomination, Colossus, Storm Tyrant), Potion Mixer (3 x10 + 1 Clover Leaf) |
| Luck Potion x100 | x100 | 3 min | Storm Tyrant 1 in 50, Feral Colossus 1 in 100, never sold |
| Luck Totem (whole server) | x2 | 15 min | Bosses, Arena Shop, Potion Mixer (2 x5 + 2 Clover Leaves) |
| Golden Totem (whole server) | x3 | 15 min | Feral Colossus, Storm Tyrant, 30-day login |
| Glitch Totem (whole server) | x5 | 10 min | Storm Tyrant 1 in 200; given to the server when someone breaks reality |
| Bronze Clover (worn) | x1.1 | always | Craft: 10 Clover Leaves |
| Silver Clover (worn) | x1.25 | always | Craft: Bronze Clover + 40 Clover Leaves + 500 DNA Shards |
| Gold Clover (worn) | x1.5 | always | Craft: Silver Clover + 150 Clover Leaves + 5K DNA Shards |
| Rainbow Clover (worn) | x2.0 | always | Craft: Gold Clover + 500 Clover Leaves + 1 Luck Potion x100 |

**Potion rules**

- Drink from Inventory > Potions. A drunk potion starts now if nothing better is working. If something
  better is working, it **waits** and starts when that one ends. The queue shows in the Potions tab.
- Potions count down only while the player is in the game.
- Potions are kept on rebirth.

**Totem rules**

- Placing a totem puts its model (`Lucky_LuckTotem`, `Lucky_GoldenTotem`, `Lucky_GlitchTotem`) next to the
  player's lab, and gives its luck to **everyone in the server** for its time. A small toast tells everyone:
  "PixelPanda placed a Luck Totem: everyone here gets Luck x2 for 15:00" (mockup 05).
- Only the best totem in the server works. A new totem of the same kind adds its time to the running one
  (up to 60 minutes).

**Clover Charms** are crafted at the Potion Mixer from Clover Leaves (and DNA Shards). Each charm is the
next step of the last one; crafting the next one uses up the old one. One is worn at a time.

### 4.4 Permanent luck

| Source | Bonus |
|---|---|
| Each rebirth | +5% |
| Each point in Fortune | +0.2% (Fortune keeps its old effects too) |
| Each species in the Dex | +0.25% (64 species: +16%) |
| Lucky Pass (game pass, owner decision) | +50% |

### 4.5 Beginner's Luck

New players start with luck x5. It fades smoothly to x1 over their first 10 minutes of
play. This is what makes the first splices and hatches exciting: the first Rare and Epic come fast. Show it
in the luck chip as "Beginner's Luck x4.2" with a small timer, and in the breakdown pop-up. It is only for
the first 10 minutes of an account, never again.

### 4.6 Where luck comes from (faucets)

Luck items are **earned**, mostly in the Feral Wilds. That gives the Wilds a strong reason to exist at every
stage of the game.

Drop chance per calmed monster:

| Area | Level | Drops |
|---|---|---|
| Shore | 5 | Potion x2 1.2%, Clover Leaf 0.40% |
| Jungle | 12 | Potion x2 1.5%, Potion x5 0.30%, Clover Leaf 0.80% |
| Lava rocks | 20 | Potion x2 1.8%, Potion x5 0.60%, Potion x10 0.08%, Clover Leaf 1.2% |
| Mushroom bog | 32 | Potion x5 1.0%, Potion x10 0.15%, Clover Leaf 2.0% |
| Storm rocks | 45 | Potion x5 1.2%, Potion x10 0.30%, Potion x25 0.02%, Clover Leaf 3.0% |

Bosses:

| Boss | Always | Chance |
|---|---|---|
| Big Goo | Potion x2 x2 | Potion x5 35%, Luck Totem 2.0% |
| Feral Colossus | Potion x5 x2, Clover Leaf x5 | Potion x10 40%, Potion x25 5.0%, Golden Totem 3.0%, Potion x100 1.0% |
| The Abomination | Potion x10, Clover Leaf x8 | Potion x25 12%, Luck Totem 15% |
| The Storm Tyrant | Potion x10 x2, Clover Leaf x12 | Potion x25 25%, Golden Totem 6.0%, Potion x100 2.0%, Glitch Totem 0.50% |

**Potion Mixer** (new, in the Market Hall, model `Market_PotionMixer`): turn small potions into big ones and
craft charms.

| Put in | Get | DNA Shards |
|---|---|---|
| 3 x Luck Potion x2 | Luck Potion x5 | 25 |
| 3 x Luck Potion x5 | Luck Potion x10 | 120 |
| 3 x Luck Potion x10 + 1 Clover Leaf | Luck Potion x25 | 600 |
| 2 x Luck Potion x5 + 2 Clover Leaves | Luck Totem | 200 |

Charms are crafted at the Mixer too (recipes in 4.3).

**Other faucets**: daily reward (day 2: x2 potion, day 5: x5 potion, day 7: Luck Totem), Board quests (a
x2 potion now and then), the wheel (potions as prizes), the Arena Shop (Luck Totem for Arena Tokens).

### 4.7 Golden monsters

3.0% of monsters in the Wilds spawn **golden** (gold aura, a sparkle and "+LUCK" over their head).
Calming one drops x3 of its normal drops. Never flash; a soft gold glow is enough.

### 4.8 Giving luck

| Way | Rules |
|---|---|
| **Give** button (Inventory > Potions > Give) | pick a player in the same server and how many; both players level 5+; up to 20 potions a day; the receiver gets a toast "Mira gave you a Luck Potion x5!" (mockup 05) |
| **Trading** | potions and totems can go in the trade window like any item |
| **Totems** | placing one is a gift to the whole server, with the giver's name on the toast |
| Not giftable | Clover Charms, Beginner's Luck, permanent luck |

Log every gift for analytics (14) and to catch alt-account farming.

### 4.9 Honest odds

Every window with a roll shows the chances **with the player's current luck** next to the chances at luck
x1: stand window, splice odds, wheel, Egg Nest. The text says "Chances already count your luck". This keeps
rule 9 (honest shop) true for every luck multiplier.

---

## 5. Rolls: stands, splices, eggs, wheel

### 5.1 Stands

Each stand has 5 species. The first is the **fallback** (what you get when nothing rarer hits). The other
four are rolled rarest first. A stand's `SourceLuck` is set so its top prize is **1 in 500 at luck
x1**:

```
StandLuck = 0.002 * X(top prize)
```

A hatch costs 1.5 times the shop value of the average hatch for a player with luck x8
(typical mid-game luck). Prices and odds:

| Stand | Level | Price | Top prize | Odds at luck x1 (rarest first) |
|---|---|---|---|---|
| Sprout | 2 | 370 | Frog (1 in 120) | Frog 0.20%, Crab 0.96%, Scorpion 2.0%, Beetle 5.8%, Ant 91% |
| Bloom | 6 | 2.8K | Bat (1 in 800) | Bat 0.20%, Owl 1.00%, Porcupine 2.1%, Piranha 4.4%, Crab 92% |
| Toxic | 10 | 22K | Mammoth (1 in 6K) | Mammoth 0.20%, Jellyfish 1.00%, Shark 2.8%, Mantis 5.2%, Owl 91% |
| Gilded | 14 | 89K | Kraken (1 in 22K) | Kraken 0.20%, Worm 1.0%, Wolf 2.7%, Bat 5.3%, Raptor 91% |
| Glacier | 18 | 320K | Kitsune (1 in 72K) | Kitsune 0.20%, Basilisk 0.90%, Mammoth 2.4%, Panther 6.3%, Wolf 90% |
| Void | 23 | 1.4M | Phoenix (1 in 260K) | Phoenix 0.20%, Hydra 0.94%, Kraken 2.3%, Yeti 4.2%, Mammoth 92% |
| Treasure | 28 | 12M | Prismstag (1 in 1.9M) | Prismstag 0.20%, Cerberus 1.00%, Unicorn 2.1%, Kitsune 5.1%, Hydra 92% |
| Magma | 34 | 30M | Golem (1 in 4.4M) | Golem 0.20%, Wyvern 1.1%, Cerberus 2.3%, Unicorn 4.7%, Dragon 92% |
| Thunder | 40 | 210M | Haloray (1 in 28M) | Haloray 0.20%, Glasswing 0.85%, Prismstag 2.9%, Reaper 4.3%, Wyvern 92% |
| Candy | 47 | 1.2B | Orbweaver (1 in 150M) | Orbweaver 0.20%, Haloray 1.1%, Qilin 2.5%, Glasswing 4.4%, Golem 92% |
| Glowshroom | 55 | 5.8B | Skyserpent (1 in 1B) | Skyserpent 0.20%, Orbweaver 1.3%, Sunscarab 3.0%, Haloray 6.8%, Qilin 89% |
| Pearl | 66 | 28B | Moonbear (1 in 6.5B) | Moonbear 0.20%, Skyserpent 1.3%, Moonmoth 3.2%, Orbweaver 8.3%, Sunscarab 87% |
| Neon | 80 | 170B | Singularity (1 in 50B) | Singularity 0.20%, Leviathan 0.66%, Moonbear 1.5%, Starwhale 3.9%, Skyserpent 94% |
| Black Hole | 100 | 930B | Quasar (1 in 500B) | Quasar 0.20%, Sentinel 0.62%, Singularity 2.0%, Leviathan 6.5%, Moonbear 91% |

Odds at luck x5 and the full rows are in `1_Data/tables.md`. The stand window looks like mockup 08.

### 5.2 Splicing: the species upgrade roll

The existing rule stays: **the child keeps the stronger parent's body**, traits are inherited as today.
New: when the splice ends, the child rolls for a **rarer species**:

- Candidates: every species rarer than the stronger parent, **up to 2 tiers higher** (only 1 tier higher
  from Common, Uncommon and Rare, so the start climbs tier by tier), never Angel, Demon or Axolotl.
- `SourceLuck = SpliceE(tier of the stronger parent) * X(stronger parent) * Partner`
- `Partner` = x1.5 if both parents are the same species, otherwise x1.
- The weaker parent may be at most 2 tiers below the stronger one.
- Luck is read **when the player presses Splice** (so a potion that ends during a long splice still counts).
- If the roll misses, the child is the stronger parent's species.

`SpliceE` per tier was solved so that climbing out of a tier takes this many splices on average at luck x4:

| Climbing out of | Splices at luck x4 | at luck x10 | at luck x25 | Splice luck factor |
|---|---|---|---|---|
| Common | 2 | 1 | 1 | 0.172 |
| Uncommon | 4 | 2 | 1 | 0.0861 |
| Rare | 5 | 2 | 1 | 0.0684 |
| Epic | 70 | 28 | 11 | 0.00434 |
| Legendary | 330 | 132 | 53 | 0.000772 |
| Mythic | 500 | 200 | 80 | 0.000707 |
| Chromatic | 1K | 400 | 160 | 0.000481 |
| Divine | 2K | 800 | 320 | 0.000378 |
| Celestial | 3.2K | 1.28K | 512 | 0.000428 |
| Cosmic | 5.5K | 2.2K | 880 | 0.000348 |
| Eternal | 13K | 5.2K | 2.08K | 0.00048 |
| Null to Glitch | 6.5K | 2.6K | 1.04K | 0.000258 |

**Worked example.** Wolf + Wolf (Epic, 1 in 1.6K), luck x5 (a x5 potion):
- SourceLuck = 0.00434 (Epic factor) x 1,600 x 1.5 (same species) = **10.4**
- Times luck x5: **52.1**. Each candidate, rarest first, hits with min(1, 52.1 / X):
  - Panther (1 in 2.2K): 1 in 44
  - Worm (1 in 4.2K): 1 in 83
  - Mammoth (1 in 6K): 1 in 117
  - Yeti (1 in 12K): 1 in 233
  - Wyvern (1 in 800K): 1 in 15.4K
- Chance the child becomes rarer than Wolf: **6.0%**; otherwise it is a Wolf.

Splice time and fee per tier (fee = seconds of the stronger parent's income):

| Tier | Splice time | Fee (seconds of income) |
|---|---|---|
| Common | 15 s | 20 |
| Uncommon | 25 s | 30 |
| Rare | 40 s | 45 |
| Epic | 1 min | 60 |
| Legendary | 1.5 min | 90 |
| Mythic | 2.5 min | 120 |
| Chromatic | 4 min | 150 |
| Divine | 6 min | 180 |
| Celestial | 9 min | 240 |
| Cosmic | 13 min | 300 |
| Eternal | 20 min | 360 |
| `?@$73.gndkx!` | 30 min | 420 |

The splice odds window (mockup 07) shows the chance the child becomes a rarer species (with the player's luck
right now) and the top candidates with "1 in N" each.

### 5.3 Eternal and Glitched

Eternal (Ouroboros, Chronowyrm, Worldroot) and tier 12 (Null, Glitch) come **only from splices**. When a
player splices a Glitch, the whole server sees a short "reality broke" moment (screen-edge glitch frame, no
flashing) and **everyone in the server gets a Glitch Totem's luck (x5) for 10 minutes**. That turns the
rarest moment into a gift for everyone.

### 5.4 Egg Nest and the wheel

- **Egg Nest eggs** use their stand's pool and rules (stand eggs bought for later hatch with the luck you have
  when they hatch).
- **The wheel** rolls its prizes rarest first with luck x1 (luck never changes the wheel, so it stays the
  same for everyone). Add Luck Potions x2/x5/x10 and a Luck Totem as prizes.

### 5.5 Variant rolls (aura, size)

Each new mutant (from any roll) rolls its aura and size **once**, rarest first, with
`chance = base chance * sqrt(PlayerLuck)` (capped at 50%). The square root keeps auras special even at high
luck. Base chances are in 6.4.

---

## 6. Economy

### 6.1 Currencies

| Currency | Role | Faucets (in) | Sinks (out) |
|---|---|---|---|
| **Biomass** | main money | garden income, smashing, Wilds, quests | shop, stands, zones, garden slots, splice fees, **rebirth** |
| **DNA Shards** | crafting money | dissolving spare mutants, quests, bosses | Potion Mixer, charms, lab upgrades |
| **Clover Leaves** (new) | luck material | Wilds drops, bosses | charms, Mixer recipes |
| Arena Tokens | arena money | arena fights | Arena Shop (incl. Luck Totem) |
| Spins | wheel | daily, quests, Robux | wheel |

### 6.2 One rule for prices

Every price is **"seconds of income"**:

```
income(X)   = 1.0 * X^0.62      Biomass per second, before variants
damage(X)   = 10.0 * X^0.36
shopPrice   = income(X) * payback(X)          payback = seconds from the table below, smooth inside a tier
```

| Tier | Common | Uncommon | Rare | Epic | Legendary | Mythic | Chromatic | Divine | Celestial | Cosmic | Eternal | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Payback | 30 s | 1.2 min | 3 min | 8 min | 25 min | 1.2 h | 3.6 h | 9.7 h | 22 h | 50 h | 111 h | 222 h |

The shop sells only **Common to Legendary** (and the event species). Mythic and up come from stands and
splices only, so the shop never skips the game.

### 6.3 A mutant's income

```
mutantIncome = income(X) * Aura * Size * Age * Evolution * (1 + (Traits% + Combos% + Mutations% + Marks%) / 100)
playerIncome = sum(garden mutantIncome) * (1 + PlayerBonus% / 100) * (1 + 0.5 * Rebirths) * Paid
```

`Paid` is x2 with the 2x Biomass pass (unchanged). Online x2 stays as it is today.

### 6.4 Compressed variants

The old multipliers went up to x90 (aura) and x15 (size). Multiplied together they broke the economy. Now:

| Part | Values |
|---|---|
| Aura (income / damage) | Normal x1.0 / x1.0, Gold x1.5 / x1.25, Diamond x2.0 / x1.5, Rainbow x3.0 / x2.0, Shadow x4.5 / x2.6, Nebula x7.0 / x3.5 |
| Size (income) | Tiny x0.9, Normal x1.0, Big x1.1, Huge x1.25, Massive x1.5, Colossal x2.0, Titan x3.0, Worldbreaker x5.0 |
| Age | Baby x1.0, Young x1.05, Adult x1.1, Mature x1.2, Elder x1.3, Ancient x1.4, Primordial x1.5 |
| Evolution | Evolved x1.25, Ascended x1.5, Transcendent x2.0 |
| Traits (added %) | common +5%, uncommon +10%, rare +15%, epic +25%, legendary +40%, limited +30% |
| Secret combo | +20% each |
| Mutations (added %, max 3) | Frozen +25%, Overgrown +20%, Fossilized +35%, Shocked +40%, Moonlit +50%, Molten +60%, Crystallized +75%, Ghostly +100%, Cursed +150%, Radiant +200%, Galactic +250%, Corrupted +400% |
| Event marks (added %) | Irradiated +25%, Drenched +15%, Blooming +20%, Starlit +50% |

**Rename the Cosmic aura to "Nebula"**: "Cosmic" is also a tier name, and section 14 of your overview lists it
as a name used twice. (Titan, Mythic and Giant: Titan stays a size; Giant is not used any more; Mythic is
only a tier.)

Note: v0.4 gave mutations income x1.5 to x10. With v0.5 they become **added %** (+25% to +400%), so a
Corrupted mutant is still the best but cannot break the curve.

### 6.5 Garden and splicers

6 slots at the start; 24 more to buy (the first costs 250, each next one x1.42, the last 800K); +12 with the Extra Slots pass; +8 from rebirth perks.

Splicers: the 1st is free; the **2nd costs 12K Biomass** (most players buy it around minute 5-8; free at
Rebirth 1 if not bought); the **3rd** is the 3rd Splicer pass, or free at Rebirth 5.

### 6.6 Zones and Wilds

Higher places now need rebirths, because max level grows only with rebirths. This is what spreads the game out
so there is always a next place to reach.

Simulator zones:

| Zone | Level | Price | Rebirths needed |
|---|---|---|---|
| Crystal Field | 1 | free | - |
| Goo Marsh | 4 | 600 | - |
| Treasure Vault | 8 | 9K | - |
| Frozen Mine | 13 | 120K | - |
| Cosmic Rift | 18 | 1.2M | - |
| Lava Falls | 24 | 12M | - |
| Thunder Peak | 30 | 150M | - |
| Candy Cove | 38 | 2.5B | 1 |
| Glowshroom Grove | 48 | 50B | 2 |
| Coral Kingdom | 60 | 1.2T | 3 |
| Neon City | 75 | 40T | 5 |
| Black Hole | 95 | 2Qa | 7 |

Feral Wilds:

| Area | Level | Price | Monsters | Boss | Rebirths needed |
|---|---|---|---|---|---|
| Shore | 5 | free | 2-8 | Big Goo (Lv 10) | - |
| Jungle | 12 | 40K | 10-20 | - | - |
| Lava rocks | 20 | 2M | 20-30 | The Abomination (Lv 40, needs Rebirth 1) | - |
| Mushroom bog | 32 | 1B | 30-45 | - | 1 |
| Storm rocks | 45 | 200B | 45-65 | The Storm Tyrant (Lv 65, needs Rebirth 2) | 2 |

Stands open at: Sprout L2, Bloom L6, Toxic L10, Gilded L14, Glacier L18, Void L23, Treasure L28, Magma L34 (R1), Thunder L40 (R1), Candy L47 (R2), Glowshroom L55 (R3), Pearl L66 (R4), Neon L80 (R5), Black Hole L100 (R7).

### 6.7 Fights

Damage now comes from X, so monster HP must follow the same curve. A level-L monster has

```
HP(L) = 50 * 1.148^L        (a level-fit team calms it in about 5 hits)
Boss HP = 30 * HP(level);  Feral Colossus (world boss) = 60 * HP(level), damage shared by everyone
```

The "level-fit" mutant at level L is about 1 in 10^(L/6): level 12 ~ Rare, level 30 ~ Mythic, level 60 ~
Cosmic. Biomass and XP rewards per monster: keep today's curves, scaled so a Wilds minute is worth about the
same as a smashing minute in the zone of the same level.

---

## 7. Progression: the first 10 minutes, then the curve

### 7.1 The first 10 minutes

The goal: a new player feels **fast, lucky progress**: many new mutants, a few tier-ups, the first zone and
the first splices. Beginner's Luck (x5 fading to x1) carries most of it.

| Minute | What happens | Why it is fast |
|---|---|---|
| 0-1 | Tutorial: smash crystals, buy a Blob, place it | Blob costs 60; smashing gives about 3/s |
| 1-2 | First Sprout hatch, first Uncommon | Sprout opens at level 2; luck x5 |
| 2-4 | First splice: Uncommon | climbing out of Common takes about 2 splices; 15-25 s each |
| 3-5 | Goo Marsh (600), first Rare | level 4; Rare climbs in about 5 splices |
| 5-8 | 2nd Splicer, Shore in the Wilds, first Luck Potion x2 drop | Shore opens at level 5 |
| 8-12 | **First Epic** | Beginner's Luck still about x2 |
| 10 | Beginner's Luck ends; a toast: "Your Beginner's Luck is over: find Luck Potions in the Feral Wilds!" | teaches where luck comes from |

### 7.2 The curve after that

Target times for a typical player (active play, no Robux) and what the simulator measured with these
numbers (median of 3 runs per profile):

| Milestone | Target | typical | payer | casual |
|---|---|---|---|---|
| first Rare | a few min | 3 min | 2 min | 4 min |
| first Epic | ~10 min | 6 min | 4 min | 7 min |
| first Legendary | ~1 h | 1.3 h | 25 min | 1.8 h |
| first Mythic | ~3 h | 3.1 h | 2.7 h | 5.2 h |
| first Chromatic | ~8 h | 8.9 h | 4.2 h | 5.2 h |
| first Divine | ~16 h | 18 h | 15 h | 29 h |
| first Celestial | 20-35 h | 27 h | 23 h | 49 h |
| first Cosmic | 50-70 h | 76 h | 45 h | 104 h |
| first Eternal | ~140 h | 169 h | 82 h | 314 h |
| first tier 12 (Null) | 400-500 h | 522 h | 402 h | - |
| Rebirth 1 | 4-6 h | 5.4 h | 4.7 h | 8.3 h |
| Rebirth 2 | 9-13 h | 12 h | 10 h | 18 h |
| Rebirth 3 | 15-22 h | 21 h | 18 h | 33 h |
| Rebirth 5 | 35-50 h | 48 h | 38 h | 73 h |
| Rebirth 10 | 150-250 h | 214 h | 161 h | 304 h |
| Rebirth 15 | 500-900 h | 815 h | 722 h | - |
| Level 10 | ~30 min | 27 min | 22 min | 37 min |
| Level 30 | ~5 h | 5.1 h | 4.7 h | 8.0 h |

- **typical**: plays actively, half smashing, a third in the Wilds, 2 splicers.
- **payer**: the same plus 2x Biomass, 2x speed splicer, extra slots and the Lucky Pass.
- **casual**: plays less well (70% efficiency), rarely fights bosses.

The charts are in `2_Simulator/results/` (`timeline.png`, `rebirths.png`).

### 7.3 Levels

- Max level = **30 + 10 per rebirth** (Rebirth 20: level 230).
- 3 stat points per level (Power / Vitality / Fortune) as today.
- XP to the next level: `40 * n^1.75 * 1.035^n` (table in `1_Data/tables.md`).
- At max level the XP bar turns gold and says "Max level: Rebirth to go higher".

---

## 8. Rebirth (and no more Prestige)

### 8.1 Rules

| | |
|---|---|
| Needs | your **max level** and the Biomass cost |
| Costs | Biomass (paid when you rebirth); x9 more each time at first, then gentler (table) |
| You keep | all mutants, items and potions, Dex, garden slots, zones you paid for, DNA Shards, hats |
| You start again | level 1, Biomass 0, stat points |
| You get | max level +10, Biomass +50% (added: x1.5, x2.0, x2.5 ...), luck +5%, a perk |

The rebirth window (mockup 06) shows both needs with progress bars, what you keep, what starts again, what
you get (before -> after), the next rebirth's cost, and a big "Rebirth for <cost>" button (grey until both
needs are met).

### 8.2 Table

| Rebirth | Needs level | Costs | x last | Max level after | Biomass after | Luck after | Perk |
|---|---|---|---|---|---|---|---|
| 1 | 30 | 25M | - | 40 | x1.5 | +5% | 2nd Splicer slot free. Opens (Lv 31-40): Mushroom bog, Magma stand, Candy Cove, Thunder stand, The Abomination |
| 2 | 40 | 220M | x9 | 50 | x2.0 | +10% | Auto-Hatch at stands; +2 garden slots. Opens (Lv 41-50): Storm rocks, The Storm Tyrant, Candy stand, Glowshroom Grove |
| 3 | 50 | 1.8B | x8 | 60 | x2.5 | +15% | 4th pet slot. Opens (Lv 51-60): Glowshroom stand, Coral Kingdom |
| 4 | 60 | 14B | x7.5 | 70 | x3.0 | +20% | Potion Mixer recipe: Luck Totem; +2 garden slots. Opens (Lv 61-70): Pearl stand |
| 5 | 70 | 88B | x6.5 | 80 | x3.5 | +25% | 3rd Splicer slot free; Rebirth hat: Helix Halo. Opens (Lv 71-80): Neon City, Neon stand |
| 6 | 80 | 530B | x6 | 90 | x4.0 | +30% | +2 garden slots |
| 7 | 90 | 2.9T | x5.5 | 100 | x4.5 | +35% | Stands hatch 3 at once. Opens (Lv 91-100): Black Hole zone and Black Hole stand |
| 8 | 100 | 12T | x4 | 110 | x5.0 | +40% | - |
| 9 | 110 | 41T | x3.5 | 120 | x5.5 | +45% | - |
| 10 | 120 | 100T | x2.5 | 130 | x6.0 | +50% | Gold name tag; 5th pet slot |
| 11 | 130 | 220T | x2.2 | 140 | x6.5 | +55% | - |
| 12 | 140 | 450T | x2 | 150 | x7.0 | +60% | - |
| 13 | 150 | 800T | x1.8 | 160 | x7.5 | +65% | - |
| 14 | 160 | 1.4Qa | x1.7 | 170 | x8.0 | +70% | - |
| 15 | 170 | 2.2Qa | x1.6 | 180 | x8.5 | +75% | Rainbow name tag; +2 garden slots |
| 16 | 180 | 3.3Qa | x1.5 | 190 | x9.0 | +80% | - |
| 17 | 190 | 4.9Qa | x1.5 | 200 | x9.5 | +85% | - |
| 18 | 200 | 7.4Qa | x1.5 | 210 | x10.0 | +90% | - |
| 19 | 210 | 11Qa | x1.5 | 220 | x10.5 | +95% | - |
| 20 | 220 | 17Qa | x1.5 | 230 | x11.0 | +100% | Max rebirth: title 'Mad Scientist' and the Helix Crown hat |

The cost grows by x9 for the first rebirth, then less (x8, x7.5 ... x1.5), because late-game income grows
slower. The time between rebirths still grows every time (section 7.2): **every rebirth is harder than the
last**, but the late ones stay reachable.

### 8.3 Prestige is removed

Remove the Prestige button, window and +25% bonus. Old prestige levels are converted once (12).

---

## 9. Information hierarchy: HUD and Inventory

### 9.1 Principles

1. **One tile, one window.** Each HUD tile opens one window. Inside, tabs split it up. No window opens another
   window to show something the player owns.
2. **Things you own live in the Inventory.** Mutants, food, potions, eggs, items and hats.
3. **Places live in the world.** Shops, the Mixer, the Splicer and stands are walked up to (rule 1: small HUD).
4. **The HUD shows only what changes your next decision**: level, Biomass, Shards, rarest mutant, luck and the
   active boosts.

### 9.2 The new HUD

Mockup `4_UI_Mockups/01_HUD.png`.

| Place | Before | After |
|---|---|---|
| Top middle | level+XP, Biomass +/s, Shards, best Rank, bonus chip | level+XP (with "Max Lv 40 · Rebirth 1"), Biomass +/s, Shards, **Rarest: 1 in X** |
| Under it | bonus chip | chips: Biomass bonus, **Luck xN**, the working potion and its time |
| Left tiles | Mutants, Quests, Gifts, Store, Rebirth, My Lab | **Inventory**, Quests, Gifts, Store, Rebirth, My Lab |
| Bottom left | - | one-line hint ("You have 3 Luck Potions. Drink one, then splice!"), only when useful |
| Top right, bottom | Board quest, splice chips, SMASH/AUTO | unchanged |

The Rebirth tile shows a red "!" when the player can rebirth.

### 9.3 The Inventory window

Mockups `02_Inventory_Mutants.png` and `03_Inventory_Potions.png`.

| Tab | Shows | Actions |
|---|---|---|
| **Mutants** | every mutant: garden, storage and pets; filters (All, Garden, Storage, Pets); sort (Rarest, Income, Damage, Newest) | Equip / Unequip (pet), Place / Store (garden), Splice (opens the Splicer with it), Dissolve (for DNA Shards), Lock |
| **Food** | the 10 foods and how many | Feed (pick a mutant), Buy more (walks you to the Food Market) |
| **Potions** | Luck Potions, Totems, Clover Leaves, Charms; "Working now" bar and the queue | Drink, Give, Mix (walks you to the Mixer), Place (totem), Wear (charm) |
| **Eggs** | stand eggs you bought for later | Hatch (to the Egg Nest), Auto-Hatch |
| **Items** | Catalyst, Rainbow Serum, Essences, Age Potions, fish and glowbugs | Use (pick a mutant) |
| **Hats** | all 18 hats | Wear on a pet |

The card and detail panel follow 3.5. The window is 744 x 366 on phone (inside the kit's 440-960 x 636 max).
Tabs scroll sideways on small phones.

### 9.4 Where everything moves

| Was | Now |
|---|---|
| Mutants tile > My Mutants | Inventory > Mutants |
| My Mutants > Food | Inventory > Food |
| My Mutants > Eggs | Inventory > Eggs |
| My Mutants > Decor | at your lab: a **Decor** board (walk up, press E) |
| My Mutants > Feeders | at your lab: next to the feeding boxes |
| Items in random windows | Inventory > Items |
| Hats in the wardrobe | Inventory > Hats (the wardrobe can stay as a place too) |
| Prestige | removed |

Mockup `09_Navigation_Map.png` shows the whole map: 6 tiles, their tabs, and what is in the world.

### 9.5 Pop-ups

| Pop-up | Mockup | Opens from |
|---|---|---|
| Your Luck | 04 | the luck chip |
| Give Luck | 05 | Inventory > Potions > Give |
| Rebirth | 06 | Rebirth tile |
| Splice Odds | 07 | the Splicer, after choosing parents |
| Stand | 08 | walking up to a stand |

All pop-ups follow rule 7 (small) and rule 8 (Reduced Motion: no scale bounce, no shine sweep).

---

## 10. Mutant Reveal v3 (3D)

The obtain animation is rebuilt in **real 3D**. The full build spec, with timings, camera formulas, every effect and
its colour, and the Lua counter function, is `../Mutant_Reveal_v3/Mutant_Reveal_v3_Spec.md`. The videos in
`../Mutant_Reveal_v3/1_Preview_Videos/` are the reference: match their timing first and their look second.

**What it is.** A glowing 3D core blasts up a shaft and smashes through **one ring-gate per tier** (a Mythic
breaks 5 gates). A big **"1 in X" counter plate** climbs tier by tier as it goes: 1 → 10 → 100 → 1K → ...,
reaching each gate's number exactly as that gate breaks. The tier word flips over and the colours change at
every hit. After the last gate, the core arcs onto a summit platform. The counter rolls on to the species' X
and locks with a pop, then the core cracks and bursts, and the mutant drops out and lands. The **end card keeps
the v2 look** (counter at the top, rarity word, mutant, name + NEW!, chips, buttons, world-news chip).

**What is gone.** The ribbons (the title is now 3D letters that slam in), the 2D egg, the 2D tunnel, Power,
Rank and "TIER UP", and full-screen flashes. The card chips are now "1 in X", the variants (aura, size,
mutation) and the source (stand name or "Spliced"). There are no income or damage chips on the reveal; those
show in the Inventory.

**Slower, rank by rank.** The first gates come fast (about 0.6 s apart). Later gaps grow to 2.1 s, or 2.9 s
for tier 12, with a "strain" beat before each hard hit. Six timing levels; a tier uses its level's timing and
stops after its own number of gates.

| Level (preview video) | Used for | Length |
|---|---|---|
| `1_Pop_Uncommon` | Common, Uncommon | 5.8 s |
| `2_Shine_Epic` | Rare, Epic | 8.9 s |
| `3_Climb_Mythic` | Legendary, Mythic | 12.2 s |
| `4_Ascend_Celestial` | Chromatic, Divine, Celestial | 17.0 s |
| `5_Legend_Eternal` | Cosmic, Eternal | 20.5 s |
| `6_Glitch_Tier12` | `?@$73.gndkx!` | 24.2 s |

**How to build it.**
- Build the stage on the client, far from the map (for example at y = 4000), so each player sees only their own reveal.
- The camera is `Scriptable` and is set every frame. There are 7 shot types (launch, chase, orbit, top, fly-by,
  summit wide and summit hero), with shake from smooth noise.
- 3D props are in `../Mutant_Reveal_v3/3_Models/` (`Reveal_Core`, `Reveal_GateRing`, `Reveal_CounterPlate` and others).
- The counter is a `SurfaceGui` on `Reveal_CounterPlate`, placed in front of the camera every frame. Make the
  small tier word on it bigger if it reads too small on phones.
- The previews are low-resolution renders with no motion blur. In the game these are live parts and will look
  sharper.

**Rules kept.**
- Tap anywhere to skip, which jumps to the end card.
- Tier 12 is always scrambled as `?@$73.gndkx!`.
- No full-screen flashing.
- Exact "1 in X" on the card.
- A Reduced Motion version of about 2.5 s: no shaft, no flying and no shake. The camera cuts straight to the
  summit, the counter counts 1 → X in 0.8 s, and the core opens with a 0.3 s fade. See the spec.
- Common and Uncommon reveals stay short (under 6 s), so cheap hatches never get in the way. A setting "Skip
  reveals below: [tier]" is a good extra.

---

## 11. New models

All FBX follow the usual rules: front faces -Z, names with `__Neon_` and `__Glass_` suffixes, light tri counts.

| Model | Folder | Size (studs) | Tris | What |
|---|---|---|---|---|
| `Item_LuckPotion_x2` | LuckItems | 2.1 x 2.2 x 3.6 | 3728 | chunky round flask, glowing liquid, clover on the cork, x2 badge on the front. |
| `Item_LuckPotion_x5` | LuckItems | 2.3 x 2.4 x 3.9 | 3824 | chunky round flask, glowing liquid, clover on the cork, x5 badge on the front. |
| `Item_LuckPotion_x10` | LuckItems | 3.0 x 2.6 x 4.2 | 3908 | chunky round flask, glowing liquid, clover on the cork, x10 badge on the front. |
| `Item_LuckPotion_x25` | LuckItems | 3.1 x 2.8 x 4.6 | 4330 | chunky round flask, glowing liquid, clover on the cork, x25 badge on the front. |
| `Item_LuckPotion_x100` | LuckItems | 3.2 x 3.0 x 4.9 | 4124 | chunky round flask, glowing liquid, clover on the cork, x100 badge on the front. |
| `Item_CloverLeaf` | LuckItems | 3.1 x 0.4 x 3.1 | 848 | one glowing four-leaf clover with a stem. |
| `Item_CloverCharm_Bronze` | LuckItems | 2.8 x 0.6 x 3.2 | 2260 | a medal with a four-leaf clover. |
| `Item_CloverCharm_Silver` | LuckItems | 2.8 x 0.6 x 3.2 | 2260 | a medal with a four-leaf clover. |
| `Item_CloverCharm_Gold` | LuckItems | 2.8 x 0.6 x 3.2 | 2260 | a medal with a four-leaf clover. |
| `Item_CloverCharm_Rainbow` | LuckItems | 2.8 x 0.6 x 3.2 | 2860 | a medal with a four-leaf clover. |
| `Lucky_LuckTotem` | LuckWorld | 5.3 x 4.2 x 9.2 | 3748 | stone totem with a big glowing clover; placed by a player, gives luck to everyone in the server while it glows (~9 studs tall). |
| `Lucky_GoldenTotem` | LuckWorld | 5.3 x 4.2 x 9.2 | 3748 | stone totem with a big glowing clover; placed by a player, gives luck to everyone in the server while it glows (~9 studs tall). |
| `Lucky_GlitchTotem` | LuckWorld | 5.3 x 4.2 x 9.2 | 3748 | stone totem with a big glowing clover; placed by a player, gives luck to everyone in the server while it glows (~9 studs tall). |
| `Market_PotionMixer` | LuckWorld | 7.2 x 7.4 x 5.9 | 3366 | a bubbling cauldron fed by three glass funnels, with an output tap and a shelf of potions. |

FBX: `3_Luck_Items/fbx/`. Icons (512 px, for the Inventory): `3_Luck_Items/icons/`. Sheet: `3_Luck_Items/Luck_Items_Sheet.jpg`.

The v0.4 roster (32 new bodies, 16 traits, 12 mutations, walks) is in `Roster_Expansion_v0.4/` and
`Walk_Animations/`; its numbers are replaced by this update's numbers where they differ (the X values
in 3.3, mutation bonuses in 6.4).

---

## 12. Save migration

Run once per player, on the first join after the update. Keep a backup of the old save in a separate
DataStore key for 30 days.

| Old | New |
|---|---|
| Power, Rank on each mutant | dropped (species X decides everything) |
| Biomass | **keep the same hours of income**: `new = old * (new garden income / old garden income)`, at least 1,000 |
| Level | min(old level, 30 + 10 * rebirths) |
| Rebirths | kept (max level follows) |
| Prestige N | removed; the player gets N x Luck Potion x10, N x 5 Clover Leaves and a badge "Old Prestige N" (owner decision) |
| Zones, stands | keep what was bought, even if the new gates are higher |
| Auras, sizes | kept; their new multipliers apply |
| Cosmic aura | renamed Nebula (same look) |

Show a one-time pop-up: "Big update! Mutants now show their rarity, and luck is here. Your Biomass was
converted to keep your progress." with a "Show me" button that opens the Inventory.

---

## 13. My extra ideas

Ranked by value for the effort.

1. **Lucky Moon** (event): at night in the game's day cycle, 15% chance of a Lucky Moon: luck x2 for everyone
   for 5 minutes, the sky turns green. Free, makes nights special, pairs with the weather system.
2. **Dex luck** (already in 4.4): every species found gives +0.25% luck forever. Gives collectors a reason to
   keep old species.
3. **Breaking reality** (5.3): a Glitch splice gives the whole server luck x5. The rarest moment becomes social.
4. **"Next goal" card** in Quests: always shows the next thing to reach (next zone, next stand, next rebirth)
   with how far you are. Keeps players oriented after the first 10 minutes.
5. **Luck quests**: one daily quest "Drink a potion and splice 5 times" teaches the loop.
6. **Rarest leaderboard**: the server board shows each player's rarest mutant as "1 in X". Very readable.
7. **Potion countdown sound**: a soft tick in the last 10 seconds of a potion, so players splice before it ends.
8. **No pity timer.** I left out "guaranteed after N tries" on purpose: luck items already do that job and
   keep the odds simple and honest.

---

## 14. Analytics and acceptance tests

**Events to log** (with player level, rebirths, luck and time played):

| Event | Fields |
|---|---|
| `mutant_obtained` | species, X, source (stand, splice, shop, egg, wheel), luck, aura, size |
| `splice_done` | parents, child, upgraded (yes/no), luck, tier |
| `potion_drunk` / `potion_given` / `totem_placed` | item, from, to |
| `luck_drop` | item, area, golden (yes/no) |
| `rebirth` | number, minutes since the last one, Biomass paid |
| `first_10_min` | at minute 10: best X, zones, splices, level |
| `inventory_tab_opened` | tab |

**Acceptance tests**

| # | Test | Pass when |
|---|---|---|
| 1 | Roll odds | 1,000,000 Sprout hatches at luck x1 match the table within 5% for each species |
| 2 | Luck stacking | x5 potion + x2 totem + Silver charm + 1 rebirth = 5 * 2 * 1.25 * 1.05 = x13.1 in the chip and the pop-up |
| 3 | Potion queue | drink x5 then x10: x10 works now, x5 waits; when x10 ends, x5 starts with its full time |
| 4 | Luck cap | 100 * 5 * 2 * 2 * 1.7 shows x1K |
| 5 | Splice reach | a Rare parent can never make a Legendary, an Epic parent never a Chromatic; Angel/Demon/Axolotl never come from a splice |
| 6 | Tier 12 name | the string "Glitched" never shows in any UI, label or chat message |
| 7 | Beginner's Luck | a new account has x5 at 0:00, x3 at 5:00, x1 at 10:00 and later |
| 8 | Rebirth | grey until both needs are met; after it: level 1, Biomass 0, max level +10, mutants kept |
| 9 | Migration | an old save with Prestige 3 gets 3 x10 potions, 15 Clover Leaves and the badge, once |
| 10 | Give | both players under level 5 or over 20 gifts in a day: the Give button is grey with the reason |
| 11 | Phone | every new window fits 844 x 390 with no clipped text |
| 12 | Reduced Motion | every new pop-up and the reveal have a still version |

---

## 15. Decisions for the owner

| # | Question | My suggestion |
|---|---|---|
| 1 | Sell Luck Potions for Robux? | Sell only x2 and x5 bundles; x25 and x100 only from play. Show their odds effect honestly. |
| 2 | Lucky Pass (+50% permanent luck)? | Yes, it is simple and fair because luck is shown everywhere. |
| 3 | Prestige conversion | N x Luck Potion x10 + 5N Clover Leaves + badge (12). |
| 4 | Biomass conversion | keep the same hours of income (12). |
| 5 | Names for the Wilds areas | still yours (I used Shore, Jungle, Lava rocks, Mushroom bog, Storm rocks as placeholders). |
| 6 | Limited traits' event | still open (section 14 of the overview). |

---

## 16. Files in this folder

| Path | What |
|---|---|
| `UPDATE_v0.5_FOR_DEVELOPER.md` | this document |
| `1_Data/update_v05.json`, `1_Data/UpdateV05Data.lua` | all numbers (same data, two formats) |
| `1_Data/tables.md` | every table, generated, readable |
| `2_Simulator/simulate.py`, `2_Simulator/results/` | the model player, its results and charts |
| `3_Luck_Items/` | luck item FBX, icons and a contact sheet |
| `4_UI_Mockups/` | 9 phone mockups (844 x 390 at 2x) and their HTML |
| `tools/update_data.py` | makes the data files; change numbers here |
| `tools/make_mockups.py`, `tools/shoot.js` | remake the mockups |
| `../Mutant_Reveal_v3/` | the 3D obtain animation: previews, storyboards, models and spec |
| `../Roster_Expansion_v0.4/`, `../Walk_Animations/` | the 64 bodies, traits, mutations and walks |
