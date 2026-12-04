# AFTERSKY v3: Design Specification

The redesign of AFTERSKY's gameplay. It replaces the systems in the v2 GDD where they conflict, and keeps the world,
the story and every asset. Numbers here match the Luau reference modules in `Luau/` (when you change one, change both).

**Contents**
1. Pillars and the core loop
2. Art direction: the ash and the color
3. Constellations: physical and permanent stars, kits, mastery
4. The Star Seer and constellation missions
5. Races
6. Classes, stats and controls
7. Combat and PvP
8. The Colosseum (a separate place)
9. Progression and monsters
10. The Forge (a place, not a menu)
11. UI, inventory and icons
12. The world map
13. Monetization and Roblox policy
14. What happens to the v2 systems

---

## 1. Pillars and the core loop

**Three pillars define a character:** **Race** (rolled), **Class** (chosen), **Constellation** (found or bought).
Stats exist but are secondary. **Titles are removed.**

**Design goals**
- **Feel first.** Combat must feel as snappy and flashy as the best Roblox action games: fast M1 strings, dashes,
  big readable abilities, hit-stop and screen shake.
- **Always a next goal.** A rumor to chase, a mastery level to reach, a race evolution, a forge masterwork, a
  Colosseum rating.
- **Explore with clues.** The old rule "nothing is marked" is gone. Rumors give a map circle and three clues; the
  best clues still make you think.
- **Risk and reward.** Physical stars can be lost when you swap; upsets against stronger monsters pay out hugely.

**The core loop**
1. Fight monsters at or slightly above your level, earn XP, Star Dust and drops.
2. Spend Star Dust at the **Star Seer** on a **rumor** (a random star, odds shown).
3. Travel to the rumor's circle, unlock its clues, start and finish one of the star's **4 mission variants**.
4. Get the star as a **physical item**: bond it (equip) or store it in your **Star Pouch**.
5. Raise its **mastery** to unlock X, C, V, F and its Awakening; take it into PvP and the **Colosseum**.
6. Forge better gear at an **anvil**; evolve your **race**; repeat with stronger rumors (Fable at Lv 150, God Tier at 700).

---

## 2. Art direction: the ash and the color

**The rule:** the grey, dusty, starlit "Ash and Starlight" look now lives **only in the Ash Zone**: **Kindle** and
**the Graveyard of Trucks**. Step past the ridge and the world is **alive and saturated**. It's the game's first
"wow" moment, and it gives the story a new visual meaning: the ash is where the Strays wake; the world beyond
remembers color.

**Targets per region** (concept art in `Art/Regions/`, made from the existing renders so composition and models
match; lighting presets in `data/region_palettes.json`):

| Region | Look | Key colors |
|---|---|---|
| Kindle, Graveyard (Ash Zone) | Unchanged: grey ash, warm firelight, the Lantern | Ash grey, amber |
| Old Babel | Golden-hour sunset, turquoise flooded streets, vines and banners on the towers | Coral, magenta, amber, turquoise |
| The Rootwild | Emerald forest, sunbeams through the canopy, bioluminescent flowers, fireflies | Jade, lime, turquoise, pink |
| The Drowned Coast | Bright tropical lagoon at midday, pastel half-sunk houses, candy-striped lighthouse | Turquoise, mint, peach, lilac |
| The Underway | Magical neon metro: crystal veins, murals, warm lanterns | Cyan, magenta, warm gold |
| The Glasslands | Prismatic crystal desert at dusk, rainbow refraction, glittering glass rain | Magenta, cyan, gold, violet |
| The Frostbound Reach | Aurora nights over sparkling snow | Aurora green, violet, pink, sapphire |
| The Wound | Radiant star crater, rainbow-edged pillars of light | White-gold, rose, rainbow |
| The Skyfall Isles | Pastel dawn, waterfalls into the sky, rainbows | Pink, lavender, gold |
| The Endless Descent | Each floor its own vivid theme (sapphire palace, jade garden, crimson forge...) | Varies per floor |
| Starfall Rifts | Cosmic nebula light spilling into the world | Purple, magenta, teal |

**How to implement**
- **Lighting:** `Luau/Client/RegionLighting.client.lua` detects the region from the camera position and cross-fades
  Lighting, Atmosphere, ColorCorrection, Bloom and SunRays to that region's preset (4 s blend). The Ash Zone gets
  saturation -0.55; color regions get +0.18 to +0.35. Keep `DayNightCycle`; this tints on top of it.
- **Terrain and water:** recolor terrain materials per region with `Terrain:SetMaterialColor` per biome (grass
  greener in the Rootwild, sand pink-gold in the Glasslands, snow brighter blue-white). Set `Terrain.WaterColor` by
  region (turquoise in Old Babel and the Coast).
- **Models:** keep every model. Brighten them with SurfaceAppearance `Color` tints where needed (banners, house
  paint, foliage), and add emissive accents (`_Glow` meshes, Neon parts) in each region's colors.
- **Foliage and props:** add flowers, vines and banners in region colors. Remove the out-of-place ice props in the
  Frostbound Reach and the randomly placed firs (tester bugs 23-24).
