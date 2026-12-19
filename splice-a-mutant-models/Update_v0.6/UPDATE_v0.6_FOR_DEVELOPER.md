# Grow a Mutant v0.6: numbers, art and decisions for the code session

**Read this first:** `0_Spec/GrowAMutant_Update_Spec.md` (the owner's spec). It says *what* to build and *how*
(Phase 0 discovery, server rules, migrations, QA). This file adds what the spec left open: **every number,
every model, every screen, and every decision**, checked with an economy simulator against the live v0.5 design.

Rules that do not change:

- The spec wins on intent. What you find in the code (Phase 0) wins on details. Write down every clash in `DISCOVERY.md`.
- All numbers are in the config modules in `1_Config/ReplicatedStorage/Config/`. Do not type numbers into logic.
- Every change has a feature flag (`Config.Features`). Every save change goes through the versioned migration.
- Player text: short, simple English. Monsters are **calmed**, never killed. The Glitched tier is always shown as
  `?@$73.gndkx!`. No full-screen flashes. Every animation has a Reduced Motion version. Phone first (844 x 390).

---

## 0. What is in this folder

| Folder | What | Use it for |
|---|---|---|
| `0_Spec/` | the owner's spec, unchanged | what to build |
| `1_Config/ReplicatedStorage/Config/` | **11 ModuleScripts + `init.lua`**: Features, Levels, Islands, Bosses, Doors, Rebirth, Upgrader, Combat, Eggs, Products, Performance | drop into ReplicatedStorage as `Config` |
| `1_Config/update_v06.json`, `tables_v06.md` | the same numbers as JSON, and as readable tables | checking, other tools |
| `2_Islands/` | Frozen Wild and Abyss Wild: model kits, boss gear, portals, placement data, maps, concept renders, `ISLANDS.md` | Change 2 |
| `3_Upgrader_and_Props/` | the Upgrader machine, door barrier, star and beam effects, `UPGRADER.md` | Changes 3, 4, 8 |
| `4_UI/` | 12 screen mockups (844 x 390) and icons: Dev Product icon, star badges 1-10, island icons | all UI |
| `5_Performance_LOD/` | low-detail meshes (LOD1, LOD2) for all 64 bodies, shared palette texture, stats, `PERF_LOD.md` | Change 6 |
| `6_Simulator/` | economy simulator, results, charts, hours printout | checking balance |
| `tools/` | the scripts that made the numbers, config and mockups | re-tuning |
| `7_Eggs/` | models and 512 px Inventory icons for the Frost, Abyss, Trench and Helix Gift eggs, plus the Static Egg icon | new egg sources (section 4) |
| `8_Earlier_Packs/` (in the zip) | the earlier packs v0.6 builds on: v0.5, the 64 mutant kits and walks, the v0.4 roster, the world redesign, Mutant Reveal v3 (`8_Earlier_Packs/README.md`) | only what Phase 0 finds missing |
| `blender/` (in the zip) | the Blender scripts that built every model | only for changing the art |

### What this pack expects from earlier packs

Phase 0 should confirm these are already in the game. Anything missing is in `8_Earlier_Packs/` (its `README.md`
gives the install order).

| Needed | From | Used for |
|---|---|---|
| The 64 mutant kits with traits and auras (`Kit_<Body>`) | `8_Earlier_Packs/Walk_Animations/2_Rigged_Kits/` | island monsters and bosses are these kits, recoloured, with boss gear on the kit's trait anchors (`ISLANDS.md`); LOD check against `Kit_Wolf` |
| The Feral Wilds island and its monster setup | `8_Earlier_Packs/World_Redesign/` and the live game (D5) | the new islands copy its layout, spawners and reward flow. Its arrival pad `Hub_SpawnPad` is copied into `2_Islands/fbx/Shared/` |
| v0.5 systems: luck, 1-in-X rarity, rebirth, Inventory | `8_Earlier_Packs/Big_Update_v0.5/` | everything in this file builds on them |
| Catalyst, Rainbow Serum and Essence items | the live game (D6) | they move from the Splicer to the Upgrader; no new art |
| Existing egg stands (Wolf, Treasure, Magma, Thunder ...) | the live game | only their odds change (`Eggs.ChangedStands`); no new art |
| The 64-body roster data (species such as Chronowyrm, Worldroot) | `8_Earlier_Packs/Roster_Expansion_v0.4/` | the new stands sell these species |
| The 3D obtain animation | `8_Earlier_Packs/Mutant_Reveal_v3/` | new eggs hatch with it; no change |

To change a number: edit `tools/data_v06.py`, run it, then `tools/write_config_v06.py`. To check the change:
`6_Simulator/simulate_v06.py`, `make_charts_v06.py`, `hours_printout_v06.py`.

### Config at a glance

```
Config = require(ReplicatedStorage.Config)
Config.Features.LegacySplicer          -- false
Config.Levels.MaxLevel                 -- 300
Config.Levels.MaxLevelByRebirth[r+1]   -- 30, 40 ... 130, 147 ... 300
Config.Levels.XpToNext[level]          -- XP from level to level+1
Config.Islands.FrozenWild.Areas[i]     -- Name, Level, DoorId, Price, Drops, Monsters{...}, Boss
Config.Bosses.MinDamageShare           -- 0.05
Config.Doors.List                      -- 27 doors: Id, Island, Level, Price
Config.Rebirth.Rows[n]                 -- NeedLevel, Cost, NewMaxLevel, Perk
Config.Upgrader.RequiredLevel          -- 50
Config.Combat.PostBreakCooldown        -- 1.5
Config.Eggs.NewStands / StaticEgg / HelixGiftEgg / BeginnersLuck / ChangedStands
Config.Products.UpgraderSkip.ProductId -- 0: set the real id from the Creator Dashboard
Config.Performance.LOD / PerformanceMode / Network / Events / Targets
```

---

## 1. Answers to the spec's open questions

The owner can change any of these later. Each is a config value or a flag.

| # | Question | Decision | Where |
|---|---|---|---|
| Q1 | XP above the cap | Thrown away. The bar says `MAX`. Same at a rebirth cap (e.g. 70 at Rebirth 4). | `Levels.OverflowXp` |
| Q2 | More islands? | No. Frozen Wild and Abyss Wild fill levels 55 to 300. | - |
| Q3 | Underwater | Normal walking on the sea floor; underwater look only. | `ISLANDS.md` |
| Q4 | Level needed for a portal? | No, the boss calm only. Area doors inside each island have levels. | - |
| Q5 | Rebirth resets portals? | Yes. | `Rebirth.ResetPortals = true` |
| Q6 | Keep the Splicer? | No. The Upgrader replaces it. Old code stays behind a flag. | `Features.LegacySplicer = false` |
| Q7 | Turn auto off? | No. 1.5 s rest per mutant after each break. | `Combat.AutoAttackEnabled = true` |
| Q8 | Upgrade levels and bonus | 10 stars, +10% each (x2.0 at 10 stars). | `Upgrader.MaxLevel`, `StatBonusPerLevel` |
| Q9 | Item effects | The old Splicer effects, moved to the Upgrader (section 9). | `Upgrader.Ingredients` |
| Q10 | Island bands | Fitted to the real v0.5 levels (section 3). | `Islands`, `Doors` |

Extra decisions the spec did not ask about, but the code needs:

| Topic | Decision |
|---|---|
| Where rare mutants come from without the Splicer | 3 new stands, the Static Egg, and 3 live stands gain one species each (section 4) |
| First 10 minutes without splicing | Beginner's Luck x10 (was x5) fading over 10 minutes, and the **Helix Gift Egg** (a sure Epic) at the end of the tutorial |
| Door prices | Re-set, because doors now lock again at every rebirth (section 6) |
| Rebirths 13-20 | Max level +17 per rebirth (not +10), costs smoothed (section 6) |
| Rebirth perks that named the Splicer | Replaced (section 6) |
| Upgrade fee | 0 for now; the cooldown is the limit. Owner knob `Upgrader.UpgradeFeeShards` |
| Catalyst | Adds a random trait (its old effect), so its odds show before UPGRADE. Owner knob `Ingredients.Catalyst.Mode = "DoubleBonus"` makes it the spec's plain +20% with no randomness |

---

## 2. How v0.6 fits v0.5

v0.6 builds on the v0.5 design (`8_Earlier_Packs/Big_Update_v0.5/UPDATE_v0.5_FOR_DEVELOPER.md` in the
zip; in the repo `../Big_Update_v0.5/`): 1-in-X rarity, luck, rebirth,
the Inventory. Phase 0 tells you how much of v0.5 is live. Where v0.5 is not live yet, use the v0.5 numbers
with the v0.6 changes below.

| v0.5 | v0.6 |
|---|---|
| Max level 30 + 10 per rebirth, 230 at Rebirth 20 | same to Rebirth 10 (130), then **+17 per rebirth: 300 at Rebirth 20** |
| XP curve to 230 | **same to level 130**; above it `X(L) = X(130) x 1.03^(L-130)`, so level 300 is reachable |
| Splicer at every lab; Eternal and Glitched came only from splices | **no Splicer**; Upgrader on Glowshroom Grove from level 50; new egg sources (section 4) |
| Doors stay open after rebirth (the bug) | doors and portals **lock again**; prices re-set so re-opening is quick |
| Beginner's Luck x5 | **x10** for the first 10 minutes, plus the Helix Gift Egg |
| Feral Wilds was the last combat island | Frozen Wild (Lv 55-105) and Abyss Wild (Lv 110-300) after it |

**Live players above level 130?** v0.5 testers can't be there yet (the cap only passes 130 at Rebirth 11). If D2 finds
any, keep their stored level and XP; only XP-to-next above 130 is smaller now. Nobody loses a level.

---

## 3. Change 1: level 300 and island bands

### Max level by rebirth

| Rebirths | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Max level | 30 | 40 | 50 | 60 | 70 | 80 | 90 | 100 | 110 | 120 | 130 | 147 | 164 | 181 | 198 | 215 | 232 | 249 | 266 | 283 | 300 |

### XP curve

- Levels 1-130: the v0.5 table, unchanged (`Levels.XpToNext`).
- Above 130: `X(L) = X(130) x 1.03^(L - 130)`. It is smooth at 130 and always rises. The spec's default `g = 1.035`
  made level 300 take far longer than the rest of the game, so the simulator settled on 1.03.

### Hours printout (the spec asks for this)

From `6_Simulator/results/hours_printout.md`: the median first time each simulated player reaches the level,
counting all play and rebirths before it.

| Level | XP for this level | Total XP from level 1 | Rebirths needed | typical | payer | casual |
|---|---|---|---|---|---|---|
| 10 | 2.5K | 8.89K | 0 | 31 min | 28 min | 48 min |
| 30 | 39K | 342K | 0 | 5.7 h | 5.5 h | 9.3 h |
| 50 | 200K | 2.46M | 2 | 19.9 h | 19.3 h | 32.8 h |
| 100 | 3.7M | 68.2M | 7 | 83.9 h | 81.0 h | 139 h |
| 150 | 31M | 810M | 12 | 251 h | 249 h | 424 h |
| 200 | 130M | 4.38B | 15 | 516 h | 513 h | 874 h |
| 250 | 590M | 20B | 18 | 958 h | 956 h | not in 1,600 h |
| 300 | 2.6B | 88.7B | 20 | 1404 h | 1401 h | not in 1,600 h |

Still build the Studio debug command from the spec. It prints the same table from the live XP rates.

### Island bands (fitted to v0.5)

The spec guessed Feral Wilds at about 100-149. In v0.5 it is levels 5-65, so the bands move down:

| Band | Levels | Entry |
|---|---|---|
| Starter zones (Crystal Field ... Candy Cove) | 1-47 | zone doors (level + Biomass) |
| **Level-50 island: Glowshroom Grove** (Upgrader) | 48-59 | zone door at level 48 |
| Later zones: Coral Kingdom, Neon City, Black Hole | 60-99 | zone doors |
| Feral Wilds (existing) | 5-65 | area doors; final boss **The Storm Tyrant** (Lv 65) |
| **Frozen Wild** (new) | 55-105 | portal after The Storm Tyrant; 5 area doors inside |
| **Abyss Wild** (new) | 110-300 | portal after **The Blizzard Wyrm**; 5 area doors inside |

The Upgrader needs level 50, and the island opens at 48: players at 48-49 see `Reach level 50 to use the Upgrader`.

UI: the level badge fits 3 digits (font 14 to 12 px above 99). The bar says `MAX` at the player's cap and
`MAX LEVEL` in gold at 300. See `4_UI/10_XP_Bar_Max.png`.

---

## 4. Rarity without the Splicer

In v0.5, splicing was the main way up the tiers, and 8 species came **only** from splices. v0.6 gives each of them a
source, and the simulator checked that every tier is still reached (section 11).

### Former splice-only species

| Species | Tier | v0.6 source |
|---|---|---|
| Manticore | Legendary | Treasure stand (added) |
| Thunderbird | Mythic | Magma stand (added) |
| Shardback | Chromatic | Thunder stand (added) |
| Ouroboros | Eternal | Frost Egg, Abyss Egg, Trench Egg |
| Chronowyrm | Eternal | Abyss Egg, Trench Egg |
| Worldroot | Eternal | Trench Egg, Static Egg |
| Null | ?@$73.gndkx! | Static Egg |
| Glitch | ?@$73.gndkx! | Static Egg |

**Live stands that gain a species.** Rolls are rarest first, so the top prize and the price stay the same. The new
species only takes chance from the commoner ones below it. Update the stand's odds panel.

| Stand | Adds | Odds at luck x1 (new) |
|---|---|---|
| Treasure | Manticore | Prismstag 0.20%, Cerberus 1.00%, Unicorn 2.1%, Manticore 4.1%, Kitsune 4.9%, Hydra 88% |
| Magma | Thunderbird | Golem 0.20%, Wyvern 1.1%, Thunderbird 1.6%, Cerberus 2.2%, Unicorn 4.6%, Dragon 90% |
| Thunder | Shardback | Haloray 0.20%, Glasswing 0.85%, Shardback 1.9%, Prismstag 2.9%, Reaper 4.2%, Wyvern 90% |

### New stands (same rules as v0.5 stands: Biomass price, odds panel before buying, luck counts)

| Stand | Where | Level | Price | Odds at luck x1 |
|---|---|---|---|---|
| Frost Egg | Frozen Wild, Blizzard Peak | 95 | 630B | Ouroboros 0.05%, Sentinel 0.47%, Leviathan 5.0%, Moonbear 11%, Starwhale 84% |
| Abyss Egg | Abyss Wild, Coral Maze | 140 | 6.5T | Chronowyrm 0.07%, Ouroboros 0.93%, Quasar 2.8%, Sentinel 8.4%, Leviathan 88% |
| Trench Egg | Abyss Wild, Glow Trench | 215 | 35T | Worldroot 0.07%, Chronowyrm 0.87%, Ouroboros 12%, Quasar 31%, Sentinel 57% |

Stand models (in `2_Islands/fbx/`): `FrostWild_EggStand`, `Abyss_EggStand` and `Abyss_TrenchEggStand` (the Abyss stand in deep blue
and violet, same part names). Placement is in `2_Islands/4_Placement/`; egg spots are `<Stand>_Egg1..3`.

### Egg models and icons (`7_Eggs/`, sheet: `7_Eggs/Eggs_Sheet.png`)

| Egg | Model | Icon (512 px, transparent) | Shown |
|---|---|---|---|
| Frost Egg | `7_Eggs/fbx/Egg_Frost.fbx` | `7_Eggs/icons/Icon_Egg_Frost.png` | Blizzard Peak stand |
| Abyss Egg | `7_Eggs/fbx/Egg_Abyss.fbx` | `7_Eggs/icons/Icon_Egg_Abyss.png` | Coral Maze stand |
| Trench Egg | `7_Eggs/fbx/Egg_Trench.fbx` | `7_Eggs/icons/Icon_Egg_Trench.png` | Glow Trench stand |
| Helix Gift Egg | `7_Eggs/fbx/Egg_HelixGift.fbx` | `7_Eggs/icons/Icon_Egg_HelixGift.png` | last tutorial step, then the Inventory |
| Static Egg | `2_Islands/fbx/AbyssWild/Abyss_StaticEgg.fbx` | `7_Eggs/icons/Icon_Egg_Static.png` | boss drop, then the Inventory |

- Eggs are 1.8 wide and about 2.4 tall (2.9 with the lure or bow). Pivot at the bottom centre, front -Z. Put one on
  each `<Stand>_Egg1..3` spot of its stand and hide the placeholder sphere there.
- Use the icons on the Inventory egg card, the stand's odds panel and the hatch screen. If the game shows eggs in a
  ViewportFrame instead, use the models.
- Neon parts (`__Neon_<Colour>`) only glow softly: no pulsing faster than once a second (Reduced Motion: no pulse).

### Static Egg (boss drop, not sold)

Dropped by **The Abyss Sovereign** (30% per player with kill credit) and **Deep Leviathan** (15%). It hatches like a
stand egg and the hatch reveal shows the odds. Its info panel shows this table (luck counts):

| Luck | Glitch | Null | Worldroot |
|---|---|---|---|
| x1 | 1 in 3.3K | 1 in 497 | 100% (rest) |
| x10 | 1 in 330 | 1 in 50 | 98% |
| x25 | 1 in 132 | 1 in 20 | 94% |
| x100 | 1 in 33 | 1 in 5 | 77% |

### First 10 minutes

- **Beginner's Luck x10** (v0.5: x5), fading to x1 over the first 10 minutes. `Eggs.BeginnersLuck`.
- **Helix Gift Egg:** once per account, at the end of the tutorial (minute 5-7). Always an Epic: Wolf, Jellyfish or
  Panther, 1/3 each. The reveal shows the species' real 1 in X. Save `profile.helixGiftClaimed = true`.

---

## 5. Change 2: Frozen Wild and Abyss Wild

Full art guide: **`2_Islands/ISLANDS.md`** (kits, lighting presets, fog, particles, sea floor, placement, maps).
All monster and boss stats are in `Config.Islands`. Here are the rules behind them.

### Layout (mirrors the Feral Wilds)

Each island: 5 areas in a row, each behind an area door. 3 monsters per area, a boss in areas 1, 3 and 5
(area 5's boss is the island's final boss), a whole-server boss in its own arena, a safe spawn, a return portal.

| Frozen Wild | Lv | Monsters (body) | Boss |
|---|---|---|---|
| Frost Shore | 55 | Frost Slime (Blob) 52, Snow Crab (Crab) 55, Ice Gecko (Gecko) 58 | Snowball Goo (Giant Blob) 60 |
| Pine Drifts | 65 | Tundra Wolf (Wolf) 63, Frost Owl (Owl) 66, Rime Spider (Spider) 69 | - |
| Ice Caverns | 75 | Ice Bat (Bat) 73, Glacier Mole (Mole) 76, Crystal Scorpion (Scorpion) 79 | The Frostbite Hydra (Giant Hydra) 85 |
| Aurora Fields | 85 | Aurora Moth (Moonmoth) 83, Frost Kitsune (Kitsune) 86, Ice Mantis (Mantis) 89 | - |
| Blizzard Peak | 95 | Blizzard Yeti (Yeti) 93, Rime Griffin (Griffin) 96, Hailstorm Phoenix (Phoenix) 99 | **The Blizzard Wyrm** (Giant Wyvern) 105, final |
| Frozen Crater | - | whole server: **Frost Colossus** (Giant Mammoth) 80 | |

| Abyss Wild | Lv | Monsters (body) | Boss |
|---|---|---|---|
| Kelp Forest | 110 | Kelp Slug (Slug) 108, Reef Piranha (Piranha) 112, Bubble Frog (Frog) 116 | Old Clamjaw (Giant Crab) 120 |
| Coral Maze | 140 | Coral Jellyfish (Jellyfish) 138, Urchin Porcupine (Porcupine) 143, Reef Shark (Shark) 148 | - |
| Sunken Wrecks | 175 | Wreck Rat (Rat) 172, Barnacle Basilisk (Basilisk) 178, Drowned Raptor (Raptor) 184 | The Gloom Angler (Giant Piranha) 185 |
| Glow Trench | 215 | Lantern Worm (Worm) 212, Sea Cobra (Cobra) 218, Glowray (Haloray) 224 | - |
| Abyss Rift | 255 | Abyss Kraken (Kraken) 252, Deep Sentinel (Sentinel) 260, Void Starwhale (Starwhale) 268 | **The Abyss Sovereign** (Giant Kraken) 290, final |
| The Maw | - | whole server: **Deep Leviathan** (Giant Leviathan) 200 | |

Monsters reuse the player bodies (as in the Feral Wilds) with the island's colour set and gear from
`2_Islands/fbx/BossGear` and the island kits. "Giant X" = the body at boss scale, as Feral Wilds bosses are.

### Stats (formulas, so you can add areas later)

`L` = monster level, `f` = island factor.

| Stat | Formula |
|---|---|
| HP | `50 x 1.148^min(L,90) x 1.016^max(0,L-90) x f.hp` |
| Damage | `4 x L^1.15 x f.damage` |
| XP per calm | `4 x 1.55^step(L) x 10 x f.rewards` |
| Biomass per calm | `2.5 x 4.6^min(11,step) x 2^max(0,step-11) x 10 x f.rewards` |
| Boss | HP x30 (whole-server boss x60); XP and Biomass as in `Config.Islands` |

| Island factor | HP | Damage | Rewards |
|---|---|---|---|
| Feral Wilds | 1 | 1 | 1 |
| Frozen Wild | 1.25 | 1.25 | 1.3 |
| Abyss Wild | 1.5 | 1.5 | 1.6 |

The spec's flat x3 / x9 multipliers assumed the islands sat right after Feral Wilds at the same level. Here HP
already grows with level, so the island factor is small. **Check in Studio:** a player at an area's level with a
typical team should calm its boss in about the time The Storm Tyrant takes at level 65. Tune `Factors.hp` per island.

### Drops

Area drops (luck potions, Clover Leaves, Essences) and boss drops (adds Catalyst, Rainbow Serum, totems, the Static
Egg) are in `Config.Islands[...].Areas[i].Drops` and `Boss.Drops`. Catalyst and Rainbow Serum matter more now
(they feed the Upgrader), so the new bosses drop them.

### Portals (spec Change 2, with these details)

| Portal | Where | Opens after | Flag |
|---|---|---|---|
| Feral Wilds to Frozen Wild | end of Storm rocks | The Storm Tyrant | `bossKills.FeralWild_Final` |
| Frozen Wild to Abyss Wild | end of Blizzard Peak | The Blizzard Wyrm | `bossKills.Frozen_Final` |
| return portals | next to each island's spawn | always | goes to the island before, or to the lab |

- **Kill credit:** the player's mutants did at least **5% of the boss's max HP**, and the player was in the arena when
  the boss was calmed. Every player with credit gets the flag, not only the last hit. `Abyss_Final` is saved too
  (for a future island and for stats).
- Prompt text: locked `Calm The Storm Tyrant to unlock`, open `Enter Frozen Wild`. Locked portal models use the
  `__Locked` parts, open ones the `__Open` parts (`2_Islands/fbx/Portals`, render: `ISLANDS.md`).
- Server checks the flag, then `PivotTo` the island spawn. The region check (section 6) also covers the islands:
  a player inside Frozen Wild without `FeralWild_Final` goes back to the portal (same for Abyss Wild).
- Mockups: `4_UI/06_Portal_Locked.png`, `4_UI/07_Portal_Open.png`.

---

## 6. Change 3 and Change 4: Splicer out, doors lock again

### Removing the Splicer (Change 3)

1. Remove Splicer models and prompts from every lab template and every spawned lab at server start.
2. **In-progress splices** (the migration): if the saved record already holds the rolled result, give that child now
   (what the timer would have given). If it does not, give both parents back. Never both, never neither.
3. Catalyst, Rainbow Serum and Essences stay in the Inventory (Items tab). They now go into the Upgrader.
4. **Evolving:** if evolving happened at the Splicer (D6), move it into the Upgrader window as a second tab,
   `Evolve`. It keeps today's cost, uses no cooldown and gives no stars.
5. Quests, achievements, tips and the tutorial that say "splice" now say "upgrade" or "hatch". The v0.5 HUD
   `Splice!` button becomes `Upgrader` (it shows the way to Glowshroom Grove, or `Reach level 50`).
6. Remove `profile.splicer` only after the migration succeeded (spec section 12).

### Doors lock again at rebirth (Change 4)

On rebirth, in the same save as the level reset: `doorsUnlocked = {}`, portal flags reset (`Rebirth.ResetPortals`),
teleport to the lab, **keep** the Upgrader timer. The client refreshes every door at once.
Mockups: `4_UI/08_Rebirth.png` (lists what locks again), `4_UI/09_Rebirth_Toast.png`.

**Region check:** 3 times a second (`Rebirth.RegionCheckHz`, spec: 2-4). Each door owns the zone box behind it.
A player inside a zone they have not opened goes back to that door's front. One loop for all players, no
per-door loops.

**Door barrier model:** `3_Upgrader_and_Props/fbx/Zone_GateBarrier.fbx`, set per player on the client (see `UPGRADER.md`).

**Door prices.** v0.5 priced late doors for a one-time buy, about 100x a rebirth's cost. Paid again after every
rebirth, that stalled the game. v0.6 prices each door at a few minutes of a typical player's income when they first
reach its level: `min(20, 1 + 0.42 x level)` minutes (from the simulator). Re-opening after a rebirth is quicker,
because income is higher by then. Crystal Field and Shore stay free. Full list: `Config.Doors.List` and
`1_Config/tables_v06.md`.

| Door | Level | v0.6 price | v0.5 price |
|---|---|---|---|
| Goo Marsh | 4 | 7.9K | 600 |
| Frozen Mine | 13 | 1.2M | 120K |
| Thunder Peak | 30 | 38M | 150M |
| Glowshroom Grove | 48 | 1.1B | 50B |
| Neon City | 75 | 110B | 40T |
| Black Hole | 95 | 750B | 2Qa |
| Frost Shore (Frozen Wild) | 55 | 4.9B | new |
| Blizzard Peak (Frozen Wild) | 95 | 750B | new |
| Kelp Forest (Abyss Wild) | 110 | 4.7T | new |
| Abyss Rift (Abyss Wild) | 255 | 1.5Qa | new |

### Rebirth table (v0.6)

Rebirths 1-13 cost the same as v0.5. After that the cost grows more smoothly, and from Rebirth 11 the max level rises by 17.

| Rebirth | Needs level | Cost | Max level after | Perk (changed perks in bold) |
|---|---|---|---|---|
| 1 | 30 | 25M | 40 | **Auto-Hatch at stands** (was: 2nd Splicer slot) |
| 2 | 40 | 220M | 50 | **+2 garden slots** (Auto-Hatch moved to Rebirth 1) |
| 3 | 50 | 1.8B | 60 | 4th pet slot |
| 4 | 60 | 14B | 70 | Potion Mixer recipe: Luck Totem; +2 garden slots |
| 5 | 70 | 88B | 80 | Helix Halo; **1 Essence of each element** (was: 3rd Splicer slot) |
| 6 | 80 | 530B | 90 | +2 garden slots |
| 7 | 90 | 2.9T | 100 | Stands hatch 3 at once |
| 8 | 100 | 12T | 110 | - |
| 9 | 110 | 41T | 120 | - |
| 10 | 120 | 100T | 130 | Gold name tag; 5th pet slot |
| 11 | 130 | 220T | 147 | - |
| 12 | 147 | 450T | 164 | **Upgrader shows the next 3 stars in the preview** |
| 13 | 164 | 800T | 181 | - |
| 14 | 181 | 1.2Qa | 198 | - |
| 15 | 198 | 1.8Qa | 215 | Rainbow name tag; +2 garden slots |
| 16 | 215 | 3.1Qa | 232 | - |
| 17 | 232 | 6.1Qa | 249 | - |
| 18 | 249 | 12Qa | 266 | **6th pet slot** |
| 19 | 266 | 25Qa | 283 | - |
| 20 | 283 | 49Qa | 300 | Max rebirth: title "Mad Scientist" and the Helix Crown hat |

v0.5's "Opens (Lv ...)" notes still hold for rebirths 1-7: they say which zones and stands the new max level reaches.

---

## 7. Change 5: no odds on egg cards in the Inventory

Egg cards in the Inventory's Eggs tab show only the rarity: `Epic`, not `Epic · 1 in 1.6K`. The incubator card shows
`Starwhale — Celestial`. Everything else on the card stays. Mockup: `4_UI/05_Eggs_Tab_Before_After.png`.

**Odds stay in these places** (Roblox paid random items rules; Biomass and Shards can be bought with Robux):

- the hatch reveal (`1 in X` climbing),
- every stand's odds panel, shown **before** the player buys an egg (v0.5 `08_Stand_Odds`),
- the Store, for anything random,
- the Static Egg's info panel,
- the Upgrader, when a Catalyst is in the slot (section 9).

If `PolicyService:GetPolicyInfoForPlayerAsync(player).ArePaidRandomItemsRestricted` is true, hide every Robux path to
a random result for that player: Robux packs of Biomass or Shards used on stands, and the Upgrader skip.

---

## 8. Change 6: performance

Measure first, as the spec says (`PERF_REPORT.md`). Then use these.

### LOD meshes (in this pack)

`5_Performance_LOD/` has two low-detail versions of all 64 bodies, made from the v0.4 kits. Each is **one MeshPart**
using one shared 512 px texture (`MutantPalette.png`). **`PERF_LOD.md`** has the import steps, a command-bar setup loop
and the swap rules. `LOD_Data.lua` (a ModuleScript) gives each body's LOD sizes, pivot offsets and triangle counts.

| Distance from the camera | Show | Animate |
|---|---|---|
| under 120 studs | full kit (traits, aura ring, mutation parts, stars, name) | yes, nearest 60 only; past the cap show LOD1 |
| 120-300 studs | **LOD1**: one mesh, about 42% of the triangles | no |
| optional 220-300, Performance mode, or more than ~150 LOD1 on screen | **LOD2**: about 175 triangles | no |
| over 300 studs, or another garden out of view | hidden | no |

- **Hysteresis:** switch at 115/125 and 295/305 studs, so mutants on a border don't flicker.
- **Auras on LODs:** a textured mesh can't be tinted. Auras are already palette swaps, so set the LOD's `TextureID` to
  the matching `aura_palettes/MutantPalette_<Aura>.png`. For Rainbow, use one frame (e.g. Rainbow3) or cycle it at
  most twice a second. Aura rings, particles, Highlights, traits, mutation parts, stars and names stay on the full model.
- **Re-upload the aura palettes.** The repo's old `textures/Palette_<Aura>.png` files are out of date (their bottom
  rows differ). Upload `MutantPalette.png` and the 12 `aura_palettes/` files fresh, and use those ids.
