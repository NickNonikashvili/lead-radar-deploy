# 02 — Mutants

What a mutant is, how strong it is, what it does when equipped, and how it is named. The maths
lives in `ReplicatedStorage/MutantShared/DNA` and every number in `Config`. The same `DNA` module
runs on the server and on the client, so the numbers shown in the UI are the numbers the server uses.

Mutants can be in one of four places: **equipped** (they follow the player), in a **zone slot
(tank slot in code)** where they earn coins, in the **Splicer**, or **idle** in the inventory.
After this line, "zone slot" means tank slot.

---

## 1. The DNA record

A mutant is a plain table, safe to save and to send over the network (`DNA.new()`):

| Field | Type | Meaning |
|---|---|---|
| `id` | string | Unique id, `"<userId>-<unix time>-<counter>-<random 1000–9999>"` (`DNA.newId`). Dealer stock uses `"dealer-<rotation>-<slot>"` until bought; the bought copy gets a fresh id (`DNA.clone`). |
| `body` | string | One of the 32 bodies in section 4 (`Blob` … `Glitch`). |
| `traits` | list of strings | 0 to 4 trait names, in the order they were gained (`Config.MAX_TRAITS = 4`). |
| `aura` | integer 1–6 | Index into `Config.Auras` (1 = Normal … 6 = Cosmic). |
| `element` | string or nil | `Water`, `Fire`, `Acid`, `Lightning`, or none. |
| `born` | unix time | When this copy was created. Not used by any rule. |

Two other shapes exist:

- **Compact form** (`DNA.compact` / `DNA.expand`): `{ id, b, t, a, e }`. Used in the `Pets`
  player attribute so every client can draw everyone's pets.
- **Client list** (`fullState` in `MutantServer`): `id, body, traits, aura, element` plus `where`
  (`"equipped"`, `"tank"`, `"splicer"` or nil for idle). `born` is not sent.

## 2. Power

Power is the single strength number. Pet damage, zone-slot income, Dealer price, splice time,
dissolve value and rarity all derive from it.

```
power = bodyPower × (1 + sum of trait mults) × auraMult × elementBonus
elementBonus = 1.25 if the mutant has an element, else 1      (Config.ELEMENT_POWER_BONUS = 0.25)
```

Lives in `DNA.power()`. An unknown body gives power 0; an unknown trait adds nothing.

| Example | Calculation | Power | Rarity |
|---|---|---|---|
| Starter Blob | 1 × 1 × 1 × 1 | 1 | Common |
| Starter Slug | 2.5 × 1 × 1 × 1 | 2.5 | Common |
| Slug + ExtraEyes | 2.5 × 1.20 | 3.0 | Uncommon (exactly on the line) |
| Gold Fire Spikes Frog (Glow, Spikes) | 15 × 1.65 × 1.8 × 1.25 | 55.7 | Epic |
| Rainbow Fire Wings Worm (Void, Giant, Crystal, Wings) | 100 × 4.05 × 5 × 1.25 | 2,531 | Secret |
| Strongest shop body: Cosmic Worm with element and the 4 best traits | 100 × 4.05 × 13 × 1.25 | 6,581 | Divine |
| Strongest possible: Cosmic Glitch with element and the 4 best traits | 250,000 × 4.05 × 13 × 1.25 | 16,453,125 | Glitched |

## 3. Rarity bands

Rarity is derived from power alone, everywhere (`DNA.rarityIndex`, `Config.Rarities`). A mutant
gets the highest band whose minimum it reaches. This is design rule 2: labels never lie.

| # | Rarity | Power from | Power below |
|---|---|---|---|
| 1 | Common | 0 | 3 |
| 2 | Uncommon | 3 | 12 |
| 3 | Rare | 12 | 45 |
| 4 | Epic | 45 | 150 |
| 5 | Legendary | 150 | 500 |
| 6 | Mythic | 500 | 1,500 |
| 7 | Secret | 1,500 | 4,500 |
| 8 | Divine | 4,500 | 12,000 |
| 9 | Celestial | 12,000 | 30,000 |
| 10 | Cosmic | 30,000 | 75,000 |
| 11 | Eternal | 75,000 | 200,000 |
| 12 | Glitched (shown as `?@$73.gndkx!`) | 200,000 | no limit (max possible 16,453,125) |

