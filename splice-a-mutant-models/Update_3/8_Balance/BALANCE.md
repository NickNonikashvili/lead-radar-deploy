# Update 3 balance (spec item 9)

Made by `8_Balance/balance_u3.py` from `tools/data_u3.py`. Re-run it after changing any number; `tools/write_config_u3.py` then rewrites the Luau modules.

## How damage works

Every damage number follows the level curve the game already uses for monster HP, `g(L) = 1.148^min(L,90) * 1.016^max(0,L-90)`:

| What | Formula |
|---|---|
| Monster HP (v0.6, unchanged) | `50 * g(L) * islandHp` (Feral 1, Frozen 1.25, Abyss 1.5) |
| Level-fit pet team | `5 * g(L)` DPS: calms a level-L Feral monster alone in 10 s (v0.6) |
| Sword hit | `Power * (1 + 0.08 * (weaponLevel - 1)) * SwordScale(playerLevel) * comboMult` |
| Pistol shot | `Power * (1 + 0.08 * (weaponLevel - 1)) * PistolScale(playerLevel)` |
| SwordScale(L) | `1.15 * 5 * g(L) / (ExpectedSwordPower(L) * 2.612)` |
| PistolScale(L) | `0.8 * 5 * g(L) / (ExpectedPistolPower(L) * 2.308)` |
| Essence ability | `coef * 5 * g(L) * (1 + 0.005 * mastery)` per target (coef per ability below) |
| Mutant attack | `mutant damage stat * attack-type mult` (stat: v0.5 `10 * X^0.36`) |

`ExpectedSwordPower(L)` is the Uncommon of the newest sword stand at level L, smooth in between (levels 1, 13, 30, 60, 95: 13, 38, 105, 270, 680). Pistols: levels 5, 55, 110: 50, 138, 375. Sword hits per second with the combo: 2.612 (x Power); pistol: 2.308 shots per second with reloads.

So an **on-level weapon** (the Uncommon of the newest stand) always deals 1.15x (sword) or 0.8x (pistol) the damage of level-fit pets, a Legendary about 2.3x that, and a weapon from the stand before slowly falls to about 0.4x: that is the reason to visit the next stand. The weapon's **Power** (the owner's numbers: 10 ... 1400) is what the stand and the card show; the Stats row also shows the real hit at the player's level.

## Weapon hits by level

Hit = one combo hit (x1) of the weapon at Lv 1. Monster HP = a level-L Feral monster.

| Level | Monster HP | Pets DPS | SwordScale | Rusty Blade (10) | Uncommon of newest stand | Omega Mutant Blade (1400) | PistolScale | Uncommon pistol of newest stand |
|---|---|---|---|---|---|---|---|---|
| 1 | 57.4 | 5.74 | 0.194 | 1.94 | Bone Knife 2.53 | 272 | 0.0398 | Spore Shooter 1.99 |
| 5 | 99.7 | 9.97 | 0.236 | 2.36 | Bone Knife 3.07 | 331 | 0.0691 | Spore Shooter 3.46 |
| 10 | 199 | 19.9 | 0.301 | 3.01 | Bone Knife 3.92 | 422 | 0.125 | Spore Shooter 6.23 |
| 13 | 301 | 30.1 | 0.348 | 3.48 | Spore Blade 13.2 | 488 | 0.177 | Spore Shooter 8.86 |
| 20 | 790 | 79 | 0.603 | 6.03 | Spore Blade 22.9 | 844 | 0.404 | Spore Shooter 20.2 |
| 30 | 3.14K | 314 | 1.32 | 13.2 | Obsidian Edge 138 | 1.84K | 1.31 | Spore Shooter 65.6 |
| 45 | 24.9K | 2.49K | 6.51 | 65.1 | Obsidian Edge 684 | 9.12K | 7.67 | Spore Shooter 383 |
| 60 | 197K | 19.7K | 32.2 | 322 | Void Cutter 8.69K | 45.1K | 45.3 | Icicle Launcher 6.25K |
| 75 | 1.57M | 157K | 172 | 1.72K | Void Cutter 46.4K | 241K | 273 | Icicle Launcher 37.7K |
| 95 | 13.4M | 1.34M | 870 | 8.7K | Nebula Saber 591K | 1.22M | 1.63e+03 | Icicle Launcher 225K |
| 110 | 17M | 1.7M | 1.1e+03 | 11K | Nebula Saber 750K | 1.55M | 1.58e+03 | Coral Shooter 591K |
| 150 | 32.2M | 3.22M | 2.08e+03 | 20.8K | Nebula Saber 1.42M | 2.92M | 2.97e+03 | Coral Shooter 1.11M |
| 200 | 71.1M | 7.11M | 4.61e+03 | 46.1K | Nebula Saber 3.13M | 6.45M | 6.58e+03 | Coral Shooter 2.47M |
| 250 | 157M | 15.7M | 1.02e+04 | 102K | Nebula Saber 6.93M | 14.3M | 1.45e+04 | Coral Shooter 5.45M |
| 300 | 348M | 34.8M | 2.25e+04 | 225K | Nebula Saber 15.3M | 31.5M | 3.22e+04 | Coral Shooter 12.1M |

