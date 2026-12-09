# 05 — Economy

Where coins and other resources come from, where they go, and how the idle income works. Numbers
are from `Config`; rules from `MutantServer`, `PlayerData`, `Progression`, `Shop` and `Spin`.

The idle income comes from **zone slots (tank slots in code)**: places in the player's lab where
mutants live and earn coins. In the new art direction they walk freely in the Mutant Zone; in code
and data they are "tanks" (`data.tanks`, `TANK_INCOME_PER_POWER`, `Actions.Tank`). Below they are
called zone slots.

---

## 1. Currencies and resources

| Resource | Saved as | Earned by | Spent on |
|---|---|---|---|
| Coins | `coins` | Zone slots, breakables, enemies, bosses, quests, codes | Specimens, Dealer, spins, zone slots, zone gates |
| DNA Shards | `shards` | Dissolving mutants only | Crafting Catalysts (150) and Rainbow Serums (400) |
| Catalysts | `catalysts` | Start (1), crafting, bosses, code SPLICE, Robux | A guaranteed new trait in a splice |
| Rainbow Serums | `serums` | Crafting only | +1 aura step on any mutant |
| Essences (4 kinds) | `essences` | Enemy and boss drops, Robux Essence Pack | Forcing a splice's element |
| Instant Splices | `rushes` | Robux only | Finishing a running splice now |
| Spin credits | `spin.credits` | Robux, code RELEASE | One spin each |

Robux never buys coins directly, and coins never buy Robux items.

## 2. The coin multiplier

Every coin reward except codes goes through `Progression.addCoins`, which applies:

```
coinMult = (1 + 0.01 × Fortune + coins buff) × 2 (2x Coins pass) × 2 (2x Coins boost) × 1.1 (VIP)
coins added = max(1, round(base × coinMult))
```

The pass, boost and VIP factors only apply when owned or active. Zone-slot income uses the same
multiplier (`incomePerSecond`). The coins buff from equipped mutants is capped at 1.0 but at most
0.96 is reachable (`02_Mutants.md`).

## 3. Coin sources

| Source | Amount (before the multiplier) | Notes | Code |
|---|---|---|---|
| Starting coins | 150 | once | `Config.START_COINS` |
| Zone slots, online | sum of power × 0.25 per second | goes into "pending"; press Collect | 1-second loop in `MutantServer` |
| Zone slots, offline | same rate × seconds away | capped, see section 4 | `onPlayerAdded` |
| Breakables | 5 to 6,400 each × the player's damage share | everyone who hit it gets a share | `Breakables.onBroken` |
| Enemy kills | 12 to 678 each, full amount | to everyone with at least 10% of its health dealt, plus the top damager | `Combat.onDeath` |
| Boss kills | Big Goo 3,575; The Abomination 21,810 | 2% threshold | `Config.Bosses` |
| Quests | 144 to 21,810 | repeatable | `Config.Quests` |
| Code RELEASE | 1,000 | once per player; not multiplied | `Actions.RedeemCode` |

## 4. Zone slots

### 4.1 How many

| | Value | Config |
|---|---|---|
| Unlocked at start | 3 | `START_TANK_SLOTS` |
| Most you can own by buying | 12 in total (the 3 free ones plus 9 purchases) | `MAX_BOUGHT_TANKS` |
| The +4 Tanks pass | +4 on top | `tankSlots()` in `PlayerData` |
| Absolute maximum | 16 | `TANK_PEDESTALS` |

> **Code vs handoff:** the handoff says "3 to start, buy up to 12". In code 12 is the cap on the *total* (`data.tankSlots`, which starts at 3), so a player can make 9 purchases, not 12. With the pass the total is 16, which is exactly the number of spots per lab.

### 4.2 Prices

`tankCost(bought) = floor(500 × 2.4^(bought − 3))`, where `bought` is the current total. Bought in
the Mutants panel ("+ Tank · price") with `Actions.BuyTankSlot`.

| Purchase | Slots after | Price | Running total |
|---|---|---|---|
| 1 | 4 | 500 | 500 |
| 2 | 5 | 1,200 | 1,700 |
| 3 | 6 | 2,880 | 4,580 |
| 4 | 7 | 6,911 | 11,491 |
| 5 | 8 | 16,588 | 28,079 |
| 6 | 9 | 39,813 | 67,892 |
| 7 | 10 | 95,551 | 163,443 |
| 8 | 11 | 229,323 | 392,766 |
| 9 | 12 | 550,376 | 943,142 |

