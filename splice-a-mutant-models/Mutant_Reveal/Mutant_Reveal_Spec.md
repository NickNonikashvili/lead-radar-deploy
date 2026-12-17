# Mutant Reveal: the new "you got a mutant" animation (version 2)

For the code session. This is a spec with art and numbers, not a code patch, as GAME_STATE.md asks.

**What it is.** One reveal animation for every way a player gets a new mutant. It grows with the rarity:
- **Common to Mythic (levels 1 to 3):** the egg drops onto a pedestal and **flips into the next tier's colours** each time the number climbs into a new tier. Bonuses burst out of it and fly into the number. Then it charges, bursts, and the mutant leaps out spinning.
- **Chromatic and up (levels 4 and 5):** a full show. The egg races down a tunnel with one gate per tier, shattering each gate and flipping as it passes. In the arena, lightning strikes it once per bonus. The screen goes dark with a heartbeat, a line of light opens, and the mutant drops in spinning while its rarity slams onto a ribbon.
- **Tier 12 (`?@$73.gndkx!`):** the full show, glitched. It ends with the "broke reality" screen and a reveal that tears in.

**The number on top.** Every level shows the mutant's power as a multiplier, **"10x", "1,139x", "2,300,000x"**, with no "POWER" label. It starts at 0.0x and climbs slowly, rolling like an odometer, through every tier on the way. It stays on the final card.

**What changed from version 1:**
- the number replaces the POWER label, and climbs slowly;
- every level is longer;
- new pieces:
  - the egg drops, hops and flips into each tier's colours;
  - a spinning 3D mutant;
  - the pedestal, the sunburst and the spotlight;
  - camera punches;
  - crack beams, sparks pulled in, bouncing shell pieces;
  - bonuses that fly into the number;
  - the TIER UP banner;
  - the ribbon title with a shine;
  - confetti cannons;
  - tunnel props and shattering gates;
- sound.

Watch `1_Preview_Videos/` first; the videos now have sound. Every time and size below comes from the preview engine in `tools/` (`timelines.json`), so the videos and this page agree.

| Folder | What |
|---|---|
| `1_Preview_Videos/` | one MP4 per level, 1280 × 720, 30 fps, with sound. `6_Glitch_Tier12.mp4` is tier 12; `0_All_Levels.mp4` plays all six |
| `2_Sprites/` | 42 PNGs, white or grey, tinted in game with `ImageColor3` |
| `3_Storyboards/` | one sheet per level with a frame at each beat |
| `tools/` | the preview engine (open `reveal_preview.html?play=run` in a browser), the renderers, the sound maker, the mutant turntables |

---

## 1. Which level plays

The level follows the mutant's **final tier**, the one the card shows, after traits, aura and element.

| Level | Tiers | Preview mutant | Until the card | Whole preview |
|---|---|---|---|---|
| **1 Pop** | Common, Uncommon | Spider, 10x Uncommon | 5.6 s | 8.4 s |
| **2 Shine** | Rare, Epic | Horned Wolf, 69x Epic | 8.9 s | 11.7 s |
| **3 Climb** | Legendary, Mythic | Gold Horned Dragon, 1,139x Mythic | 11.6 s | 14.4 s |
| **4 The Run** | Chromatic, Divine, Celestial | Rainbow Winged Kitsune, 3,360x Chromatic | 17.7 s | 20.5 s |
| **5 Legend** | Cosmic, Eternal | Crowned Gold Leviathan, 132,300x Eternal | 20.2 s | 23.0 s |
| **Tier 12** | `?@$73.gndkx!` | Shadow Horned Glitch, 2,300,000x | 20.1 s | 22.9 s |

The whole preview includes 2.4 s of the finished card. In game the card waits for a tap.

What each level adds:
- **1 Pop:**
  - the stage: a dark tinted backdrop, a sunburst, a spotlight and a pedestal;
  - the egg drops in and flips once per tier;
  - a short charge with 3 cracks, a small burst;
  - the mutant leaps out with 1 turn;
  - the ribbon title.
- **2 Shine:**
  - the bonuses fly into the number;
  - a longer charge with sparks pulled in and 4 crack beams;
  - a bigger burst, 1.5 turns;
  - confetti cannons.
- **3 Climb:**
  - more tiers to flip through;
  - the longest charge, with 7 crack beams;
  - the biggest burst, 2 turns;
  - confetti cannons and falling confetti.
- **4 The Run:**
  - the tunnel with a shattering gate per tier;
  - the arena with a lightning bonus chain and TIER UP banners;
  - the blackout heartbeat, the line opens;
  - the mutant drops in spinning onto a pedestal.
- **5 Legend:**
  - as the Run, with faster gates and camera shake;
  - 3 heartbeats instead of 2, a second shockwave, 3 rings;
  - the world news banner.
- **Tier 12:** the Legend, glitched (section 6).

The same mutant can play different levels in different places (section 2).

---

## 2. Where it plays

| Source | Level | Notes |
|---|---|---|
| Stands: Sprout, Bloom, Toxic, Gilded, Glacier, Void | by tier | |
| Garden eggs: plain and golden, incubator hatch | by tier | |
| Wild eggs: Mythic and Chromatic | by tier, **at least Climb** | The player saw the mutant before buying, so this is a celebration more than a surprise. |
| Specimen Crate | by tier | Use the crate's picture in place of the egg: it drops, hops and bursts the same way, without the flips. |
| Mutant Wheel | by tier, **from the burst on** | The sliding card strip already builds suspense. When it stops, play the level from its burst beat: skip the egg, the climb and the tunnel. |
| Splice claim | by tier, **final part only** | Keep the in-world splice show. It already climbs through the tiers and lands the child. The new reveal replaces the old reveal card: levels 1 to 3 play from the burst, levels 4, 5 and tier 12 from the blackout heartbeat. |
| Specimen Shop, Mutant Dealer, Store pets (Starter Pet, Skater Pet, Community Pet) | **at most Shine** | The player knows what they bought, so there is no climb. |

