# 06 — Spin (the Mutant Wheel)

The gacha. One spin gives one mutant of a random rarity tier. Code: `ServerScriptService/MutantServer/Spin`,
`Config.Spin`, `Config.spinCost`, and `DNA.fromTier` for turning a tier into a mutant. The wheel
machine stands in the Splice Lab; the Spin panel is also in the side menu.

A spun mutant goes into the inventory, not into one of the **zone slots (tank slots in code)**; the
player places or equips it from the Mutants panel.

---

## 1. One spin, step by step (`Spin.spin`)

1. **Inventory check.** At 80 mutants the spin is refused before anything is paid:
   "Inventory full (80) — dissolve some mutants".
2. **Payment**, chosen by the server in this order:
   1. the free spin, if 24 hours have passed since the last free spin;
   2. otherwise one spin credit (bought with Robux or from a code);
   3. otherwise coins: `Config.spinCost(level)`; "Not enough coins (N)" if short.
3. **Roll a tier** with the player's luck and the pity rule (sections 3–4).
4. **Build a mutant of exactly that tier** (section 7) and add it to the inventory.
5. `counters.spins` +1. A Legendary, Mythic or Secret result is announced to the whole server, a Divine one
   to every server.
6. The client waits at least 1.1 s ("Spinning…"), then shows the tier banner and the mutant card,
   plus a toast "Pity guarantee triggered!" if pity forced the result (`UI.spin` in the client).

## 2. Tiers

`Config.Spin.Tiers`. The tier order matches `Config.Rarities`, so tier 4 is Epic in both lists.

| # | Tier | Base weight (= base %) | Bodies | Traits | Element chance | Aura range |
|---|---|---|---|---|---|---|
| 1 | Common | 45 | Blob, Beetle, Rat, Slug | 0–1 | 0% | Normal |
| 2 | Uncommon | 27 | Slug, Scorpion, Crab, Spider | 0–2 | 20% | Normal |
| 3 | Rare | 16 | Crab, Spider, Frog, Mantis | 1–2 | 40% | Normal–Gold |
| 4 | Epic | 8 | Frog, Mantis, Shark, Bat, Wolf | 1–3 | 60% | Normal–Gold |
| 5 | Legendary | 3.2 | Bat, Wolf, Worm, Yeti | 2–3 | 80% | Gold–Diamond |
| 6 | Mythic | 0.7 | Worm, Yeti, Kraken, Griffin | 3–4 | 100% | Diamond–Rainbow |
| 7 | Secret | 0.09 | Hydra, Kitsune, Unicorn, Dragon | 3–4 | 100% | Rainbow–Shadow |
| 8 | Divine | 0.01 | Reaper, Golem, Demon, Angel | 4 | 100% | Shadow |

v0.3 added the Secret and Divine rows and took 0.1 from Mythic, so the weights still add up to 100. The
spin never gives Celestial, Cosmic, Eternal or Glitched. Luck multiplies every tier from Epic up
(4–8). The tables below were worked out for the six v0.2 tiers and are kept for reference. See
`design/specs/Rarity_Tiers_and_Bodies.md` section 5.

The base weights add up to exactly 100. No spin can give a Shadow or Cosmic aura.

## 3. How luck changes the weights

`Spin.weights(luck)`: the weights of **Epic and better** (tier ≥ `PITY_TIER` = 4) are multiplied
by `(1 + luck)`. The lower three tiers are unchanged. Then each tier's chance is its weight divided
by the total.

```
weight(tier) = baseWeight × (1 + luck)    for Epic, Legendary, Mythic
weight(tier) = baseWeight                 for Common, Uncommon, Rare
```

Luck comes from Fortune (+0.003 per point), Luck buffs from equipped mutants (ExtraEyes +0.03,
Crystal +0.06, capped at 0.6) and VIP (+0.1) (`Progression.luck`).

| Luck | Example | Common | Uncommon | Rare | Epic | Legendary | Mythic | Epic or better |
|---|---|---|---|---|---|---|---|---|
| 0 | new player | 45.00% | 27.00% | 16.00% | 8.00% | 3.20% | 0.80% | 12.00% |
| 0.1 | VIP only | 44.47% | 26.68% | 15.81% | 8.70% | 3.48% | 0.87% | 13.04% |
| 0.25 | | 43.69% | 26.21% | 15.53% | 9.71% | 3.88% | 0.97% | 14.56% |
| 0.351 | all 117 points in Fortune | 43.18% | 25.91% | 15.35% | 10.37% | 4.15% | 1.04% | 15.56% |
| 0.5 | | 42.45% | 25.47% | 15.09% | 11.32% | 4.53% | 1.13% | 16.98% |
| 0.811 | highest reachable (Fortune 117 + 4 equipped luck mutants + VIP) | 41.01% | 24.61% | 14.58% | 13.20% | 5.28% | 1.32% | 19.80% |

## 4. Pity

`Config.Spin.PITY = 40`, `PITY_TIER = 4` (Epic).

- `data.spin.pity` counts spins in a row without an Epic or better.
- When `pity + 1 >= 40`, that is on the 40th such spin, the roll is **forced**: Common, Uncommon and
  Rare get weight 0, so the result is Epic, Legendary or Mythic in the ratio 8 : 3.2 : 0.8 (66.7%,
  26.7%, 6.7%; luck scales all three equally, so the split does not change).
