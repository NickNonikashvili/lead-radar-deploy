# Rarity tiers and the 32 bodies (v0.3)

This spec makes three changes:

- It adds 6 rarity tiers above Mythic, so there are 12 in all.
- It doubles the bodies from 16 to 32. Every tier has its own bodies.
- It moves every mutant to the **cool-creature** look. The old cute style is gone.

Design rule 2 still holds: **rarity is derived from power alone**, so labels never lie. The power
formula in `design/logic/02_Mutants.md` section 2 does not change.

The tier colours and effects are in section 2. The UI uses them on cards, banners, name plates and
the splice reveal (`UI_Redesign.md` and `Splice_Animation.md`).

---

## 1. The 12 tiers

`Config.Rarities` grows from 6 to 12 entries. A mutant gets the highest tier whose minimum power it
reaches. The first six minimums are unchanged.

| # | Tier | Power from | Shown as | Server message | How you mostly get it |
|---|---|---|---|---|---|
| 1 | Common | 0 | Common | – | Starter, shop, spin |
| 2 | Uncommon | 3 | Uncommon | – | Shop, spin, splicing |
| 3 | Rare | 12 | Rare | – | Shop, spin, splicing |
| 4 | Epic | 45 | Epic | – | Shop, spin, splicing |
| 5 | Legendary | 150 | Legendary | this server | Splicing, spin, Dealer |
| 6 | Mythic | 500 | Mythic | this server | Splicing, spin, Dealer |
| 7 | Secret | 1,500 | Secret | this server | Splicing (body mutation), very rare spin, bosses |
| 8 | Divine | 4,500 | Divine | **all servers** | Splicing (body mutation), 1-in-10,000 spin |
| 9 | Celestial | 12,000 | Celestial | all servers | Splicing (body mutation) only |
| 10 | Cosmic | 30,000 | Cosmic | all servers | Splicing (body mutation) only |
| 11 | Eternal | 75,000 | Eternal | all servers | Splicing (body mutation) only |
| 12 | Glitched | 200,000 | `?@$73.gndkx!` (scrambles) | all servers + screen glitch | Body mutation from Eternal, or the 1-in-250,000 glitch |

"All servers" uses `MessagingService` with the topic `GlobalHatch`, rate-limited to one message every
10 seconds per server.

### 1.1 The Glitched name

The internal key is `Glitched`. The player never sees that word. Wherever a tier name is shown, the
Glitched tier shows a 12-character string that re-scrambles itself:

- The resting text is `?@$73.gndkx!`.
- Every 0.07 s, 1–3 random characters swap for random characters from `?@$73.gndkx!,&/)#%*<>{}|~`.
- Every 1.2 s the whole string snaps back to the resting text for 0.15 s. That way it reads as one word.

```lua
-- ReplicatedStorage/MutantShared/GlitchName (client only)
local REST = "?@$73.gndkx!"
local POOL = "?@$73.gndkx!,&/)#%*<>{}|~"
local GlitchName = {}

function GlitchName.attach(label)
	local alive, t = true, 0
	local chars = string.split(REST, "")
	task.spawn(function()
		while alive and label.Parent do
			t += 0.07
			if t % 1.2 < 0.15 then
				label.Text = REST
			else
				for _ = 1, math.random(1, 3) do
					local i, j = math.random(1, #chars), math.random(1, #POOL)
					chars[i] = string.sub(POOL, j, j)
				end
				label.Text = table.concat(chars)
				chars = string.split(REST, "")
			end
			task.wait(0.07)
		end
	end)
	return function() alive = false end
end

return GlitchName
```

Save data, analytics and server messages use the key `Glitched`. Only the UI scrambles.

## 2. Tier colours and effects

Each tier has a **main** colour, an **edge** colour and an effect. Tiers 1–6 keep their current
colours so nothing that already exists changes. The effects stack upward: a Celestial card also
has the shine that Legendary and above get.

