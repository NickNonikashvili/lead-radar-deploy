# Mutant Reveal: the new "you got a mutant" animation

For the code session. This is a spec with art and numbers, not a code patch, as GAME_STATE.md asks.

**What it is.** One reveal animation for every way a player gets a new mutant. It grows with the rarity:
- **Common and Uncommon:** a quick egg pop.
- **Chromatic and up:** a full show. The egg flies through a tunnel with one gate per tier while the counter climbs. Each bonus then strikes it with lightning, the screen goes dark with a heartbeat, and a line of light opens onto the mutant while the rarity types itself out.
- **Tier 12 (`?@$73.gndkx!`):** the full show, glitched. It ends with the "broke reality" screen and a reveal that tears in.

**Every level shows the POWER counter on top.** It climbs through the tiers while the egg charges, then stays on the final card with the final power and tier.

Watch `1_Preview_Videos/` first. Every time and size below comes from the preview engine in `tools/` (`timelines.json`), so the videos and this page agree.

| Folder | What |
|---|---|
| `1_Preview_Videos/` | one MP4 per level, 1280 × 720, 30 fps, silent; `6_Glitch_Tier12.mp4` is tier 12; `0_All_Levels.mp4` plays all six |
| `2_Sprites/` | 32 PNGs, white or grey, tinted in game with `ImageColor3` |
| `3_Storyboards/` | one sheet per level with a frame at each beat |
| `tools/` | the preview engine (open `reveal_preview.html?play=run` in a browser), the renderers, the hero portraits |

---

## 1. Which level plays

The level follows the mutant's **final tier**, the one the card shows, after traits, aura and element.

| Level | Tiers | Until the card | What it adds |
|---|---|---|---|
| **1 Pop** | Common, Uncommon | 1.7 s | Egg wobbles twice while the counter climbs, then pops. Rarity and name on a small plate. |
| **2 Shine** | Rare, Epic | 3.0 s | Rays, 3 wobbles with cracks (each crack takes the counter into the next tier), charge, burst with rings, the rarity word punches in. Confetti from Epic. |
| **3 Climb** | Legendary, Mythic | about 5.5 s | A POWER counter climbs through a gate for each tier. Bonuses stack as popups. Cracks leak light, then a soft bloom burst. The rarity types itself letter by letter. |
| **4 The Run** | Chromatic, Divine, Celestial | about 11.5 s | The full show, as in the reference video: tunnel run, arena, lightning bonus chain with TIER UP, blackout heartbeat, the line opens, the big reveal, the typed "CHROMATIC!!". |
| **5 Legend** | Cosmic, Eternal | about 12.5 s | The Run, plus a faster tunnel with camera shake, 3 heartbeats instead of 2, a second shockwave, 3 rings, and the world news banner. |
| **Tier 12** | `?@$73.gndkx!` | about 13.5 s | The Legend, glitched: a torn last gate, scrambling counter, cyan and magenta lightning, the ring tears in two, the "broke reality" screen, and the reveal tears in (section 6). |

The same mutant can play different levels in different places (section 2).

---

## 2. Where it plays

| Source | Level | Notes |
|---|---|---|
| Stands: Sprout, Bloom, Toxic, Gilded, Glacier, Void | by tier | The egg takes the stand's colours (section 5.3). |
| Garden eggs: plain and golden, incubator hatch | by tier | |
| Wild eggs: Mythic and Chromatic | by tier, **at least Climb** | The player saw the mutant before buying, so this is a celebration more than a surprise. |
| Specimen Crate | by tier | |
| Mutant Wheel | by tier, **from the burst on** | The sliding card strip already builds suspense. When it stops, play the level from its burst beat: skip the egg, the climb and the tunnel. |
| Splice claim | by tier, **final part only** | Keep the in-world splice show. It already climbs through the tiers and lands the child. The new reveal replaces the old reveal card: levels 1 to 3 play from the burst, levels 4, 5 and tier 12 from the blackout heartbeat. |
| Specimen Shop, Mutant Dealer, Store pets (Starter Pet, Skater Pet, Community Pet) | **at most Shine** | The player knows what they bought, so there is no climb. |

