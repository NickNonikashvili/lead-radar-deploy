# 01 — Core Loop

How a player spends their time in Splice a Mutant v0.2, from the first minute to the level cap.
Every number here comes from `Config` and the server modules. Where a time is an estimate rather
than a number from the code or the handoff's simulation, it says so.

Words used in this document:

- **Mutant**: a creature the player owns. Its strength is its **power** (see `02_Mutants.md`).
- **Equipped**: a mutant that follows the player, gives buffs and attacks.
- **Zone slots (tank slots in code)**: places in the player's lab where mutants live and earn coins,
  online and offline. In the new art direction they walk around freely in the Mutant Zone of the
  player's lab instead of standing in glass tanks. The rest of this document says "zone slots".

---

## 1. The loop in one picture

```
            coins                      coins + XP (below Lv 10)
  zone slots ------> COLLECT     Mutant Simulator: pets smash breakables
       ^                |                         |
       |                v                         v
   child goes      SPEND COINS  <------------  coins
   into a free     specimens, Dealer, spins,
   zone slot       zone slots, zone gates
       ^                |
       |                v
    SPLICER  <----  two parents (keep the best, feed a cheap one)
       |
       v
   stronger mutant --> EQUIP (buffs, pet damage) --> Feral Wilds: fight for XP,
                                                     coins, essences, catalysts
```

The idea, in the handoff's words: grow mutants, splice them into stronger ones, equip up to 3–4
that follow you, give buffs and fight, and put the rest in zone slots to earn coins offline.

## 2. Minute to minute

| Activity | Where | What it gives | Rule in code |
|---|---|---|---|
| Press **Collect** | HUD button, works anywhere | All coins earned by zone slots since the last collect | `Actions.Collect` |
| Click or tap a breakable | Mutant Simulator | Coins (split by damage share); XP only below Lv 10 | `Breakables.onBroken` |
| Click or tap an enemy, press F or the Attack button | Feral Wilds | XP, coins, a chance of an element essence | `Combat.onDeath` |
| Start and open splices | Splicer machine in the Lab, or the side menu | A stronger child, 15+ XP per claim | `Actions.StartSplice`, `Actions.ClaimSplice` |
| Do a quest | Quest boards on the Simulator and the Wilds, or the side menu | A lump of XP and coins on completion | `Quests` |
| Spend coins | Shop, Spin wheel, Mutants panel, zone gates | New mutants, more zone slots, new zones | `Shop`, `Spin`, `Actions.BuyTankSlot`, `Actions.UnlockZone` |
| Spend stat points | Stats panel | Punch, pet damage, health, coins, luck | `Progression.allocate` |

Everything above is decided by the server. The client only asks (`Request(action, payload)`),
draws the result and plays effects.

## 3. The starting state

A brand-new save (`defaultData()` in `PlayerData`) contains:

| Item | Value |
|---|---|
| Coins | 150 (`Config.START_COINS`) |
| Level / XP / stat points | 1 / 0 / 0 |
| Mutants | 1 plain **Blob** (power 1) in zone slot 1, 1 plain **Slug** (power 2.5) equipped |
| Zone slots unlocked | 3 (`Config.START_TANK_SLOTS`) |
| Income | 0.25 coins per second from the Blob (900 per hour) |
| Catalysts | 1 (a guaranteed new trait for the first splice) |
| Zones open | Crystal Field |
| Everything else | 0 (shards, serums, essences, Instant Splices, spin credits) |

The player spawns on the Splice Lab, in front of the Splicer, Shop and Spin machines, and is given
one of the 8 small player labs (`World.assignPlot`).

## 4. The first 15 minutes, step by step

Times are estimates, except the two anchored to the handoff's simulation (Lv 5 at about 8 min,
Goo Marsh at about 14 min).

