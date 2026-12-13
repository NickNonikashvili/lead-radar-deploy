# Splice a Mutant v0.2: design folder

Everything about the v0.2 game in one place: **how it works** (`logic/`), **how it should look, sound and fit
together** (`specs/`), and **which models it needs** (the models themselves are in `../fbx/`, listed in
`specs/Model_Catalog.md`). Written from the v0.2.0 installer code and the handoff notes; every number comes
from `Config` and the modules.

![World map](images/World_Map.png)

The Splice Lab, where players spawn, is a small rectangle: one street, 3 labs on each long side, the shops on both
short ends (layout: `specs/World_Layout.md`).

![Splice Lab island](../previews/lab/Lab_Island_Overview.png)

## Start here

| You are... | Read |
|---|---|
| the game owner | this page, then `specs/Story_and_Intro.md`, `specs/Rarity_Tiers_and_Bodies.md`, `logic/01_Core_Loop.md`, `specs/World_Layout.md`, `specs/Mutant_Visual_Spec.md` |
| the scripter putting the art in | `specs/Integration_Spec.md` (step by step, with code), then `specs/World_Layout.md` |
| making new models or UI | `specs/Art_Style_Guide.md`, `specs/UI_Redesign.md` (the new UI and its motion), `specs/UI_Spec.md`, `specs/Model_Catalog.md` |
| balancing or fixing bugs | `logic/00_Index.md` (every Check note in one table), then the system's doc |

## What's in this folder

### Game logic (`logic/`): how every system works, from the code

| Doc | Covers |
|---|---|
| [00 Index](logic/00_Index.md) | overview, how to read the numbers, every note in one table, glossary |
| [01 Core Loop](logic/01_Core_Loop.md) | minute to minute, the first 15 minutes, goals, the three islands |
| [02 Mutants](logic/02_Mutants.md) | DNA, power, rarity, bodies, traits, auras, elements, buffs, income, dissolving |
| [03 Splicing](logic/03_Splicing.md) | every splice rule in order, timing, Rush / Instant, Rainbow Serum, worked examples |
| [04 Progression](logic/04_Progression.md) | XP curve (Lv 1–40 table), stats, health, equip slots, level gates |
| [05 Economy](logic/05_Economy.md) | coins in and out, zone slots, income, offline cap, Specimens, the Dealer, prices |
| [06 Spin](logic/06_Spin.md) | the Mutant Wheel: payment, tiers, luck, pity, free spin, odds disclosure |
| [07 Pets and the Mutant Simulator](logic/07_Pets_and_Mutant_Simulator.md) | equipped pets, targeting, zones, breakables, reward shares |
| [08 Combat](logic/08_Combat.md) | Feral Wilds, punching, enemies, AI, bosses, element advantage, death |
| [09 Quests](logic/09_Quests.md) | quest boards, quest types, rewards |
| [10 Monetization](logic/10_Monetization.md) | passes, products, codes, how purchases are granted |
| [11 Server, Data and Security](logic/11_Server_Data_and_Security.md) | services, saving, session locks, remotes, validation |

### Specs (`specs/`): how everything should look and fit

| Doc | Covers |
|---|---|
| [World Layout](specs/World_Layout.md) | the three islands to scale: where every model stands, what changes from the v0.2 map, performance and lighting |
| [Integration Spec](specs/Integration_Spec.md) | import pipeline, asset folders, the MutantFactory swap, labs and zone mutants, props, gates, breakables, arenas, test checklist |
| [Rarity Tiers and Bodies](specs/Rarity_Tiers_and_Bodies.md) | **v0.3**: the 12 rarity tiers (Common to the glitched `?@$73.gndkx!`), their colours and effects, the 32 bodies, body mutation, shop and spin changes |
| [Splice Animation](specs/Splice_Animation.md) | **v0.3**: tossing the parents into the Splicer, the charge-up and rarity climb, burst, landing and reveal, with `roblox/ui/SpliceToss.lua` and a preview video |
| [Mutant Visual Spec](specs/Mutant_Visual_Spec.md) | what every body, trait, aura, element and the feral look show; scales; readability rules |
| [Art Style Guide](specs/Art_Style_Guide.md) | the toy world and the cool-creature mutants: shapes, palette, materials, faces, light, icons, effects, technical rules, do and don't |
| [UI Spec](specs/UI_Spec.md) | every screen today (wireframes, colours, sizes) and the recommended art pass; the 2D asset list |
| [UI Redesign](specs/UI_Redesign.md) | the new design for every HUD item, panel, pop-up, reward screen, toast and world label (with a link to the design canvas), and the motion for each, with `roblox/ui/UIAnim.lua` |
| [Story and Intro](specs/Story_and_Intro.md) | the story ("The Mutant Revolution"), Professor Helix, the 20-second first-join intro, one-time story lines, boss lines, loading tips |
| [Audio Spec](specs/Audio_Spec.md) | about 90 sound moments, music per island, mixing and delivery |
| [Model Catalog](specs/Model_Catalog.md) | every model with its v0.2 status, size, triangles and script parts |

### Images (`images/`)

Island maps (`World_Map`, `Lab_Island_Layout`, `Sim_Island_Layout`, `Wilds_Island_Layout`), mutant reference sheets
(`Mutant_Examples`, `Mutant_Traits`, `Mutant_Auras`, `Mutant_Elements`, `Mutant_Feral`) and the `Palette`.
The lab building: `../previews/lab/`.

### Scripts for the game (`../roblox/v02/`)

* `MutantFactory_KitBuild.lua`: the game's `Factory.build` returns the mesh mutants; the built-in shapes stay as the
  fallback. Tested against a mock of the Roblox API (31 checks).
