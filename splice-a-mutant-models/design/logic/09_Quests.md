# 09 — Quests

Blox Fruits-style quests: take one, finish it, take another. Code: `ServerScriptService/MutantServer/Quests`
and the QUESTS section of `Config` (`Config.Quests` plus a generator loop that adds one quest per
enemy and per boss). The panel is `Panels.Quests` in the client UI.

Quests do not involve zone slots (tank slots in code).

---

## 1. Rules

| Rule | Detail | Code |
|---|---|---|
| One active quest | The save holds one `quest = { id, progress }` or nothing. | `data.quest` |
| Accept | Needs the quest's minimum level, and for a break quest the zone that has its target must be unlocked. | `Quests.accept` |
| Replacing | Accepting another quest replaces the active one and its progress, without asking. | `Quests.accept` |
| Abandon | Clears the active quest. No cost, no cooldown. | `Quests.abandon` |
| Repeatable | Every quest can be done again and again. The count per quest is saved (`questsDone`) and shown as "done ×N". | `complete()` |
| Rewards | XP through `addXP` (× XP multiplier) and coins through `addCoins` (× coin multiplier), paid at once on the last step. At Lv 40 the XP part is 0. | `complete()` |
| Feedback | Toast "Quest: <title>" on accept; toast "Quest complete! +N XP · +N coins", a "QUEST COMPLETE" banner and a full sync on completion. | `Quests` |

> **Check:** `AcceptQuest` does not refuse when a quest is already active, and the panel shows "Accept" on every other unlocked quest. One mis-tap throws away the current progress.

## 2. What counts as progress

`Quests.progress(player, data, kind, target)` adds 1 when the kind matches and the target matches
(or the quest has no target):

| Kind | Counted when | Who counts |
|---|---|---|
| `kill` | an enemy or boss with that key dies | every player who gets the kill reward (at least 10% of its health, 2% for bosses, or the top damager) |
| `break` | a breakable with that key breaks | only players who dealt **at least 50%** of its health |
| `splice` | a splice is claimed | the player claiming |

A kill made before the quest was accepted does not count. Progress is saved with the rest of the save.

## 3. Where quests are offered

- Quest boards with a "Quests" prompt stand next to the travel pads on the Mutant Simulator and on
  the Feral Wilds. They open the Quests panel.
- The Quests panel is also in the side menu, and the quest tracker at the top of the screen opens it
  ("No quest — tap to pick one").
- The panel lists quests grouped by island (Splice Lab, Mutant Simulator, Feral Wilds). A quest is
  shown as "Locked" when the level is too low or its zone is closed, and gets a star ("recommended")
  when its minimum level is within 6 levels below the player's level.

## 4. How rewards are computed

The five hand-made quests have fixed rewards. The others are generated from enemy stats
(`Config.enemyStats`):

```
Defeat 8 <enemy>:  count = 8,  minLevel = max(1, enemyLevel − 3)
                   xp    = floor(enemy xp    × 8 × 1.5)
                   coins = floor(enemy coins × 8 × 1.5)

Defeat <boss>:     count = 1,  minLevel = max(1, bossLevel − 2)
                   xp    = floor(enemy xp at boss level    × boss xpMult)
                   coins = floor(enemy coins at boss level × boss coinMult)
```

So a kill quest pays 1.5× the XP and coins of the 8 kills on top of the kills themselves (2.5× in
total). A boss quest pays the same as one boss kill (2× in total).

## 5. Every quest (16)

Rewards are before multipliers. "One full run" adds what the required kills or breaks themselves
pay to the quest reward (breakable XP only counts below Lv 10). "Share of a level" compares one
full run's XP with the XP needed for the next level at the given level.

### Hand-made quests (`Config.Quests`)

| Id | Island | Title | Target | Count | Min Lv | Needs zone | Quest XP | Quest coins | One full run | Share of a level |
|---|---|---|---|---|---|---|---|---|---|---|
| `crystal` | Simulator | Break 25 Crystals | Crystal | 25 | 1 | — | 400 | 150 | 575 XP, 275 coins | 383% of Lv 1 |
| `bigcrystal` | Simulator | Break 5 Big Crystals | BigCrystal | 5 | 3 | — | 700 | 400 | 925 XP, 650 coins | 140% of Lv 3 |
| `goopod` | Simulator | Break 20 Goo Pods | GooPod | 20 | 6 | Goo Marsh | 1,600 | 2,200 | 2,200 XP, 3,700 coins | 112% of Lv 6 |
| `coinpile` | Simulator | Break 10 Coin Piles | CoinPile | 10 | 14 | Treasure Vault | 0 | 14,000 | 0 XP, 23,000 coins | — |
| `splice3` | Splice Lab | Complete 3 splices | any splice | 3 | 2 | — | 500 | 500 | 500 XP + claim XP, 500 coins | 138% of Lv 2 |

### Generated kill quests (`kill_<enemy>`, Feral Wilds)