| Time (est.) | What the player does | What the code does, with numbers |
|---|---|---|
| 0:00 | Spawns in the Lab. The quest tracker says "No quest — tap to pick one". | The Blob already earns 0.25 coins/s; the Collect button appears once 1 coin is waiting. |
| 0:30 | Opens Quests and accepts **Break 25 Crystals** (Lv 1). | `Quests.accept`. Reward: 400 XP and 150 coins. |
| 0:45 | Uses the travel pad (82 studs from the Lab centre, on the side facing the Simulator) or the Travel menu. | `travel()`: 3 s cooldown, teleports to the end of the Mutant Simulator nearest the Lab, next to Crystal Field. |
| 1:00–4:00 | Clicks crystals. The Slug pet attacks the clicked one; the player also punches if within reach. | Pet hit: 2.5 damage every 0.5 s. Punch at Lv 1: 7.2, halved to 3.6 on breakables, every 0.35 s. A Crystal has 8 HP and pays 5 coins + 7 XP. A Big Crystal has 70 HP and pays 50 coins + 45 XP. |
| ~3:00 | Reaches **Lv 2** (150 XP). | +3 stat points. The level-up banner plays. |
| ~4:00 | Finishes the crystal quest. | +400 XP, +150 coins. That is usually enough for **Lv 3** (513 XP in total). |
| ~4:30 | Back in the Lab: buys a Blob (60) and accepts **Complete 3 splices** (Lv 2, 500 XP + 500 coins). | Specimens are plain bodies with no traits. |
| ~5:00 | Splices the equipped Slug with the new Blob, using the free Catalyst. | Both parents leave their places at once, so no pet follows for the 42–43 s the splice takes. Child: a Slug with one guaranteed new trait. Claim gives about 21 XP and drops the child into a free zone slot; the player equips it from the Mutants panel. |
| 5:00–8:00 | Repeats splices with cheap Blobs, equips the best child, does **Break 5 Big Crystals** (Lv 3, 700 XP + 400 coins). | New-trait chance without a Catalyst: 35% with no traits, 25% with one. |
| ~8:00 | Reaches **Lv 5** (2,209 XP in total). Handoff sim: 8 min. | Second equip slot. Feral Wilds travel opens. The Crab specimen (1,500 coins) unlocks. Quest "Defeat 8 Escaped Specimens" unlocks. |
| 8:00–14:00 | Smashes for coins; tries the Shore on the Feral Wilds (Goo Slimes Lv 2, Lab Rats Lv 5). | Enemies give full XP and coins to everyone who did at least 10% of their health, plus a 22% essence chance. |
| ~14:00 | Pays **2,500 coins** to open Goo Marsh. Handoff sim: 14 min. | `unlockZone()`. The gate stops colliding for this player only (client `Controls.onState`). |
| ~15:00 | Accepts **Break 20 Goo Pods** (Lv 6, 1,600 XP + 2,200 coins). | Goo Pods have 220 HP and pay 75 coins. |

What the player has learned by minute 15: splicing only adds, pets do the work, coins buy more
mutants and zone slots, and the Wilds are where XP comes from.

## 5. Mid-term goals (first evening)

| Goal | What it unlocks or gives | Where in code |
|---|---|---|
| Lv 5 | 2nd equip slot, Feral Wilds travel, Crab specimen | `Config.EquipSlotsByLevel`, `Config.Islands.Wilds.minLevel`, `Config.Specimens` |
| Goo Marsh (2,500 coins) | Goo Pods and Goo Mounds; the Goo Pod quest | `Config.Zones` |
| Buy zone slots 4–6 | 500, 1,200 and 2,880 coins | `tankCost()` in `MutantServer` |
| Lv 10 | Big Goo boss quest; breakables stop giving XP | `Config.BREAKABLE_XP_MAX_LEVEL` |
| Big Goo (Lv 12 boss, every 6 min) | 35% Catalyst, 2 Acid essences, 940 XP, 3,575 coins | `Config.Bosses.BigGoo` |
| Lv 12 | Frog specimen (8,000 coins) | `Config.Specimens` |
| Lv 15 | 3rd equip slot | `Config.EquipSlotsByLevel` |
| Treasure Vault (60,000 coins) | Coin Piles and Vault Chests (no XP, only coins) | `Config.Zones` |

## 6. Long-term goals

| Goal | Why it lasts |
|---|---|
| Level 40 (the v0.2 cap) | 644,150 XP in total. The handoff's simulation reaches it in about 11 h 37 m of play. |
| Bat (Lv 20) and Worm (Lv 30) specimens | The two strongest bodies: power 40 and 100. |
| The Abomination (Lv 40 boss, every 12 min) | Always drops a Catalyst; 15% base chance of a Legendary mutant. |
| Aura climbs up to Cosmic | Each climb is rarer: 8%, 2%, 0.5%, 0.12%, 0.03% per splice. The handoff estimates about 3 weeks to Cosmic. |
| All 16 zone slots | 9 purchases (943,142 coins in total) plus the +4 game pass. |
| A full team of Mythics | Rarity Mythic starts at power 500. Above it are Secret, Divine, Celestial, Cosmic, Eternal and Glitched; the strongest possible mutant has power 16,453,125. |
| Collection ("dex") | The save records every body, trait, aura and element ever owned (28 entries). No panel shows it yet. |