- Any Epic-or-better result resets the counter to 0; anything else adds 1.
- The panel shows "Epic or better guaranteed within N spins" and a progress bar.

How often pity triggers: the chance of 39 spins in a row without Epic+ is 0.68% at luck 0, 0.43%
with VIP, 0.14% with 117 Fortune.

## 5. The free spin

- One free spin every **24 hours** (`Config.Spin.FREE_COOLDOWN = 86,400 s`), counted from the moment
  the last free spin was used (`data.spin.lastFree`).
- When it is ready it is always used first, even if the player has credits.
- The Spin menu button shows a red dot when it is ready, and the panel shows "Next free spin in
  h:mm:ss" or "Your daily free spin is ready!". A new player's first spin is free.

> **Code vs handoff:** the handoff says "daily free spin". In code it is a 24-hour cooldown from the last use, not a reset at a fixed time of day, so the time drifts later each day if the player is late.

## 6. Robux spin credits and the coin price

| Way to pay | Amount | Source |
|---|---|---|
| Spin credit | 1 per spin | Robux products: 1 Spin (49 Robux, +1 credit), 10 Spins (399 Robux, +10 credits); code RELEASE (+1) |
| Coins | `spinCost(level)` = 400 × 1.2^(level − 1), rounded down to 2 significant digits | see the table in `05_Economy.md` (400 at Lv 1, 2,000 at Lv 10, 12,000 at Lv 20, 480,000 at Lv 40) |

The free spin and credits cost the same at every level; only the coin price grows.

> **Code vs handoff:** the handoff gives the coin price as `400 × 1.2^(level−1)`. The code also rounds it down to two significant digits (Lv 3: 576 → 570; Lv 20: 12,779 → 12,000).

## 7. How a tier becomes a mutant (`DNA.fromTier`)

Design rule 2: rarity is always derived from power, so a "Legendary" result must really have
Legendary power. The tier template alone cannot promise that (a Bat with Gold aura and two weak
traits is only Epic), so the code uses **rejection sampling**:

1. Up to **60 attempts**. Each attempt: pick a body from the tier's list (equal chance); pick a trait
   count in the tier's range (equal chance) and draw that many different traits by rarity weight;
   give a random element with the tier's element chance; pick an aura in the tier's range (equal
   chance). If the resulting power is in the tier's rarity band, return it.
2. **Nudge**, if all 60 attempts missed: add random traits (up to 4), then aura steps, until the
   rarity is high enough (at most 20 steps); then remove traits from the end while it is too high.

How often the first attempt already fits, from 40,000 generated mutants per tier:

| Tier | First attempt fits | Average attempts | Nudge needed | Power seen: lowest / typical / highest |
|---|---|---|---|---|
| Common | 82% | 1.22 | never | 1.0 / 1.25 / 2.9 |
| Uncommon | 81% | 1.24 | never | 3.0 / 6.0 / 11.8 |
| Rare | 69% | 1.46 | never | 12.0 / 21.6 / 44.6 |
| Epic | 59% | 1.71 | never | 45.0 / 75.0 / 149 |
| Legendary | 62% | 1.61 | never | 150 / 278 / 500 |
| Mythic | 100% | 1.00 | never | 544 / 981 / 2,500 |

Because 60 misses in a row are practically impossible (at a 59% hit rate the chance is under 10⁻²³),
the spin banner (the rolled tier) and the card colour (rarity from power) always agree in practice.

The same function generates Mutant Dealer stock (with a clock-seeded generator, `05_Economy.md`) and
the Legendary boss drop (`08_Combat.md`).

What a spin is worth in DNA Shards if dissolved, at luck 0: about **4.6 shards** on average
(1 for a Common, 2.4 Uncommon, 6.2 Rare, 13.4 Epic, 29.1 Legendary, 61.8 Mythic).

## 8. Odds disclosure

Design rule 5 and Roblox policy: paid random items show their odds before purchase.

- `Spin.odds(player, data)` computes each tier's percentage with the player's **current luck** and
  sends it in every full state (`Spin.state`), refreshed at least every 30 s.
- The Spin panel shows a header "ODDS (with your luck +N%)" and six tiles with two decimals
  (for example "Mythic 0.80%"), above the Spin button and the 1 Spin / 10 Spins Robux buttons.
- A hint explains: "Odds are shown before every spin and include your current luck. Fortune stat,
  VIP and some traits raise luck. The coin price rises with your level; Robux spins and the daily
  free spin don't."
- The tiles show luck but not pity; the pity counter is shown separately.

> **Check:** the Store panel also sells 1 Spin and 10 Spins, and shows no odds there. The odds are only on the Spin panel. Showing them (or a link to them) next to the Store buttons would be safer for the policy.

## 9. Summary of the numbers

| Setting | Value | Config |
|---|---|---|
| Coin price base / growth | 400 / ×1.2 per level | `COST_BASE`, `COST_GROWTH` |
| Free spin cooldown | 24 h | `FREE_COOLDOWN` |
| Pity | 40 spins | `PITY` |
| Pity tier and luck threshold | Epic (4) | `PITY_TIER` |
| Rejection sampling attempts | 60 | in `DNA.fromTier` |
| Announcement | Legendary and Mythic | `Spin.spin` |