Purchase 4 is 6,911 rather than 6,912 because the code rounds down a floating-point result. After
purchase 9 the button disappears ("You have every tank you can buy").

### 4.3 Placing mutants

- `Actions.Tank` puts a mutant into the **first empty unlocked** slot; it is removed from equip first.
  "All N tanks are full — buy another tank in your Lab" when there is none.
- `Actions.Untank` takes it out (it becomes idle).
- A claimed splice child goes into the first free slot automatically.
- A mutant in the Splicer cannot be placed.

### 4.4 Income and the cap

```
income per second = (sum over unlocked slots of power × 0.25) × coinMult
pending cap       = income per second × 8 h        (24 h with the 24h Offline pass)
```

- Every second the server adds one second of income to `pending`, until `pending` reaches the cap.
- **Collect** (HUD button, works on any island) moves `floor(pending)` into coins. The button shows
  a live estimate between syncs.
- The cap uses the *current* income: adding a mutant raises the cap.

> **Code vs handoff:** the handoff calls the 8 h limit an "offline cap". In code it caps uncollected coins at all times: a player who stays online and never presses Collect also stops earning after 8 hours' worth.

### 4.5 Offline earnings

When a player joins (`onPlayerAdded`):

```
elapsed = clamp(now − lastSeen, 0, cap)          cap = 8 h or 24 h
if elapsed > 30 s and income > 0:  pending = min(pending + income × elapsed, income × cap)
```

`lastSeen` is written at every save (every 90 s while playing, and when leaving), so a crash costs
at most about 90 seconds of offline time. The income uses the player's multiplier at the moment
they join (equipped buffs, Fortune, passes, an active boost). The toast reads "While you were away
(h:mm:ss) your tanks made N coins — press Collect!" (`MutantServer.onPlayerAdded`).

> **Check:** the toast shows `income × elapsed` before the cap is applied, so a player who left with coins still uncollected is told they earned more than was actually added to `pending`.

### 4.6 What it looks like in the world

Each player gets one of the 8 labs. The code draws zone-slot mutants standing on 16 pedestals in a
4×4 grid; locked spots are grey and half transparent; each mutant has a name tag with "+N/s"
(`World.refreshPlot`). The art direction replaces this with mutants walking freely in the Mutant
Zone; only that function changes. The UI text still says "tank" and needs new wording.

## 5. Specimens

Always in stock, plain bodies with no traits, no aura and no element (`Config.Specimens`,
`Shop.buySpecimen`). They are splice feedstock and cheap zone-slot fillers.

| Body | Price | Level | Power | Income/s in a slot | Pays back in | Dissolves for |
|---|---|---|---|---|---|---|
| Blob | 60 | 1 | 1 | 0.25 | 4 min | 1 shard |
| Slug | 250 | 1 | 2.5 | 0.625 | 6 min 40 s | 1 shard |
| Crab | 1,500 | 5 | 6 | 1.5 | 16 min 40 s | 2 shards |
| Frog | 8,000 | 12 | 15 | 3.75 | 35 min 33 s | 5 shards |
| Bat | 40,000 | 20 | 40 | 10 | 1 h 6 min | 9 shards |
| Worm | 200,000 | 30 | 100 | 25 | 2 h 13 min | 15 shards |

"Pays back in" is price ÷ income with no coin multiplier. Buying checks the level, the coins and
the inventory limit (80) before charging.

## 6. The Mutant Dealer

Blox Fruits-style rotating stock in the Shop's "Mutant Dealer" tab (`Shop.dealerStock`).

### 6.1 Rotation, seeded by the clock

```
rotation = floor(unix time / 3600)            Config.Dealer.PERIOD = 3600 s
seed     = rotation × 7919 + 1337
```

Every server builds the same stock from the same seed with `Random.new(seed)`, so no messaging
between servers is needed. Stock changes on the hour (UTC). The panel shows "Same stock on every
server · New stock in m:ss". The stock is cached per rotation.

> **Check:** the stock is only identical on servers running the same code and `Config`. During an update, old and new servers can show different Dealer stock in the same hour.

### 6.2 What is in stock

4 slots (`Config.Dealer.SLOTS`). For each slot a rarity is drawn by weight, then a mutant of exactly
that rarity is generated with the Spin tier template (`DNA.fromTier`, see `06_Spin.md`) using the
seeded random generator.