- **Weak LOD2s:** Phoenix, Angel and Wyvern (thin wings) and Glasswing (the glass goes dark) have the weakest LOD2
  outlines. If they look poor in game, use LOD1 for those four at every distance.
- **Check once in Studio:** place `Kit_Wolf` and `LOD1_Wolf` with the same `PivotTo(cf)`. They must overlap. If the
  LOD faces backwards, negate the Z of every pivot offset in `LOD_Data.lua`.
- **Savings for one client** (8 players × 30 mutants): parts 4,815 → 662 (−86%), triangles 2.85M → 655k (−77%),
  animated rigs 240 → 30.

Garden mutants are client-side visuals with `AnimationController`; the server keeps only data (spec Change 6). Run
the LOD checks from the one garden scheduler below, not one loop per mutant.

### Numbers (`Config.Performance`)

| Setting | Value |
|---|---|
| Garden mutant update | one scheduler, 8 Hz, 40 mutants per batch |
| Replication | 10 Hz, one batched RemoteEvent per tick |
| Client to server remotes | token bucket: 20 per second, burst 40 |
| Event entities per server | 60 at most |
| Particle rate cap per emitter | Low 10, Medium 40, High 120 |
| Emitters off beyond | 200 studs |
| Targets | server 55 Hz; client 60 FPS in the garden, 45 in events, 30 on low-end with Performance mode; under 50 KB/s |