## Weapon stands

Odds at every stand: Common 60% / Uncommon 28% / Rare 9% / Epic 2.7% / Legendary 0.3%. Price per roll = 20 minutes of a typical player's income when they first reach the stand's level (Update 2 simulator), rounded. Duplicates: +1 weapon level (max 5, +8% each); a duplicate at Lv 5 gives DNA Shards (2 / 5 / 15 / 50 / 200 x the stand number).

| Stand | Where | Level | Price per roll | Common | Uncommon | Rare | Epic | Legendary | Common vs stand before |
|---|---|---|---|---|---|---|---|---|---|
| SwordStand1 | Crystal Field (island 1) | 1 | 3K (1st sword free) | Rusty Blade 10 | Bone Knife 13 | Slime Saber 17 | Toxic Katana 22 | Mutant Cleaver 30 |  |
| SwordStand2 | Frozen Mine (island 4) | 13 | 3.5M | Iron Sword 30 | Spore Blade 38 | Crystal Edge 48 | Venom Fang 62 | Gene Splitter 85 | x3.00 |
| SwordStand3 | Thunder Peak (island 7) | 30 | 71M | Magma Brand 85 | Obsidian Edge 105 | Frost Rapier 130 | Plasma Saber 165 | DNA Helix Blade 220 | x2.83 |
| SwordStand4 | Coral Kingdom (island 10) | 60 | 9.4B | Storm Blade 220 | Void Cutter 270 | Neon Katana 330 | Dragonbone 410 | Celestial Sword 550 | x2.59 |
| SwordStand5 | Black Hole (island 13) | 95 | 560B | Cosmic Edge 550 | Nebula Saber 680 | Star Splitter 840 | Black Hole Blade 1050 | Omega Mutant Blade 1400 | x2.50 |
| PistolStand1 | FeralWild, Shore | 5 | 100K | Slime Pistol 40 | Spore Shooter 50 | Acid Blaster 64 | Toxin Revolver 82 | Gene Gun 110 |  |
| PistolStand2 | FrozenWild, Frost Shore | 55 | 5B | Frost Pistol 110 | Icicle Launcher 138 | Blizzard Blaster 175 | Cryo Revolver 225 | Absolute Zero 300 | x2.75 |
| PistolStand3 | AbyssWild, Kelp Forest | 110 | 3.8T | Bubble Gun 300 | Coral Shooter 375 | Tide Blaster 470 | Abyss Revolver 600 | Leviathan Cannon 800 | x2.73 |

Spec: x2.6-2.8 between stands. The owner's Commons go x3.00, x2.83, x2.59, x2.50 (swords) and x2.75, x2.73 (pistols); kept as given. Expected rolls for one Legendary: 333 (about 111 hours of income at 20 min a roll): Legendaries are a long goal, Rares (1 in 11) and Epics (1 in 37) are the normal upgrades.

## Essence abilities

`coef` = damage of one cast to one target, in seconds of an on-level sword's DPS. Chosen so that **R = (sword + essence DPS) / sword DPS** is exactly 1.2 / 1.3 / 1.4 / 1.5 / 1.6 when abilities 1 ... 5 unlock (mastery 0 / 15 / 30 / 45 / 60), casting each ability when it is ready and swinging the sword in between (spec: essence = 1.2-1.6x sword DPS). AoE abilities hit every target in the area for the same damage; single-target is what the table counts.

