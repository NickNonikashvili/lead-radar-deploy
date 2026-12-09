# 08 — Combat (Feral Wilds)

Fighting on the Feral Wilds: the player's punch, wild enemies, their AI, the two bosses, rewards
and drops. Code: `ServerScriptService/MutantServer/Combat` and `Entities`; numbers in the FERAL
WILDS section of `Config`. Pets fight too (damage rules in `07_Pets_and_Mutant_Simulator.md`).

Combat does not involve zone slots (tank slots in code); mutants in zone slots never fight.

---

## 1. The island

Centre (360, 0, -170), radius 150, travel from Lv 5. Three areas lie on the line from the island
centre towards the Lab (`Config.Areas`, `World.areaAnchor`):

| Area | Distance from centre towards the Lab | Radius | Label | Enemies |
|---|---|---|---|---|
| Shore | +85 (the side facing the Lab) | 45 | Lv 1–10 | Goo Slime, Lab Rat, Escaped Specimen; boss Big Goo |
| Jungle | 0 (the centre) | 45 | Lv 10–25 | Acid Toad, Spark Beetle, Ember Imp |
| Crater | -85 (the far side) | 45 | Lv 25–40 | Tide Serpent, Storm Bat, Magma Crab; boss The Abomination |

The level labels are text only; nothing stops a player from walking into the Crater. Travellers
arrive 118 studs from the centre on the Lab side, inside the Shore area. The pads and the quest
board are at 132.

## 2. Punching

`Combat.punch(player, data, entity)`, called by `Actions.Target` (click or tap) and
`Actions.AttackNearest` (F key, Attack button).

```
punch damage = (6 + 1.2 × level + 2 × Power) × (1 + punch buff)       Config.PUNCH_BASE, PUNCH_PER_LEVEL, PUNCH_PER_POWER
               × 0.5 against breakables
```

| Rule | Value | Config |
|---|---|---|
| Cooldown | 0.35 s between punches; faster clicks are ignored | `PUNCH_COOLDOWN` |
| Reach | 14 studs + the target's radius (enemies: half the model's width + 1; breakables: 2) | `PUNCH_RANGE` |
| Element | punches ignore elements | — |
| Needs | a living character | — |

Inputs:

| Input | Action | What is hit |
|---|---|---|
| Left click on an enemy or breakable | `Target` | that entity (pets attack it even out of punch reach) |
| Tap on a touch screen | `Target` | same |
| F key | `AttackNearest` | nearest enemy within 20 studs; if none, nearest hittable thing within 18 studs |
| On-screen "ATTACK" button (Wilds) / "SMASH" (Simulator) | `AttackNearest` | same |

Each punch that lands shows an orange damage number and an orange ring.

## 3. Enemy stats

Every enemy's numbers come from its **level** alone (`Config.enemyStats(level)`):

```
hp     = floor(28 × level^1.55)
damage = floor(4 + 1.6 × level)                       per bite
xp     = max(5, floor(xpToNext(level) / (45 + 7 × level)))
coins  = floor(5 × level^1.35)
```

The XP rule means one level takes about `45 + 7 × level` kills of enemies at that level. Body and
traits are only the look of the enemy; they do not change its stats. The element changes pet
damage against it and which essence it drops.

## 4. All 9 enemies

`Config.Enemies`, 4 of each alive at a time (`Config.ENEMIES_PER_TYPE`), 36 in total.

| Enemy | Lv | Area | Element | Body, traits (look) | Scale | HP | Bite | XP | Coins | Kills per level | Punches to kill (no points / all in Power) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Goo Slime | 2 | Shore | Acid | Blob; Slime | 1.0 | 81 | 7 | 6 | 12 | 61 | 10 / 6 |
| Lab Rat | 5 | Shore | none | Slug; Tail, Horns | 1.0 | 339 | 12 | 18 | 43 | 82 | 29 / 10 |
| Escaped Specimen | 8 | Shore | Water | Frog; ExtraEyes | 1.05 | 702 | 16 | 31 | 82 | 102 | 45 / 13 |
| Acid Toad | 12 | Jungle | Acid | Frog; Slime, Spikes | 1.15 | 1,317 | 23 | 47 | 143 | 130 | 65 / 16 |
| Spark Beetle | 17 | Jungle | Lightning | Crab; Horns, Spikes | 1.15 | 2,261 | 31 | 65 | 229 | 166 | 86 / 19 |
| Ember Imp | 22 | Jungle | Fire | Bat; Horns | 1.1 | 3,372 | 39 | 82 | 324 | 201 | 105 / 22 |
| Tide Serpent | 28 | Crater | Water | Worm; Tail | 1.2 | 4,900 | 48 | 101 | 449 | 243 | 124 / 25 |
| Storm Bat | 33 | Crater | Lightning | Bat; Wings, ExtraEyes | 1.25 | 6,322 | 56 | 116 | 561 | 277 | 139 / 27 |
| Magma Crab | 38 | Crater | Fire | Crab; Spikes, Crystal | 1.35 | 7,867 | 64 | 130 | 678 | 312 | 153 / 29 |