- **Skyboxes:** the Ash Zone keeps the dark starless sky with the broken moon. Color regions use bright skies
  (sunset, blue day, aurora night, pastel dawn); the three moon fragments stay visible everywhere, ESE.
- **Particles:** ash in the Ash Zone; fireflies, pollen, sea spray, glass rain, snow, light motes elsewhere.

---

## 3. Constellations: physical and permanent stars, kits, mastery

### 3.1 Two kinds of star
| | Physical star | Permanent star |
|---|---|---|
| How you get it | Finish one of its missions (or a drop or trade, if trading is on) | **Robux only** (a developer product per star) |
| Where it lives | Your **Star Pouch** (3 slots, +2 with a gamepass), or bonded (equipped) | Your **Vault**, forever |
| Equipping | **Bond** it: the item is consumed and the star is equipped | Equip from the Vault any time |
| When you equip something else | The bonded physical star is **lost**, unless you also own it permanently | It returns to the Vault |
| Mastery | **Always saved per constellation** in your profile, so re-earning a star keeps your mastery |

**On finishing a mission:** a dialog offers **Bond now** or **Store in Pouch** (if there's room). With no choice
in 20 s, it bonds. If bonding would destroy a physical star, the client must show the loss warning and the server
requires `confirm = true` (see `ConstellationService`).

**Codex:** every constellation has a Codex page (moves, lore, mastery record), unlocked the first time you hold it.

**Trading (optional feature flag, off at launch):** physical stars can be traded through a secure two-sided trade
window. Permanent stars never trade. If you enable it, log trades, add a confirmation timer, and enforce Roblox's
rule against real-money trading.

### 3.2 The kits (56 constellations + the ???, all in `data/constellations_v3.json`)
Every kit has:
- a **type**: `Valor` (weapons and martial arts), `Element` (become or command an element), or `Form` (transform).
  There are 20 Valor, 20 Element and 16 Form kits, plus the ??? (Element: he is the night itself; section 3.3).
- a **signature color** on top of its grade **rim color** (Historical amber, Fable silver-blue, God Tier white-gold).
- a **legend** (the story the star remembers) and a **signature mechanic** taken from that story that **no other
  star has** (Musashi's Five Rings cycle, Medusa's facing-based gaze, the Little Match Girl's dwindling matches, the
  Lord Below's two realms...). At least 3 of the 5 moves read, build or spend it.
- a **passive**, an **M1 combo** (the constellation's basic attack when held), and **Z X C V F** moves. Every move
  has a **story link** (the moment of the legend it comes from), a **tap** version and a **hold** version (charged
  or different), a kind, damage tier 1-6, cooldown, range, crowd control, VFX notes and a counter.
- an **Awakening** at Mastery 500: a named awakened form from the story's climax that upgrades the signature
  mechanic and at least 3 moves, and a sample **combo**.

The full kits are also printed in `AFTERSKY_Constellation_Abilities.pdf` (and `.md`).

**Mastery unlocks** (gain mastery by landing the constellation's moves and M1s): Z at 1, X at 25, C at 75, V at
150, F at 300, Awakening at 500, cap 600. At 600 the star's light in the Living Sky gains a ring.

**Power budget by grade:** Historical 100, Fable 130, God Tier 170 (damage multipliers x1.0, x1.3, x1.7; the
Outer God x2.2, section 3.3). God
Tier F moves are true screen-filling ultimates.

**Power per slot** (raised in the abilities rework; holds may go one tier higher, within the slot's max):

| Slot | Damage tier | Cooldown | Role |
|---|---|---|---|
| Z | 2-3 | 4-8 s | The kit's identity move (never a plain dash) |
| X | 3-4 | 7-12 s | Combo starter or main tool |
| C | 3-4 | 9-16 s | The signature mechanic's payoff, or the kit's trick |
| V | 4-5 | 13-22 s | The big story moment |
| F | Historical 5, Fable 5, God Tier 6 | 55-100 s | The legend's climax; ranges 40-90 studs (God Tier up to 120) |

**Element type rule:** basic M1 attacks from players **without Iron Will** pass through Element users (costing the
Element user a little stamina each time). Moves always hit. This makes Will matter in PvP (section 7.3).

**Rules every kit already respects** (keep them when tuning): max hard stun 1.2 s (an F may reach 1.5 s), max root
2 s, every big move has a telegraph that matches its power, every kit has a mobility move and a combo starter, an F
deals at most 55% (Historical), 60% (Fable), 65% (God Tier) or 70% (Outer God) of a same-level player's max health per cast
(`Progression.ClampUltimateVsPlayer`), and nothing one-shots a same-level player at full health.

**VFX:** use the grade rim color for outlines and the signature color for the body of the effect. Build from the
existing `Animations/` pack (combat and constellation animations) and `Constellations/` models.

### 3.3 Grade Outer God: the ???
One constellation stands outside the grades and outside the sky: **the ???, the Emperor of the Outer Night**, grade
**Outer God**. Full kit in `data/constellations/outer_god.json` (merged last into `constellations_v3.json`) and on the
??? page of `AFTERSKY_Constellation_Abilities.pdf`. Server code: `Luau/Server/OuterGodService.lua`.

**Who he is.** Before the first story there was no sky, only the Outer Night, and it had an emperor. Every star is a
lamp people pinned over his dark; when Wren began to forget and stars fell, the holes let him look in. He is not the
Unwritten (it hungers for lost stories; he hungers for nothing). Nobody ever named him, so the sky lists him as ???.
This **replaces** the v2 idea that the ??? is Wren's own star; Wren stays the story's Last Witness.

**The kit (completely different from the other 56: no shared mechanic):**

| Slot | Name | What it does |
|---|---|---|
| Signature | Dominion of the Unlit | Darkness (night, caves, the Underway, Ash Storms, unlit interiors, his own night) is his: +20% damage, 1% health regen/s, off enemy minimaps beyond 30 studs, every move gains a Dominion effect. Light (lamps, Signal Flares, fire and sun moves) carves 12-stud holes in it |
| Passive | Eyes Older Than Light | **Night Vision** (darkness, smoke and every blind never dim his screen; hidden or invisible enemies within 40 studs show as white outlines) and **x1.3 to all five stats** (final values, after soft caps) |
| M1 | Scepter of the Starless Court | 5 hits; the last makes the target's star flicker (+1 s on their next move cooldown) |
| Z | **Emperor's Night** | 0.5 s gutter, then every enemy within **100 studs** loses sight for **6 s** (black beyond 4 studs; nameplates, health bars, minimap, lock-on and damage numbers hidden). **Cooldown 90 s.** Hold: a 60-stud night follows him for 8 s |
| X | The Door Behind the Stars | Blink into any shadow within 60 studs (120 in Dominion), arriving behind an enemy. Hold: leave the door open 8 s and step back through it |
| C | Tithe of Light | 30-stud grab: lift 1 s and take 15% of each of the target's stats for 12 s (up to 3 tributes). Hold: 8% from everyone in a cone |
| V | Every Lamp Goes Out | 50-stud cone: silence constellation moves 2.5 s and put their last move back on full cooldown; their star goes dark in the sky |
| F | The Eye Behind the Sky | A 150-stud eye opens in the sky for 8 s: its gaze crushes the healthiest enemy under open sky every second, nobody under it can cast an F, and it ends in a tier 6 weight (cap 70%) |
| Awakening | The Night Unmasked | Mastery 500: Emperor's Night lasts 8 s and catches latecomers, 2 Door charges, 20% tithes x4, the Eye stays 10 s |

**Grade rules.** Grade multiplier **x2.2** (`Progression.GradeMult["Outer God"]`), F tier 6, F cap **70%** of a
same-level player's health. The x1.3 stats are applied by `Progression.FinalStat`. Emperor's Night's 90 s cooldown is
the designer's call and overrides the Z range in the slot table. **All five moves are usable from the moment the
throne is taken** (no mastery gates); the Awakening still needs Mastery 500. Lockout caps still apply: blindness and
silence aren't stuns, so everyone can always move, attack and dodge.

**Getting him.** Never sold, never rumored by the Star Seer (`Unlisted = true` in the catalog), never in the Codex
lists or the Star Shop. **One holder across every server** (a cross-server DataStore claim). The v2 hidden ending
stays (GDD section 18) with v3 wording:
1. Level 2,500+, all 24 Fable Codex pages, at least 8 of the 12 God Tier Codex pages.
2. Sit in the driver's seat of the exact truck you woke up in, at night, while the hidden **Final Condition** is true
   (pool of 8 in the data; it re-rolls whenever the star returns). Press the horn.
3. The Firmament Observatory: The Last Night, as written, including the Unwritten wearing your own build. **New
   ending:** the dome splits, the Outer Night looks in, and a voice says "Someone has to sit where the lamps can't
   reach. I'm tired of watching alone." The crown is yours.
4. Anyone after the first finds the throne taken and earns **Worthy**. A Worthy player can challenge the holder to a
   **Throne Duel** (the v2 Witness Duel, renamed) once per real week with the Bow emote, at Even Ground levels. The
   winner takes the ???; the old holder earns **Rested**. Ordinary deaths never transfer him.

**The burden.** Nameless (others see ??? for name, level, star and stats; no leaderboards, no Inspect), log in every
7 real days or the star falls for everyone to see, and the server's sky holds a lightless star while he's in it.
Design option: switch the global lock to one holder per server if it proves too punishing.

**New consumable for counterplay:** the **Signal Flare** (Star Shop, 500 Star Dust, stack of 5): thrown, it lights a
12-stud circle for 8 s. Light is the answer to the whole kit, so every player must be able to carry some.

---

## 4. The Star Seer and constellation missions

### 4.1 The Star Seer (NPC in Kindle, next to the Lantern)
Pay Star Dust for a **rumor**. Code: `Luau/Server/StarSeerService.lua`.

| Level | Price | Historical | Fable | God Tier |
|---|---|---|---|---|
| 0-149 | 25,000 | 100% | 0% | 0% |
| 150-699 | 80,000 | 80% | 20% | 0% |
| 700-1,499 | 250,000 | 70% | 26% | 4% |
| 1,500+ | 600,000 | 70% | 26% | 4% |

- Every star within a grade is equally likely. You can't roll a star you already hold a rumor for. The ??? (Outer
  God) is never rumored (section 3.3).
- **Pity:** a Fable-or-better rumor within 12 purchases (once Fable is unlocked); a God Tier within 80 (once unlocked).
- **Rumor slots:** 3 (+1 with the "Seer's Favor" gamepass). Rumors don't expire; you can abandon one.
- **Odds are shown before every purchase** (it's a paid random item: Star Dust can be bought with Robux).

**A rumor gives:**
- the **star's name and grade**, and the Seer's **rumor line** (written per mission in the data);
- a **vicinity circle** on the map: radius 420 / 620 / 820 studs (Historical / Fable / God Tier), placed so the
  true spot is inside but never at the centre;
- **clue 1** immediately. **Clue 2** unlocks when you enter the circle; **clue 3** after 15 minutes inside it
  (total), or at once with a **Lantern Oil** consumable (sold by the Collector).

### 4.2 Missions (224 of them: 4 per star, in the data)
Each mission has a **template**, a **region and landmark**, a **minimum level**, an optional **time or weather
condition**, the **rumor** text, **3 clues**, the **trigger**, **2-4 steps**, the **final challenge**, the
**fail rule** and an estimated **duration**. Code: `Luau/Server/MissionDirector.lua`.

**Templates to build** (8 generic systems drive all 224 missions):

| Template | What it is | Build as |
|---|---|---|
| `T1_TRIAL` (36) | Duel a legend-themed guardian | A private pocket arena (cloned from `ServerStorage.MissionPockets`), a boss rig, win/lose hooks. Example handler included |
| `T2_GAUNTLET` (23) | Survive or defend through waves | A wave spawner on the anchor with a defend target and a timer |
| `T3_HUNT` (32) | Track a roaming legendary elite by its signs | A roaming elite with a waypoint path; footprints, sounds or light trails spawn near the player |
| `T4_RITUAL` (34) | Collect or perform things in order, often at a time or in weather | A step list of interactables (ProximityPrompts) checked in order, plus the time/weather gate |
| `T5_ESCORT` (35) | Protect or chase something from A to B | A path-following NPC or object with health; chase variant: catch it before the end |
| `T6_RUN` (25) | Timed parkour or traversal | Checkpoints with a timer; ghost of your best run |
| `T7_RIDDLE` (33) | Solve a riddle by doing a specific action at a place | A server-side condition check at the anchor (stand, emote, carry an item, hit X times...) |
| `T8_RAID` (6) | A party boss for 2-5 players (God Tier) | A reserved-server boss arena via TeleportService; party lobby at the anchor |

**Anchors:** for every mission, place a Part tagged `MissionAnchor` with attribute `Id` = the mission's `AnchorId`
(for example `TheSnowQueen_2`) at its landmark. Its prompt and rigs exist only for players holding that rumor.

**Failing:** the rumor stays; retry after a template cooldown (30 s to 10 min). **Level gate:** below the mission's
`MinLevel` the trigger says "The star doesn't answer you yet." (a clear message, not silence).

**Story:** the 12 Chronicle Fable missions still award their Wren Page, and the 12 Wandering Fables their Margin
Notes (as in v2). They're kept in the player's Codex.

---

## 5. Races

Rolled once, right after the opening. Rerolled with a **Rebirth Ember** (75,000 Star Dust, or 99 R$). Full data in
`data/races.json`; code in `Luau/Server/RaceService.lua`; portraits in `Art/Races/`.

| Race | Rarity | Odds | Identity | V1 passive (examples) | T skill (V2, Lv 100) |
|---|---|---|---|---|---|
| Human | Common | 34% | Adaptable, fast learner | +12% XP, +8% mastery | Second Wind: heal 18%, refill stamina |
| Elf | Common | 22% | Agile, deadly at range | Triple jump, longer dashes | Silverleaf Veil: 2 s untargetable blur |
| Dwarf | Common | 20% | Unshakable tank, master smith | 40% knockback resistance, forge bonus | Stoneheart: 3 s of stone (50% damage reduction) |
| Wildkin | Uncommon | 12% | Beast-folk speed | +12% speed, no fall damage | Pounce: leap and pin |
| Tideborn | Uncommon | 7% | Rules the water | Breathe and fight better in water | Riptide: ride a wave |
| Sylph | Rare | 3% | Gliding fae trickster | Glide, +10% constellation damage | Glamour: swap places with a target |
| Ashen | Rare | 1.5% | Burns, refuses to die | 6% lifesteal, burn immune | Cinder Rise: cheat death every 90 s |
| Starborn | Legendary | 0.5% | Constellations answer them | +15% constellation damage | Supernova: blinding burst |

- **Evolution:** V1 at once; V2 at Lv 100 (unlocks the T skill); V3 at Lv 800 after **Race Trial I**; V4
  **Awakening** at Lv 1,600 after **Race Trial II** in the Wound. Awakening is a 10-12 s transformation (hold T when
  the race meter is full). Earned evolution stages carry over if you reroll.
- **Reroll rules:** never the same race twice in a row; a Rare or better within 25 rerolls; **odds shown before
  every reroll**.
- **Visuals:** races are avatar layers (`ReplicatedStorage.RaceParts.<Race>`: ears, tails, wings, fins, beards,
  ember cracks, star freckles) added as Accessories on top of any Roblox avatar.

---

## 6. Classes, stats and controls

### 6.1 Classes (kept from v2, simplified)
The 10 classes stay (Knight, Assassin, Swordmaster, Berserker, Ranger, Gunslinger, Monk, Starcaller, plus hidden
Reaper and Chronicler). Chosen at Lv 10 in the Hall of Classes.
- A class decides your **weapon family**, a **class passive**, and four **class arts**: when your weapon is held
  (slot 1), Z X C V use the class arts (the v2 class skills, remapped). They unlock with **weapon mastery**: Z at 1,
  X at 50, C at 150, V at 300.
- **Class Evolution** at Lv 250 (choose one of two advanced forms; it upgrades the arts) and a **Starborn Art** on F
  at Lv 2,500.
- **The skill tree is removed**; its passive bonuses fold into the class passive and the evolutions.

### 6.2 Stats (3 points per level, respec with a Stat Reset Scroll)
| Stat | Effect |
|---|---|
| Strength | +0.25% weapon damage per point (soft cap 1,000) |
| Vitality | +20 max health per point |
| Stellar | +0.25% constellation damage per point (soft cap 1,000) |
| Agility | Stamina, run speed; a third dash charge at 150, a fourth at 400 |
| Will | Size of the Will meter, Iron Will strength, Foresight dodges |

### 6.3 Controls (fixes tester bug 34: "X, LMB, B, V, C, Z, T, G do nothing")
| Action | PC | Gamepad | Mobile |
|---|---|---|---|
| Attack (M1 string) | Left mouse | R2 | Attack button |
| Block / parry | Right mouse (hold) | L2 | Block button |
| Dash | Q | B | Dash button |
| Moves of the held slot | Z X C V F | X, Y, R1, L1, R3 | The hotbar's move rail above Attack (`09_hotbar.png`) |
| Race skill | T | D-pad up | T button |
| Iron Will (toggle) | G | D-pad left | G button |
| Foresight (hold) | H | D-pad right | H button |
| Starsight (reveal clues nearby) | R | L3 | (in a menu) |
| Interact | E | A | Tap prompt |
| Hotbar: weapon / constellation / quick items | 1 / 2 / 3, 4 | (radial) | Hotbar taps |
| Bag / Map / Journal | B / M / J | Select / D-pad down / menu | HUD buttons |
| Fold or open the mission tracker | Click its header | (none: it folds itself in fights) | Tap its header |

**The held slot** (Blox Fruits style): M1 and Z X C V F always act on what you hold. Slot 1 is your weapon (class
arts), slot 2 your constellation (its moves), slots 3-4 consumables. Code: `Luau/Client/InputController.client.lua`.

---

## 7. Combat and PvP

### 7.1 Feel targets
- **M1 strings:** 4 hits (3-5 by weapon), about 0.32 s apart. Each hit stuns for 0.35 s; the last knocks back 8
  studs. The string resets after 0.8 s without input. Air M1s keep juggled targets airborne briefly.
- **Dash (Q):** 2 charges (3 s recharge each), 18 studs, 0.18 s of invulnerability. Dash-cancel any move's recovery.
- **Block (hold right mouse):** 70% less damage from the front, drains stamina. The first 0.15 s is a **parry**: the
  attacker is staggered 0.6 s. Heavy moves (damage tier 4+) break guard.
- **Juice:** 60-80 ms hit-stop on heavy hits, a small screen shake scaled by damage, a white hit flash, a damage
  number (big and gold for crits), and a hit sound per weapon type.
- **Breakaway:** if you've been stunned for 2.5 s within any 4 s window, the next stun is replaced by a prompt:
  press Q to burst free (costs 40 Will). This ends infinite combos.

### 7.2 Damage
`damage = BaseHit(level) x moveTier x (1 + stat bonus) x gradeMult x gapMult x resistances`
- `BaseHit(L) = 10 + L`. Move tier multipliers: tier 1 x1.0, 2 x1.8, 3 x2.8, 4 x4.0, 5 x5.5, 6 x7.5 (God Tier
  ultimates only). All in `Progression.lua` (`MoveTierMult`, `GradeMult`, `MoveDamage`).
- `gradeMult`: Historical 1.0, Fable 1.3, God Tier 1.7, Outer God 2.2 (constellation moves only). The ??? also
  multiplies all five final stats by 1.3 (`Progression.FinalStat`).
- `gapMult`: only against monsters (section 9). PvP uses levels through stats and health, not gap multipliers.

### 7.3 Will (the second layer of PvP)
Learned from trainers: Iron Will from the Lamplighters' hall (Lv 60), Foresight from a hermit in the Frostbound
Reach (Lv 300).
- **Iron Will (G, toggle):** your attacks hit Element users, +12% damage dealt, -8% damage taken. Drains Will 3/s.
- **Foresight (H, hold):** automatically dodges up to 3 incoming attacks (15 Will each). Big moves with telegraphs
  can't be dodged this way, only by moving.
- **Starsight (R):** a pulse that briefly highlights nearby clue objects and tracks (exploration, not combat).

### 7.4 PvP zones and factions
| Zone | Where | Rules |
|---|---|---|
| Safe | Kindle, the Graveyard | No PvP (duel by mutual request only) |
| Wilds | Most regions | PvP on. You can't attack players below 70% of your level unless they're Outlawed or hit you first |
| Deadzone | The Wound, Skyfall Isles, Endless Descent | No protection at all; double rewards |

- **Factions** (choose at Lv 20, switch every 7 days): the **Lamplighters** (earn **Honor** by defeating Outlaws)
  or the **Rust Choir** (earn **Bounty** by defeating anyone in the Wilds). High-Bounty players are marked
  **Outlaw** and show on the bounty board in Kindle; hunting them pays Honor and Star Dust.
- **Death:** respawn at your last lit campfire. You drop 10% of carried Star Dust in the Wilds, 25% in Deadzones (the
  killer takes it). Banked Star Dust (at the Lantern or any campfire) is always safe.
- **Anti-grief:** spawn protection 10 s; repeat kills on the same victim within 5 minutes give nothing.

### 7.5 Hit detection and netcode
- The client plays animations and VFX instantly; the **server** confirms hits.
- On each attack frame the server checks a box or sphere query (`GetPartBoundsInBox`) around the attack, after
  **rewinding targets** by the attacker's ping (up to 250 ms, using a 20 Hz position history).
- Validate range (+20% tolerance), line of sight for projectiles, cooldowns and rate limits on the server.
- Fix the tester's hitbox bugs (6, 27, 32): collision and hit boxes must match the visible mesh; use simple
  CanQuery boxes for big props (houses, flowers) instead of mesh collisions.

---

## 8. The Colosseum (a separate place)

A second place in the same universe. Enter through the **Colosseum Gate** in Kindle (TeleportService; profile data
is shared across the universe, with session locking). Code: `Luau/Colosseum/ColosseumService.lua`. UI mockup:
`UI_Mockups/png/07_colosseum.png`.

- **Two roles.** **Duelists** queue for 1v1 (2v2 later). **Spectators** sit in the stands, watch and bet.
- **Matchmaking:** by Colosseum rating (Elo, K = 32), closest ratings first; the same pair can't meet again within
  10 minutes.
- **Each duel:** a 25 s betting window, then a 150 s fight, then 30 s of sudden death (damage x1.5); after that the
  higher health percentage wins. Level differences are evened out with "Even Ground" scaling.
- **Betting:** pool betting. Each side's pool is split among the winning side's bettors in proportion to their bets,
  after a 5% house fee. Max bet: 25% of your balance, at most 5,000. If one side has no bets, everyone is refunded.
  **Duelists may bet only on themselves.**
- **Prizes:** the winner gets a fixed Star Dust prize from the arena (2,000 + 50 x average level) and 120 Glory; the
  loser gets 30 Glory.

**Currency for bets (important): Glory, not Star Dust.** Glory is earned only in the Colosseum and is never sold or
converted. Roblox's rules forbid wagering anything bought with Robux, and Star Dust is sold for Robux in the
current plan. So the duel prize can be Star Dust, but the bets can't. If the designer removes the Robux Star Dust
packs and checks the current policy, `AllowStarDustBets` can be turned on.

---

## 9. Progression and monsters

Formulas are in `Luau/Shared/Progression.lua`, and the simulation that tuned them in
`_Source/redesign/progression_sim.py`.

**Level-gap damage** (gap = monster level - player level):
- Your damage to it: x1 at gap 0 or below, otherwise `1 / (1 + (gap / 6)^2.2)`. That's x0.6 at +5, x0.25 at +10 and
  about 0 at +480.
- Its damage to you: `1 + 0.08 x gap` (up to +25), then `+0.02` per level beyond.
- From gap 12 up, hits show **TOO STRONG** instead of a number, so the player understands why.

**Example: a level 20 player standing and trading blows**

| Monster level | Time for you to kill it | Time for it to kill you | Verdict |
|---|---|---|---|
| 15 | 7 s | 31 s | easy |
| 20 | 9 s | 22 s | easy |
| 23 | 12 s | 16 s | struggle (needs dodging and skills) |
| 25 | 17 s | 13 s | struggle (needs dodging and skills) |
| 28 | 32 s | 10 s | wall |
| 30 | 48 s | 9 s | wall |
| 40 | 221 s | 5 s | wall |
| 500 | never | 0.1 s | wall |

**XP:** `XP = BaseXp(monster level) x GapBonus(gap) x your damage share`. Players who dealt under 10% of the damage
get nothing (no carrying). **Upset rule:** for gap 25+, you get at least enough XP for 1 level per 5 levels of gap.

| Kill | XP | Levels gained |
|---|---|---|
| Lv 20 kills Lv 20 | 589 | 0 (about 1/25 of a level) |
| Lv 20 kills Lv 30 | 2,274 | 0 (about 1/6 of a level) |
| Lv 20 kills Lv 60 | 153,682 | 8 |
| Lv 20 kills Lv 500 | 10,571,536 | 96 |
| Lv 300 kills Lv 330 | 6,708,836 | 6 |

XP to the next level is `120 x L^1.6 + 380`. Same-level kills per level: 22 at Lv 10, 33 at Lv 100, 44 at Lv 1,000.
No level cap.

**Monster ranks:** normal (14 same-level hits to kill), elite (x4 health, x1.4 damage), boss (x25, x2.2), world boss
(x120, x3). Region level bands stay as in v2 (Graveyard 1-15 up to the Skyfall Isles 900-2,000, Descent 1,500+).

**Monster AI fixes (tester bugs 7 and 12):**
- **Leash:** each spawn has a leash radius (120 studs for normals; bosses are arena-bound). A monster dragged past it
  walks back, but it **stays hittable and fights back** if hit on the way. It only regenerates after 8 s with no
  damage taken or dealt. No instant full heals.
- **Streaming and despawn:** monsters more than 350 studs from every player go dormant (no AI, not replicated); use
  StreamingEnabled with monster models set to Atomic and non-persistent. Despawn corpses after 6 s.
- **Spawn caps** per area, so a server never piles up hundreds of idle monsters.

---

## 10. The Forge (a place, not a menu)

Code: `Luau/Server/ForgeStationService.lua`. Mockup: `UI_Mockups/png/05_forge.png`.

**Where:** anvils are Parts tagged `ForgeAnvil`: **Ozzie's Forge** in Kindle (all recipes), plus regional forges
(a glass-forge in the Glasslands, a frost-forge in the Frostbound Reach, and the **Celestial Forge** in the Wound for
Celestial items). An anvil serves one smith at a time; others can watch.

**The flow:**
1. **Choose:** walk up, press E, and the camera moves to the anvil. Drag 2-3 items onto it, plus an optional catalyst.
   The anvil shows the result, the success chance and the cost.
2. **Heat:** hold Space to pump the bellows and keep the temperature in the green zone for 6 s (20 s limit).
   Overheating cracks the metal (lower quality).
3. **Hammer:** strike 7 times as the gold ring meets the metal (Perfect within 80 ms, Good within 180 ms).
4. **Quench:** one timed dip in the water barrel.
5. **Result:** 0-5 stars of quality. Stars raise the success chance (+8% per star above 2.5); 5 stars makes a
   **Masterwork** (an extra substat). Failing never destroys Mythic-or-better inputs.

The client only sends button timestamps; the server simulates the heat and scores the strikes.

**Recipes** (the builder writes `ForgeRecipes` from the v2 forging rules):

| Kind | Inputs | Result |
|---|---|---|
| Fuse | 2 items of the same rarity | A random item of the next rarity in that slot |
| Infuse | A weapon + a monster drop or material | A named variant with a new effect (e.g. Glassedge + Glass Bomb = Prism Edge: hits leave refracting shards) |
| Temper | An item + materials | Raises its level to yours |
| Enhance | An item + Star Dust | +1 to +20 (the quality stars set the success chance) |
| Celestial | Mythic + Starstones (Celestial Forge only) | A Celestial item |

---

## 11. UI, inventory and icons

The v3 UI is **rounded, modern and fantasy**: glass panels with soft blur, gold hairlines with a diamond, pill
buttons, big readable icons, rarity and grade colors. **Visual spec:** `UI_Mockups/png/` (10 screens, built in HTML so
the layout is exact). **Roblox implementation:** `Luau/Shared/Theme.lua` (colors, radii, fonts, and Panel, Button,
KeyCap and ItemCard builders). Fonts: Merriweather (headings, uppercase) and Builder Sans (body), both in Roblox.

| Screen | Mockup | Must have |
|---|---|---|
| HUD | `01_hud.png` | Player plate (avatar, level, race and class chips, health, energy and Will bars), Star Dust, region banner, minimap with rumor circles, the collapsible mission tracker (see `10_tracker.png`), the slim hotbar (see `09_hotbar.png`), control hints, toasts and pickup feed |
| Bag | `02_inventory.png` | Category tabs, a rarity-card grid, an equipped paper doll, quick slots, a detail pane with Use / Quick slot / Drop |
| Constellations | `03_constellations.png` | The equipped star (moves, mastery, physical or permanent), the Star Pouch with Bond and Drop, the loss warning, the Vault with Robux prices |
| Star Seer | `04_star_seer.png` | NPC dialog, buy button with price, **the odds table**, pity progress, the reveal card, the vicinity map, clue list, held rumors |
| Forge | `05_forge.png` | Steps bar, anvil slots, result preview and chance, heat tube with zone, hammer ring, beat track, quality stars |
| Character | `06_character.png` | The three pillars (Race, Class, Constellation) as cards, race evolution, stats with + buttons |
| Colosseum | `07_colosseum.png` | Countdown, two fighter cards (race, class, constellation, record, pool), VS, bet panel, spectator feed |
| Map | `08_map.png` | Painted map, fog over undiscovered regions, rumor circles, campfires, player arrow, tracked rumors, fast travel |
| Hotbar | `09_hotbar.png` | One 60 px rail: items 1-4, a divider, moves Z X C V F (F wider). The star line above the moves (kit name in its grade colour, mastery and a mastery line), a 3 px XP line under it. Cooldown shade with seconds, the hold fill, a white flash when ready, mastery locks, the held-slot underline. Grade colours, Outer God black, steel grey class arts when the weapon is held. Splits in two on touch. Built by `Luau/Client/Hotbar.lua` |
| Mission tracker | `10_tracker.png` | Open: grade line, title, rumor quote, objectives, clue bar, next-clue note. Folded: one 56 px pill (gem, title, next objective, clue or step dots). Tap or click the header to fold or open (no key); the choice is saved. Folds itself while fighting and opens 6 s after the last hit; news glows on the folded pill; a newly tracked rumor opens for 6 s; on phones it starts folded beside the minimap. Built by `Luau/Client/MissionTracker.lua` |

**Inventory icons:** every item gets a rounded **rarity card** rendered from its real model.
`_Source/redesign/render_icons.py` (Blender) renders the transparent icon, and `make_icon_cards.py` frames it. The 18
consumables are done in `Art/Icons/cards/`; run the same two scripts on the other categories (point them at a
different `Items/` or `Weapons/` folder). Upload the cards and use `Theme.ItemCard`.

**Fix tester bug 11 (inventory lag):** build the grid once and reuse cells (pool ImageLabels), virtualize long lists,
and never rebuild the whole grid on each item change.

---

## 12. The world map

- `Art/Map/AFTERSKY_World_Map_v3.png`: the labelled painted map (3072x2048), for the website, thumbnails and a
  loading tip.
- In game, use the **unlabelled tiles** (`Art/Map/tiles/`, 3 columns x 2 rows of 1024 px; Roblox images max out at
  1024) laid out in a frame you can pan and zoom, and draw labels as real TextLabels from `map_labels.json`
  (positions as 0-1 of the image) so they stay crisp and can be translated.
- Map coordinates: the image covers map x -11,000 to 9,800 and y -3,900 to 9,970 (Roblox X = map x, Roblox Z = -map
  y). `u = (X + 11000) / 20800`, `v = (9970 + Z) / 13870`.
- Features: fog over undiscovered regions (reveal on entry), rumor circles, lit campfires (fast travel between them),
  player arrow, Underway station markers, Starfall Rift markers when one is open.

---

## 13. Monetization and Roblox policy

**Sell:**

| Product | Kind | Suggested price |
|---|---|---|
| Permanent Historical constellation | Developer product (one per star) | 799 R$ |
| Permanent Fable constellation | Developer product | 1,499 R$ |
| Permanent God Tier constellation | Developer product | 2,999 R$ |
| Bigger Star Pouch (+2 slots) | Gamepass | 299 R$ |
| Seer's Favor (+1 rumor slot) | Gamepass | 399 R$ |
| Rebirth Ember (race reroll) | Developer product | 99 R$ |
| Cosmetics (auras, trails, star skins, emotes) | Developer products or gamepasses | 49-499 R$ |
| Star Dust packs (from v2) | Developer products | As in v2 |
| Private servers | Roblox private servers | 100 R$/month |

**Policy rules (must do):**
- **Paid random items need visible odds.** Rumors and race rerolls are random and can be paid for with Star Dust
  (which is sold for Robux) or Robux. Show the exact odds before each purchase (the mockups do).
- **No wagering of Robux-bought currency.** Colosseum bets use Glory (section 8).
- **Trading** (if enabled): items only, never Robux; warn about scams; log trades.
- Fill in the **Experience Guidelines questionnaire** truthfully (random items, PvP, cartoon violence).
- **Fairness:** permanent stars are a convenience (no loss when swapping), not extra power. A physical copy of a star
  is exactly as strong as the permanent one.

---

## 14. What happens to the v2 systems

| v2 system | In v3 |
|---|---|
| Titles | Removed. Old title achievements become cosmetic Roblox badges or auras with no stat buffs |
| "Nothing is marked", no clues | Replaced by rumors and clues. The world still hides plenty (rifts, hidden classes, secrets) |
| Fixed secret constellation triggers | Replaced by 4 randomized missions per star, unlocked by rumors |
| Fallen Shelf (buy a Historical for Star Dust) | Removed: physical stars come from missions; permanent stars are Robux |
| Star Shop | Stays (consumables, rotating rare items, Lantern Oil, Rebirth Ember for Star Dust; new: Signal Flare) |
| Skill trees | Removed; folded into class passives and evolutions |
| Constellation Bonded x3 / Channeled x1 | Replaced: one equipped star at a time, a 3-slot Star Pouch, the permanent Vault |
| The Count, the Living Sky, the Ledger | Stay. Bonding a star still lights it in your server's sky |
| Story (Wren, Pages, Margin Notes) | Stays, delivered through the Fable missions |
| Grade ??? | Becomes grade **Outer God**: the Emperor of the Outer Night (section 3.3). Out of the lists and the Seer; the hidden ending stays with a new last scene |
| Colosseum of Ash (Kindle) | Becomes the gate to the Colosseum place |
