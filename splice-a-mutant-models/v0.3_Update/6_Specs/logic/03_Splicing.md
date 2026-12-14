# 03 — Splicing

Splicing is the game's own mechanic: two parent mutants go into the Splicer and, after a timer,
one child comes out. The maths is in `DNA.splice()`; the server actions are `Actions.StartSplice`,
`Actions.ClaimSplice`, `Actions.Rush` and `Actions.UseSerum` in `MutantServer`; all chances are in
`Config.Splice`.

A newborn child is dropped into a free **zone slot (tank slot in code)**; "zone slot" is used below.

---

## 1. The rule that must never break

From the handoff (design rule 1) and the comment above `Config.Splice`:

> A splice never makes things worse. The gamble is upside only: a new trait, an aura climb, a new
> element.

*Why:* the first draft let traits and auras go down. A simulation showed players' best mutant
ending with no traits after 1,300 splices, which kills the game. The one exception is trait
overflow (section 3.2), and the UI warns about it before the player presses Start.

## 2. Starting a splice

`Actions.StartSplice` with payload `{ a, b, catalyst, essence }` checks, in order:

| Check | Message if it fails |
|---|---|
| `a` and `b` are two different id strings | "Pick two different mutants" |
| Both exist in the player's save | "Mutant not found" |
| Neither is already in the Splicer | "One of them is already splicing" |
| Fewer running splices than splicer slots | "Your Splicer is busy" |
| If a Catalyst is asked for, the player owns one | "You have no Catalyst" |
| If an essence is asked for, it is a real element and the player owns one | "Unknown essence" / "You have no X Essence" |

Then the server rolls the child immediately (`DNA.splice`), takes the Catalyst (unless it was not
needed, see 3.3) and the essence, removes both parents from their places (equipped or zone slot),
and stores the splice: `{ a, b, finish = now + duration, child, info }`.

The parents stay in the save, marked "In the Splicer", until the splice is claimed. While a parent
is splicing it cannot be equipped, put in a zone slot or dissolved. If the player splices an
equipped mutant, its pet and buffs are gone until the child is equipped.

## 3. How the child is made (`DNA.splice`, in order)

### 3.1 Body: the parent with the stronger body

The child takes the body with the higher **body** power (Blob 1 … Worm 100). On a tie, parent A's body.

> **Code vs handoff:** the handoff says "the stronger parent's body" and "the stronger parent's element". In code "stronger" means the higher *body* power, not the higher total power: a Cosmic Frog (power 195+) spliced with a plain Bat (40) gives a Bat-bodied child.

This never lowers power, because the body multiplier can only go up.

**Body mutation (v0.3).** After the body is picked, one roll may swap it for a random body of the
next tier up. The base chance is 6% for Common–Epic bodies, 4% for Legendary–Mythic, 2.5% for
Secret–Divine, 1.5% for Celestial–Cosmic and 1% for Eternal (which mutates into the Glitch body). It
doubles when both parents have the same body and is multiplied by (1 + luck), with luck counted up
to 1. Catalysts do not change it. The cap is 25%. Separately, any splice has a 1-in-250,000 chance to give a Glitch body. The roll is made in
`StartSplice` with the rest of the child, so it can't be re-rolled. It sets `info.bodyMutated`, and
the reveal plays its big version. Full rules: `design/specs/Rarity_Tiers_and_Bodies.md` section 4.

### 3.2 Traits: the union of both parents

All traits of both parents, without duplicates, in order (A's first, then B's new ones).

- If the union has 4 traits or fewer, the child gets all of them. Nothing is lost.
- If the union has more than 4 (**overflow**), 4 survivors are picked **uniformly at random** from
  the union and the rest are dropped. `info.overflow = true`.

`DNA.previewOverflow(a, b)` returns how many traits would be dropped; the Splicer panel shows it
before the player starts (section 9).