| Id | Title | Enemy Lv | Min Lv | Count | Quest XP | Quest coins | One full run (8 kills + reward) | Share of a level |
|---|---|---|---|---|---|---|---|---|
| `kill_GooSlime` | Defeat 8 Goo Slimes | 2 | 1 | 8 | 72 | 144 | 120 XP, 240 coins | 33.1% of Lv 2 |
| `kill_LabRat` | Defeat 8 Lab Rats | 5 | 2 | 8 | 216 | 516 | 360 XP, 860 coins | 24.4% of Lv 5 |
| `kill_Escapee` | Defeat 8 Escaped Specimens | 8 | 5 | 8 | 372 | 984 | 620 XP, 1,640 coins | 19.7% of Lv 8 |
| `kill_AcidToad` | Defeat 8 Acid Toads | 12 | 9 | 8 | 564 | 1,716 | 940 XP, 2,860 coins | 15.5% of Lv 12 |
| `kill_SparkBeetle` | Defeat 8 Spark Beetles | 17 | 14 | 8 | 780 | 2,748 | 1,300 XP, 4,580 coins | 12.1% of Lv 17 |
| `kill_EmberImp` | Defeat 8 Ember Imps | 22 | 19 | 8 | 984 | 3,888 | 1,640 XP, 6,480 coins | 10.0% of Lv 22 |
| `kill_TideSerpent` | Defeat 8 Tide Serpents | 28 | 25 | 8 | 1,212 | 5,388 | 2,020 XP, 8,980 coins | 8.3% of Lv 28 |
| `kill_StormBat` | Defeat 8 Storm Bats | 33 | 30 | 8 | 1,392 | 6,732 | 2,320 XP, 11,220 coins | 7.2% of Lv 33 |
| `kill_MagmaCrab` | Defeat 8 Magma Crabs | 38 | 35 | 8 | 1,560 | 8,136 | 2,600 XP, 13,560 coins | 6.4% of Lv 38 |

### Generated boss quests (`boss_<boss>`, Feral Wilds)

| Id | Title | Boss Lv | Min Lv | Count | Quest XP | Quest coins | One full run (kill + reward) | Share of a level |
|---|---|---|---|---|---|---|---|---|
| `boss_BigGoo` | Defeat Big Goo | 12 | 10 | 1 | 940 | 3,575 | 1,880 XP, 7,150 coins | 41.6% of Lv 10 |
| `boss_Abomination` | Defeat The Abomination | 40 | 38 | 1 | 3,375 | 21,810 | 6,750 XP, 43,620 coins | 16.7% of Lv 38 |

Titles: the server adds an "s" only if the name does not already end in one (`Quests.title`); the
panel's own list (`questName`) always adds "s" for kill quests.

## 6. Observations from the numbers

- The share of a level that one kill-quest run gives falls steadily, from 33% at Lv 2 to 6.4% at
  Lv 38. Late levels lean on plain kills and bosses.
- Big Goo's quest is the biggest single XP reward around Lv 10–12: 1,880 XP for one kill (41.6%
  of Lv 10). The boss is up for at most 4 minutes in every 6, and the whole server shares it.
- The Abomination's quest XP is wasted at Lv 40 (XP stops at the cap); only the coins and drops
  remain.
- The Simulator break quests keep paying XP after Lv 10 (Goo Pods: 1,600 XP each run, 11% of
  Lv 20), see the "Code vs handoff" note in `07_Pets_and_Mutant_Simulator.md`.
- `coinpile` is a pure coin quest: 23,000 coins per run including the piles.

## 7. Which quests a player sees, by level

"Recommended" (star) means unlocked and with a minimum level no more than 6 below the player's.
Zone-locked break quests stay "Locked" until the zone is bought.

| Player level | Recommended (starred) quests |
|---|---|
| 1 | Break 25 Crystals, Defeat 8 Goo Slimes |
| 3 | + Complete 3 splices, Defeat 8 Lab Rats, Break 5 Big Crystals |
| 6 | + Defeat 8 Escaped Specimens, Break 20 Goo Pods (needs Goo Marsh) |
| 8 | Break 5 Big Crystals, Break 20 Goo Pods, Complete 3 splices, Defeat 8 Lab Rats, Defeat 8 Escaped Specimens |
| 10 | Break 20 Goo Pods, Defeat 8 Escaped Specimens, Defeat 8 Acid Toads, Defeat Big Goo |
| 15 | Break 10 Coin Piles (needs Treasure Vault), Defeat 8 Acid Toads, Defeat 8 Spark Beetles, Defeat Big Goo |
| 20 | Break 10 Coin Piles, Defeat 8 Spark Beetles, Defeat 8 Ember Imps |
| 25 | Defeat 8 Ember Imps, Defeat 8 Tide Serpents |
| 30 | Defeat 8 Tide Serpents, Defeat 8 Storm Bats |
| 35 | Defeat 8 Storm Bats, Defeat 8 Magma Crabs |
| 38–40 | Defeat 8 Magma Crabs, Defeat The Abomination |

All lower quests stay available without the star.

## 8. Rewards with multipliers (examples)

Quest rewards go through the same multipliers as everything else (`04_Progression.md`).

| Quest | Base | With 2x XP pass | With 2x XP pass + 2x XP boost | Coins with 2x Coins pass + VIP |
|---|---|---|---|---|
| Break 20 Goo Pods | 1,600 XP, 2,200 coins | 3,200 XP | 6,400 XP | 4,840 coins |
| Defeat 8 Ember Imps | 984 XP, 3,888 coins | 1,968 XP | 3,936 XP | 8,554 coins |
| Defeat The Abomination | 3,375 XP, 21,810 coins | 6,750 XP | 13,500 XP | 47,982 coins |

(Coins column assumes no Fortune points and no coin buffs: 2 × 1.1 = ×2.2.)

## 9. How quests are stored and generated

- The list is built once when `Config` loads: the five hand-made entries, then one `kill_<key>` per
  entry of `Config.EnemyOrder` and one `boss_<key>` per entry of `Config.BossOrder`. Changing an
  enemy's level in `Config.Enemies` changes its quest automatically.
- A saved quest whose id no longer exists is cleared the next time the state is built
  (`Quests.active`).
- The roadmap adds daily and weekly quests in v0.3; v0.2 has only these repeatable ones.