---

## 3. Rules for every level

- **The number is on top in every level** (section 4.1). It drops in as the egg lands, climbs, and stays on the final card, a little smaller and higher. In levels 4, 5 and tier 12 it fades out with the blackout and drops back in with the card.
- **Any tap skips** straight to the final card, as in the splice show. The "tap anywhere to skip" hint fades in once the card is up in levels 1 to 3, and from 0.6 s in levels 4 and 5.
- **The HUD and the avatar hide** while it plays, as in the splice show. Only the player who got the mutant sees it. News uses the existing rules: Legendary to Chromatic to the server, Divine and up to every server.
- **No full-screen flashing.** The brightest moments are:
  - The burst bloom: a radial `Glow` up to 60% opacity. It rises over 0.2 s and falls over 0.5 s.
  - Edge tints (the `Vignette` sprite) at 0.62 opacity at most. Bonuses are at least 1.5 s apart, so these come under once a second.
  - Lightning flicker, which stays on the bolt sprite and never covers the screen.
  - The blackout, which is a 0.4 s fade.
  - Camera punches zoom by 3% to 8%, never more, and the screen shake is 14 px at most.
- **Reduced Motion on:** show only the final card, with the number on top already at its final value; it does not roll. The backdrop is still (rays, sunburst and rings do not turn). The mutant stands at its three-quarter view (section 5.5), without spinning or swaying. There is no egg, tunnel, lightning, camera movement, shake, heartbeat or confetti. The card fades in over 0.2 s. For tier 12 there are no slices or colour ghosts, and the name changes one letter at a time every 0.5 s.
- **Length cap:** the chain shows at most **4 bonuses**, the 4 biggest. If the base tier needs more than 8 s of tunnel, shrink all gate gaps by the same factor so the tunnel takes 8 s.
- **Several mutants at once** (hatching more than one): play the highest level for the best one, then show the rest as Pop cards from the burst on, one after another, or as a grid if the game has one.
- **Sound** is soft (section 8). The owner asked for no loud sounds when things appear.

### Text style (all big words)

- **Font:** Fredoka One. Labels and chips use Builder Sans Extra Bold.
- **Outline:** navy `#1C0F47`, a UIStroke about 13% of the text size, with round joins.
- **Depth:** a second copy of the text in the tier's deep colour, offset down by 8.5% of the size and drawn under it.
- **Fill:** a UIGradient from top to bottom, from the tier's light colour to its main colour.
  - Light colour: the main colour mixed 50% with white.
  - Deep colour: the main colour mixed 32% with black. Divine `#C9951A`, Celestial `#5E8FE0`, Cosmic `#8E1C9C`, Chromatic `#2EB8C8`.
- **Chromatic:** each letter takes its own hue around the rainbow. **Eternal:** `#FFE7A0` to `#FF2E4D`. **Cosmic:** `#FFD6F6` to `#FF4FD8`.

### Layout

Positions are Scale values of the screen (x, y) with the anchor at the centre. The preview is 1280 × 720.

| Element | Position | Size |
|---|---|---|
| Pedestal, levels 1 to 3 | top face centred at (0.5, 0.706) | 0.28 of the screen width |
| Egg, levels 1 to 3 | bottom centre at (0.5, 0.706), on the pedestal | Pop 0.33, Shine 0.34, Climb 0.36 of the screen height |
| Egg in the tunnel | bottom centre at (0.5, 0.72) on a hover pad, hopping 14 px | 0.21 high |
| Egg in the arena | (0.5, 0.78) | 0.28 high |
| Mutant, levels 1 to 3 | feet at (0.5, 0.706), on the pedestal | Pop 0.35, Shine 0.37, Climb 0.39 of the screen height |
| Mutant, levels 4, 5 and tier 12 | feet at (0.5, 0.717), on a smaller pedestal (0.23 wide) | 0.35 high (larger bodies up to 0.43); at most 0.31 of the width |
| The number, while the egg is in play | (0.5, 0.117) | 0.266 × 0.156 |
| The number, on the card | (0.5, 0.089) | 80% of that. It moves there over 0.4 s (in-out cubic) from the burst, or drops in from above with back easing (0.4 s) after a blackout |
| Bonus, while it holds | (0.5, 0.308) | text 0.069 high, 115% as it lands, then 100% |
| TIER UP banner | a band 96 px high across the screen at y 0.406, turned −5° | "TIER UP!" text 0.083 high, tier name 0.058 high |
| Caption ("ULTRA RARE" or the odds, levels 4, 5 and tier 12) | (0.5, 0.172) | text 0.026 high |
| Rarity title on its ribbon | levels 1 to 3 (0.5, 0.244); levels 4, 5 and tier 12 (0.5, 0.261) | text 0.086 to 0.106 high; ribbon 2.75 × the text height, as wide as the text ÷ 0.7 plus 2.6 × the text height |
| Subtitle ("HATCHED!" or "SPLICED!") | (0.5, 0.344) | text 0.039 high |
| Name | (0.5, 0.822) | text 0.053 high, with a NEW! badge on the left (`#FF4F7B`, turned −10°, gently pulsing) |
| Chips: the number, income, traits, aura | (0.5, 0.883) | game chip style; the first chip reads like the counter, "1,139x" |
| Buttons: "Awesome!" and the source's own button ("Hatch again", "Equip", "Splice again") | (0.418 and 0.582, 0.953) | 190 × 46 px |

---

## 4. Beat sheets

Times are in seconds from the start. Easing: "back" is an overshoot (Roblox `Enum.EasingStyle.Back`), "cubic" is `Cubic`, "sine" is `Sine`.

### 4.1 The number