| # | Tier | Main | Edge / second | Card and plate | In the world (pet, zone slot) |
|---|---|---|---|---|---|
| 1 | Common | `#9EA3B8` | `#6E7488` | flat | none |
| 2 | Uncommon | `#5CC23A` | `#3A8F22` | flat | none |
| 3 | Rare | `#4FA8FF` | `#2C74D6` | soft glow on the frame | none |
| 4 | Epic | `#A27BFF` | `#6F45E0` | frame glow pulses (1.6 s) | faint purple rim light |
| 5 | Legendary | `#FFB020` | `#E07A00` | gold shine sweeps the card every 2.4 s | gold sparkles at the feet |
| 6 | Mythic | `#FF4F7B` | `#C21F4E` | shine + pink frame pulse | pink sparkles + rim light |
| 7 | Secret | `#0E0E14` | `#3DFFB5` | **black card**, mint edge and text, name hidden as `???` in the Index until found | mint smoke at the feet |
| 8 | Divine | `#FFF6D6` | `#FFD54A` | white-gold card, slow light rays behind the art | soft halo ring + light beam on spawn |
| 9 | Celestial | `#8FE3FF` | `#B9A2FF` | sky-to-lavender gradient, twinkling stars | orbiting star motes |
| 10 | Cosmic | `#1B1446` | `#FF4FD8` | deep indigo card, scrolling starfield + pink nebula | nebula swirl at the feet |
| 11 | Eternal | `#FF2E4D` | `#FFB020` | molten red→gold gradient that flows, ember sparks | ember trail + heat shimmer |
| 12 | Glitched | `#050507` | `#00F0FF` / `#FF00D4` | black card, RGB-split text, scanlines, 1-frame jitter every ~0.8 s | model flickers, cyan/magenta ghost copies offset ±0.15 studs |

Rules that keep it readable:

- Text on tiers 7, 10 and 12 is the edge colour (they have dark cards). Everything else uses white
  text with a dark outline, as now.
- Effects are cosmetic only. Below the "Low effects" setting, tiers 9–12 fall back to their flat
  card with the edge colour as a 2 px stroke.
- A tier's colour is never used for anything else (buttons, currencies), so a colour always means a
  tier.

## 3. The 32 bodies

Body power puts a plain body at the bottom of its tier. Traits, an aura and an element push a mutant
up through the tiers, exactly as before. **New** = added in v0.3. Everything else is restyled.

| Tier | Body | Power | Look (cool-creature style) | New? | How to get the body |
|---|---|---|---|---|---|
| Common | Blob | 1 | toxic ooze with a glowing core and a jagged grin | | Starter |
| Common | Beetle | 1.5 | armoured rhino beetle with a big horn and six hooked legs | New | Specimen shop (100) |
| Common | Rat | 2 | hunched sewer rat with long incisors, a torn ear and a whip tail | New | Specimen shop (150) |
| Common | Slug | 2.5 | spiny sea-slug with stalk eyes and glowing tips | | Specimen shop (250) |
| Uncommon | Scorpion | 4 | sand scorpion with pincers and a neon stinger | New | Specimen shop (700) |
| Uncommon | Crab | 6 | armoured crab with one huge crusher claw and a spiked shell | | Specimen shop (1,500) |
| Uncommon | Axolotl | 8 | sleek axolotl with neon gill fronds and a finned tail | | VIP Lab |
| Uncommon | Spider | 10 | long-legged spider, eye cluster, fangs, glowing back mark | New | Specimen shop (4,000) |
| Rare | Frog | 15 | poison-dart frog, crouched, neon stripes | | Specimen shop (8,000) |
| Rare | Mantis | 22 | tall mantis with scythe arms and a triangle head | New | Specimen shop (16,000) |
| Rare | Shark | 30 | land shark on two clawed legs, rows of teeth | New | Specimen shop (25,000) |
| Rare | Bat | 40 | vampire bat with big leather wings and fangs | | Specimen shop (40,000) |
| Epic | Wolf | 60 | dire wolf with a spiked mane and glowing eyes | New | Specimen shop (90,000) |
| Epic | Worm | 100 | armoured sandworm rearing up, round toothed maw | | Specimen shop (200,000) |
| Epic | Yeti | 130 | hulking horned yeti with ice-crystal armour | | Body mutation, spin |
| Legendary | Kraken | 180 | octopus with a beak, hooked tentacles and glowing spots | | Body mutation, spin |
| Legendary | Griffin | 280 | eagle head and wings on a lion body | | Body mutation, spin |
| Legendary | Hydra | 420 | three-headed serpent | New | Body mutation |
| Mythic | Kitsune | 600 | sleek spirit fox with three tails and spirit flames | | Body mutation, spin |
| Mythic | Unicorn | 850 | armoured war unicorn with a crystal horn | | Body mutation, spin |
| Mythic | Dragon | 1,200 | horned dragon with a long neck and big wings | | Body mutation, spin |
| Secret | Reaper | 1,800 | floating hooded wraith with a scythe and glowing eyes | New | Body mutation, Feral Wilds boss |
| Secret | Golem | 2,600 | obsidian golem with lava cracks | New | Body mutation, Feral Wilds boss |
| Secret | Demon | 3,600 | horned demon with bat wings and a spade tail | | Body mutation |
| Divine | Angel | 5,500 | armoured seraph, four wings, halo | | Body mutation, spin |
| Divine | Phoenix | 8,000 | fire bird with a burning tail | | Body mutation, spin |
| Celestial | Moonmoth | 14,000 | huge moth with crescent-moon wings | New | Body mutation |
| Celestial | Starwhale | 20,000 | floating whale with constellation marks | New | Body mutation |
| Cosmic | Leviathan | 35,000 | coiled cosmic sea-serpent with nebula fins | New | Body mutation |
| Cosmic | Sentinel | 50,000 | armoured titan around a black-hole core | New | Body mutation |
| Eternal | Ouroboros | 90,000 | golden serpent biting its own tail, a living ring | New | Body mutation |
| Glitched | Glitch | 250,000 | a corrupted creature of offset slices and RGB ghosts | New | See section 4.2 |