| Essence | Key | Ability | Cooldown | Cast | coef | Damage at L60, mastery 60 (on-level sword hit = 8.69K) |
|---|---|---|---|---|---|---|
| Fire | Z | Blaze Shot | 4 s | 0.45 s | 1.25 | 36.9K |
| Fire | X | Flame Dash | 8 s | 0.5 s | 1.03 | 30.6K |
| Fire | C | Fire Pillar | 12 s | 0.7 s | 1.31 | 38.6K |
| Fire | V | Blaze Barrage | 16 s | 2.5 s | 2.81 | 82.9K |
| Fire | F | Inferno Meteor | 25 s | 1.2 s | 1.80 | 53.1K |
| Lightning | Z | Spark Bolt | 4 s | 0.35 s | 1.15 | 33.9K |
| Lightning | X | Thunder Step | 7 s | 0.3 s | 0.79 | 23.3K |
| Lightning | C | Chain Lightning | 11 s | 0.55 s | 1.15 | 33.9K |
| Lightning | V | Storm Strike | 16 s | 0.9 s | 1.55 | 45.7K |
| Lightning | F | Storm Form | 25 s | 0.8 s | 1.67 | 49.3K |
| Water | Z | Water Whip | 4 s | 0.5 s | 1.30 | 38.4K |
| Water | X | Tidal Push | 8 s | 0.55 s | 1.07 | 31.7K |
| Water | C | Ice Spikes | 12 s | 0.6 s | 1.21 | 35.6K |
| Water | V | Water Orbs | 16 s | 0.9 s | 1.49 | 44.1K |
| Water | F | Tsunami | 25 s | 1.2 s | 1.90 | 56.2K |
| Acid | Z | Acid Spit | 4 s | 0.45 s | 1.25 | 36.9K |
| Acid | X | Corrosion Cloud | 9 s | 0.5 s | 1.11 | 32.7K |
| Acid | C | Toxic Geyser | 12 s | 0.6 s | 1.22 | 36.1K |
| Acid | V | Melt Beam | 16 s | 3.0 s | 3.23 | 95.3K |
| Acid | F | Acid Apocalypse | 25 s | 1.0 s | 1.63 | 48K |

| Mastery | 0 | 15 | 30 | 45 | 60 | 80 | 100 |
|---|---|---|---|---|---|---|---|
| R (all four essences, within 0.03) | 1.20 | 1.30 | 1.40 | 1.50 | 1.60 | 1.68 | 1.76 |

## Mastery pace

Points per hit = `100 * damage / target max HP` (x1 if the target is less than 10 levels below you, x0.5 below 25, x0.1 below that) plus 10 when an ability lands the calming hit. Points for the next mastery level: `287 * (1 + mastery / 25)`, rounded.

Hours of non-stop fighting at your level (typical: on-level sword; weak: a sword at 0.5x):

| Mastery | 15 | 30 | 45 | 60 | 80 | 100 |
|---|---|---|---|---|---|---|
| Typical | 0.6 h | 1.3 h | 1.9 h | 2.5 h | 3.3 h | 4.3 h |
| Weak sword | 0.6 h | 1.2 h | 1.8 h | 2.3 h | 3.1 h | 4.0 h |

## Time to calm a normal monster (spec: 3-6 s at the recommended level)

Player level = the area's level. Kits: **pets** only; **+ sword** (Uncommon Lv1 of the newest stand); **+ sword + essence** (same, essence at mastery 30); **weak** (a Common from the stand before, mastery 0); **Legendary** (Legendary Lv3 of the newest stand, mastery 60). Pistols: the same idea; see the pistol column (pistol + essence instead of the sword).

