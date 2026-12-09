# 07 — Pets and the Mutant Simulator

Equipped mutants are the player's **pets**: they follow the player, attack what the player targets,
and give buffs. The Mutant Simulator is the Pet Simulator-style island where pets smash
breakables for coins. Code: `Pets`, `Breakables`, `Entities` (server); `PetRenderer` and `Controls`
(client); numbers in the MUTANT SIMULATOR section of `Config`.

A mutant is either equipped, in a **zone slot (tank slot in code)**, in the Splicer, or idle. Only
equipped mutants are pets; zone slots earn coins instead (`05_Economy.md`).

---

## 1. Equipping

| Rule | Detail | Code |
|---|---|---|
| Slots | 1 at Lv 1, 2 at Lv 5, 3 at Lv 15; +1 with the +1 Equip pass (max 4) | `Progression.equipSlots` |
| Equip | From idle or from a zone slot (it leaves the slot). Not from the Splicer. | `Actions.Equip` |
| Unequip | Becomes idle | `Actions.Unequip` |
| Effects | Buffs recomputed and pets redrawn on the next full sync (within 0.2 s) | `flush()` → `Progression.refreshBuffs`, `Pets.publish` |
| Start | The starter Slug is equipped | `defaultData()` |

## 2. Server maths vs client rendering

Pets cost nothing on the network. The server never moves a pet; it only does the damage maths and
publishes two player attributes:

| Attribute | Content | Set by |
|---|---|---|
| `Pets` | JSON list of the equipped mutants in compact form `{ id, b, t, a, e }` | `Pets.publish` (on every full sync) |
| `PetTarget` | Entity id the pets are attacking, or `""` | `Pets.setTarget` |

Every client (`PetRenderer`) draws **every** player's pets from these attributes, each frame:

- Pet models are built with `MutantFactory.build` at scale 0.62 and do not block clicks or cast shadows.
- **Following:** pets walk in formation behind the owner (offsets (±3.6, 3.4), (±6.2, 6.4), (0, 8)),
  bobbing slightly, smoothed towards the goal.
- **Attacking:** if the target's model is within 85 studs of the owner, the pets circle it and
  "lunge" in and out.
- If a pet ends up more than 60 studs from its goal (after a teleport), it snaps there.

So what players see is decoration. The damage is decided on the server, from the numbers below,
whatever the pets appear to do.

## 3. Damage per hit

`Pets.start` runs a tick every **0.5 s** (`Config.PET_HIT_INTERVAL`). For each player who is alive
and has at least one pet and a valid target, `Pets.damageAgainst` sums all equipped pets:

```
vs a breakable:  damage = Σ power × 1.0                                    × (1 + 0.015 × Power stat)
vs an enemy:     damage = Σ power × 0.6 × elementFactor(pet, enemy)        × (1 + 0.015 × Power stat)
```

`Config.PET_BREAK_MULT = 1.0`, `Config.PET_FIGHT_MULT = 0.6`. The element factor is ×1.5, ×0.75 or
×1 (`02_Mutants.md`). The damage is applied at once; there is no travel time. Damage beyond the
target's remaining health is wasted (`Entities.damage` caps it). The player sees one floating
near-white number per tick with the whole team's damage (`ctx.hit(..., "pet")`).

| Team | Damage per hit vs breakables | Per second |
|---|---|---|
| Starter Slug (2.5), no Power | 2.5 | 5 |
| 2 plain Crabs (6 + 6) | 12 | 24 |
| 3 typical Epics (75 each) | 225 | 450 |
| 3 typical Legendaries (278 each), 57 Power | 834 × 1.855 = 1,547 | 3,094 |

## 4. Targeting

| How | What happens | Code |
|---|---|---|
| Click (mouse) or tap (touch) on a breakable or enemy | The client raycasts up to 600 studs and sends `Target { id }`. The server checks the target is alive and hittable, sets it as the pet target, and also punches if the player is in reach. | `Controls.pick`, `Actions.Target` |
| **F** key or the on-screen **Attack / Smash** button | `AttackNearest`: the nearest enemy within 20 studs; if none, the nearest hittable thing within 18 studs. Sets the pet target and punches. | `Actions.AttackNearest` |
| **Auto Target** pass | When pets have no valid target, they pick the nearest hittable thing (breakable or enemy) within 60 studs by themselves. | `Pets.tick`, `Config.AUTO_TARGET_RANGE` |

A target is **dropped** when it dies, when it is more than **75 studs** from the player
(`Config.PET_RANGE`), when the player travels, or when the player respawns. "Hittable" means alive,
and for a breakable, in a zone the player has unlocked (`Pets.canHit`). Clicking a breakable in a
locked zone shows "Unlock Goo Marsh first (2,500 coins)".

The Attack button shows on the Simulator ("SMASH") and the Wilds ("ATTACK"); the hint "Click
enemies · F to punch" shows on non-touch devices.

## 5. Zones and gates

The island is centred at (0, 0, -330) with radius 130. Zones run in a row along -Z, away from the
Lab (`Config.Zones`):

| Zone | Price | Z range | Breakables at once | Types (weight) |
|---|---|---|---|---|
| Crystal Field | free | -228 to -300 | 16 | Crystal 85, Big Crystal 15 |
| Goo Marsh | 2,500 | -300 to -385 | 14 | Goo Pod 85, Goo Mound 15 |
| Treasure Vault | 60,000 | -385 to -455 | 12 | Coin Pile 85, Vault Chest 15 |