`Config.Bodies` gets these 32 entries and `Config.BodyOrder` this order. `DNA.body` accepts all 32.
The old rule stays: in a splice the child takes the body with the higher body power.

**Strongest possible mutant:** Glitch × 4.05 (best four traits) × 13 (Cosmic aura) × 1.25 (element)
= 16,453,125 power. `DNA.short` already shortens this to `16.45M`.

**Splice time** is still capped at 600 s, so the big bodies don't make splices longer than today's
cap. **Income** is still power × 0.25 coins/s.

## 4. Body mutation (new)

Until now a splice could never give a body that neither parent had. Body mutation is the new way to
climb into the high tiers.

### 4.1 The roll

After `DNA.splice` picks the body (stronger body wins), it rolls once for a **body mutation**:

```
chance = base(tier of the chosen body)
       × 2            if both parents have the same body
       × (1 + luck)   luck counted up to 1, so at most × 2
chance = min(chance, 0.25)
```

Catalysts do not change this chance. Catalysts are sold for Robux, and design rule 4 keeps the very top
out of Robux's reach. Luck multiplies instead of adding, so a lucky player gets at most twice the chance
(an early version added luck, which would have given a lucky player a 25% Glitch chance per Ouroboros
splice).

The splice **timer** is worked out from the child before the mutation, so a long timer never gives the
surprise away.

| Chosen body's tier | Base chance | Mutates into |
|---|---|---|
| Common → Epic (1–4) | 6% | a random body of the next tier |
| Legendary, Mythic (5–6) | 4% | a random body of the next tier |
| Secret, Divine (7–8) | 2.5% | a random body of the next tier |
| Celestial, Cosmic (9–10) | 1.5% | a random body of the next tier |
| Eternal (11) | 1% | Glitch |
| Glitched (12) | – | never mutates |

On a mutation:

- `info.bodyMutated = true`
- The child keeps all its traits, its aura and its element.
- The splice reveal plays its big version (`Splice_Animation.md`).

The roll happens in `StartSplice`, so design rule 7 holds: it is decided at the start and can't be
re-rolled.

### 4.2 The Glitch body

The Glitch body can be reached in two ways:

1. **Body mutation from an Ouroboros** (1% a splice, ×2 if both parents are Ouroboros, × (1 + luck)).
2. **The glitch.** Any splice, at any tier, has a 1-in-250,000 chance to produce a Glitch body. Luck
   does not change this. It is the "secret" players talk about.

When a Glitch is born:

- The whole server gets a 1.5 s screen glitch: RGB split, scanlines and the scrambled name.
- Every server gets the `GlobalHatch` message.

### 4.3 Specimen shop

The shop adds Beetle, Rat, Scorpion, Spider, Mantis, Shark and Wolf at the prices in section 3. Their
unlock levels sit between their neighbours: Beetle 1, Rat 1, Scorpion 3, Spider 8, Mantis 14,
Shark 17, Wolf 25. Bodies from Epic tier up (except Worm) are never sold.

## 5. Spin tiers

`Config.Spin.Tiers` gets two more rows. The spin never gives Celestial or higher.

| # | Tier | Base weight (= %) | Bodies | Traits | Element chance | Aura range |
|---|---|---|---|---|---|---|
| 1 | Common | 45 | Blob, Beetle, Rat, Slug | 0–1 | 0% | Normal |
| 2 | Uncommon | 27 | Slug, Scorpion, Crab, Spider | 0–2 | 20% | Normal |
| 3 | Rare | 16 | Crab, Spider, Frog, Mantis | 1–2 | 40% | Normal–Gold |
| 4 | Epic | 8 | Frog, Mantis, Shark, Bat, Wolf | 1–3 | 60% | Normal–Gold |
| 5 | Legendary | 3.2 | Wolf, Worm, Yeti | 1–3 | 80% | Gold |
| 6 | Mythic | 0.7 | Yeti, Kraken, Griffin | 1–3 | 100% | Gold–Diamond |
| 7 | Secret | 0.09 | Kitsune, Unicorn, Dragon | 1–2 | 100% | Gold |
| 8 | Divine | 0.01 | Angel, Phoenix | 0–1 | 50% | Normal |

The weights still add up to exactly 100. The tier is still rolled first, then `DNA.fromTier` builds a
mutant whose power really is in that tier.

Tiers 5–8 were tuned with the real `DNA.fromTier` code. In 3,000 spins of each tier, every result
landed in the rolled tier and every listed body came up. The first draft of this table overshot. Its
Divine row always gave Celestial or higher, and its Secret row overshot 13% of the time, because a
tier's own bodies combined with a high aura pass the next tier's minimum. A row's bodies, traits and
aura must stay inside its tier's power band. Recheck with `v0.3_Update/1_Code/tests/` after any change.

Luck now multiplies the weights of every tier from **Epic up**: tiers 4–8. Pity is unchanged: after
40 spins without Epic or better, the next spin is Epic or better.

## 6. Other changes

- **Dealer:** unchanged (Uncommon–Mythic).
- **Index (collection book):** 32 pages. Secret bodies show as a black silhouette with `???` until
  owned. The Glitch page is fully scrambled until owned.
- **Feral Wilds:** Reaper and Golem are the two new bosses. Their drops have a 0.5% chance to give the
  body as a plain mutant.
- **Dissolve shards:** still `max(1, floor(power ^ 0.6))`. A plain Glitch gives 1,732.
- **Server messages:** Legendary and Mythic on this server. Secret on this server with a mint flash.
  Divine and up on all servers.

## 7. Code checklist

| Module | Change |
|---|---|
| `Config.Rarities` | 12 entries: `{ name, minPower, color, edge, fx }` from sections 1–2 |
| `Config.Bodies` / `BodyOrder` | 32 bodies, powers from section 3, `tier` field added |
| `Config.Splice` | `BODY_MUTATION` (base chances from section 4.1), `SAME_BODY_MULT = 2`, `MUTATION_CAP = 0.25`, `GLITCH_ODDS = 250000`, `GLITCH_BODY = "Glitch"` |
| `Config.Spin.Tiers` | 8 rows from section 5. `PITY_TIER` stays 4: luck already boosts tiers from `PITY_TIER` up |
| `DNA.splice` | body-mutation roll after the body pick, `info.bodyMutated`, timer from the un-mutated child, `opts.luck` |
| `DNA.rarityIndex` | loops over 12 bands (no other change) |
| `MutantShared/GlitchName` | new (section 1.1) |
| `UI` | tier styles from section 2 on cards, plates, banners, the splice reveal |
| `MutantAssets/Kits` | 32 kits, `Kit_<Body>` (`fbx/MutantKits/`) |