---

## 3. Rules for every level

- **The POWER counter is on top in every level.** It appears with the egg, climbs through the tiers while the egg charges (section 4), and stays on the final card, a little smaller and higher, showing the final power and tier. In levels 4, 5 and tier 12 it fades out with the blackout and drops back in with the card.
- **Any tap skips** straight to the final card, as in the splice show. The "tap anywhere to skip" hint fades in from the first second. Level 4 and 5 show it from 0.6 s.
- **The HUD and the avatar hide** while it plays, as in the splice show. Only the player who got the mutant sees it. News uses the existing rules: Legendary to Chromatic to the server, Divine and up to every server.
- **No full-screen flashing.** The brightest moments are:
  - A radial glow at 55% opacity at most. It rises over 0.1 s or more and falls over 0.35 s or more.
  - Edge tints, using the `Vignette` sprite, at 0.62 opacity at most. The bonus chain spaces them 0.72 s apart, which is under 1.5 per second.
  - Lightning flicker, which stays on the bolt sprite and never covers the screen.
  - The blackout, which is a 0.35 s fade.
- **Reduced Motion on:** show only the final card, with the counter on top showing the final power. The backdrop is still (rays and rings do not turn), with no egg, tunnel, lightning, shake, heartbeat or confetti. The card fades in over 0.2 s. For tier 12 there are no slices or colour ghosts, and the name changes one letter at a time every 0.5 s.
- **Length cap:** the chain shows at most **4 bonuses**, the 4 biggest. If the base tier needs more than 4 s of tunnel, shrink all gate gaps by the same factor so the tunnel takes 4 s.
- **Several mutants at once** (hatching more than one): play the highest level for the best one, then show the rest as Pop cards one after another, or as a grid if the game has one.
- **Sound** is UI only and soft (section 8). The owner asked for no loud sounds when things appear.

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
| Egg, levels 1 to 3 | bottom centre at (0.5, 0.65 to 0.69) | 0.29 to 0.33 of screen height |
| Egg in the tunnel | bottom centre at (0.5, 0.72), hopping 14 px | 0.21 high |
| Egg in the arena | (0.5, 0.78) | 0.28 high |
| Mutant | Pop (0.5, 0.47); Shine and Climb (0.5, 0.53); levels 4, 5 and tier 12 (0.5, 0.575) | 0.35 high in Pop, 0.42 in Shine and Climb, 0.38 in the rest; at most 0.34 of the width |
| POWER counter plate, while the egg is in play | (0.5, 0.114) | 0.258 × 0.164 |
| POWER counter plate, on the card | (0.5, 0.089) | 80%: 0.206 × 0.131. It moves there over 0.4 s (in-out cubic) from the burst, or drops in from above with back easing (0.4 s) after a blackout |
| Caption ("ULTRA RARE" or the odds, levels 4, 5 and tier 12) | (0.5, 0.189) | text 0.031 high |
| Rarity title | Shine (0.5, 0.244), Climb (0.5, 0.247), levels 4, 5 and tier 12 (0.5, 0.264) | text 0.1 to 0.106 high |
| Subtitle ("HATCHED!" or "SPLICED!") | (0.5, 0.358) | text 0.039 high |
| Bonus popups, newest | (0.5, 0.285 to 0.3) | text 0.069 high; each older row 52 px lower and 78% the size; only 4 show |
| Name | (0.5, 0.79 to 0.8) | text 0.056 high, with a NEW! badge on the left (`#FF4F7B`, turned −10°, gently pulsing) |
| Chips: power, income, traits, aura | (0.5, 0.86) | game chip style |
| Buttons: "Awesome!" and the source's own button ("Hatch again", "Equip", "Splice again") | (0.418 and 0.582, 0.947) | 190 × 48 px |
| Pop plate (level 1 only) | (0.5, 0.85) | 420 × 100 px cream panel with the rarity word on its top edge |