The handoff's design rule 3 ("finite goals that renew") is why the level cap is low: each future
island raises it.

## 7. Pacing milestones (from the handoff)

These times come from `tools/sim_economy.py`, a simulation of a "sensible player". That script is
not part of the source text, so the times cannot be re-checked here; re-run it after any balance
change.

| Milestone | Simulated time | Target |
|---|---|---|
| Lv 5 (Feral Wilds opens) | 8 min | 8–15 min |
| Goo Marsh unlocked | 14 min | 10–25 min |
| Lv 10 | 39 min | 40–75 min |
| Treasure Vault unlocked | 1 h 33 m | 1.5–3 h |
| Lv 20 | 3 h 16 m | 3–5 h |
| Lv 30 | 7 h 11 m | 6–9 h |
| Lv 40 (cap) | 11 h 37 m | 11–16 h |

Every simulated time is inside its target except one.

> **Check:** Lv 10 at 39 min is 1 minute faster than its 40–75 min target in the handoff's own table.

Kill time at the player's own level is meant to be about 5–10 s (see `08_Combat.md`: with all
stat points in Power, punches alone take about 3.5–10 s on the Lv 5–38 enemies).

## 8. The three islands and why each exists

| | Splice Lab | Mutant Simulator | Feral Wilds |
|---|---|---|---|
| Code key | `Lab` | `Sim` | `Wilds` |
| Centre / radius | (0, 0, 0) / 95 | (0, 0, -330) / 130 | (360, 0, -170) / 150 |
| Travel from level | 1 | 1 | 5 |
| What is there | Spawn, Splicer, Shop, Spin wheel, 8 player labs with 16 zone-slot spots each, travel pads (v0.2 code; the art pass makes it 6 labs on one street with the shops at both ends: `specs/World_Layout.md`) | 3 zones in a row along -Z: Crystal Field (free), Goo Marsh (2,500), Treasure Vault (60,000); a quest board; travel pads | 3 areas: Shore (Lv 1–10), Jungle (10–25), Crater (25–40); 9 enemy types × 4; 2 timed bosses; a quest board; travel pads |
| Borrowed from | Grow a Garden (idle income that grows offline, rotating stock) plus our own Splicer | Pet Simulator (pets that smash objects for coins, zones you buy open) | Blox Fruits (level-gated areas, "Lv. N Name" enemies, quests, bosses) |
| Why it exists | The home base: the money engine and the place where mutants get stronger | The early-game XP and the steady coin farm; gives pets a job | The XP engine after Lv 10, the source of essences and Catalysts, and the place where element choice matters |
| Main modules | `World.buildLab`, `Shop`, `Spin`, `Actions.StartSplice` | `World.buildSim`, `Breakables`, `Pets` | `World.buildWilds`, `Combat` |

**Travel.** Each island has pads to the other two (`travelPad`), and the Travel menu does the same
(`Actions.Travel`). The server checks the level gate and a 3-second cooldown, then teleports the
character and clears the pet target. Arrival points: Lab (0, 8, 10); Simulator 110 studs from its centre
on the Lab side, just outside Crystal Field; Wilds 118 studs from its centre on the side facing the Lab,
inside the Shore area.

**Gates are guidance, not walls.** Swimming is allowed: the sea gap is 105 studs from the Lab to the
Simulator and about 153 studs to the Wilds. A low-level player who swims to the Wilds simply meets
enemies that are too strong. Zone gates on the Simulator are solid parts for players who have not
paid, but the real lock is on the server: pets and punches cannot hurt breakables in a zone the
player has not unlocked (`Pets.canHit`).

**Zone slots and the art direction.** In the current code the mutants in zone slots are drawn
standing still on 16 pedestals in a 4×4 grid on the player's lab floor (`World.refreshPlot`, model
scale 0.75, with a name tag showing "+N/s"). The new art direction has them walking freely in the
Mutant Zone. Only the presentation changes; the economy rules in `05_Economy.md` stay the same.
Player-facing text in the UI still says "tank" ("To tank", "+ Tank", "TANKS — earn coins, even
offline") and will need new wording.