"Kills per level" is `xpToNext(level) ÷ xp`, rounded up: because the XP is rounded down, it is 1–2
kills more than the `45 + 7 × level` target. "Punches to kill" is for a player at the enemy's level
with no buffs: first with 0 stat points in Power, then with all `3 × (level − 1)` points in Power. Punching every 0.35 s, the all-Power column is
2–10 s, matching the handoff's "about 5–10 s at your own level". Pets shorten it further.

How dangerous each enemy is to a player of the same level with no Vitality and no regeneration:

| Enemy | Player HP | Bites to kill the player | About |
|---|---|---|---|
| Goo Slime | 110 | 16 | 22 s |
| Lab Rat | 125 | 11 | 15 s |
| Escaped Specimen | 140 | 9 | 13 s |
| Acid Toad | 160 | 7 | 10 s |
| Spark Beetle | 185 | 6 | 8 s |
| Ember Imp | 210 | 6 | 8 s |
| Tide Serpent | 240 | 5 | 7 s |
| Storm Bat | 265 | 5 | 7 s |
| Magma Crab | 290 | 5 | 7 s |

## 5. Enemy AI

`think()` runs for every enemy every 0.1 s (`Combat.start`). The enemy is one welded model moved by
setting its anchored root's CFrame, so only one CFrame per enemy replicates.

| Behaviour | Rule | Config |
|---|---|---|
| Home | A random point in its area (regular enemies) or the area centre (bosses) | `World.randomAreaPoint`, `World.areaAnchor` |
| Aggro | Chases the **nearest** living player within 38 studs of the enemy (53.2 for bosses) | `ENEMY_AGGRO` (bosses ×1.4) |
| Chase speed | 11 studs/s (bosses 8.8), with a little hop while moving | `ENEMY_SPEED` (bosses ×0.8) |
| Attack | When within 7 studs + its own radius: bites every 1.4 s (bosses 1.68 s) for its damage | `ENEMY_ATTACK_RANGE`, `ENEMY_ATTACK_EVERY` (bosses ×1.2) |
| Leash | If it gets more than 70 studs from home, it walks home ignoring players; on arrival (within 2 studs) it **heals fully and forgets who damaged it** | `ENEMY_LEASH` |
| Idle | Every 3–6 s picks a point within 10 studs of home and walks there at 45% speed (about 5 studs/s) | in `think()` |
| Respawn | 8 s after death, at a new random point in its area | `ENEMY_RESPAWN` |

Enemies do not heal in any other way. They target players, never pets. Their bite ignores
elements and uses Roblox's `Humanoid:TakeDamage`.

> **Check:** pets can hit an enemy from up to 75 studs away from the player, but enemies only notice players within 38 studs (53 for bosses). A player who stands 40–75 studs away and clicks an enemy can kill it, or a boss, with pets alone without ever being attacked.

## 6. Bosses

`Config.Bosses`. Stats are the normal enemy stats at the boss's level, multiplied:

| | Big Goo | The Abomination |
|---|---|---|
| Level / area | 12 / Shore | 40 / Crater |
| Element | Acid | none |
| Look | Blob; Slime, Giant; scale 2.0; Diamond aura glow | Worm; Giant, Spikes, ExtraEyes, Horns; scale 1.9; Diamond aura glow |
| HP | 1,317 × 25 = **32,925** | 8,518 × 30 = **255,540** |
| Bite | floor(23 × 1.8) = **41** every 1.68 s | floor(68 × 2.2) = **149** every 1.68 s |
| XP | 47 × 20 = **940** | 135 × 25 = **3,375** |
| Coins | 143 × 25 = **3,575** | 727 × 30 = **21,810** |
| Drops (each rewarded player) | 2 Acid essences; Catalyst 35% | 3 random essences; Catalyst 100%; Legendary mutant 15% × (1 + luck) |
| Spawns every | 6 min | 12 min |
| Lives for | 4 min | 5 min |
| Quest | "Defeat Big Goo", Lv 10+ | "Defeat The Abomination", Lv 38+ |

**Timing** (`bossLoop`): the first spawn comes 90 s after the server starts. After that, every
`every` seconds the server spawns the boss if it is not already alive. A boss that is not killed
within its lifetime disappears ("Big Goo slipped back into the wild…"). Bosses do not respawn on
the 8 s enemy timer.

