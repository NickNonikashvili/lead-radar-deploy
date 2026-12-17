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
| Luck | none | potions, totems, charms, permanent luck, Beginner's Luck; one multiplier, capped at x<<LUCK_CAP>> |
| Feral Wilds | XP, Biomass, items | also **Luck Potions** and **Clover Leaves** (golden monsters drop x3) |
| Giving | trading only | **Give** button for potions; a placed totem gives luck to the whole server |
| Stands | 55/27/12/5/1 for every stand | rarest-first rolls; the top prize is 1 in <<STAND_TOP>> at luck x1; odds shown with your luck |
| Splicing | child keeps the stronger body; Glitch 1 in 250K | same body rule, plus a **species upgrade roll** that luck improves; can climb up to 2 tiers |
| Multipliers | aura up to x90, size x15, rebirth x6.3, prestige | **compressed**: aura up to x7, size up to x5; traits, mutations and marks are **added** % |
| Prices | grew faster than income in places | every price is "seconds of income" from one table |
| Levels | 1-40 | max level **30 + 10 per rebirth** (up to <<MAX_LEVEL>>) |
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

<<TIERS>>

### 3.3 Species

All 64 species, rarest last. Full rows (income, damage, shop price, how to get) are in `1_Data/tables.md`.

<<SPECIES_SHORT>>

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
PlayerLuck = Potion * Totem * Charm * Event * (1 + Permanent% / 100) * BeginnersLuck      (max x<<LUCK_CAP>>)
```

| Part | Where from | Stacks? |
|---|---|---|
| Potion | the best Luck Potion working now | only the best one works; the others wait their turn |
| Totem | the best Totem working in this server | only the best one; totems are server-wide |
| Charm | the Clover Charm the player wears | one charm slot |
| Event | Lucky Moon and other luck events (13) | only the best one |
| Permanent | <<PERM>> | all added together |
| Beginner's Luck | x<<BEG_START>> when a new player first joins, fading to x1 over <<BEG_MIN>> minutes of play | new players only, once |

Show the total on the HUD as a green chip **"Luck x12.5"**. Tap it to open the **Your Luck** pop-up that
lists each part (mockup `4_UI_Mockups/04_Luck_Breakdown.png`). Hide the chip while luck is exactly x1.

### 4.3 Luck items

<<LUCK_ITEMS>>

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
| Each rebirth | +<<PERM_REB>>% |
| Each point in Fortune | +<<PERM_FORT>>% (Fortune keeps its old effects too) |
| Each species in the Dex | +<<PERM_DEX>>% (64 species: +16%) |
| Lucky Pass (game pass, owner decision) | +<<PERM_PASS>>% |

### 4.5 Beginner's Luck

New players start with luck x<<BEG_START>>. It fades smoothly to x1 over their first <<BEG_MIN>> minutes of
play. This is what makes the first splices and hatches exciting: the first Rare and Epic come fast. Show it
in the luck chip as "Beginner's Luck x4.2" with a small timer, and in the breakdown pop-up. It is only for
the first <<BEG_MIN>> minutes of an account, never again.

### 4.6 Where luck comes from (faucets)

Luck items are **earned**, mostly in the Feral Wilds. That gives the Wilds a strong reason to exist at every
stage of the game.

<<WILDS_DROPS>>

**Potion Mixer** (new, in the Market Hall, model `Market_PotionMixer`): turn small potions into big ones and
craft charms.

<<MIXER>>

**Other faucets**: daily reward (day 2: x2 potion, day 5: x5 potion, day 7: Luck Totem), Board quests (a
x2 potion now and then), the wheel (potions as prizes), the Arena Shop (Luck Totem for Arena Tokens).

### 4.7 Golden monsters

<<GOLDEN>> of monsters in the Wilds spawn **golden** (gold aura, a sparkle and "+LUCK" over their head).
Calming one drops x<<GOLDEN_X>> of its normal drops. Never flash; a soft gold glow is enough.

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
four are rolled rarest first. A stand's `SourceLuck` is set so its top prize is **1 in <<STAND_TOP>> at luck
x1**:

```
StandLuck = <<STAND_TOP_ODDS>> * X(top prize)
```

A hatch costs 1.5 times the shop value of the average hatch for a player with luck x<<STAND_PRICE_LUCK>>
(typical mid-game luck). Prices and odds:

<<STANDS>>

Odds at luck x5 and the full rows are in `1_Data/tables.md`. The stand window looks like mockup 08.

### 5.2 Splicing: the species upgrade roll

The existing rule stays: **the child keeps the stronger parent's body**, traits are inherited as today.
New: when the splice ends, the child rolls for a **rarer species**:

- Candidates: every species rarer than the stronger parent, **up to 2 tiers higher** (only 1 tier higher
  from Common, Uncommon and Rare, so the start climbs tier by tier), never Angel, Demon or Axolotl.
- `SourceLuck = SpliceE(tier of the stronger parent) * X(stronger parent) * Partner`
- `Partner` = x<<SAME_SPECIES>> if both parents are the same species, otherwise x1.
- The weaker parent may be at most 2 tiers below the stronger one.
- Luck is read **when the player presses Splice** (so a potion that ends during a long splice still counts).
- If the roll misses, the child is the stronger parent's species.

`SpliceE` per tier was solved so that climbing out of a tier takes this many splices on average at luck x4:

<<SPLICE_CLIMB>>

**Worked example.** Wolf + Wolf (Epic, 1 in 1.6K), luck x5 (a x5 potion):
<<WORKED_EXAMPLE>>

Splice time and fee per tier (fee = seconds of the stronger parent's income):

<<SPLICE_TIME>>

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
income(X)   = <<INCOME_FORMULA>>      Biomass per second, before variants
damage(X)   = <<DAMAGE_FORMULA>>
shopPrice   = income(X) * payback(X)          payback = seconds from the table below, smooth inside a tier
```