| Island | Area | Level | pets | + sword | + sword + essence | weak | Legendary | pistol + essence | check |
|---|---|---|---|---|---|---|---|---|---|
| FeralWild | Shore | 5 | 10.0 s | 5.5 s | 4.3 s | 5.2 s | 2.9 s | 4.3 s | PASS |
| FeralWild | Jungle | 12 | 10.0 s | 7.0 s | 4.9 s | 6.0 s | 3.5 s | 4.4 s | PASS |
| FeralWild | Lava rocks | 20 | 10.0 s | 5.7 s | 4.3 s | 6.5 s | 3.0 s | 4.6 s | PASS |
| FeralWild | Mushroom bog | 32 | 10.0 s | 4.8 s | 3.9 s | 6.1 s | 2.7 s | 4.8 s | PASS |
| FeralWild | Storm rocks | 45 | 10.0 s | 5.8 s | 4.4 s | 6.5 s | 3.2 s | 5.0 s | PASS |
| FrozenWild | Frost Shore | 55 | 12.5 s | 8.2 s | 5.9 s | 8.4 s | 4.3 s | 5.3 s | PASS |
| FrozenWild | Pine Drifts | 65 | 12.5 s | 6.2 s | 5.0 s | 7.6 s | 3.5 s | 5.6 s | PASS |
| FrozenWild | Ice Caverns | 75 | 12.5 s | 7.0 s | 5.4 s | 7.9 s | 3.9 s | 5.8 s | PASS |
| FrozenWild | Aurora Fields | 85 | 12.5 s | 7.8 s | 5.7 s | 8.2 s | 4.2 s | 6.0 s | PASS |
| FrozenWild | Blizzard Peak | 95 | 12.5 s | 5.8 s | 4.8 s | 7.4 s | 3.3 s | 6.2 s | PASS |
| AbyssWild | Kelp Forest | 110 | 15.0 s | 7.0 s | 5.7 s | 8.9 s | 4.0 s | 6.4 s | PASS |
| AbyssWild | Coral Maze | 140 | 15.0 s | 7.0 s | 5.7 s | 8.9 s | 4.0 s | 6.4 s | PASS |
| AbyssWild | Sunken Wrecks | 175 | 15.0 s | 7.0 s | 5.7 s | 8.9 s | 4.0 s | 6.4 s | PASS |
| AbyssWild | Glow Trench | 215 | 15.0 s | 7.0 s | 5.7 s | 8.9 s | 4.0 s | 6.4 s | PASS |
| AbyssWild | Abyss Rift | 255 | 15.0 s | 7.0 s | 5.7 s | 8.9 s | 4.0 s | 6.4 s | PASS |

## Bosses (spec: 60-120 s solo, 30-60 s with 3 players)

Boss HP = `HpX * 50 * g(L) * islandHp`. Update 3 lowers HpX from 30 to 20 / 16 / 14 (Feral / Frozen / Abyss) and whole-server bosses from 60 to 45 / 36 / 30, because the new weapons and essences add damage and fights now have telegraphs to dodge (players hit about 85% of the time). Players at the boss's level with the + sword + essence kit (mastery 30).

| Boss | Island | Level | HP | solo | 3 players | 6 players | check |
|---|---|---|---|---|---|---|---|
| Big Goo | FeralWild | 10 | 3.98K | 111 s | 37 s | 18 s | PASS |
| Feral Colossus (whole server) | FeralWild | 30 | 141K | 203 s | 68 s | 34 s | PASS |
| The Abomination | FeralWild | 40 | 250K | 99 s | 33 s | 17 s | PASS |
| The Storm Tyrant | FeralWild | 65 | 7.87M | 94 s | 31 s | 16 s | PASS |
| Snowball Goo | FrozenWild | 60 | 3.95M | 90 s | 30 s | 15 s | PASS |
| Frost Colossus (whole server) | FrozenWild | 80 | 140M | 235 s | 78 s | 39 s | PASS |
| The Frostbite Hydra | FrozenWild | 85 | 124M | 108 s | 36 s | 18 s | PASS |
| The Blizzard Wyrm | FrozenWild | 105 | 315M | 90 s | 30 s | 15 s | PASS |
| Old Clamjaw | AbyssWild | 120 | 420M | 95 s | 32 s | 16 s | PASS |
| The Gloom Angler | AbyssWild | 185 | 1.18B | 95 s | 32 s | 16 s | PASS |
| Deep Leviathan (whole server) | AbyssWild | 200 | 3.2B | 203 s | 68 s | 34 s | PASS |
| The Abyss Sovereign | AbyssWild | 290 | 6.23B | 95 s | 32 s | 16 s | PASS |

Whole-server bosses are checked at 6 players (30-75 s).

## Wilds pace (keeps the Update 2 economy)

Update 2 assumed 6 calms a minute. With the typical Update 3 kit a calm takes 3.8 s + 3 s to reach the next one: 8.8 calms a minute. So Biomass, XP and drop chances per calm are multiplied by **0.7** (`Config.Update3.Balance.WildRewardPerCalmMult`): per minute the Wilds pay about what they paid in Update 2, and fights feel faster.

## Monster Arena waves

Enemy level = the party's level. Wave n: `4 + floor(1.2 n)` enemies (max 24, 14 alive at once), HP x1.07 per wave, damage x1.05 per wave; mini-boss every 5th wave (12x HP); co-op HP x players^0.8. Time = all enemies of the wave calmed by one player with the + sword + essence kit (mastery 30), average role HP 1.1x.