---

## 4. Beat sheets

Times are in seconds from the start. Easing: "back" is an overshoot (Roblox `Enum.EasingStyle.Back`), "cubic" is `Cubic`, "sine" is `Sine`.

### 4.1 Level 1 · Pop (Common, Uncommon)

| Time | Beat |
|---|---|
| 0.00–0.25 | The world dims to 50% black and blurs 2 px. A soft white `Glow` sits behind the egg. |
| 0.05–0.35 | The egg grows in with back easing. The POWER counter fades in on top, at 0. |
| 0.35–1.00 | Two wobbles of ±11° around the egg's bottom centre. The counter climbs to the mutant's power (out-cubic), entering each tier on the way in equal steps and popping to 112% as it does. |
| 1.00–1.12 | Squash: X ×1.14, Y ×0.82. |
| 1.12 | **Pop.** The egg hides. 7 `Puff` fly out, growing and fading over 0.55 s. 4 `Shard` in the egg colour fly out and fall under gravity. One `Ring` in the tier colour grows from 40 to 230 px over 0.5 s. |
| 1.12–1.45 | The mutant grows in with back easing, then bobs ±4 px. 6 sparkles twinkle. The counter moves to its card place (1.12–1.52). |
| 1.35–1.70 | The plate slides up from below with back easing: rarity word, name, power and income. |
| 2.00 | The "tap" hint fades in. The card waits for a tap. |

### 4.2 Level 2 · Shine (Rare, Epic)

| Time | Beat |
|---|---|
| 0.00–0.30 | The world dims to 66% and blurs 3 px. `Rays` fade in and turn slowly (0.25 rad/s). A `Glow` sits behind the egg. Both take the counter's current tier colour. |
| 0.10–0.40 | The egg grows in. The POWER counter fades in on top, at 0. |
| 0.45–1.90 | Three wobbles, each wider (7° to 15°). Cracks 1, 2 and 3 appear at 0.95, 1.45 and 1.90, each with a small puff of sparkles. The counter climbs from 0.45, and **each crack takes it into the next tier** (an Epic: Uncommon, Rare, Epic; a Rare: cracks 2 and 3 for Uncommon and Rare). It pops to 112% at each, and the rays, glow and egg light change to that tier's colour. The rays and glow grow brighter. |
| 1.90–2.20 | Charge: the egg shakes fast, swells 6% and lights up from inside in the tier colour. The counter climbs to the final power. The screen shakes 4 px. |
| 2.20 | **Burst.** 6 shards and 6 puffs. A `Ring_Shock` in the tier colour grows to 420 px, then a white-tinted `Ring` to 300 px. 14 sparkles. The screen shakes 9 px. |
| 2.20–2.60 | The mutant grows in from 20% with back easing. The counter moves to its card place (2.20–2.60). |
| 2.25–2.55 | The rarity word ("EPIC!") punches in from 230% to 100%, from −14° to −3°, then sways ±1°. |
| 2.30 | Confetti (Epic only): 70 pieces in the tier colour, white and gold. |
| 2.60–3.00 | The name, chips and buttons slide up. |

### 4.3 Level 3 · Climb (Legendary, Mythic)

The climb has **one step per tier from Common to the mutant's base tier**. The base tier is the tier of the body's power before traits, aura and element. The first step is at 0.55 s. The gap starts at 0.5 s and each gap is ×0.86 the one before, but never under 0.24 s. Each bonus comes 0.5 s after the one before, starting 0.15 s after the last step.

Example (Gold Horned Dragon: base 550, Mythic):
- steps at 0.55, 1.05, 1.48, 1.85, 2.17, 2.44
- bonuses at 2.83 and 3.33
- burst at 4.28
- card at 5.5