- **Format:**
  - under 10: one decimal ("0.0x", "3.6x", "9.9x");
  - from 10 up: whole numbers with thousands commas ("10x", "1,139x", "2,300,000x").
  - The "x" is 78% of the digits' size, in the current tier's colours.
  - The tier name sits under the number.
- **It climbs slowly:**
  - from 0 at the start of the climb, through each tier's lowest power at the moment the egg flips (levels 1 to 3) or passes a gate (levels 4 and up), then to the base power;
  - between those points it moves on a **log scale**: value = exp(lerp(ln(a + 1), ln(b + 1), k)) − 1, with k linear in time; the last step to the base power and each bonus use out-cubic;
  - so 0 → 3 and 30,000 → 75,000 both take the whole gap, and every digit change is visible.
- **Odometer roll:**
  - The last digit rolls up to the next one during the last quarter of each step (out-cubic).
  - A higher digit rolls only while every digit below it is rolling from 9 to 0.
  - The digits sit in a window 1.04 × their size high, so a rolling digit is cut at its edges.
  - No roll where the format changes (9.9 → 10, 999 → 1,000).
  - Fast climbs blur into a spin; that is wanted.
- **Tier change:** the tier name flips over (Y scale |cos|, 0.32 s; the new name shows from halfway). The plate's rim and the "x" take the new colour, and the plate pops to 114% and settles over 0.25 s.
- **Heat:** the `Glow` behind the plate grows and brightens with the tier: opacity 0.35 + 0.35 × tier ÷ 12, and size 1.35 to 2.25 × the plate's width. From Legendary up, sparkles twinkle around it (4 + tier of them).
- **Each bonus arriving:** the plate pops (114%), sparkles burst from it, then the number climbs to the new power over 0.6 s.

### 4.2 Levels 1 to 3: the stage

The egg flips **once per tier from Uncommon to the mutant's base tier** (the tier of the body's power before traits, aura and element):
- The climb starts at 1.25 s.
- The first flip comes after a gap: Pop 1.15 s; Shine 0.95 s, each gap ×0.88, never under 0.55 s; Climb 0.9 s, each gap ×0.86, never under 0.5 s.
- The number reaches the base power 0.9 s after the last flip.
- Each bonus comes 1.3 s after the one before, the first 0.4 s after that.
- The charge starts 1.6 s after the last bonus (0.35 s after the base power if there are none). It lasts Pop 0.6 s, Shine 0.9 s, Climb 1.2 s.

Examples:
- **Spider** (10x, Uncommon):
  - flip at 2.40;
  - charge 3.65–4.25, burst at 4.25;
  - lands at 4.92, card at 5.62.
- **Horned Wolf** (base 60 Epic, final 69x):
  - flips at 2.20, 3.04, 3.77;
  - bonus at 5.07;
  - charge 6.67–7.57, burst at 7.57;
  - lands at 8.37, card at 8.85.
- **Gold Horned Dragon** (base 550 Mythic, final 1,139x):
  - flips at 2.15, 2.92, 3.59, 4.16, 4.66;
  - bonuses at 5.96 and 7.26;
  - charge 8.86–10.06, burst at 10.06;
  - lands at 11.01, card at 11.60.

| Time | Beat |
|---|---|
| 0.00–0.50 | **The stage.** The world dims to 60% and blurs 4 px. Over it, a radial backdrop in the current tier's colour (section 5.2), a turning `Sunburst` (section 5.3) and a soft white spotlight (`Beam`, upside down, from the top). The `Pedestal` rises in from below with back easing (0.08–0.5). A `Glow` in the tier colour sits behind the egg's place. |
| 0.35–0.80 | **The egg drops** from 620 px above, falling with in-quad easing, turning from −29° to 0°, stretched 14% tall. Its shadow on the pedestal grows as it falls. |
| 0.80 | **It lands:** squash 30% that springs back (damped: amplitude × e^(−7t) × cos(22t)), 8 `Puff`s kicked out sideways, a flat white `Ring` on the pedestal, camera punch 3%, shake 5 px. The number drops in from above (back easing, 0.55–0.95). |
| 1.25 → charge | **The climb.** The number climbs (section 4.1). The egg wobbles (±2° to ±5°, faster toward the charge). The sunburst and the glow get brighter as the number climbs. |
| each flip | **The egg flips into the next tier.** It crouches 14% for 0.12 s before the flip, then over 0.42 s it hops 80 px and turns a full circle around its vertical axis (X scale cos(2πk)). When it is edge-on, a quarter of the way through, it swaps to the new tier's colours (section 5.4) and a white sheen crosses it. A `Ring` in the new colour and 12 sparkles burst from it. It lands with a 22% squash, a 4.5% camera punch and a 3 px shake. The backdrop, sunburst, glow, pedestal rim and egg light all take the new colour. |
| cracks | Crack 1 halfway through the flips, crack 2 just after the base power, crack 3 0.3 s into the charge (Pop: all three in its short charge), each with a puff of sparkles. |
| each bonus | **The bonus bursts out of the egg** (the egg jolts): the popup flies up to (0.5, 0.31) while growing from 20% to 115% with back easing (0.24 s), wobbles, shrinks to 100%, then at 0.55 s **flies in an arc into the number** (0.3 s, in-out cubic, curving out to the side, alternating left and right), shrinking to 32% with a sparkle trail. On arrival (0.85 s) the number pops and climbs over 0.6 s. If it lifts the tier, the egg flips and the TIER UP banner slams in (section 4.4). |
| charge | **The charge.** The egg shakes faster and harder, grows 8%, pulses, and lights up from inside. Sparks are **pulled in** from up to 640 px away (Shine 28, Climb 46). **Light beams** shoot out of the cracks one after another (`Crack_Beam`: Shine 4, Climb 7), each with a white core. The camera **pushes in slowly** (Pop 5%, Shine 8%, Climb 12%). |
| burst | **Burst.** The push lets go and the camera punches (4% to 7%) and rolls (Pop ±1°, Shine ±1.5°, Climb ±1.7°) for 1 s. Screen shake 8 to 13 px. A soft white bloom (section 3). The egg's **cap** (`Egg_Top_*`) flies off up and to the right, spinning, and falls off screen. The **bottom shell** (`Egg_Bottom_*`) squashes flat over 0.4 s. 14 to 16 `Shard`s in the egg colour **bounce on the pedestal** (gravity 2,100 px/s², bounce 36%), and those that miss it fall away. `Ring_Shock` and `Ring` in the tier colour, puffs and sparkles. The stage backdrop cross-fades to the reveal backdrop over 0.4 s. |
| burst + 0.05 | **The mutant leaps out of the shell**, spinning (Pop 1 turn, Shine 1.5, Climb 2, slowing with out-cubic). It grows from 30% while arcing 115 px up, then lands on the pedestal: Pop at +0.67 s, Shine at +0.8 s, Climb at +0.95 s. While spinning fast, 3 faint copies trail behind it. It lands with a 24% squash that springs back, a dust ring, a 4% camera punch and a 6 px shake. Then it **sways** about its three-quarter view (±14°, about 5 s a cycle) and breathes (1.4%). |
| burst + 0.12 | Rays, glow and turning `Ring_Dashed` behind the mutant. **Confetti cannons** fire from both bottom corners (Shine 56, Climb 76 pieces, section 5.6); Climb adds 70 falling pieces 0.5 s later. |
| landing − 0.12 | **The title.** The `Ribbon` unfurls (X scale 0 → 1 with back easing, 0.32 s). From 0.12 s the letters slam in one every 0.055 s: each drops from 320% size, 34 px higher and turned ±26°, to 100% over 0.16 s with back easing, then sways gently. After the last letter a **shine** sweeps across the word (0.6 s), and again every 2.4 s. |
| after the title | The name, chips and buttons slide up (0.4 s). The number has moved to its card place since the burst. |

