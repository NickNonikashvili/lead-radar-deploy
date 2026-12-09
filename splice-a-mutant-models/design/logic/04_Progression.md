# 04 — Progression

Levels, XP, stat points and everything they change on the player's character. The rules are in
`ServerScriptService/MutantServer/Progression`; the numbers in the PLAYER section of `Config`.

Zone slots (tank slots in code) are mentioned once below; they do not depend on level.

---

## 1. Level cap and the XP curve

- Level cap: **40** (`Config.MAX_LEVEL`). Each future island is meant to raise it (design rule 3).
- XP needed to go from level L to L + 1 (`Config.xpToNext`):

```
xpToNext(L) = floor(100 × L^1.65 + 50)
```

- Reaching Lv 40 takes **644,150 XP** in total.
- XP is kept between levels: one big reward can give several levels at once (`Progression.addXP`
  loops). At Lv 40 the XP bar is set to 0, shows "MAX LEVEL", and all further XP is ignored.

## 2. Level table (Lv 1–40)

"Total XP to reach this level" is the sum of all earlier "XP to next" values. "Base punch" is the
punch damage with no Power points and no buffs (section 4).

| Level | XP to next level | Total XP to reach this level | Stat points earned so far | Max health (no Vitality) | Base punch (no Power) | Equip slots | New at this level |
|---|---|---|---|---|---|---|---|
| 1 | 150 | 0 | 0 | 105 | 7.2 | 1 | Blob, Slug specimens; quests Break 25 Crystals, Defeat 8 Goo Slimes |
| 2 | 363 | 150 | 3 | 110 | 8.4 | 1 | quests Complete 3 splices, Defeat 8 Lab Rats |
| 3 | 662 | 513 | 6 | 115 | 9.6 | 1 | quest Break 5 Big Crystals |
| 4 | 1,034 | 1,175 | 9 | 120 | 10.8 | 1 |  |
| 5 | 1,473 | 2,209 | 12 | 125 | 12 | 2 | **2nd equip slot**; Feral Wilds travel; Crab specimen; quest Defeat 8 Escaped Specimens |
| 6 | 1,972 | 3,682 | 15 | 130 | 13.2 | 2 | quest Break 20 Goo Pods |
| 7 | 2,529 | 5,654 | 18 | 135 | 14.4 | 2 |  |
| 8 | 3,140 | 8,183 | 21 | 140 | 15.6 | 2 |  |
| 9 | 3,804 | 11,323 | 24 | 145 | 16.8 | 2 | quest Defeat 8 Acid Toads |
| 10 | 4,516 | 15,127 | 27 | 150 | 18 | 2 | breakables stop giving XP; quest Defeat Big Goo |
| 11 | 5,277 | 19,643 | 30 | 155 | 19.2 | 2 |  |
| 12 | 6,084 | 24,920 | 33 | 160 | 20.4 | 2 | Frog specimen |
| 13 | 6,936 | 31,004 | 36 | 165 | 21.6 | 2 |  |
| 14 | 7,832 | 37,940 | 39 | 170 | 22.8 | 2 | quests Defeat 8 Spark Beetles, Break 10 Coin Piles |
| 15 | 8,770 | 45,772 | 42 | 175 | 24 | 3 | **3rd equip slot** |
| 16 | 9,750 | 54,542 | 45 | 180 | 25.2 | 3 |  |
| 17 | 10,771 | 64,292 | 48 | 185 | 26.4 | 3 |  |
| 18 | 11,831 | 75,063 | 51 | 190 | 27.6 | 3 |  |
| 19 | 12,930 | 86,894 | 54 | 195 | 28.8 | 3 | quest Defeat 8 Ember Imps |
| 20 | 14,068 | 99,824 | 57 | 200 | 30 | 3 | Bat specimen |
| 21 | 15,243 | 113,892 | 60 | 205 | 31.2 | 3 |  |
| 22 | 16,455 | 129,135 | 63 | 210 | 32.4 | 3 |  |
| 23 | 17,704 | 145,590 | 66 | 215 | 33.6 | 3 |  |
| 24 | 18,988 | 163,294 | 69 | 220 | 34.8 | 3 |  |
| 25 | 20,308 | 182,282 | 72 | 225 | 36 | 3 | quest Defeat 8 Tide Serpents |
| 26 | 21,662 | 202,590 | 75 | 230 | 37.2 | 3 |  |
| 27 | 23,051 | 224,252 | 78 | 235 | 38.4 | 3 |  |
| 28 | 24,473 | 247,303 | 81 | 240 | 39.6 | 3 |  |
| 29 | 25,929 | 271,776 | 84 | 245 | 40.8 | 3 |  |
| 30 | 27,418 | 297,705 | 87 | 250 | 42 | 3 | Worm specimen; quest Defeat 8 Storm Bats |
| 31 | 28,939 | 325,123 | 90 | 255 | 43.2 | 3 |  |
| 32 | 30,493 | 354,062 | 93 | 260 | 44.4 | 3 |  |
| 33 | 32,079 | 384,555 | 96 | 265 | 45.6 | 3 |  |
| 34 | 33,696 | 416,634 | 99 | 270 | 46.8 | 3 |  |
| 35 | 35,344 | 450,330 | 102 | 275 | 48 | 3 | quest Defeat 8 Magma Crabs |
| 36 | 37,024 | 485,674 | 105 | 280 | 49.2 | 3 |  |
| 37 | 38,734 | 522,698 | 108 | 285 | 50.4 | 3 |  |
| 38 | 40,474 | 561,432 | 111 | 290 | 51.6 | 3 | quest Defeat The Abomination |
| 39 | 42,244 | 601,906 | 114 | 295 | 52.8 | 3 |  |
| 40 | — (cap) | 644,150 | 117 | 300 | 54 | 3 | **level cap**: XP stops |