### Performance mode (Settings toggle, saved per player)

60 to 20 animated mutants; full models within 60 studs (not 120), LOD1 to 150; other players' gardens hidden beyond
120 studs; effects Low; cooldown rings hidden beyond 60 studs; event effects one per area, not per player.
First launch: on if the player's saved Roblox graphics level is 1-3. Mockup: `4_UI/12_Settings_Performance.png`.

---

## 9. Change 7 and Change 8: cooldown and the Upgrader

### Post-break cooldown (Change 7)

1.5 s for **every mutant that was hitting** the broken object. Other mutants keep going. Auto stays on.
Server timing (`os.clock()` per mutant). Optional ring above the mutant, client-only. Mockup: `4_UI/11_Cooldown_Ring.png`.
The simulator counts the effect as income x0.78 from smashing; the economy above already includes it.

### The Upgrader (Change 8)

Model and effects: **`3_Upgrader_and_Props/UPGRADER.md`** (`Sim_Upgrader` with `Star01`-`Star10`, ingredient sockets,
screen, prompt anchor; `Sim_UpgradeStar`, `Sim_UpgraderBeam`). One machine near Glowshroom Grove's spawn; add a
second copy (30+ studs away) if live servers crowd it. Each player gets their own window and sees their own stars
and socket lights on the machine, so many players can use one machine.