### 4.3 Levels 4 and 5: the Run and the Legend

The tunnel has **one gate per tier from Common to the base tier**:
- The camera starts moving at 1.0 s.
- The gap before the first gate is Run 1.5 s (each gap ×0.86, never under 0.7 s) or Legend 1.25 s (×0.88, never under 0.5 s).
- After the last gate the camera slows to a stop in 0.85 s.
- The bonuses come 1.5 s apart, plus 0.45 s after one that lifts the tier.

Examples:
- **Rainbow Winged Kitsune** (base 420 Legendary, final 3,360x Chromatic):
  - gates at 2.50, 3.79, 4.90, 5.85, 6.67, arrives at 7.67;
  - bonuses at 8.02, 9.52 and 11.47 (Wings lifts it to Mythic, Rainbow to Chromatic);
  - blackout at 13.22, heartbeats at 13.92 and 14.52;
  - opens at 15.62, card at 17.73.
- **Crowned Gold Leviathan** (base 35,000 Cosmic, final 132,300x Eternal):
  - 10 gates, the last at 8.67, arrives at 9.67;
  - bonuses at 10.02, 11.52 (Gold lifts it to Eternal) and 13.47;
  - heartbeats at 15.92, 16.52, 17.12;
  - opens at 18.22, card at 20.21.