> **Check:** overflow keeps 4 random traits, not the 4 strongest, so it can make the child weaker than the stronger parent (example 3 below: only a 1 in 70 chance to keep all four of the best parent's traits). Keeping the strongest 4 would honour rule 1 fully.

### 3.3 A new trait

**Without a Catalyst:** if the child has fewer than 4 traits, it rolls for one more trait. The chance
depends on how many traits it has *after* the union (`Config.Splice.NEW_TRAIT_CHANCE`, index =
trait count + 1):

| Traits after the union | New-trait chance |
|---|---|
| 0 | 35% |
| 1 | 25% |
| 2 | 15% |
| 3 | 10% |
| 4 | 0% (no roll) |

The new trait is drawn by rarity weight from the traits the child does not have (`DNA.randomTrait`;
weights in `02_Mutants.md`). `info.mutated = true`.

**With a Catalyst** (the normal roll above is skipped):

| Child's traits | What the Catalyst does | Catalyst used? |
|---|---|---|
| Fewer than 4 | Adds one random new trait (by rarity weight). Guaranteed. | Yes |
| 4, and a stronger trait exists that it does not have | Replaces the weakest trait (lowest mult) with a **strictly stronger** trait not already present, picked uniformly at random. | Yes |
| 4, and no stronger trait is missing | Nothing changes. | No: refunded, toast "Catalyst refunded — nothing better to roll" |

> **Check:** on a full mutant the Catalyst picks the replacement uniformly, not by rarity weight. On a mutant with Tiny, Horns, ExtraEyes and Tail, 8 stronger traits are missing, so Void comes up 1 time in 8 (12.5%), against under 1% for a normal weighted roll. Catalysts (49 Robux each) become the easy route to Void.

### 3.4 Aura: never lower, small chance to climb

The child starts with the **higher** aura of the two parents. Then it may climb one step
(`Config.Splice.AURA_UPGRADE_CHANCE`, index = that aura):

| From | To | Climb chance per splice | Expected splices |
|---|---|---|---|
| Normal | Gold | 8% | 12.5 |
| Gold | Diamond | 2% | 50 |
| Diamond | Rainbow | 0.5% | 200 |
| Rainbow | Shadow | 0.12% | 833 |
| Shadow | Cosmic | 0.03% | 3,333 |
| Cosmic | — | no roll | — |

`info.upgraded = true` when it climbs. Luck does not affect the trait, aura or element rolls. It only
affects body mutation (3.1).

### 3.5 Element

1. If an **essence** was used, the child gets that element, even if both parents had another one.
2. Otherwise it gets the element of the parent with the stronger body; if that parent has none, the
   other parent's element.
3. If neither parent has an element (and no essence), a **4%** chance (`NEW_ELEMENT_CHANCE`) gives
   a random element, each of the four equally likely.

`info.newElement = true` when the child's element is one neither parent had. An element always adds
+25% power, so changing it with an essence never lowers power.

### 3.6 Duration

The splice time is computed from the finished child's power (`DNA.spliceDuration`):

```
duration = floor( clamp( 30 + sqrt(childPower) × 8 , 30 , 600 ) )   seconds
           Config.Splice.MIN_DURATION = 30, DURATION_SCALE = 8, MAX_DURATION = 600
```

| Child power | Example | Duration |
|---|---|---|
| 1 | plain Blob | 38 s |
| 2.5 | plain Slug | 42 s |
| 6 | plain Crab | 49 s |
| 15 | plain Frog | 60 s |
| 40 | plain Bat | 80 s |
| 100 | plain Worm | 110 s (1:50) |
| 150 | Legendary floor | 127 s (2:07) |
| 500 | Mythic floor | 208 s (3:28) |
| 1,000 | | 282 s (4:42) |
| 2,000 | | 387 s (6:27) |
| 5,000 | | 595 s (9:55) |
| 5,077 or more | | 600 s (10:00, the cap) |
| 6,581 | strongest possible | 600 s |

> **Code vs handoff:** the handoff says "30 s to 10 min". Because 30 s is *added* to `sqrt(power) × 8`, the shortest real splice is 38 s (a plain Blob child); the 30 s minimum is never reached.

## 4. Results are rolled at the start

The whole child (body, traits, aura, element, new id) and the `info` flags are decided inside
`StartSplice` and saved in `data.splices`. Claiming only hands over what is stored, so leaving,
rejoining or rushing cannot re-roll it (design rule 7). The client never sees the child before it is
claimed: the state sends only `{ index, a, b, finish }`, and the panel shows "Slug × Blob → ???".

## 5. Claiming

`Actions.ClaimSplice { index }` works once `now >= finish`:

1. Both parents are deleted.
2. The child is added (always fits: two out, one in) and recorded in the collection record.
3. `counters.splices` +1 and quest progress for "Complete 3 splices".
4. XP: `15 + sqrt(childPower) × 4` before XP multipliers (22 XP for a Horns Slug, 104 for a power-500 child).
5. The child goes into the first free unlocked zone slot, so it starts earning. If all are full it
   stays idle in the inventory.
6. A Legendary, Mythic or Secret child is announced to the whole server. Divine and up are announced
   to every server.

The client shows a banner with the rarity and a toast "Born: <name> (power)" plus "New trait!",
"Aura up!" and "New element!" when the flags are set.

## 6. Catalyst, Essence, Rainbow Serum

| Item | What it does | How to get it |
|---|---|---|
| **Catalyst** | Guaranteed new trait, or a stronger swap on a full mutant (3.3). One per splice. | 1 in the starting save; craft for 150 DNA Shards; Big Goo 35%, The Abomination 100%; code SPLICE; Robux product (49) |
| **Essence** (one per element) | Forces the child's element (3.5). One per splice. | Enemy drops (22% × (1 + luck), the enemy's element, random for Lab Rat); bosses (2 Acid / 3 random); Robux Essence Pack (79) = 3 random |
| **Rainbow Serum** | Used on any mutant from the Mutants panel: aura +1 step, up to Cosmic (`Actions.UseSerum`). Not part of a splice. | Craft for 400 DNA Shards only |