| Time | Beat |
|---|---|
| 0.00–0.40 | The world dims to 84%, blurs 4 px, and gets an edge tint in the current tier colour. |
| 0.10–0.40 | The egg grows in. The POWER counter fades in on top, at 0, Common. |
| each step | A `Gate` in that tier's colour zooms from behind the egg toward the camera, from 25% to 340% over 0.55 s, then gone. A `Ring` leaves the egg. The egg hops 14 px. The counter ticks up to that tier's lowest power and pops to 112%. The tier name under it changes colour. Radial `SpeedLine`s get faster. The egg's inner glow takes the tier colour. |
| last step | The counter climbs on to the base power. |
| each bonus | Sparkle burst, a `Ring_Shock` and an edge tint in the bonus colour. The popup lands on top of the stack. The counter climbs to the new power over 0.3 s. Screen shake 7 px. |
| burst − 0.45 | The cracks grow over 0.45 s while `Rays` leak out of the egg. |
| burst | **Bloom:** a white `Glow`, 1,500 px across, rises to 55% in 0.22 s and fades in 0.45 s. 7 shards, `Ring_Shock` to 520 px, `Ring` to 380 px. Screen shake 12 px. The popups fade out over 0.3 s. The counter stays, showing the final power, and moves to its card place (0.4 s). |
| burst → +0.4 | The mutant grows in from 30%. Rays, glow and one turning `Ring_Dashed` appear behind it. 90 pieces of confetti. |
| burst + 0.15 | The rarity title types itself, one letter every 0.07 s. Each letter drops from 240% size and 40 px higher, turned −17°, with back easing over 0.26 s. |
| title + 0.25 s after the last letter | The name, chips and buttons slide up (0.4 s). |

### 4.4 Level 4 · The Run (Chromatic, Divine, Celestial)

The tunnel has **one gate per tier from Common to the base tier**, like the biome zones in the reference video:
- The first gate is passed at 1.40 s.
- The gap between gates starts at 0.75 s; each gap is ×0.9 the one before, never under 0.3 s.
- After the last gate the camera slows to a stop in 0.85 s.
- The bonuses come 0.72 s apart.

Example (Rainbow Winged Kitsune: base 420 Legendary, final 3,360 Chromatic):
- gates at 1.40, 2.08, 2.68, 3.23, 3.72
- arrives at 4.57
- bonuses at 4.82, 5.54, 6.26
- blackout at 7.06
- opens at 9.16
- card at 11.5