## 3. What a level-up does

When XP crosses the line (`Progression.addXP`):

| Effect | Amount |
|---|---|
| Stat points | +3 per level (`Config.STAT_POINTS_PER_LEVEL`); 117 in total by Lv 40 |
| Max health | +5 per level (`Config.HEALTH_PER_LEVEL`) |
| Punch damage | +1.2 per level (`Config.PUNCH_PER_LEVEL`) |
| Equip slot | at Lv 5 and Lv 15; the toast adds "Equip slot N unlocked!" |
| Feedback | toast "LEVEL UP! Lv. N (+3 stat points)" (+6, +9 … when several levels come at once), banner "LEVEL N!", a gold ring, health and speed re-applied |

The player's level is also shown on the leaderboard (`leaderstats.Level`, next to `Coins`) and set as
the `Level` player attribute.

## 4. Stats and their effects

Players spend stat points in the Stats panel with +1, +5 or +10 buttons (`Actions.Allocate`). The
server never adds more than the player has. There is no cap per stat.

| Stat | Per point | Config key | Used in |
|---|---|---|---|
| **Power** | +2 punch damage | `PUNCH_PER_POWER = 2` | `Progression.punchDamage` |
| | +1.5% pet damage | `PET_DAMAGE_PER_POWER = 0.015` | `Progression.petMult` |
| **Vitality** | +10 max health | `HEALTH_PER_VITALITY = 10` | `Progression.maxHealth` |
| **Fortune** | +1% coins | `COINS_PER_FORTUNE = 0.01` | `Progression.coinMult` |
| | +0.3% luck | `LUCK_PER_FORTUNE = 0.003` | `Progression.luck` |

The exact formulas (all in `Progression`):

```
punchDamage = (6 + 1.2 × level + 2 × Power) × (1 + punch buff)        punch buff capped at 1.0
petMult     = 1 + 0.015 × Power
maxHealth   = 100 + 5 × level + 10 × Vitality + health buff            health buff capped at 400
coinMult    = (1 + 0.01 × Fortune + coins buff) × 2 (2x Coins pass) × 2 (2x Coins boost active) × 1.1 (VIP)
xpMult      = (1 + xp buff) × 2 (2x XP pass) × 2 (2x XP boost active)
luck        = 0.003 × Fortune + luck buff + 0.1 (VIP)
```

Each "× 2" or "× 1.1" only applies when the player owns that pass or has that boost running.
Buffs come from equipped mutants (`02_Mutants.md`, section 8).

What all 117 points in one stat give at Lv 40:

| All points in | Gives |
|---|---|
| Power | punch 6 + 48 + 234 = **288** (576 with the punch buff at its cap); pet damage ×2.755 |
| Vitality | max health 100 + 200 + 1,170 = **1,470** (1,630 with 4 Giant mutants equipped) |
| Fortune | coins +117% (multiplier 2.17 before passes); luck +0.351 |

**Stat Reset** (Robux product, 99) returns every spent point (`Progression.resetStats`). There is
no free reset.

## 5. Health, regeneration, walk speed, double jump

`Progression.applyCharacter` runs on spawn, on every full sync and after a level-up or allocation:

| Property | Value |
|---|---|
| Max health | `maxHealth` above, rounded down. Current health keeps the same percentage. |
| Walk speed | 16 (`Config.BASE_WALKSPEED`) + speed buff (capped at 12), so 16 to 28 |
| Regeneration | every second, + regen buff HP (Slime +1, Water +1.5, capped at 10) via `Progression.regenTick` |
| Double jump | `DoubleJump` attribute true if any equipped mutant has Wings; the client (`Controls`) allows one extra jump in mid-air (upward speed 52) |

> **Check:** the code does not replace Roblox's default character "Health" script, so Roblox's own regeneration also runs on top of the regen buff. At low levels it heals about as much as a Slime buff, which makes that buff feel weak.

## 6. Equip slots by level

`Config.EquipSlotsByLevel` and `Progression.equipSlots`:

| Level | Equip slots | With the +1 Equip pass |
|---|---|---|
| 1–4 | 1 | 2 |
| 5–14 | 2 | 3 |
| 15–40 | 3 | 4 |

When all slots are full, Equip fails with "All N equip slots are full — Lv. X unlocks another".

## 7. Every XP source and its limits

All XP goes through `Progression.addXP`, which multiplies by `xpMult`, rounds to the nearest whole
number (at least 1) and does nothing at Lv 40.

| Source | Base XP | Limits | Code |
|---|---|---|---|
| Enemy kill | `enemyStats(level).xp` (6 to 130 for the 9 enemies) | Full XP to everyone who dealt at least 10% of its health, plus the top damager | `Combat.onDeath`, `Config.enemyStats` |
| Boss kill | Big Goo 940, The Abomination 3,375 | Threshold 2% of health instead of 10% | `Config.Bosses` |
| Breakable | 7 / 45 / 30 / 150 (Crystal, Big Crystal, Goo Pod, Goo Mound); Treasure Vault objects give 0 | Only while the player is **below Lv 10**; multiplied by the player's share of the damage | `Breakables.onBroken`, `BREAKABLE_XP_MAX_LEVEL = 10` |
| Quest completion | 0 to 3,375 (see `09_Quests.md`) | One active quest; repeatable without limit | `Quests` |
| Claiming a splice | `15 + sqrt(childPower) × 4` (19 to 340) | One per finished splice; limited by splice time and splicer slots | `Actions.ClaimSplice` |
| 2x XP | doubles all of the above | 2x XP pass (forever), 2x XP boost (30 min per purchase; code WILDS gives 15 min). Pass and boost stack to ×4. | `Progression.xpMult` |
| Fungus trait | +8% XP per equipped Fungus | Buff cap 0.6; only 0.32 reachable | `DNA.buffs` |

Enemy XP is tuned so that a level takes about `45 + 7 × L` same-level kills
(`KILLS_PER_LEVEL_BASE`, `KILLS_PER_LEVEL_STEP`). Because enemy XP is rounded down, the real count
is 1–2 kills higher: 61 kills at Lv 2, up to 312 at Lv 38. Details in `08_Combat.md`.

## 8. Level gates

Some gates block the action on the server; others are only labels.

| Gate | Level | Enforced? | Where |
|---|---|---|---|
| Travel to Feral Wilds | 5 | Yes, for pads and the Travel menu ("Feral Wilds unlocks at Lv. 5 — level up on the Mutant Simulator"). Swimming there is allowed. | `travel()`, `Config.Islands` |
| Travel to Splice Lab / Mutant Simulator | 1 | — | `Config.Islands` |
| Shore / Jungle / Crater areas | "1–10", "10–25", "25–40" | No. Text on a billboard only; enemy strength is the real gate. | `Config.Areas` |
| Mutant Simulator zones | none | Paid with coins (2,500 and 60,000), not level | `Config.Zones` |
| Specimens | 1, 1, 5, 12, 20, 30 | Yes ("Unlocks at Lv. N") | `Shop.buySpecimen` |
| Quests | each quest's `minLevel` | Yes ("Reach Lv. N first") | `Quests.accept` |
| Equip slots | 5, 15 | Yes | `Progression.equipSlots` |
| Breakable XP | below 10 | Yes | `Breakables.onBroken` |

## 9. Things progression does not touch

- Zone slots, splicer slots and the inventory limit do not grow with level (they grow with coins or
  passes).
- Luck does not change splice chances; it changes spin odds, essence drops and the boss Legendary
  drop (`05_Economy.md`, `06_Spin.md`, `08_Combat.md`).
- The spin coin price does grow with level: 400 × 1.2^(level − 1), see `06_Spin.md`.