v0.3 grew the list from 6 to 12 tiers. The first six minimums did not change. Colours, card
effects and the scrambled Glitched name are in `design/specs/Rarity_Tiers_and_Bodies.md`.

## 4. Bodies

`Config.Bodies` and `Config.BodyOrder`. In a splice the child always takes the body with the higher
body power, and may then **mutate** one tier up (see `03_Splicing.md` section 3.1).

v0.3 has 32 bodies, at least one in every tier. A plain body sits at the bottom of its tier:

| Tier | Bodies (power) |
|---|---|
| Common | Blob 1, Beetle 1.5, Rat 2, Slug 2.5 |
| Uncommon | Scorpion 4, Crab 6, Axolotl 8, Spider 10 |
| Rare | Frog 15, Mantis 22, Shark 30, Bat 40 |
| Epic | Wolf 60, Worm 100, Yeti 130 |
| Legendary | Kraken 180, Griffin 280, Hydra 420 |
| Mythic | Kitsune 600, Unicorn 850, Dragon 1,200 |
| Secret | Reaper 1,800, Golem 2,600, Demon 3,600 |
| Divine | Angel 5,500, Phoenix 8,000 |
| Celestial | Moonmoth 14,000, Starwhale 20,000 |
| Cosmic | Leviathan 35,000, Sentinel 50,000 |
| Eternal | Ouroboros 90,000 |
| Glitched | Glitch 250,000 |

The specimen shop sells these:

| Body | Power | Model shape | Specimen price | Specimen level |
|---|---|---|---|---|
| Blob | 1 | ooze | 60 | 1 |
| Beetle | 1.5 | beetle | 100 | 1 |
| Rat | 2 | rat | 150 | 1 |
| Slug | 2.5 | sea-slug | 250 | 1 |
| Scorpion | 4 | scorpion | 700 | 3 |
| Crab | 6 | crab | 1,500 | 5 |
| Spider | 10 | spider | 4,000 | 8 |
| Frog | 15 | poison-dart frog | 8,000 | 12 |
| Mantis | 22 | mantis | 16,000 | 14 |
| Shark | 30 | land shark | 25,000 | 17 |
| Bat | 40 | vampire bat | 40,000 | 20 |
| Wolf | 60 | dire wolf | 90,000 | 25 |
| Worm | 100 | sandworm | 200,000 | 30 |

The other bodies come from body mutation, the spin, bosses and VIP (Axolotl). The full list,
with each body's look, is in `design/specs/Rarity_Tiers_and_Bodies.md` section 3.

## 5. Traits (all 12)

`Config.Traits`. **Mult** adds to the power multiplier. **Rarity weight** is how often the trait is
picked when a random new trait is rolled (`DNA.randomTrait`): the chance is the weight divided by
the total weight of the traits the mutant does not have yet. The percentage column is for a mutant
with no traits (total weight 324). The **equip buff** only works while the mutant is equipped.

| Trait | Mult | Rarity weight | Chance (no traits yet) | Equip buff | Shown in UI as | Model |
|---|---|---|---|---|---|---|
| Tiny | +0.10 | 40 | 12.3% | speed +1 | +1 speed | whole model scaled ×0.7 |
| Horns | +0.15 | 50 | 15.4% | punch +0.08 | +8% punch | two horns on the head |
| ExtraEyes | +0.20 | 45 | 13.9% | luck +0.03 | +3% luck | three extra eyes |
| Tail | +0.22 | 38 | 11.7% | speed +2 | +2 speed | three-ball tail |
| Slime | +0.25 | 35 | 10.8% | regen +1 | +1 HP/s | glassy body, three drips |
| Glow | +0.30 | 30 | 9.3% | coins +0.04 | +4% coins | neon core and a point light |
| Spikes | +0.35 | 25 | 7.7% | punch +0.12 | +12% punch | four back spikes |
| Fungus | +0.40 | 20 | 6.2% | xp +0.08 | +8% XP | three mushrooms |
| Wings | +0.45 | 18 | 5.6% | double jump | double jump | two wings |
| Crystal | +0.60 | 12 | 3.7% | luck +0.06 | +6% luck | glassy body, four crystal shards |
| Giant | +0.80 | 8 | 2.5% | max health +40 | +40 max HP | model scaled ×1.45 |
| Void | +1.20 | 3 | 0.9% | coins +0.12 | +12% coins | dark neon body, purple particles |