| Setting | Value |
|---|---|
| Needs | level 50 (checked on every request) |
| Stars | 0-10 per mutant (`mutant.upgradeLevel`) |
| Bonus | +10% income and damage per star, added together (10 stars = x2.0), then multiplied with aura, size, etc. |
| Result | always works: +1 star, no failure, the mutant is never lost |
| Cooldown | 1 upgrade per hour per player (`upgrader.readyAt`), kept through rejoin and rebirth |
| Skip | Developer Product `UpgraderCooldownSkip`, **19 R$**: `Skip wait · 19` while on cooldown |
| Fee | 0 (owner knob `UpgradeFeeShards`) |

**Items (0-3, at most 1 of each, used only after the server saved the upgrade):**

| Item | Effect in the Upgrader | Old Splicer effect |
|---|---|---|
| **Catalyst** | adds 1 random trait if the mutant has a free trait slot (max 4 traits). The odds show before UPGRADE. With no free slot: +10% extra on this upgrade instead | a new trait in the next splice, for sure |
| **Rainbow Serum** | aura up one tier: Normal, Gold, Diamond, Rainbow, Shadow, Nebula. At Nebula: +5% extra on this upgrade instead | aura up one tier |
| **Essence** | +1 extra star (this upgrade gives 2). A Water, Fire, Acid or Lightning Essence also sets the element if the mutant has none. Greyed out at 9 stars, so it is never wasted | chose an element; needed to evolve |