| Rarity | Weight (per slot) |
|---|---|
| Uncommon | 30 |
| Rare | 32 |
| Epic | 22 |
| Legendary | 12 |
| Mythic | 4 |

There are never Commons. Each hour: 15.1% chance of at least one Mythic, 50.2% chance of at least
one Legendary or Mythic.

### 6.3 Price

```
price = floor(power^1.1 × 160 / 10) × 10        Config.Dealer.PRICE_PER_POWER = 160
```

Examples (power ranges from 40,000 generated samples per rarity):

| Rarity | Lowest power → price | Typical power → price | Highest power → price |
|---|---|---|---|
| Uncommon | 3.0 → 530 | 6.0 → 1,140 | 11.8 → 2,410 |
| Rare | 12.0 → 2,460 | 21.6 → 4,690 | 44.6 → 10,410 |
| Epic | 45.0 → 10,530 | 75.0 → 18,470 | 149 → 39,330 |
| Legendary | 150 → 39,610 | 278 → 77,930 | 500 → 148,760 |
| Mythic | 544 → 163,320 | 981 → 312,660 | 2,500 → 874,680 |

The template can produce a Mythic of up to 2,531 power (a Rainbow Worm with an element and the
four best traits), which would cost 886,720.

### 6.4 Buying

`Actions.BuyDealer { slot }`:

- One purchase per slot per player per rotation (`data.dealer.bought`, reset when the rotation
  changes). The card then shows "Bought" with a tick.
- Needs enough coins and room in the inventory; the player gets a copy with a fresh id.
- Buying a Legendary or Mythic is announced to the whole server.

## 7. Crafting

`Actions.Craft` in the Splicer panel ("CRAFT WITH DNA SHARDS"):

| Item | Cost | Config |
|---|---|---|
| Catalyst | 150 DNA Shards | `Config.Crafting.CATALYST_SHARDS` |
| Rainbow Serum | 400 DNA Shards | `Config.Crafting.SERUM_SHARDS` |

Shard values per mutant are in `02_Mutants.md` (1 for a Blob, 41 for a power-500 Mythic).

## 8. Zone gates on the Mutant Simulator

| Zone | Price | Opened by |
|---|---|---|
| Crystal Field | free (open from the start) | — |
| Goo Marsh | 2,500 | the kiosk at the gate (hold 0.3 s) or the Travel menu |
| Treasure Vault | 60,000 | same |

`unlockZone()` checks the coins and that the zone is not already open, then saves it in
`data.zones`.

## 9. Spin coin cost

When there is no free spin and no credit, a spin costs coins (`Config.spinCost`):

```
raw  = 400 × 1.2^(level − 1)
cost = raw rounded down to 2 significant digits
```

| Level | Raw | Cost |
|---|---|---|
| 1 | 400 | 400 |
| 2 | 480 | 480 |
| 3 | 576 | 570 |
| 5 | 829 | 820 |
| 10 | 2,064 | 2,000 |
| 15 | 5,136 | 5,100 |
| 20 | 12,779 | 12,000 |
| 25 | 31,799 | 31,000 |
| 30 | 79,125 | 79,000 |
| 35 | 196,889 | 190,000 |
| 40 | 489,924 | 480,000 |

Why it grows: so coin spins never become spammable late in the game (comment in `Config.Spin`).

## 10. Coin sinks at a glance

| Sink | Price range | Repeats? |
|---|---|---|
| Specimens | 60 – 200,000 | unlimited |
| Mutant Dealer | 530 – about 887,000 | 4 per hour |
| Spins (coins) | 400 – 480,000 | unlimited |
| Zone slots | 500 – 550,376 (943,142 for all 9) | 9 times |
| Zone gates | 2,500 and 60,000 | once each |

There are no other coin sinks in v0.2.

## 11. Simulated pacing

The handoff's simulation (`tools/sim_economy.py`, not included in the source text) gives:

| Milestone | Time | Target |
|---|---|---|
| Lv 5 (Feral Wilds opens) | 8 min | 8–15 min |
| Goo Marsh unlocked | 14 min | 10–25 min |
| Lv 10 | 39 min | 40–75 min |
| Treasure Vault unlocked | 1 h 33 m | 1.5–3 h |
| Lv 20 | 3 h 16 m | 3–5 h |
| Lv 30 | 7 h 11 m | 6–9 h |
| Lv 40 (cap) | 11 h 37 m | 11–16 h |

Run the script again after any change to this document's numbers.