**Announcements** to the whole server: "Big Goo (Lv. 12) has appeared in the Shore!", "Big Goo has
been defeated!", and for a Legendary drop "<player> got a LEGENDARY <name> from The Abomination!"
(the game adds an icon in front of each). The nameplate shows a crown and gold text.

**Legendary drop:** built with the Legendary spin template (`DNA.fromTier`), so it is always a real
Legendary. At luck 0 the chance is 15%; at the highest reachable luck (0.811) it is 27.2%.

> **Check:** if the player's inventory is full (80), the Legendary boss drop is silently lost: no mutant, no announcement, no message.

> **Check:** Big Goo's home is the Shore centre, 33 studs from where travellers arrive and 48 studs from the travel pads, both inside its 53-stud boss aggro radius. While it is alive, a fresh Lv 5 player (125 HP) arriving on the Wilds can be chased at once and die in 4 bites (about 5 s).

## 7. Element advantage in combat

Only **pet** damage uses elements: `power × 0.6 × elementFactor(pet element, enemy element)`.

| Enemy element | Enemies | Best pet element (×1.5) | Worst pet element (×0.75) |
|---|---|---|---|
| Acid | Goo Slime, Acid Toad, Big Goo | Fire | Lightning |
| Water | Escaped Specimen, Tide Serpent | Lightning | Fire |
| Lightning | Spark Beetle, Storm Bat | Acid | Water |
| Fire | Ember Imp, Magma Crab | Water | Acid |
| none | Lab Rat, The Abomination | no advantage | no disadvantage |

Each pet uses its own element, so a mixed team gets a mix of factors. Punches and enemy bites
ignore elements.

## 8. Kill share and rewards

When an enemy dies (`Combat.onDeath`), the reward list comes from `Entities.contributors(e, share)`:

- every player whose damage (pets + punches) is at least **10%** of the enemy's max HP
  (`Config.KILL_SHARE = 0.10`), or **2%** for bosses (`Config.BOSS_SHARE = 0.02`);
- plus the top damager, even below the threshold, so a solo kill always counts.

Each player on the list gets the **full** reward, not a share: the enemy's XP and coins (after their
own multipliers), +1 kill, quest progress for "Defeat N <enemy>", and their own drop rolls. The
design reason is in the handoff: "no kill stealing". Damage by players who are no longer in the
server is skipped. A leash reset (section 5) wipes the damage record.

## 9. Essence drops

| Killed | Drop | Chance |
|---|---|---|
| Regular enemy | 1 essence of the enemy's element (random element for Lab Rat) | 22% × (1 + luck) (`Config.ESSENCE_DROP`) |
| Big Goo | 2 Acid essences | always |
| The Abomination | 3 essences, each a random element | always |

The roll is made separately for each rewarded player. Examples: 22% at luck 0, 24.2% with VIP,
29.7% with 117 Fortune, 39.8% at the highest reachable luck (0.811). A toast shows "+1 Fire
Essence".

## 10. Player death and respawn

- Enemy bites are the only damage source. Health is restored only by Roblox's own regeneration and
  the regen buff (`04_Progression.md`).
- At 0 HP Roblox respawns the character with its default delay (the code does not change it) at the
  Splice Lab spawn. The spawn has no protective force field (`Duration = 0`).
- On respawn the server sets the player's island back to Lab, clears the pet target and re-applies
  max health and walk speed (`CharacterAdded` in `onPlayerAdded`).
- Nothing is lost on death: no coins, items or XP. Damage the player already dealt to an enemy
  still counts if someone else finishes it, unless it leashes home first.

## 11. Quick reference

| Setting | Value | Config |
|---|---|---|
| Punch base / per level / per Power | 6 / 1.2 / 2 | `PUNCH_BASE`, `PUNCH_PER_LEVEL`, `PUNCH_PER_POWER` |
| Punch cooldown / reach | 0.35 s / 14 + radius | `PUNCH_COOLDOWN`, `PUNCH_RANGE` |
| Aggro / leash | 38 / 70 studs | `ENEMY_AGGRO`, `ENEMY_LEASH` |
| Attack range / interval | 7 + radius / 1.4 s | `ENEMY_ATTACK_RANGE`, `ENEMY_ATTACK_EVERY` |
| Speed | 11 studs/s | `ENEMY_SPEED` |
| Respawn | 8 s | `ENEMY_RESPAWN` |
| Enemies per type | 4 | `ENEMIES_PER_TYPE` |
| Boss changes | aggro ×1.4, speed ×0.8, attack interval ×1.2 | hard-coded in `Combat` |
| Kill share / boss share | 10% / 2% | `KILL_SHARE`, `BOSS_SHARE` |
| Essence drop | 22% × (1 + luck) | `ESSENCE_DROP` |