> **Check:** `UseSerum` does not check whether the mutant is in the Splicer. The Mutants panel hides the button there, but a direct request would spend a Serum on a parent that is about to be deleted.

> **Check:** the Serum raises the aura one step every time, all the way to Cosmic. For 400 shards it skips the 0.03% Shadow-to-Cosmic climb (about 3,333 splices). Shards come from dissolving, including mutants won with Robux spins (about 4.6 shards per spin at base luck, so about 87 spins per Serum).

## 7. Rush and Instant Splice

- `Actions.Rush { index }`: spends one **Instant Splice** (`data.rushes`) to set a running splice's
  finish time to now. Refused if it is already done or the player has none.
- The Robux product **Instant Splice** (25) adds one, then immediately uses it on the oldest splice
  that is still running (the first one in the list). If nothing is running, it is kept for later.
- The Splicer panel shows "Finish now (n)" when the player has Instant Splices, and otherwise a
  "Finish now" button that opens the Robux purchase.
- There is no free source of Instant Splices in v0.2.

## 8. Splice slots and the Triple Splicer pass

| | Running splices at once | Where |
|---|---|---|
| Default | 1 | `Config.Splice.SLOTS = 1` |
| With the **Triple Splicer** pass (199 Robux) | 3 | `splicerSlots()` in `MutantServer` (the 3 is written there, not in Config) |

The panel shows "Slots n/m" and the Start button reads "Splicer busy" when all slots are used.

## 9. The Splicer panel and its warning

When two parents are picked, the panel previews the result (client `Panels.Splicer`):

- Body, aura "(never lower)", element (or the chosen essence), and the new-trait chance.
- Either "Every trait carries over" (with a tick) or, in red, "N trait(s) will be lost at random (max 4)"
  (with a warning sign).
- Hint: "splice your best mutant with a cheap one — it keeps everything the best one has."

There is no extra confirmation step: the warning is a line in the preview. After starting, an
overflow also gives the toast "Some traits were lost — more than 4 in total".

> **Check:** the preview's new-trait chance counts both parents' traits added together (capped at 4), not the union. When the parents share traits it shows a lower chance than the real one (example 2 shows 0% but the real chance is 10%). With a Catalyst it always shows 100%, even on a full mutant where the Catalyst may only swap or be refunded.

## 10. Worked examples

### Example 1: the first splice (Slug + Blob, with the starting Catalyst)