The four strongest traits (Void, Giant, Crystal, Wings) add +3.05 together, so the best possible
trait multiplier is ×4.05.

## 6. Auras

`Config.Auras`. The aura multiplies power. In a splice the child keeps the higher aura of its two
parents and may climb one step (`03_Splicing.md`).

| Index | Aura | Power mult | Highlight on model | Sparkle particles |
|---|---|---|---|---|
| 1 | Normal | ×1 | none | no |
| 2 | Gold | ×1.8 | yes, gold | no |
| 3 | Diamond | ×3 | yes, light blue | yes |
| 4 | Rainbow | ×5 | yes, pink | yes |
| 5 | Shadow | ×8 | yes, purple | yes |
| 6 | Cosmic | ×13 | yes, cyan | yes |

`MutantFactory.build` adds a `Highlight` for any aura above Normal, and a sparkle `ParticleEmitter`
in the aura colour when `particles = true` (Diamond and above), unless effects are switched off
(UI thumbnails).

## 7. Elements and the cycle

`Config.Elements`. Each element beats the next one in the cycle:

```
Water > Fire > Acid > Lightning > Water
```

| Element | Beats | Loses to | Equip buff | Shown as |
|---|---|---|---|---|
| Water | Fire | Lightning | regen +1.5 | +1.5 HP/s |
| Fire | Acid | Water | punch +0.15 | +15% punch |
| Acid | Lightning | Fire | coins +0.08 | +8% coins |
| Lightning | Water | Acid | speed +3 | +3 speed |

Any element also gives +25% power (section 2).

**Advantage numbers** (`DNA.elementFactor(attacker, defender)`): ×1.5 against the element you beat
(`Config.ELEMENT_ADVANTAGE`), ×0.75 against the element that beats you
(`Config.ELEMENT_DISADVANTAGE`), ×1 otherwise or when either side has no element.

| Attacker ↓ / Defender → | Water | Fire | Acid | Lightning | none |
|---|---|---|---|---|---|
| Water | 1 | **1.5** | 1 | 0.75 | 1 |
| Fire | 0.75 | 1 | **1.5** | 1 | 1 |
| Acid | 1 | 0.75 | 1 | **1.5** | 1 |
| Lightning | **1.5** | 1 | 0.75 | 1 | 1 |
| none | 1 | 1 | 1 | 1 | 1 |

In v0.2 the factor is used in one place only: pet damage against enemies (`Pets.damageAgainst`).
Punches and enemy attacks ignore elements. Water and Acid are neutral to each other, as are Fire
and Lightning.

## 8. Equip buffs: kinds and caps

`DNA.buffs(list)` adds up the trait buffs and element buffs of every equipped mutant, then caps
each kind (`Config.BuffCaps`). The result is stored in the session and refreshed on every full
sync (`Progression.refreshBuffs`).

| Kind | What it does | Cap | Max reachable with 4 equipped | Max with 3 equipped |
|---|---|---|---|---|
| speed | + studs/s walk speed (base 16) | 12 | 24 → capped at 12 | 18 → 12 |
| luck | + luck (spin odds, drops) | 0.6 | 0.36 | 0.27 |
| coins | + coin multiplier | 1.0 | 0.96 | 0.72 |
| xp | + XP multiplier | 0.6 | 0.32 | 0.24 |
| punch | × (1 + punch) on punch damage | 1.0 | 1.40 → capped at 1.0 | 1.05 → 1.0 |
| health | + max health | 400 | 160 | 120 |
| regen | + HP per second | 10 | 10 | 7.5 |
| doubleJump | true if any equipped mutant has Wings | — | — | — |

"Max reachable" assumes each equipped mutant carries every trait of that kind plus the matching
element (for example luck: ExtraEyes + Crystal = 0.09 per mutant). A mutant has at most 4 traits,
so it cannot carry all of these at once.

> **Check:** the caps for luck (0.6), coins (1.0), xp (0.6) and health (400) can never be reached; the most 4 equipped mutants can give is 0.36, 0.96, 0.32 and 160.