Because Catalyst and Rainbow Serum can add a little extra, save the bonus too: `mutant.upgradeBonus` (e.g. 0.55).
The stat multiplier is `1 + mutant.upgradeBonus`. Stars show `upgradeLevel`.

**Catalyst odds.** Use the game's own trait draw (the same weights as a hatch), minus traits the mutant already has.
Show the chance per trait rarity (or per trait) before UPGRADE. The % on the mockup are examples. Switch to
`Ingredients.Catalyst.Mode = "DoubleBonus"` for the spec's no-random version (+20% on this upgrade).

**Receipts:** exactly as the spec (one central `ProcessReceipt`, `processedPurchases`, `skipCredits`, save before
`PurchaseGranted`).

Screens: `01_Upgrader.png` (pick, items, preview, odds), `02_Upgrader_Cooldown.png` (`Ready in 42:17`, skip),
`03_Upgrade_Result.png`, `04_Inventory_Mutant_Stars.png` (stars on cards; `Upgrader` replaces `Splice`).
Stars over garden mutants: `4_UI/icons/Badge_Star_01.png` ... `Badge_Star_10.png` on a small BillboardGui (hide with LOD1).
Dev Product icon: `4_UI/icons/DevProduct_UpgraderCooldownSkip.png` (512 x 512).