| Time | Beat |
|---|---|
| 0.00–0.60 | The world fades out as the tunnel fades in around the egg. The egg rides a **hover pad** (a glowing ring in the current tier colour) with a trail of light streaming back toward the camera. |
| 1.0 → last gate | **The run.** The camera flies down the tunnel, faster at each gate. White `SpeedLine`s stream from the vanishing point. **Props** float along both walls, one kind per tier zone (section 5.1). The number drops in just before the first gate. |
| each gate | **The gate shatters** as the camera goes through: 22 `Shard`s in the gate's colour fly out past the edges of the screen (0.6 s), with a faint shock ring. **FOV kick:** a 6% camera punch, a burst of speed lines, a 3 px shake. An edge tint in the new tier colour (0.55 at most, over 0.3 s). From the second gate the **egg flips** into the new tier's colours, as in 4.2. The zone past the gate takes that tier's colours. |
| last gate + 0.15 → + 1.0 | **Arrival.** The tunnel cross-fades to the arena over 0.85 s: a turning sunburst, a dark round platform with a rim in the base tier colour, 7 light pillars, and a pulsing `Ring` on the floor. The egg lands with back easing, a dust ring, a 4% punch and a 6 px shake. |
| each bonus | **Lightning.** A bolt strikes the egg from the top of the screen: `Bolt_n_Glow` in the bonus colour, with `Bolt_n_Core` in white over it. It flickers for 0.32 s. Also: an edge tint in the bonus colour (0.62 at most), a `Glow` on the egg, 18 sparkles, a flat `Ring_Shock` on the floor, a 5% punch and an 8 px shake. The egg cracks one more step. **The bonus bursts out of the egg and flies into the number** (as in 4.2). |
| bonus that lifts the tier | A second bolt and a 14 px shake. When the bonus lands in the number, the egg flips into the new tier and the **TIER UP banner** slams in (section 4.4). |
| from the first bonus | Light beams grow out of the cracks (6 beams), stronger until the blackout. |
| last bonus + 1.75 → + 0.4 | **Blackout.** Everything fades to black over 0.4 s with sine easing, the number too. |
| + 0.3, then every 0.6 s | **Heartbeat.** A small `Ring` in the final tier colour, with a soft `Glow` and a white dot, swells in and out: Run 2 beats, Legend 3, each ring a little bigger (46, 56, 66 px), each with a 3% camera pulse. |
| + 0.5 after the last beat | The ring shrinks to a dot (0.28 s). The dot stretches into a vertical line, `Line_Glow` in the tier colour with a thin white core, from 8 to 640 px high in 0.32 s. |
| line end → + 0.38 | **The line opens** like a door. A clipping frame widens from the centre with in-cubic easing, showing the reveal scene. Its two edges glow white, and a soft white glow peaks at 50% in the middle, not a flash. An 8% camera punch and a roll of ±1.7° for 1.1 s. Then a `Ring_Shock` in the tier colour grows to 760 px. Shake 8 px (Legend 14 px, plus a second `Ring_Shock` 0.15 s later in the tier's second colour). |
| open | **The reveal.** The reveal backdrop with its sunburst (section 5.2). Two layers of `Rays` turn opposite ways. `Ring_Dashed` grow in with back easing and turn (Run 2, Legend 3). Motes drift out, sparkles twinkle. Confetti cannons fire (80 pieces) and 110 pieces fall from 0.6 s later. |
| open + 0.15 → + 0.95 | **The mutant drops in** from 760 px above, spinning 2 turns, stretched 15% tall, and lands on the pedestal with a squash, a dust ring, a flat `Ring_Shock` on the floor, a 4% punch and a 7 px shake. Then it sways and breathes as in 4.2. |
| open + 0.38 | The number drops back in from above to its card place (back easing, 0.4 s), at its final value. |
| open + 0.48 | The caption fades in: "ULTRA RARE", or the source's odds, such as "1 IN 4,000", when they are known. |
| open + 0.73 | The title on its ribbon, with "!!" (as in 4.2). |
| title + 0.055 s per letter + 0.37 | "HATCHED!" or "SPLICED!" pops in under it. |
| + 0.4 → + 0.8 | The name, chips and buttons slide up. **Legend:** the world news banner slides in at the top right with the card ("★ Tester got a Crowned Gold Leviathan!"), using the existing news text. |

Legend also shakes the camera 2.5 px while running, from the middle gate to the last.

### 4.4 The TIER UP banner

A band 96 px high, turned −5°, across the whole width at y 0.406:
- **Fill:** a gradient from the new tier's colour mixed 25% with white to its deep colour, at 94% opacity.
- **Edges:** 7 px navy lines on both edges, and a white line at 35% just inside the top.
- **Text:** "TIER UP!" in cream and gold, its letters bobbing, and the tier name in its colours to the right.
- **Motion:** it slides in from the left with back easing (0.2 s), holds, and slides out to the right (in-cubic, 0.78–1.0 s).

The next bonus waits 0.45 s longer, so the two never overlap.

---

## 5. Look

### 5.1 The tunnel

The preview draws the tunnel in 2D with perspective. A point (X, Y, Z) in front of the camera appears on screen at:
- x = 0.5 + 0.4375 · X / Z
- y = 0.4167 − 0.778 · (Y − 1.7) / Z

These are Scale values. They match a vertical field of view of about 65°.

**Recommended:** build it as **local 3D parts** far from the map (for example 5,000 studs up), made only on the client, and fly the camera through it. That way the Neon parts get the game's Bloom. The FOV kick is then a real `Camera.FieldOfView` punch (about −4°, back over 0.45 s). The egg, number, popups, lightning and all the reveal parts stay a ScreenGui on top. A `ViewportFrame` also works, without the glow.

Sizes in studs (1 preview unit = 3 studs):

| Piece | Size and placement |
|---|---|
| Floor | 25 studs wide. Stripes 6 studs long in two shades of the zone colour: the colour mixed 50% and 68% with `#0A0620`. A brighter seam every 18 studs. |
| Walls | 4 studs high on both edges, a little darker than the floor, with a **Neon** top edge in the zone colour mixed 30% with white. |
| Posts | **Neon** light posts on the walls every 9 studs, 3 × 9 studs, in the zone colour, fading out by 300 studs. |
| Gates | A rounded **Neon** arch every 42 studs (tier *k*'s gate at 42·*k*): 28 studs wide, 30 high, in the tier colour. The tier name sits on top in white Fredoka with a navy stroke. A Neon light pillar, 8 studs wide and 48 high, at 60% transparency, stands behind each gate's centre. When the camera passes, swap the gate for pieces that fly outward. |
| Props | One every 7.8 studs along the tunnel, on alternating random sides, 4 to 13 studs out from the walls and 4 to 14 studs up, bobbing 1 stud and turning. About 2.5 studs across, Neon or with a glow, in the zone colour. One kind per tier: Common cube, Uncommon leaf, Rare bubble, Epic crystal, Legendary coin (spinning), Mythic flame, Chromatic prism (rainbow edge), Divine feather, Celestial star, Cosmic ringed planet, Eternal ember, tier 12 cyan, magenta and white squares that jump about every 0.12 s. |
| Zones | The stretch past gate *k* has tier *k*'s colours: floor, walls, posts, props, motes, and a sky gradient from the colour mixed 82% with `#05020F` down to it mixed 45% with `#140A33`. A pale fog band in the next zone's colour sits on the horizon. |
| Motes | 90 small glowing balls in the zone colour, drifting toward the camera. |
| Camera | 5 studs above the floor, looking straight down the tunnel. |

### 5.2 Backdrops

The stage (levels 1 to 3, until the burst):
- a radial gradient from the current tier colour mixed 58% with `#1A0E40` in the middle to `#07040F` at the edges, at 86% over the dimmed world;
- the `Sunburst` in the tier colour mixed 35% with white, at 7% to 18% opacity as the number climbs, turning faster as it climbs (0.1 to 0.35 rad/s);
- a white spotlight at 13%, and an edge tint in the tier colour at 30%.

The reveal (after the burst or the opening):

| Tier | Middle → edge | Rays and the two-tone sunburst | Rings |
|---|---|---|---|
| Chromatic | `#7B4FE0` → `#1E0F4A`, plus a slowly turning rainbow wheel at 35% overlay | `#4FF0FF`, `#FF5FC8`, `#FFE14A` | the same three |
| Cosmic | `#B0249E` → `#140E38` | `#FF4FD8`, `#8E6BFF` | `#FF4FD8`, `#8E6BFF`, `#FFB8F0` |
| Eternal | `#C8123A` → `#2A0410` | `#FF2E4D`, `#FFB020` | `#FFB020`, `#FF2E4D`, `#FFD27A` |
| Tier 12 | `#1B1645` → `#020205`, with dark scanlines (2 px every 4 px, 16%) over everything | `#00F0FF`, `#FF00D4` | `#00F0FF`, `#FF00D4`, `#E6FFFF` |
| others | the tier colour mixed 35% with `#2A1460` → the second colour mixed 60% with `#0B0620` | the tier colour and its light colour | the tier colour |

The reveal sunburst: the first colour at 26%, with a second copy at 92% size in the second colour at 70% of that, turned half a wedge, both turning at 0.14 rad/s.

### 5.3 The stage pieces

| Piece | How |
|---|---|
| `Pedestal` | tinted with the tier colour mixed 55% with white; a pulsing `Ring` in the tier colour lies flat on its top face. Its top face's centre is 150/420 down the sprite. |
| `Sunburst` | 20 soft wedges; scale it to cover the screen from the egg's middle (1,500 px across in the preview). |
| Spotlight | `Beam`, upside down, from above the screen down to the pedestal, white, 13%. |
| Shadows | a black ellipse at 35% under the egg (30% under the mutant), shrinking as it rises. |

### 5.4 Egg colours

The egg now wears the colours of **the tier the number has reached**. It starts Common and flips into each tier on the way:
- fill: white mixed 30% with the tier colour;
- spots: the tier colour;
- tier 12: fill `#34304E`, spots cyan `#00F0FF`, and its inner light switches between cyan and magenta every 0.25 s.

The stand, garden or wild egg can show its own look while it drops, then take the tier colours at the first flip.

The egg is three layers plus cracks, and for the burst a cap and a bottom:
- `Egg_Fill` tinted with the fill, `Egg_Spots` tinted with the spots, `Egg_Line` untinted, `Egg_Crack_1` to `_3` untinted;
- `Egg_Top_Fill`, `Egg_Top_Spots`, `Egg_Top_Line` and `Egg_Bottom_*`: the same egg cut along a zigzag, the same size, so they line up with the whole egg.

The Specimen Crate uses the crate's picture with the same drop, squash and burst, and wood-coloured shards.

### 5.5 The mutant

Show the mutant **live in 3D** in a `ViewportFrame`, turning about its vertical axis, as the preview's turntables do:
- Angle 0° faces the camera; the resting view is **−25°** (three-quarter).
- **Spin in:** from −25° − 360° × turns to −25°, with out-cubic easing.
- **Sway:** −25° + 14° × sin(1.15 × t), easing in over the first 0.67 s.
- **Land:** scale X × (1 + 0.8 s), Y × (1 − s), with s = 0.24 × e^(−6t) × cos(19t).
- **Breathe:** Y × (1 + 0.014 × sin(2.6 t)).
- The preview fakes the live view with 72 pictures per mutant, 5° apart (`tools/turntables/`), cross-fading between neighbours.
- Where a live view is not possible, use the body picture and fake the spin with an X-scale flip.

### 5.6 Confetti cannons

- **Two bursts**, from just inside the bottom corners.
- **Launch:** each piece leaves within 0.22 s, at 2,000 to 3,000 px/s, 13° to 45° in from straight up.
- **Flight:** gravity 900 px/s² with air drag 3.4 per second, so pieces rise to the top third, slow, and flutter down at about 260 px/s. They sway ±26 px and spin, flipping with X scale cos(t).
- **Fade:** they fade out from 3.2 s to 4 s.
- **Colours:** the tier colour, its second colour, white, gold `#FFD23F` and the light colour. Chromatic uses `#78FFEB`, `#FF7AC8`, `#FFE66B`, white and `#A27BFF`; tier 12 uses cyan, magenta and white.

### 5.7 Bonus colours (popups, lightning, edge tints)

| Bonus | Colour | Text |
|---|---|---|
| Trait | the trait's rarity colour (Common grey to Legendary gold, limited `#FF5A5A`) | `HORNS +15%` |
| Aura | the aura colour (Gold `#FFC832`, Diamond `#96E1FF`, Rainbow `#FF78DC`, Shadow `#9646FF`, Cosmic `#5AB4FF`) | `GOLD AURA ×1.8` |
| Element | the element colour | `FIRE +25%` |
| Size Big or larger | `#4FE3FF` | `HUGE SIZE!` (it changes income, not power, so the number does not move) |

Order: traits from weakest to strongest, then aura, then element, then size.

### 5.8 Camera

The preview moves one camera over the whole scene (in game: a UIScale and Rotation on the root frame, or the real camera in the tunnel). The UI on top gets 30% of the shake only.

| Move | How |
|---|---|
| Punch | zoom in by 3% to 8% within 12% of its time, then back with in-quad over the rest (0.3 to 0.9 s) |
| Push | a slow zoom in during the charge (sine), let go over 0.45 s at the burst |
| Roll | ±1° to ±1.7°, three swings that die away over 1 s |
| Shake | random offsets that die away with (1 − t)², 3 to 14 px |

Zoom is around the egg's middle (levels 1 to 3) or the egg in the tunnel. It is never below 100%, so no edges show.

---

## 6. Tier 12 (`?@$73.gndkx!`)

Preview: `1_Preview_Videos/6_Glitch_Tier12.mp4`, storyboard `3_Storyboards/6_Glitch_Tier12.png`.

This is the Legend, glitched. **Never show the word "Glitched".**
- The tier is always written `?@$73.gndkx!`. It is never upper-cased, and it keeps scrambling (use the existing GlitchName scramble).
- In the preview, about 22% of its characters are swapped for random ones every 0.08 s.
- Tier 12 uses cyan `#00F0FF` and magenta `#FF00D4` throughout.

Example (Shadow Horned Glitch: a Glitch body, base 250,000, already tier 12; Horns +15%, then the Shadow aura ×8, final 2,300,000x):
- 12 gates, the last at 9.20, arrives at 10.20;
- bonuses at 10.55 and 12.05;
- heartbeats at 14.50 and 15.10;
- the ring tears at 15.60;
- the glitch screen from 16.00 to 17.70;
- the reveal tears in from 17.70;
- card at 20.08.

| Time | Beat |
|---|---|
| 0.00 → last gate | The Run with the Legend's shake, and gates a little faster still: the first gap 1.2 s, each gap ×0.88, never under 0.45 s. The tunnel has a gate for every tier up to the base tier; a Glitch body gets all 12. |
| tier 12's zone | The stretch past gate 12 is black, with a sky from `#020206` to `#170A2C` and floor stripes `#10122A` and `#0A0A18`. Its left posts are cyan and its right posts magenta. Its props are jumping cyan, magenta and white squares. |
| gate 12 | **Torn.** Its left half is cyan and its right half magenta. Every 0.15 s each half jumps sideways by a random amount, up to 2 studs, and the right half also jumps up or down a little. The tier name on top scrambles. A magenta pillar stands behind it. It shatters into cyan pieces. |
| from gate 12 on | The number's **digits scramble**: about 35% of them are swapped for one of `#%&?$`, re-rolled every 0.07 s. The tier name under it scrambles too, with cyan and magenta copies 3 px either side. The plate's rim, its "x" and the egg's inner light switch between cyan and magenta every 0.25 s. **Slices:** every 0.55 s, for 0.12 s, 4 thin bands of the screen (3 to 30 px high) shift sideways by up to 28 px, with a 2 px cyan or magenta line on top. |
| arena | The platform rim is cyan; the light pillars alternate cyan and magenta. |
| each bonus | Lightning as in the Run, but the bolts **alternate cyan and magenta**, starting with cyan. The edge tint, glow, sparks and floor ring take the bolt's colour. The popups keep the bonus colours. |
| blackout, 2 heartbeats | As in the Run, in cyan. |
| last beat + 0.5 → + 0.4 | **The ring tears in two.** Its left half, in cyan, slides 70 px left and 18 px up. Its right half, in magenta, slides 70 px right and 18 px down. Both fade to 30%. |
| + 1.7 s | **The glitch screen** (the existing one: "(name) broke reality"). The preview shows a version of it: a dark violet radial background, 2 px scanlines, 9 thin cyan and magenta bars (3 to 18 px) sliding slowly and jumping a little every 0.12 s. The line "Tester broke reality" resolves out of random letters from left to right, one every 0.03 s, with cyan and magenta copies either side, and grows from 94% to 106% while it is up. The player's name stays readable once it settles; "broke reality" keeps swapping a letter now and then. The scrambling tier name sits under it. It fades in over 0.15 s and out over 0.2 s. |
| screen end → + 0.35 | **The reveal tears in.** The reveal scene arrives in 16 horizontal bands. Each band starts within the first 0.22 s and slides in over 0.13 s from the left or the right, alternating, with a cyan or magenta edge that fades as it lands. Then two `Ring_Shock`s: cyan, and magenta 0.15 s later. |
| reveal | The tier 12 backdrop (section 5.2) with scanlines. 3 `Ring_Dashed`. Confetti in cyan, magenta and white. The mutant drops in spinning, with a cyan copy 6 px to its left and a magenta copy 6 px to its right, at 50%. For 0.12 s every 2 s they jump to 18 px. |
| open + 0.35 | The number drops in showing the real final value, which no longer scrambles; the tier name keeps scrambling. The caption shows the odds, "1 IN 250,000". |
| open + 0.7 | **The title scrambles in** on a dark violet ribbon with cyan and magenta copies of the ribbon either side. Random letters slam in (one every 0.055 s, as the title does) and lock into `?@$73.gndkx!` one by one. After that, about 12% of its letters keep swapping every 0.12 s. It has a cyan face and a magenta side, and cyan and magenta copies 4 px either side (7 px for a moment every 1.5 s). No "!!" is added; the name already ends in "!". No shine sweep. |
| card | "SPLICED!", then the name, chips and buttons as in the Run. Slices keep happening on the card, quietly: every 1.3 s for 0.1 s, 4 bands, up to 25 px. On the glitch screen they are stronger: every 0.4 s for 0.14 s, 5 bands, up to 38 px. |

**News:** everyone in the server gets the glitch screen, as today. There is no separate news banner.

**Safety.** The glitch looks broken without flashing:
- The slices move parts of the picture sideways; they do not change its brightness.
- The bars are thin and on black.
- The ghosts are offset copies at 50%.
- Nothing large blinks on and off, and slice bursts come at most 2.5 times a second.
- With Reduced Motion, see section 3.

---

## 7. Sprites (`2_Sprites/`)

All are white or grey on transparency, so `ImageColor3` tints them exactly like the preview, which multiplies.

**Blending.** Roblox UI has no additive blending. Use the sprites as they are, with transparency: glows and rays read well because the background behind them is dark. Where the preview adds light (glows, rays, rings, beams, lightning), a light tint at 0 to 0.3 transparency gives the same look.

| Sprite | Size | Tint | Use |
|---|---|---|---|
| `Glow` | 512 | yes | soft light behind eggs, mutants and the number; the bloom |
| `Rays` | 1024 | yes | turning light rays |
| `Sunburst` | 1024 | yes | **new:** the turning wedges behind the stage and the reveal |
| `Beam` | 256 × 1024 | yes | tunnel posts and pillars, arena pillars, the spotlight |
| `Crack_Beam` | 128 × 1024 | yes | **new:** light shooting out of the cracks; its origin is the bottom centre |
| `Line_Glow` | 96 × 1024 | yes | the heartbeat line and the opening's edges |
| `Vignette` | 1024 | yes | edge tints (stretch to the screen) |
| `Ring`, `Ring_Thick` | 512 | yes | pulses, the heartbeat, the hover pad, landings |
| `Ring_Shock` | 512 | yes | shockwaves |
| `Ring_Dashed` | 1024 | yes | turning rings behind the reveal |
| `Sparkle` | 256 | yes | twinkles, bursts, sparks pulled in, bonus trails |
| `Bolt_1/2/3_Glow` | 256 × 1024 | yes | lightning glow |
| `Bolt_1/2/3_Core` | 256 × 1024 | no (white) | lightning core, on top of its glow |
| `Gate` | 1024 | yes | tunnel gates (or the arch shape for the 3D gates) |
| `Puff` | 256 | no | dust and pop smoke |
| `Shard_1` to `4` | 160 | yes | egg shell pieces (navy edge kept) and gate pieces |
| `Confetti_Rect`, `_Circle`, `_Star` | 64 | yes | confetti; flip by scaling X with cos(time) |
| `SpeedLine` | 48 × 512 | yes | radial speed lines, the hover pad's trail, sparks pulled in |
| `Pedestal` | 1024 × 420 | yes | **new:** the stage the egg and the mutant stand on (navy outline kept) |
| `Ribbon` | 1024 × 240 | yes | **new:** the banner behind the rarity title (navy outline kept) |
| `Egg_Fill` / `Egg_Spots` | 512 × 640 | yes | the egg |
| `Egg_Line`, `Egg_Crack_1/2/3` | 512 × 640 | no | outline, shine and cracks |
| `Egg_Top_Fill/Spots/Line`, `Egg_Bottom_Fill/Spots/Line` | 512 × 640 | Fill and Spots yes | **new:** the cap and the bottom shell for the burst |

---

## 8. Sounds

The preview videos have a synthesized sound track (`tools/make_sound.py`) so the timing can be heard. In game, use Roblox sounds at the same beats. All are UI sounds for one player, at volume 0.5 or less. Lower the music to 30% during levels 4 and 5. The preview mix peaks at −4 dB through a soft limiter.

| Cue | Beat | Preview sound | In game |
|---|---|---|---|
| `tick` | every change of the number (at most about 22 a second) | a tiny pluck, a note higher per tier (pentatonic) | the button click, pitch up per tier, volume 0.15 |
| `flip` | each egg flip | an upward whoop, then a bell in the tier's note | **new:** a short "whoop" plus the "collect" chime, pitch by tier |
| `whoosh` | the egg drops, the mutant spins in, the run starts | filtered noise | **new:** a soft whoosh |
| `thump` | the egg lands, the mutant lands | a low thud | the "place" sound, pitch 0.8 |
| `crack` | each crack | a crisp snap | the "collect" sound, pitch 1.4 |
| `pop`, `swish`, `ding` | a bonus bursts out, flies, lands in the number | a bloop, a short whoosh, a bell | the "discover" sound, a swish, a chime |
| `tierup` | TIER UP | a quick rising 4-note arpeggio | **new:** a short rising jingle |
| `riser` | the charge | noise and a tone climbing, trembling faster | **new:** a soft riser |
| `boom` | the burst, the line opening | a soft low boom with a shimmer | the splice sound, faster (as the splice show's burst) |
| `letter` | each title letter | a tiny tick | the button click at volume 0.2, one step higher per letter |
| `fanfare` | the title is done | a bell arpeggio, 3 notes for Common up to 7 for the top tiers; tier 12 goes out of tune | one of the two reveal sounds |
| `sparkle` | the shine sweep | 5 tiny high bells | a soft twinkle |
| `confetti` | the cannons | little pops | **new:** soft party poppers |
| `hum` | the tunnel run | a low engine and wind, rising | **new:** a soft looping whoosh, pitch up with speed |
| `gate` | each gate | a whoosh, a soft kick and the tier's note | the button click one semitone higher per tier, plus a swish |
| `zap` | lightning | a crackle | **new:** a short electric zap, volume 0.4 |
| `swell` | into the blackout, and toward the opening | a falling, then a rising tone | **new:** a short rising whoosh |
| `heartbeat` | each beat | lub-dub | **new:** a soft low thump |
| `chime` | the world news banner | two notes | the news sound |
| `tear`, `glitch`, `blip` | tier 12: the ring tears, the glitch screen, each slice burst | a falling buzz, square-wave blips | the existing `glitch` sound (the error sound at half speed), volume 0.4 |

The exact time of every cue is in `timelines.json`, under `sound`.

---

## 9. The preview tools (`tools/`)

- `reveal.js`: the engine. `stageTimeline()` and `runTimeline()` hold every timing rule above, `PREVIEWS` holds the six sample mutants, and `soundEvents()` lists the sound cues.
- `reveal_preview.html?play=pop|shine|climb|run|legend|glitch`: loops one level in real time in a browser (silent).
- `node render_previews.js [levels]`: renders the MP4s into `1_Preview_Videos/` (three levels at a time) and writes `timelines.json`.
- `python make_sound.py`: synthesizes `sound/<level>.wav` from the cues, puts it into the MP4s, and rebuilds `0_All_Levels.mp4`. Run it after `render_previews.js`.
- `python make_storyboards.py`: renders the storyboard sheets.
- `turntables/<mutant>/t_00.png` to `t_71.png`: the six sample mutants (and the Blob), 5° apart, rendered from the game's own kits by `blender/render_reveal_turntables.py`. `portraits/` holds the still hero portraits from `blender/render_reveal_portraits.py`.
- The sprites are made by `blender/make_reveal_sprites.py`.
- **Fonts for the preview only:** Fredoka (stands in for Fredoka One) and Nunito (stands in for Builder Sans), both under the SIL Open Font License.