How the totals are used: see `04_Progression.md` (multipliers, health, speed, double jump).

## 9. Income per mutant

A mutant in a zone slot earns (`DNA.income`):

```
income per second = power × 0.25        (Config.TANK_INCOME_PER_POWER)
```

The player's coin multiplier is applied on top of the sum of all zone slots (`05_Economy.md`).

| Mutant power | Coins/s | Coins/hour | 8 h cap | 24 h cap (pass) |
|---|---|---|---|---|
| 1 (Blob) | 0.25 | 900 | 7,200 | 21,600 |
| 2.5 (Slug) | 0.625 | 2,250 | 18,000 | 54,000 |
| 10 | 2.5 | 9,000 | 72,000 | 216,000 |
| 50 | 12.5 | 45,000 | 360,000 | 1,080,000 |
| 200 | 50 | 180,000 | 1,440,000 | 4,320,000 |

## 10. Names and number formatting

**Display name** (`DNA.displayName`): aura name (only if above Normal), then element, then the
**last** trait in the list, then the body. Examples: "Blob", "Horns Slug", "Gold Fire Spikes Frog",
"Cosmic Acid Wings Worm". Two mutants with different trait lists can share a name.

**Numbers:**

| Function | Rule | Examples |
|---|---|---|
| `DNA.short(n)` | Under 1,000: whole number, or one decimal if under 10 and not whole. From 1,000: two decimals with trailing zeros removed and a suffix K, M, B, T, Qa, Qi. | 2.5 → "2.5", 42 → "42", 1,234 → "1.23K", 2,000,000 → "2M" |
| `DNA.comma(n)` | Whole number with thousands separators | 1234567 → "1,234,567" |
| `DNA.clock(s)` | "m:ss", or "h:mm:ss" from one hour | 75 → "1:15", 3725 → "1:02:05" |

Cards show power with a lightning icon and `DNA.short`, coloured by rarity.

## 11. Inventory limit

`Config.INVENTORY_LIMIT = 80` mutants in total, counting equipped, zone-slot and splicing ones.

| Way to get a mutant | What happens at 80 |
|---|---|
| Buy a specimen or a Dealer mutant | Refused: "Inventory full (80) — dissolve some mutants". No coins taken. |
| Spin | Refused before paying. |
| Claim a splice | Always fits: the two parents are removed before the child is added. |
| Boss Legendary drop | Lost without a message (see `08_Combat.md`). |

## 12. Dissolving and DNA Shards

Dissolving destroys a mutant and gives **DNA Shards** (`DNA.dissolveValue`):

```
shards = max(1, floor(power ^ 0.6))
```

| Power | Example | Shards |
|---|---|---|
| 1 – 2.9 | Blob, Slug | 1 |
| 6 | Crab | 2 |
| 15 | Frog | 5 |
| 40 | Bat | 9 |
| 100 | Worm | 15 |
| 150 | Legendary floor | 20 |
| 500 | Mythic floor | 41 |
| 2,531 | Rainbow Worm with the 4 best traits | 110 |
| 6,581 | strongest possible | 195 |

Rules (`Actions.Dissolve`, `Actions.DissolveBelow`):

- A mutant in the Splicer cannot be dissolved. An equipped or zone-slot mutant can; it is removed
  from its place first.
- The last remaining mutant cannot be dissolved.
- **Bulk dissolve** removes every *idle* mutant (not equipped, not in a zone slot, not splicing) at or
  below a rarity, always keeping at least one mutant. The server accepts rarity 1–3 (up to Rare);
  the Mutants panel offers two buttons, "Dissolve idle Commons" and "Dissolve idle ≤ Uncommon",
  each with a tap-again confirmation.

Shards are spent on crafting: a Catalyst costs 150 shards, a Rainbow Serum 400
(`Config.Crafting`, see `03_Splicing.md`).

## 13. Collection record ("dex")

Every time a mutant is added (shop, Dealer, spin, splice, boss drop) or its aura changes (Serum),
`PlayerData.recordDex` marks its body, traits, aura and element as discovered. There are 28 entries
(6 bodies, 12 traits, 6 auras, 4 elements). A new player starts with Blob, Slug and Normal. The
record is saved and sent to the client, but no panel shows it yet.