| Time | Beat |
|---|---|
| 0.00–0.45 | The world fades out as the tunnel fades in around the egg. |
| 0.65 → last gate | **The run.** The camera flies down the tunnel, faster at each gate. The egg rides ahead of the camera at the bottom centre, hopping and glowing in the current tier colour. White `SpeedLine`s stream from the vanishing point, faster with speed. |
| each gate | The counter ticks into the next tier and pops. An edge tint flashes softly in the new tier colour, 0.55 at most, over 0.3 s. The zone past the gate takes that tier's colours: floor, walls, posts, sky and motes. |
| last gate + 0.1 → +0.85 | **Arrival.** The tunnel cross-fades over 0.75 s to the arena: a dark round platform with a rim in the base tier colour, 7 light pillars behind it, and a pulsing `Ring` on the floor. The egg lands with back easing. |
| each bonus (0.72 s apart) | **Lightning.** A bolt strikes the egg from the top of the screen: `Bolt_n_Glow` in the bonus colour, with `Bolt_n_Core` in white over it. It flickers for 0.32 s. Also: an edge tint in the bonus colour (0.62 at most, in over 0.1 s and out over 0.45 s), a `Glow` on the egg, 18 sparkles and a flat `Ring_Shock` on the floor. Screen shake 8 px. The egg cracks one more step. The popup lands on top of the stack, and the counter climbs over 0.35 s. |
| bonus that changes the tier | A second bolt, screen shake 14 px, and the counter's tier name changes colour. A "TIER UP!" tag pops beside the counter for 0.9 s. |
| last bonus + 0.8 → +0.35 | **Blackout.** Everything fades to black over 0.35 s with sine easing, the counter too. |
| + 0.25, + 0.75 | **Heartbeat.** A small `Ring` in the final tier colour, with a soft `Glow` and a white dot, swells in and out: 2 beats 0.5 s apart, each ring a little bigger (46 px, then 56 px). |
| + 0.45 after the last beat | The ring shrinks to a dot (0.25 s). The dot stretches into a vertical line, `Line_Glow` in the tier colour with a thin white core, from 8 to 640 px high in 0.3 s. |
| line end → + 0.35 | **The line opens** like a door. A clipping frame widens from the centre with in-cubic easing, showing the reveal scene. The opening's two edges glow white, and a soft white glow peaks at 50% in the middle, not a flash. Then a `Ring_Shock` in the tier colour grows to 760 px. Screen shake 8 px. |
| open | **The reveal.** The backdrop is a radial gradient in the tier's palette (section 5.2). Two layers of `Rays` turn opposite ways. 2 `Ring_Dashed` grow in with back easing and turn. Motes drift out, sparkles twinkle, and 130 pieces of confetti fall. The mutant scales from 150% to 100% and bobs ±6 px. |
| open + 0.35 | The POWER counter drops back in from above to its card place (back easing, 0.4 s), showing the final power and tier. |
| open + 0.4 | The caption fades in: "ULTRA RARE", or the source's odds, such as "1 IN 4,000", when they are known. |
| open + 0.65 | The rarity types itself with "!!", one letter every 0.07 s (as in Climb). Chromatic letters each take their own hue. |
| title + 0.07 s per letter + 0.15 | "HATCHED!" or "SPLICED!" pops in under it. |
| + 0.35 → + 0.75 | The name, chips and buttons slide up. |

### 4.5 Level 5 · Legend (Cosmic, Eternal)

The same as the Run, with these changes:
- **Gates:** the gap starts at 0.62 s, ×0.87 each, never under 0.24 s. For a Cosmic base that is 10 gates, done by 4.34 s.
- **Camera shake:** 2.5 px while running, from the middle gate to the last.
- **Heartbeat:** 3 beats instead of 2.
- **Reveal:** 3 `Ring_Dashed` instead of 2, and a second `Ring_Shock` 0.15 s after the first, in the tier's second colour. Opening shake 14 px.
- **World news banner:** slides in at the top right with the card ("★ Tester got a Crowned Gold Leviathan!"). It uses the existing news text.

Example (Crowned Gold Leviathan: base 35,000 Cosmic, final 132,300 Eternal; the Gold aura lifts it Cosmic → **Eternal** mid-chain):
- arrives at 5.19
- bonuses at 5.44, 6.16, 6.88
- heartbeats at 8.28, 8.78, 9.28
- opens at 10.28
- card at 12.5

---

## 5. Look

### 5.1 The tunnel

The preview draws the tunnel in 2D with perspective. A point (X, Y, Z) in front of the camera appears on screen at:
- x = 0.5 + 0.4375 · X / Z
- y = 0.4167 − 0.778 · (Y − 1.7) / Z

These are Scale values. They match a vertical field of view of about 65°.

**Recommended:** build it as **local 3D parts** far from the map (for example 5,000 studs up), made only on the client, and fly the camera through it. That way the Neon parts get the game's Bloom, as in the reference video. The egg, counter, popups, lightning and all the reveal parts stay a ScreenGui on top. A `ViewportFrame` also works, without the glow.

Sizes in studs (1 preview unit = 3 studs):