- Each paid zone has a wall (`Gate_<zone>`, ForceField material, 26 studs high) at its near edge and
  an "Unlock" kiosk in front of it. The Travel menu also has Unlock buttons.
- Once a player pays, their own client makes that gate non-solid and almost invisible
  (`Controls.onState`). Other players still see and bump into it.
- The real lock is on the server: pets and punches cannot hurt breakables in a zone the player has
  not unlocked, wherever the player stands.
- Players arrive at the end nearest the Lab (z ≈ -220), just before Crystal Field. Pads to the Lab and the
  Wilds and a quest board are there too.

## 6. Every breakable

`Config.Breakables`. "Coins per HP" shows how much a point of damage is worth.

| Breakable | Zone | HP | Coins | XP (below Lv 10) | Weight in zone | Size | Coins per HP | Starter-Slug hits |
|---|---|---|---|---|---|---|---|---|
| Crystal | Crystal Field | 8 | 5 | 7 | 85 | 2.6 | 0.63 | 4 |
| Big Crystal | Crystal Field | 70 | 50 | 45 | 15 | 4.5 | 0.71 | 28 |
| Goo Pod | Goo Marsh | 220 | 75 | 30 | 85 | 3 | 0.34 | 88 |
| Goo Mound | Goo Marsh | 1,500 | 560 | 150 | 15 | 5.5 | 0.37 | 600 |
| Coin Pile | Treasure Vault | 3,500 | 900 | 0 | 85 | 3.5 | 0.26 | 1,400 |
| Vault Chest | Treasure Vault | 22,000 | 6,400 | 0 | 15 | 5 | 0.29 | 8,800 |

Average per object (by weight): Crystal Field 17 HP / 11.8 coins, Goo Marsh 412 HP / 148 coins,
Treasure Vault 6,275 HP / 1,725 coins.

> **Check:** later zones pay fewer coins per point of damage (Vault 0.26–0.29, Goo Marsh 0.34–0.37, Crystal Field 0.63–0.71). The Vault only wins when pets are strong enough to overkill small objects: at 300 damage per hit a Goo Mound pays 112 coins per hit and a Vault Chest only 86; the Vault Chest only pulls ahead at about 1,000 damage per hit. Worth checking that the 60,000-coin Vault feels like an upgrade.

Breakables do not fight back and do not move. Punches do half damage to them (section 8).

## 7. Spawning and respawn

- At server start each zone is filled to its count (`Breakables.start`).
- Each new object picks its type by weight and a random point inside the zone, away from the island
  edge (`World.randomZonePoint`).
- When one breaks, a new one appears **3 s** later (`Config.BREAKABLE_RESPAWN`) at a new random
  point in the same zone, with a new random type.
- Breakables are shared: every player on the server sees and hits the same objects.

## 8. Rewards and share rules

When a breakable breaks (`Breakables.onBroken`), **every** player who damaged it is rewarded by
share, where `share = damage dealt by that player (pets + punches) ÷ max HP`:

| Reward | Amount | Condition |
|---|---|---|
| Coins | `coins × share`, then × the player's coin multiplier, at least 1 | always |
| XP | `xp × share`, then × the player's XP multiplier | only if the player is **below Lv 10** and the object gives XP |
| Breaks counter | +1 | always |
| Quest progress (Break N X) | +1 | only if `share ≥ 0.5` |

This is different from enemies, where everyone above 10% gets the **full** reward (`08_Combat.md`).
Here, two players who split a Goo Pod 50/50 get 37.5 coins each (before multipliers).

Punch damage on breakables is the normal punch × 0.5 (`Combat.punch`).

> **Check:** quest progress needs at least half of a breakable's damage. When three or more players hit the same object, it can happen that nobody gets quest progress for it.

## 9. The XP cutoff at Lv 10

`Config.BREAKABLE_XP_MAX_LEVEL = 10`: breakables give XP only while `level < 10`. From Lv 10 the
island is meant to be for coins, and players should go fight ("breaking stops giving XP at this
level: go fight", comment in `Config`). Treasure Vault objects give no XP at any level.

> **Code vs handoff:** the handoff says that after Lv 10 "the island is for coins". The Simulator's break quests still pay XP at any level and are repeatable: Break 20 Goo Pods gives 1,600 XP and Break 25 Crystals 400 XP. With strong pets, the Goo Pod quest can rival fighting for XP well past Lv 10 with no risk.

## 10. Quick reference

| Setting | Value | Config |
|---|---|---|
| Pet hit interval | 0.5 s | `PET_HIT_INTERVAL` |
| Pet damage vs breakables | power × 1.0 | `PET_BREAK_MULT` |
| Pet damage vs enemies | power × 0.6 × element factor | `PET_FIGHT_MULT` |
| Max distance player ↔ target | 75 studs | `PET_RANGE` |
| Auto Target search radius | 60 studs | `AUTO_TARGET_RANGE` |
| Breakable XP stops at | Lv 10 | `BREAKABLE_XP_MAX_LEVEL` |
| Breakable respawn | 3 s | `BREAKABLE_RESPAWN` |
| Client draws attack circle within | 85 studs | `PetRenderer` |
| Pet model scale | 0.62 | `PetRenderer` |