**Result animation:** the machine's stars light one by one, a beam rises, the mutant bounces. Reduced Motion: stars
appear at once, no beam, no bounce. No full-screen flash.

---

## 10. Save data (adds to spec section 12)

```lua
profile.helixGiftClaimed = profile.helixGiftClaimed or false   -- Helix Gift Egg given
profile.bossKills        = { FeralWild_Final = false, Frozen_Final = false, Abyss_Final = false }
profile.upgrader         = { readyAt = 0, skipCredits = 0 }
profile.settings.performanceMode = nil   -- nil = decide on first launch, then true/false
mutant.upgradeLevel      = mutant.upgradeLevel or 0   -- stars
mutant.upgradeBonus      = mutant.upgradeBonus or 0   -- total bonus, e.g. 0.55
```

---

## 11. Does the economy still work? (simulator)

`6_Simulator/simulate_v06.py` plays 1,600 hours with the v0.6 rules: no Splicer, 1 upgrade per hour, doors lock
again and are re-bought, portals by boss, new stands, Static Egg, Beginner's Luck x10, Helix Gift Egg, 1.5 s
cooldown. 5 players per profile (typical, payer, casual). Charts: `6_Simulator/results/*.png`.

| Milestone (median) | typical | payer | casual |
|---|---|---|---|
| Legendary | 1.1 h | 45 min | 1.1 h |
| Mythic | 3.3 h | 3.1 h | 7.9 h |
| Chromatic | 9.0 h | 5.1 h | 8.1 h |
| Divine | 17.1 h | 16.5 h | 31.3 h |
| Celestial | 25.5 h | 18.4 h | 42.0 h |
| Cosmic | 63.1 h | 60.6 h | 104 h |
| Eternal | 81.6 h | 94.2 h | 163 h |
| ?@$73.gndkx! | 666 h | 758 h | 1064 h (4 of 5) |
| Rebirth 1 / 5 / 10 | 5.8 / 41 / 131 h | 5.5 / 38 / 128 h | 9.3 / 66 / 218 h |
| Rebirth 15 / 20 | 430 / 1174 h | 427 / 1171 h | 727 h / not in 1,600 h |
| Upgrader (level 50) | 19.9 h | 19.3 h | 32.8 h |
| Frozen Wild portal | 27.9 h | 27.1 h | 46.6 h |
| Abyss Wild portal | 83.7 h | 80.9 h | 140 h |
| Level 300 | 1404 h | 1401 h | not in 1,600 h |