| Step | Result |
|---|---|
| Body | Slug (2.5 beats 1) |
| Traits | union is empty; the Catalyst adds one by weight (Horns most likely, 15.4%) |
| Aura | Normal; 8% chance to climb to Gold |
| Element | neither parent has one: 4% chance of a random element |
| Child if it rolls Horns only | 2.5 × 1.15 = **2.875**, Common; duration floor(30 + 1.696 × 8) = **43 s**; claim XP 15 + 6.8 = **22** |
| Same child if the aura also climbs | 2.875 × 1.8 = 5.18, Uncommon; 48 s |
| Without the Catalyst | 35% chance of a trait; otherwise a plain Slug, 42 s |

### Example 2: a mid-game splice with an essence

Parent A: Gold Fire Frog with Glow and Spikes (15 × 1.65 × 1.8 × 1.25 = 55.7, Epic).
Parent B: Crab with Spikes and Wings (6 × 1.80 = 10.8, Rare). Water Essence used, no Catalyst.

| Step | Result |
|---|---|
| Body | Frog (15 beats 6) |
| Traits | union Glow, Spikes, Wings = 3 (Spikes counted once); no overflow |
| New trait | 10% (3 traits) |
| Aura | Gold; 2% chance of Diamond |
| Element | Water, forced by the essence; "New element!" because neither parent was Water |
| Child, no luck | 15 × 2.10 × 1.8 × 1.25 = **70.9**, Epic; **97 s**; claim XP 49 |
| If it also gains Tiny | 74.3, 98 s |
| If the aura climbs instead | 15 × 2.10 × 3 × 1.25 = 118.1, Epic; 116 s |
| UI preview | shows "New trait chance: 0%" because it adds 2 + 2 traits; the real chance is 10% |

### Example 3: an overflow (why the warning matters)

Parent A: Rainbow Fire Worm with Void, Giant, Crystal, Wings (100 × 4.05 × 5 × 1.25 = 2,531).
Parent B: Blob with Tiny, Horns, ExtraEyes, Tail (1 × 1.67 = 1.67).

| Step | Result |
|---|---|
| Body | Worm |
| Traits | union of 8 → overflow; the panel warns "4 trait(s) will be lost at random"; 4 survivors picked at random out of 70 possible sets |
| New trait | none (child has 4) |
| Aura / element | Rainbow (0.12% to Shadow) / Fire |
| Best case (1 in 70, 1.4%) | keeps A's four: 2,531, 432 s |
| Worst case (1 in 70) | keeps B's four: 100 × 1.67 × 6.25 = **1,044**, 288 s |
| Average | each trait survives half the time: about 1,788 |
| With a Catalyst | swaps the weakest survivor for a stronger missing trait; if the survivors are exactly A's four, nothing is stronger and the Catalyst is refunded |

Lesson for players and for the tutorial: feed a full-trait mutant only with plain specimens.

## 11. How long does Cosmic take?

The handoff estimates "Cosmic ≈ 3 weeks". Expected splices per climb come from section 3.4. The
times below use an example Worm with traits worth +2.0 and an element, at each aura (power 375,
675, 1,125, 1,875, 3,000), with one splice at a time and no breaks.

| Climb | Chance | Expected splices | Splice time | Expected non-stop time |
|---|---|---|---|---|
| Normal → Gold | 8% | 12.5 | 184 s | 0.6 h |
| Gold → Diamond | 2% | 50 | 237 s | 3.3 h |
| Diamond → Rainbow | 0.5% | 200 | 298 s | 16.6 h |
| Rainbow → Shadow | 0.12% | 833 | 376 s | 3.6 days |
| Shadow → Cosmic | 0.03% | 3,333 | 468 s | 18.1 days |
| **Total** | | **4,429** | | **22.5 days** |

Each of those splices also eats a second parent, and the player has to be online to claim and
restart. Three parallel splices only help if the player has three mutants of the same aura, because
one parent's aura passes to one child.

> **Check:** "Cosmic ≈ 3 weeks" holds only for non-stop, round-the-clock splicing (22.5 days in this example). Real play will take much longer, unless the Rainbow Serum is used (section 6), which skips any climb for 400 shards.