* `WorldProps.lua`: every prop position from the World Layout, the 6 labs, the street floors, a `place()` helper and
  sign labels. Tested against a mock of the Roblox API (89 checks).

## New models for v0.2

![Examples](images/Mutant_Examples.png)

* **Mutants:** Diamond and Shadow auras; an **element badge** (Water, Fire, Acid, Lightning) and **feral brows** for wild
  enemies on every kit; all kits rebuilt.
* **Splice Lab:** Mutant Wheel, Mutant Dealer stall, **Robux Store stall**, **market arch** (one model for both street
  ends), travel pad, quest board, island sign; the lab building and its Splicers built at 0.75 size so three fit
  along each side of a short street.
* **Mutant Simulator:** six breakables (crystals, goo, coin pile, vault chest), zone gate arch, fence, unlock kiosk,
  zone decor.
* **Feral Wilds:** area level signs, Big Goo and Abomination boss arenas, beach, jungle and crater decor.
* **Items and icons:** four essences and the Essence Pack, coins, spin tickets, Stat Reset, XP Boost, the three stat
  icons, four element icons and six new pass icons.

`specs/Model_Catalog.md` lists all models with status **needed / optional / later**.

## Design decisions in this folder

These go beyond the v0.2 code. Each is small to build and listed with the code to touch in
`specs/World_Layout.md`.

1. **No tanks.** Mutants in zone slots (tank slots in code) walk around the lab's **Mutant Zone**. Income and slot
   rules stay exactly the same; the UI words change ("Send to Zone", "IN ZONE", "+ Zone Slot").
2. **Every lab has its own Splicer.** Pad 1 = splice slot 1; pad 2 = slots 2 and 3 with the Triple Splicer pass.
3. **The Splice Lab island is a small rectangle** (212 x 168 studs, about the size of the old island): one street,
   **6 labs** (3 on each long side, entrances facing the street), so **6 players per server**. Everything is a short
   walk: spawn to the furthest shop is about 5 seconds.
4. **Shops on the short ends:** the **Mutant Market** in the west (Specimen Shop, Mutant Dealer, Leaderboard) and the
   **Lucky Plaza** in the east (Mutant Wheel, Robux Store, Codes), each behind an arch with its name. Spawn, travel
   pads and the quest board stand in the middle of the street.
5. **Simulator gates** become arches with fences (the invisible collision wall stays) and unlock kiosks.
6. **The Wilds** get level signs per area and a boss arena where each boss appears.
7. **Mutant colours:** `Config.Bodies` colours change to the model colours (`specs/Mutant_Visual_Spec.md`).

## Fix first: the most important findings

The docs mark **Code vs handoff** differences and **Check** items (possible bugs and balance risks). 37 are in
`logic/` and 22 in `specs/UI_Spec.md`. The ones to look at first:

| # | Finding | Where |
|---|---|---|
| 1 | **Paid random items without odds.** The Essence Pack (paid, random) shows no odds, and the Store sells spins without showing the odds that the Spin panel shows. Roblox's rules require odds before purchase for paid random items. | logic 06, 10 |
| 2 | **Purchases that aren't saved.** When the profile failed to load, or `Data.save` skipped the write because another server holds the lock, purchases are confirmed but not saved: the player pays and loses the item. | logic 10, 11 |
| 3 | **Pass check failures stick.** If the ownership check fails once, "not owned" is cached for the whole session: a paying player loses the pass until they rejoin. | logic 10 |
| 4 | **New players get chased by Big Goo** right at the Wilds arrival (its home is inside its aggro range of the pads). | logic 08 |
| 5 | **Boss Legendary drop lost** silently when the inventory is full. | logic 08 |
| 6 | **Catalyst makes Void easy:** on a full mutant the swap picks a new trait with equal odds (Void 12.5% instead of under 1%). | logic 03 |
| 7 | **Splice preview shows wrong odds** (counts shared traits twice; always 100% with a Catalyst). | logic 03, UI 10 |
| 8 | **Toasts and banners hide behind open panels**, so errors and rewards are invisible; only one banner at a time. | UI 18, 19 |
| 9 | **Phone layout:** tap targets and text far below phone minimums, the side menu runs off a phone screen, Attack overlaps Jump. | UI 2–4 |
| 10 | **A mis-tap loses a quest:** accepting a quest silently replaces the active one and its progress. | logic 09 |

## Roadmap: putting it together

1. **Mutants** (biggest win, smallest change): import the six v0.2 kits and install the Factory drop-in
   (`Integration_Spec.md` 1–2). Every pet, enemy and card becomes a mesh at once.
2. **Labs:** the rectangle island, server size 6, `Plot_Lab` x 6, Splicers on pads, roaming zone mutants (section 3).
3. **Street, shops and islands:** `WorldProps.placeAll`, hook the prompts (section 4), Sim gates (5), breakables (6), Wilds
   arenas (7), decor.
4. **UI art pass:** `UI_Redesign.md` (the finished designs and motion) and `UI_Spec.md` section 21 (phone-first layout, zone wording).
5. **Audio:** `Audio_Spec.md`.
6. **Fixes:** the table above, then the rest of the Check notes.

**Not yet tested in Roblox Studio.** The Lua scripts compile and pass the mock tests, the models follow the same
export as the first pack, and the facing check (Integration Spec, section 1) settles the one setting that depends on
your importer.

## Regenerating

* Models, icons, FBX: `blender/build.py` (see `../README.md`).
* Island maps and `roblox/v02/WorldProps.lua`: `blender/make_design_maps.py` (`--table` prints the placement table).
* Splice Lab island overview (`previews/lab/Lab_Island_Overview.png`): `blender/render_hub.py`.
* Model catalog: `blender/make_catalog.py` after a build.
* Lua helpers: `blender/make_roblox.py`.