What this shows:

- The first hour still climbs fast without splicing (Epic by minute 6, from the Helix Gift Egg).
- Every tier is reached. The two top tiers come from the new islands, as planned.
- Each rebirth takes longer than the one before. Once the needed level is reached, the Biomass for the rebirth
  takes at most about 40 minutes more (Rebirths 1-5); from Rebirth 6 the wait is only for **level**. Re-buying
  doors never blocks a rebirth.
- Payers are only a little faster late on (the upgrade skip and potions help, but level gates everyone).

---

## 12. Order of work and QA additions

Use the spec's phases (section 11). Add to each:

- **Phase 1:** egg cards (section 7); doors lock again plus the region check (section 6); the 1.5 s cooldown.
- **Phase 2:** measure, then the LOD meshes and Performance mode (section 8).
- **Phase 3:** `Config` modules, level 300, XP table, new rebirth rows and perks.
- **Phase 4:** the islands, bosses, drops, portals, new stands, Static Egg.
- **Phase 5:** Splicer out (with the migration), Upgrader, Dev Product, the 3 changed stands, Beginner's Luck x10,
  Helix Gift Egg.

QA, besides the spec's checklist:

- [ ] Every former splice-only species can be got (section 4 table).
- [ ] The Treasure, Magma and Thunder stands show their new odds before buying.
- [ ] Static Egg drops only for players with kill credit; its odds panel matches section 4.
- [ ] Catalyst odds show before UPGRADE; Essence is greyed at 9 stars; nothing is used if the upgrade fails to save.
- [ ] After Rebirth 11, the max level is 147 (not 140).
- [ ] No text says "killed", "Glitched" or "splice".
- [ ] Reduced Motion: upgrade result, portal open, cooldown ring.

---

## 13. Files for each change

| Change | Config | Art | Screens |
|---|---|---|---|
| 1 Level 300 | `Levels`, `Rebirth` | - | `10_XP_Bar_Max` |
| 2 Islands | `Islands`, `Bosses`, `Doors`, `Eggs.NewStands`, `Eggs.StaticEgg` | `2_Islands/`, `7_Eggs/` | `06_Portal_Locked`, `07_Portal_Open`; `icons/Island_*.png` |
| 3 Splicer out | `Features.LegacySplicer` | - | `04_Inventory_Mutant_Stars` |
| 4 Doors lock again | `Rebirth`, `Doors` | `Zone_GateBarrier` | `08_Rebirth`, `09_Rebirth_Toast` |
| 5 Egg odds | `Eggs.HideOddsInInventory` | - | `05_Eggs_Tab_Before_After` |
| 6 Performance | `Performance` | `5_Performance_LOD/` | `12_Settings_Performance` |
| 7 Cooldown | `Combat` | - | `11_Cooldown_Ring` |
| 8 Upgrader | `Upgrader`, `Products` | `3_Upgrader_and_Props/` | `01`-`04`; `icons/DevProduct_*`, `icons/Badge_Star_*` |