| Wave | Enemies | HP each (x level-fit) | Solo clear | 3-player clear |
|---|---|---|---|---|
| 1 | 5 | 1.10 | 21 s | 17 s |
| 2 | 6 | 1.18 | 27 s | 22 s |
| 3 | 7 | 1.26 | 34 s | 27 s |
| 5 (mini-boss) | 10 | 1.44 | 126 s | 101 s |
| 8 | 13 | 1.77 | 88 s | 71 s |
| 10 (mini-boss) | 16 | 2.02 | 223 s | 179 s |
| 15 (mini-boss) | 22 | 2.84 | 379 s | 304 s |
| 20 (mini-boss) | 24 | 3.98 | 561 s | 451 s |
| 25 (mini-boss) | 24 | 5.58 | 787 s | 632 s |
| 30 (mini-boss) | 24 | 7.83 | 1104 s | 887 s |
| 40 (mini-boss) | 24 | 15.39 | 2173 s | 1744 s |

Waves 1-10 are quick (under 1.5 min each solo); from about wave 20 the enemies' damage (x1.05 per wave: wave 20 hits 2.5x as hard as wave 1) and the mini-bosses decide how far a run goes, so the leaderboard rewards dodging and good Break Shop picks, not only gear.

## Mutant attack types (spec item 4)

Damage per hit = mutant damage stat x mult. Single-target DPS relative to the stat (1.00 = one hit a second). AoE and ranged types are lower on one target and better on groups or at range.

| Attack type | Cycle (anim mult / seconds) | Single-target DPS | Notes |
|---|---|---|---|
| Default | Attack1 1.0 / 1.0 s, Attack1 1.0 / 1.0 s, Attack2 1.0 / 1.0 s | 1.00 | Headbutt, then a body slam. |
| ClawBite | Attack1 0.7 / 0.8 s, Attack1 0.7 / 0.8 s, Attack2 1.4 / 1.2 s | 1.00 | Two claw swipes, then a bite lunge. |
| Sword | Attack1 0.7 / 0.7 s, Attack2 0.7 / 0.7 s, Attack3 1.0 / 1.0 s | 1.00 | 3-hit blade combo, the last a wide arc. |
| Tongue | Attack1 1.0 / 1.1 s, Attack2 0.8 / 1.0 s | 0.86 | Tongue whip with long reach; pulls small enemies in. |
| Web | Attack1 0.5 / 1.0 s, Attack2 1.0 / 1.0 s, Attack2 1.0 / 1.0 s, Attack2 1.0 / 1.0 s | 0.88 | Web shot (slows 30% for 2 s), then bites. |
| Strike | Attack1 0.7 / 0.8 s, Attack2 0.9 / 1.0 s | 1.11 | Fast strike plus poison. |
| Pincer | Attack1 0.6 / 0.6 s, Attack1 0.6 / 0.6 s, Attack2 1.0 / 1.0 s | 1.00 | Fast pincer snaps, then a crush. |
| Dive | Attack1 2.0 / 2.0 s | 1.00 | Dives from the air. |
| Ram | Attack1 1.6 / 1.6 s, Attack2 0.9 / 0.9 s | 1.00 | Backs off, charges, then bites. |
| Electric | Attack1 0.7 / 1.2 s | 0.58 | Electric sting around itself (AoE). |
| Slam | Attack1 1.4 / 2.0 s | 0.70 | Ground slam with a shockwave (AoE). |
| Spikes | Attack1 1.35 / 1.6 s | 0.84 | Fires a volley of 5 spikes (mult is for all 5 hitting one target). |

## Checks against the spec

| Target (spec item 9) | Result | |
|---|---|---|
| Normal monster 3-6 s at the recommended level | 15 of 15 areas in range with the typical kit | PASS |
| Boss 60-120 s solo, 30-60 s with 3 | solo 90-111 s, 3 players 30-37 s | PASS |
| Weapons x2.6-2.8 between stands | owner's numbers kept: x2.5-3.0 | PASS |
| Enemy HP x2.5 per island | the game's level curve is kept (x1.148 per level); weapon hits scale with player level so on-level weapons keep pace (see How damage works) | by design |
| Essence 1.2-1.6x sword DPS | 1.20 at mastery 0 ... 1.60 at mastery 60 | PASS |
| Mastery 60 in 2-3 h of active fighting | 2.5 h typical, 2.3 h with a weak sword | PASS |
| Cooldowns 4-25 s | 4-25 s | PASS |

![Time to calm by level](ttk_by_level.png)

![Mastery by hours](mastery_hours.png)