<<PAYBACK>>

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
| Aura (income / damage) | <<AURAS>> |
| Size (income) | <<SIZES>> |
| Age | <<AGES>> |
| Evolution | <<EVOS>> |
| Traits (added %) | <<TRAITS>> |
| Secret combo | +<<COMBO>>% each |
| Mutations (added %, max 3) | <<MUTS>> |
| Event marks (added %) | <<MARKS>> |

**Rename the Cosmic aura to "Nebula"**: "Cosmic" is also a tier name, and section 14 of your overview lists it
as a name used twice. (Titan, Mythic and Giant: Titan stays a size; Giant is not used any more; Mythic is
only a tier.)

Note: v0.4 gave mutations income x1.5 to x10. With v0.5 they become **added %** (+25% to +400%), so a
Corrupted mutant is still the best but cannot break the curve.

### 6.5 Garden and splicers

<<GARDEN>>

Splicers: the 1st is free; the **2nd costs 12K Biomass** (most players buy it around minute 5-8; free at
Rebirth 1 if not bought); the **3rd** is the 3rd Splicer pass, or free at Rebirth 5.

### 6.6 Zones and Wilds

Higher places now need rebirths, because max level grows only with rebirths. This is what spreads the game out
so there is always a next place to reach.

<<ZONES>>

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
the first splices. Beginner's Luck (x<<BEG_START>> fading to x1) carries most of it.

| Minute | What happens | Why it is fast |
|---|---|---|
| 0-1 | Tutorial: smash crystals, buy a Blob, place it | Blob costs 60; smashing gives about 3/s |
| 1-2 | First Sprout hatch, first Uncommon | Sprout opens at level 2; luck x5 |
| 2-4 | First splice: Uncommon | climbing out of Common takes about <<CLIMB_COMMON>> splices; 15-25 s each |
| 3-5 | Goo Marsh (600), first Rare | level 4; Rare climbs in about <<CLIMB_RARE>> splices |
| 5-8 | 2nd Splicer, Shore in the Wilds, first Luck Potion x2 drop | Shore opens at level 5 |
| 8-12 | **First Epic** | Beginner's Luck still about x2 |
| 10 | Beginner's Luck ends; a toast: "Your Beginner's Luck is over: find Luck Potions in the Feral Wilds!" | teaches where luck comes from |

### 7.2 The curve after that

Target times for a typical player (active play, no Robux) and what the simulator measured with these
numbers (median of 3 runs per profile):

<<SIM_TABLE>>

- **typical**: plays actively, half smashing, a third in the Wilds, 2 splicers.
- **payer**: the same plus 2x Biomass, 2x speed splicer, extra slots and the Lucky Pass.
- **casual**: plays less well (70% efficiency), rarely fights bosses.

The charts are in `2_Simulator/results/` (`timeline.png`, `rebirths.png`).

### 7.3 Levels

- Max level = **<<BASE_MAX>> + <<PER_REB>> per rebirth** (Rebirth 20: level <<MAX_LEVEL>>).
- 3 stat points per level (Power / Vitality / Fortune) as today.
- XP to the next level: `<<XP_FORMULA>>` (table in `1_Data/tables.md`).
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

<<REBIRTHS>>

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

<<REVEAL>>

---

## 11. New models

All FBX follow the usual rules: front faces -Z, names with `__Neon_` and `__Glass_` suffixes, light tri counts.

<<MODELS>>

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
| 4 | Luck cap | 100 * 5 * 2 * 2 * 1.7 shows x<<LUCK_CAP>> |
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