| Piece | Size and placement |
|---|---|
| Floor | 25 studs wide. Stripes 6 studs long in two shades of the zone colour: the colour mixed 50% and 68% with `#0A0620`. A brighter seam every 18 studs. |
| Walls | 4 studs high on both edges, a little darker than the floor, with a **Neon** top edge in the zone colour mixed 30% with white. |
| Posts | **Neon** light posts on the walls every 9 studs, 3 × 9 studs, in the zone colour, fading out by 300 studs. |
| Gates | A rounded **Neon** arch every 42 studs (tier *k*'s gate at 42·*k*): 28 studs wide, 30 high, in the tier colour. The tier name sits on top in white Fredoka with a navy stroke. A Neon light pillar, 8 studs wide and 48 high, at 60% transparency, stands behind each gate's centre. |
| Zones | The stretch past gate *k* has tier *k*'s colours: floor, walls, posts, motes, and a sky gradient from the colour mixed 82% with `#05020F` down to it mixed 45% with `#140A33`. A pale fog band in the next zone's colour sits on the horizon. |
| Motes | 90 small glowing balls in the zone colour, drifting toward the camera. |
| Camera | 5 studs above the floor, looking straight down the tunnel. |

### 5.2 Reveal backdrops

| Tier | Middle → edge | Rays | Rings |
|---|---|---|---|
| Chromatic | `#7B4FE0` → `#1E0F4A`, plus a slowly turning rainbow wheel at 35% overlay | `#4FF0FF`, `#FF5FC8`, `#FFE14A` | the same three |
| Cosmic | `#B0249E` → `#140E38` | `#FF4FD8`, `#8E6BFF` | `#FF4FD8`, `#8E6BFF`, `#FFB8F0` |
| Eternal | `#C8123A` → `#2A0410` | `#FF2E4D`, `#FFB020` | `#FFB020`, `#FF2E4D`, `#FFD27A` |
| Tier 12 | `#1B1645` → `#020205`, with dark scanlines (2 px every 4 px, 16%) over everything | `#00F0FF`, `#FF00D4` | `#00F0FF`, `#FF00D4`, `#E6FFFF` |
| others | the tier colour mixed 35% with `#2A1460` → the second colour mixed 60% with `#0B0620` | the tier colour and its light colour | the tier colour |

Levels 1 to 3 keep the dimmed, blurred world behind instead of a backdrop.

### 5.3 Egg colours

The egg is three layers plus a crack overlay:
- `Egg_Fill`, tinted with the egg's main colour,
- `Egg_Spots`, tinted with its second colour,
- `Egg_Line`, untinted,
- `Egg_Crack_1` to `_3`, untinted.

Suggested colours:

| Egg | Fill | Spots |
|---|---|---|
| Sprout Stand | `#B9F28A` | `#3A9C66` |
| Bloom Stand | `#FFC6E4` | `#E0559A` |
| Toxic Stand | `#D9FF6B` | `#5BA31A` |
| Gilded Stand | `#FFE6A6` | `#E07A00` |
| Glacier Stand | `#DDF4FF` | `#4FA8FF` |
| Void Stand | `#D9C8FF` | `#6F45E0` |
| Plain egg | `#FFF3D6` | `#C9A46A` |
| Golden egg | `#FFE07A` | `#E0A21F` |
| Mythic egg | `#FFD1DC` | `#C21F4E` |
| Chromatic egg | `#E9FFFB` | `#FF7AC8` |
| Any egg holding a tier 12 (preview) | `#4A4A5E` | `#00F0FF` |
| Specimen Crate | use the crate's own picture with the same wobble, squash and burst, and wood-coloured shards | |

### 5.4 Bonus colours (popups, lightning, edge tints)

| Bonus | Colour | Text |
|---|---|---|
| Trait | the trait's rarity colour (Common grey to Legendary gold, limited `#FF5A5A`) | `HORNS +15%` |
| Aura | the aura colour (Gold `#FFC832`, Diamond `#96E1FF`, Rainbow `#FF78DC`, Shadow `#9646FF`, Cosmic `#5AB4FF`) | `GOLD AURA ×1.8` |
| Element | the element colour | `FIRE +25%` |
| Size Big or larger | `#4FE3FF` | `HUGE SIZE!` (it changes income, not power) |

Order: traits from weakest to strongest, then aura, then element, then size.

---

## 6. Tier 12 (`?@$73.gndkx!`)

Preview: `1_Preview_Videos/6_Glitch_Tier12.mp4`, storyboard `3_Storyboards/6_Glitch_Tier12.png`.

This is the Legend, glitched. **Never show the word "Glitched".**
- The tier is always written `?@$73.gndkx!`. It is never upper-cased, and it keeps scrambling (use the existing GlitchName scramble).
- In the preview, about 22% of its characters are swapped for random ones every 0.08 s.
- Tier 12 uses cyan `#00F0FF` and magenta `#FF00D4` throughout.

Example (Shadow Horned Glitch: a Glitch body, base 250,000, already tier 12; Horns +15%, then the Shadow aura ×8, final 2,300,000):
- 12 gates, the last at 4.82
- arrives at 5.67
- bonuses at 5.92 and 6.64
- heartbeats at 8.04 and 8.54
- the ring tears at 8.99
- the glitch screen from 9.39 to 10.89
- the reveal tears in from 10.89
- card at 13.5

| Time | Beat |
|---|---|
| 0.00 → last gate | The Run with Legend speeds and shake. The tunnel has a gate for every tier up to the base tier; a Glitch body gets all 12. |
| tier 12's zone | The stretch past gate 12 is black, with a sky from `#020206` to `#170A2C` and floor stripes `#10122A` and `#0A0A18`. Its left posts are cyan and its right posts magenta. |
| gate 12 | **Torn.** Its left half is cyan and its right half magenta. Every 0.15 s each half jumps sideways by a random amount, up to 2 studs, and the right half also jumps up or down a little. The tier name on top scrambles. A magenta pillar stands behind it. |
| from gate 12 on | The counter's **digits scramble**: about 45% of them are swapped for one of `0123456789#%&?$`, re-rolled every 0.07 s. Its tier name scrambles too, with cyan and magenta copies 3 px either side. The plate's rim and the egg's inner light switch between cyan and magenta every 0.25 s. **Slices:** every 0.55 s, for 0.12 s, 4 thin bands of the screen (3 to 30 px high) shift sideways by up to 28 px, with a 2 px cyan or magenta line on top. |
| arena | The platform rim is cyan; the light pillars alternate cyan and magenta. |
| each bonus | Lightning as in the Run, but the bolts **alternate cyan and magenta**, starting with cyan. The edge tint, glow, sparks and floor ring take the bolt's colour. The popups keep the bonus colours. |
| blackout, 2 heartbeats | As in the Run, in cyan. |
| last beat + 0.45 → + 0.4 | **The ring tears in two.** Its left half, in cyan, slides 70 px left and 18 px up. Its right half, in magenta, slides 70 px right and 18 px down. Both fade to 30%. |
| + 1.5 s | **The glitch screen** (the existing one: "(name) broke reality"). The preview shows a version of it: a dark violet radial background, 2 px scanlines, 9 thin cyan and magenta bars (3 to 18 px) sliding slowly and jumping a little every 0.12 s. The line "Tester broke reality" resolves out of random letters from left to right, one every 0.03 s, with cyan and magenta copies either side. The player's name stays readable once it settles; "broke reality" keeps swapping a letter now and then. The scrambling tier name sits under it. It fades in over 0.15 s and out over 0.2 s. |
| screen end → + 0.35 | **The reveal tears in.** The reveal scene arrives in 16 horizontal bands. Each band starts within the first 0.22 s and slides in over 0.13 s from the left or the right, alternating, with a cyan or magenta edge that fades as it lands. Then two `Ring_Shock`s: cyan, and magenta 0.15 s later. |
| reveal | The tier 12 backdrop (section 5.2) with scanlines. 3 `Ring_Dashed`. Confetti in cyan, magenta and white. The mutant has a cyan copy 6 px to its left and a magenta copy 6 px to its right, at 50%. For 0.12 s every 2 s they jump to 18 px. |
| open + 0.35 | The counter drops in showing the real final power, which no longer scrambles; the tier name keeps scrambling. The caption shows the odds, "1 IN 250,000". |
| open + 0.65 | **The title scrambles in.** Random letters drop in (one every 0.03 s, as the typed title does) and lock into `?@$73.gndkx!` one by one, every 0.07 s after a 0.25 s lead. After that, about 12% of its letters keep swapping every 0.12 s. It has a cyan face and a magenta side, and cyan and magenta copies 4 px either side (7 px for a moment every 1.5 s). No "!!" is added; the name already ends in "!". |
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
| `Glow` | 512 | yes | soft light behind eggs, mutants, counter; the bloom |
| `Rays` | 1024 | yes | turning light rays |
| `Beam` | 256 × 1024 | yes | tunnel posts and pillars, arena pillars |
| `Line_Glow` | 96 × 1024 | yes | the heartbeat line and the opening's edges |
| `Vignette` | 1024 | yes | edge tints (stretch to the screen) |
| `Ring`, `Ring_Thick` | 512 | yes | pulses, the heartbeat |
| `Ring_Shock` | 512 | yes | shockwaves |
| `Ring_Dashed` | 1024 | yes | turning rings behind the reveal |
| `Sparkle` | 256 | yes | twinkles and bursts |
| `Bolt_1/2/3_Glow` | 256 × 1024 | yes | lightning glow |
| `Bolt_1/2/3_Core` | 256 × 1024 | no (white) | lightning core, on top of its glow |
| `Gate` | 1024 | yes | tunnel gates (or the arch shape for the 3D gates) |
| `Puff` | 256 | no | pop smoke |
| `Shard_1` to `4` | 160 | yes, egg colour | egg shell pieces (navy edge kept) |
| `Confetti_Rect`, `_Circle`, `_Star` | 64 | yes | confetti; flip by scaling X with cos(time) |
| `SpeedLine` | 48 × 512 | yes | radial speed lines |
| `Egg_Fill` / `Egg_Spots` | 512 × 640 | yes | the egg |
| `Egg_Line`, `Egg_Crack_1/2/3` | 512 × 640 | no | outline, shine and cracks |

The mutant on the reveal is the game's live 3D view (ViewportFrame) or the 512 px body picture where a live view is not possible.

---

## 8. Sounds

All are UI sounds for one player, at volume 0.5 or less. Lower the music to 30% during levels 4 and 5.

| Beat | Sound |
|---|---|
| Egg wobble | the "place" sound, pitch 1.2, volume 0.3 |
| Crack | the "collect" sound, pitch 1.4 |
| Pop and burst | the splice sound, faster (as the splice show's burst) |
| Climb step and tunnel gate | the button click, one semitone higher per tier (as the splice show's tick) |
| Lightning | **new:** a short electric zap from the Roblox library, volume 0.4 |
| Bonus popup | the "discover" sound |
| Heartbeat | **new:** a soft low thump, once per beat |
| The line opens | **new:** a short rising whoosh |
| Reveal | one of the two reveal sounds |
| Typed letters | the button click at volume 0.2, one step higher per letter |
| Tier 12: the ring tears, the slices jump | the existing `glitch` sound (the error sound at half speed), volume 0.4 |

---

## 9. The preview tools (`tools/`)

- `reveal.js`: the engine. `timeline()` holds every timing rule above, and `PREVIEWS` holds the six sample mutants.
- `reveal_preview.html?play=pop|shine|climb|run|legend|glitch`: loops one level in real time in a browser.
- `node render_previews.js [levels]`: renders the MP4s into `1_Preview_Videos/` and writes `timelines.json`.
- `python make_storyboards.py`: renders the storyboard sheets.
- `portraits/`: the six sample mutants, rendered by `blender/render_reveal_portraits.py`. The sprites are made by `blender/make_reveal_sprites.py`.
- **Fonts for the preview only:** Fredoka (stands in for Fredoka One) and Nunito (stands in for Builder Sans), both under the SIL Open Font License.
