# Splice a Mutant – 3D model kit

Every model the *Splice a Mutant* GDD needs (123 models), built in Blender in a chunky, bright, toy-like
style similar to Grow a Garden and made for young players: big shiny eyes, blush cheeks, rounded shapes, candy colours, nothing
scary. Even the demons and dragons are cute.

![Showcase](previews/showcase/showcase.png)

## What's in this folder

| Path | What |
|---|---|
| `fbx/<Category>/<Model>.fbx` | Roblox-ready FBX files, palette texture embedded |
| `SpliceAMutant_AllModels.blend` | Every model in one Blender file (one collection per category) |
| `textures/Palette_*.png` | The shared 512 px colour palette + aura variants (Gold, Toxic, Void, Cosmic, Rainbow1–6) |
| `previews/icons/<Model>.png` | 512 px transparent render of every model (use as Dex / shop / pass icons) |
| `previews/sheets/*.png` | Contact sheet per category |
| `previews/showcase/*.png` | Example mutants assembled from the kits with an aura |
| `previews/lab/*.png` | The lab building (`Plot_Lab`): labelled plan and furnished views |
| `marketing/GameIcon.png` | Experience icon, 512 × 512 (also `GameIcon_1024.png` and `GameIcon_NoText.png`) |
| `marketing/Thumbnail_1920x1080.png` | Game page thumbnail / banner, 1920 × 1080 |
| `marketing/Logo.png` | The title logo on a transparent background (loading screen, UI, group banner) |
| `roblox/ImportFixup.lua` | Command Bar script: sets Neon / Glass / SmoothPlastic after import |
| `roblox/MutantKits.lua` | ModuleScript: builds a mutant from DNA (Body + Traits + Aura) using the kits |
| `roblox/MutantWander.lua` | ModuleScript: lets mutants roam the lab's Mutant Zone on their own (hop, turn, rest) |
| `blender/` | The Python generator that builds all of the above (edit and re-run) |
| `manifest.json` | Machine-readable list: sizes, triangle counts, part names |

## How the models are built (read this first)

* **Units:** 1 Blender unit = 1 stud. A Roblox character is about 5 studs tall; the Splicer is about 12 studs tall.
* **Orientation:** every model faces Blender's front view (−Y), stands on the ground (z = 0) and is centred.
  Positions quoted in the model descriptions (pod floors, slots) are Blender coordinates (x, y, z with Z up). In Roblox,
  height is Y.
* **One palette texture for the whole game.** Every face's UVs point at a flat colour swatch in
  `textures/Palette_Normal.png`. All models share that single tiny image. To change a colour, edit the swatch,
  or edit `PALETTE` in `blender/sam/core.py` and rebuild.
* **Special materials are separate parts**, named so a script can fix them up:
  * `Name__Neon_<Colour>`: glowing bits. Set to Neon in that palette colour.
  * `Name__Glass_<Colour>_<NN>`: glass, jars, domes, bubbles. Set to Glass at NN % opacity.
  * Everything else is SmoothPlastic with the palette texture.
* **Parts for scripting** are also split out: `*_Screen`, `*_Nameplate`, `*_Sign`, `*_Tag1..6` (flat faces for a
  SurfaceGui on the **Front** face), `*_Button`, `*_Pad`, `*_Lock`, `*_Doors`, `*_Liquid`, `*_Portal`, `*_Helix`,
  `*_Specimen`. Each model's extra parts are listed in the tables below.
* **Triangle budgets:** props are mostly 1–8k triangles, and no single MeshPart is over 10k (Roblox allows 20k).

## Importing into Roblox Studio

1. **Import:** use **File → Import 3D** and pick an `.fbx`. The palette texture is embedded and uploads with the model.
   In the import preview, check the size: the Splicer should be about 16.2 studs wide and 11.9 studs tall. If it isn't, set
   **File Dimensions → Studs**, or adjust the scale, before importing. Keep it as a Model, not merged into one part.
   For many files at once, use the Asset Manager's **Bulk Import**.
2. **Fix materials:** select the imported model(s), paste `roblox/ImportFixup.lua` into the **Command Bar**, and press Enter.
   If a model comes in without its texture, upload `textures/Palette_Normal.png` once, paste its id into
   `PALETTE_TEXTURE` at the top of the script, and run it again.
3. **Facing:** if a model faces the wrong way after import, rotate it 180°. All models share the same convention, so
   once you know the rotation it's the same for everything.

## The lab (`Plot_Lab`)

![Lab plan](previews/lab/Lab_Plan.png)

![Furnished lab](previews/lab/Lab_Furnished.png)

`Plot_Lab` is the player's whole lab in one model (about 68 × 108 studs). The entrance is at the front. Behind it is
the **splicer room** with two round Splicer pads. A glass divider with a gate separates that room from the big
**Mutant Zone** lawn behind it. **There are no tanks:** mutants live loose in the zone and walk around on their own.

| Part | Where (Blender x, y, z; the entrance faces −Y) | Use |
|---|---|---|
| `Plot_Lab_SplicerPad1` | centre (−21, −36), radius 10, top z = 1.2 | Stand a `Lab_Splicer` on it, turned 90° so it faces the centre aisle |
| `Plot_Lab_SplicerPad2` | centre (21, −36), same size | The second Splicer, e.g. for the Extra Splicer pass. Leave it empty until it is bought |
| `Plot_Lab_MutantZone` | x −32..32, y −24..48, top z = 0.6 | The lawn. `MutantWander` picks random spots on it |
| `Plot_Lab_MutantSpawn` | (0, −17), just inside the gate | New mutants (fresh from the Splicer) appear here |
| `Plot_Lab_GateLeft`, `Plot_Lab_GateRight` | the 10-stud gate in the divider at y = −24 | Saloon doors. Turn off CanCollide, or swing them open with a Tween when a player is near |
| `Plot_Lab_Sign` | board over the entrance | Owner's name (SurfaceGui on the Front face) |
| `Plot_Lab_ZoneSign` | over the gate | The "MUTANT ZONE" lettering |

* **Making mutants walk:** build one with `MutantKits.Build(dna)`, then call `MutantWander.Spawn(mutant, lab)` and
  `MutantWander.Start(mutant, lab)`. Each mutant turns, hops to a random spot on the lawn, rests a few seconds and
  repeats. It always picks targets inside the zone, so it never wanders out through the gate.
  Call `MutantWander.Stop(mutant)` before the player picks it up or puts it in the Splicer.
  Speed, hop height, rest time and the distance kept from the walls are settings at the top of the file.
* **Tanks are no longer used.** `Lab_Tank`, `Lab_TankSlot_Locked` and the `+12 Tank Slots` pass icon (`Icon_ExtraTanks`)
  are still in the kit from the first design. Delete them, use them as decoration, or reuse the icon for a
  "bigger Mutant Zone" pass.
* The modular plot pieces (`Plot_FloorTile`, `Plot_Fence`, `Plot_Gate`, `Plot_NameSign`) are still there for building
  other areas.
* `blender/render_lab.py` renders the pictures above, with Splicers on both pads and mutants in the zone.

## Mutants: bodies, traits, auras and kits

The GDD's DNA system is *Body + up to 4 Traits + Aura*. Each mutant body gets a **kit** (`fbx/MutantKits/Kit_<Body>.fbx`):
the body with **every trait and every aura already fitted to that body**, each as its own named part:

```
Kit_Crab
├─ Body                          (+ Body__Glass_… / Body__Neon_… if the body has any)
├─ Trait_Horns, Trait_ExtraEyes, Trait_Tail, Trait_Slime, Trait_Glow (+ Trait_Glow__Neon_Star),
│  Trait_Spikes, Trait_Fungus, Trait_Wings (+ __Glass_Sky_50), Trait_Crystal, Trait_Void (+ __Neon_Magenta),
│  Trait_Pumpkin, Trait_Frostbite, Trait_Cosmic (+ __Neon_Star)          ← event traits
├─ Trait_Halo, Trait_AngelWings, Trait_DemonHorns, Trait_DevilTail, Trait_DragonWings, Trait_UnicornHorn,
│  Trait_Flame, Trait_Crown, Trait_FoxTails, Trait_Mane, Trait_Tentacles, Trait_Cloud   ← mythic traits
└─ Aura_Gold, Aura_Rainbow, Aura_Toxic, Aura_Void, Aura_Cosmic (rings, sparkles, bubbles, shards)
```

To build a mutant, clone its body's kit and **delete every `Trait_*` / `Aura_*` part its DNA doesn't have**.
`roblox/MutantKits.lua` does exactly that:

```lua
local MutantKits = require(ReplicatedStorage.SpliceShared.MutantKits)
local m = MutantKits.Build({ Body = "Frog", Traits = { "Wings", "ExtraEyes", "Giant" }, Aura = "Rainbow" })
m:PivotTo(CFrame.new(0, 3, 0)); m.Parent = workspace
```

* **One trait per slot is shown.** Every trait sits in a slot (head top, wings, tail, ...). If a mutant has two traits in the
  same slot, they would overlap, so `Build` only shows the better one: higher rarity first, then higher bonus. Both still
  count for income. Use `MutantKits.VisibleTraits(traits)` if your UI needs the same list. See the trait table below.
* **Body features that sit in a slot** (the Angel's halo and little wings, the Demon's horns and tail, the Dragon's wings, ...)
  are separate `BodySlot_<slot>` parts. They are shown unless a trait takes that slot, so an Angel with Angel Wings
  doesn't get four wings. `Build` handles this.
* **Tiny / Giant** are scale traits and have no mesh: `Model:ScaleTo(0.75 / 1.35)`.
* **Aura colour = texture swap.** Gold, Toxic, Void and Cosmic mutants use the matching `Palette_<Aura>.png`; eyes and mouths
  keep their colours. Rainbow cycles `Palette_Rainbow1..6`. Upload the textures and paste their ids into `PALETTE_IDS`.
* **Rare auras are huge:** `AURA_SCALE` grows the mutant with its aura (×1.1 Gold up to ×1.6 Cosmic), and a Highlight adds a
  glow outline. For extra sparkle, spin the `Aura_*` parts and add ParticleEmitters. `MutantKits.StartEffects` shows the
  pattern.
* The stand-alone `Body_*`, `Trait_*` and `Aura_*` files are the same parts (traits and auras fitted to the Blob). Use them for
  icons or for your own assembly code.
* A kit's lowest point is at z = 0, so a mutant stands straight on the Mutant Zone lawn. The Splicer's pod floors are
  listed in its description below.

## Bodies and traits at a glance

The first 7 bodies and 13 traits come from the GDD. The **mythic pack** adds 9 bodies (angels, demons and mythic animals)
and 12 traits. How to get them, rarities and bonuses are **suggestions**; tune them to your economy.
`Epic` is a new rarity between Rare and Legendary. Every value lives in `MutantKits.TraitInfo` in `roblox/MutantKits.lua`.

![Mythic bodies](previews/showcase/showcase_mythic.png)

| Body | How to get it (suggested) | Looks |
|---|---|---|
| **Blob** | Tier 1 body (shop 10 Biomass) | mint gumdrop slime |
| **Slug** | Tier 2 body (shop 60) | lilac slug with eye stalks |
| **Crab** | Tier 3 body (shop 400) | coral crab with big mitten claws |
| **Frog** | Tier 4 body (shop 2,500) | chubby green frog |
| **Bat** | Tier 5 body (shop 15,000) | round plum bat with tiny fangs |
| **Worm** | Tier 6 body (shop 90,000) | pink banded worm rising up |
| **Axolotl** | VIP Lab exclusive body | pink axolotl with feathery gills |
| **Yeti** (mythic pack) | Tier 7 body (shop 550,000) | fluffy ice-blue snow buddy with a big white face patch and round feet |
| **Kraken** (mythic pack) | Tier 8 body (shop 3.3M) | round little kraken with eight curly tentacles |
| **Griffin** (mythic pack) | Tier 9 body (shop 20M) | chubby baby griffin: feathery head, round beak, lion body, folded wings |
| **Kitsune** (mythic pack) | Tier 10 body (shop 120M) | white spirit fox with pink markings and three fluffy tails |
| **Dragon** (mythic pack) | Tier 11 body (shop 700M) | chubby teal baby dragon with nub horns, little wings and a curled tail |
| **Unicorn** (mythic pack) | MYTHIC body (rare shop restock or Robux) | pastel unicorn pony with a rainbow mane and tail and a golden horn |
| **Phoenix** (mythic pack) | MYTHIC body (rare shop restock or Robux) | round orange firebird chick with a flame crest and flame tail fan |
| **Angel** (mythic pack) | EVENT body (limited-time event, pairs with the Demon) | chubby cream cherub with golden curls, a floating halo and feathered flank wings |
| **Demon** (mythic pack) | EVENT body (limited-time event, pairs with the Angel) | cute little red devil with tiny horns, bat-wing nubs and a heart-tipped tail |

Traits sorted by slot; within a slot the last one listed wins.

| Trait | Slot | Rarity | Bonus (suggested) | Looks |
|---|---|---|---|---|
| **Fungus** | back_left | Uncommon | +40% | three red mushrooms |
| **Crystal** | back_right | Rare | +60% | crystal cluster |
| **ExtraEyes** | eyes | Common | +20% | three extra eyes on stalks |
| **Glow** | forehead | Uncommon | +30% | glowing angler lure and glowing freckles (Neon) |
| **UnicornHorn** (mythic pack) | forehead | Epic | +85% | golden spiral unicorn horn |
| **Slime** | ground | Common | +25% | slime puddle, drips and bubbles |
| **Tentacles** (mythic pack) | ground | Uncommon | +34% | four curly tentacles |
| **Cloud** (mythic pack) | ground | Rare | +48% | sits on a fluffy cloud |
| **Halo** (mythic pack) | halo | Rare | +50% | glowing golden halo (Neon) |
| **Void** | halo | Legendary | +120% | floating void halo with shards |
| **Flame** (mythic pack) | hat | Rare | +50% | flame hair (Neon core) |
| **Crown** (mythic pack) | hat | Legendary | +110% | golden jewelled crown |
| **Pumpkin** | hat | Event | event | pumpkin hat |
| **Horns** | horns | Common | +15% | ivory horns |
| **DemonHorns** (mythic pack) | horns | Uncommon | +32% | curled little demon horns |
| **Cosmic** | orbit | Event | event | orbiting mini planet and stars |
| **Spikes** | spine | Uncommon | +35% | soft yellow back spikes |
| **Mane** (mythic pack) | spine | Uncommon | +38% | rainbow pony mane |
| **DevilTail** (mythic pack) | tail | Common | +18% | thin devil tail with a heart tip |
| **Tail** | tail | Common | +22% | curly tail with a tuft |
| **FoxTails** (mythic pack) | tail | Epic | +75% | three fluffy fox tails |
| **Frostbite** | waist | Event | event | snowy icicle ring |
| **Wings** | wings | Rare | +45% | fairy wings (Glass membrane) |
| **DragonWings** (mythic pack) | wings | Rare | +55% | violet dragon wings |
| **AngelWings** (mythic pack) | wings | Epic | +90% | fluffy feathered angel wings |

## Regenerating or changing models in Blender

Everything is generated by Python, so you can tweak a number and rebuild in seconds.

* **In Blender 4.2+:** open the *Scripting* workspace, open `blender/build.py`, then **Run Script**. It builds every model into a
  new scene called `SpliceAMutant` and exports the FBX files next to the `blender` folder.
* **From a terminal:** run `blender -b -P blender/build.py -- --render`. Useful options:
  `--only Plot_Lab,Kit_Blob`, `--modules mutants,lab`, `--no-export`, `--blend out.blend`, `--list`.
* **Other scripts:** `blender/showcase.py` renders example mutants, `blender/make_roblox.py` rewrites the Lua helpers,
  `blender/make_marketing.py` renders the icon, thumbnail and logo, `blender/render_lab.py` renders the lab pictures, and `blender/make_docs.py` rewrites this README and the
  contact sheets. The logo font is Titan One (`blender/fonts`, SIL Open Font License, free for commercial use).
* **Where things live:** `sam/core.py` holds the palette, primitives and export code. The models are in
  `sam/models_mutants.py`, `models_lab.py`, `models_items.py`, `models_world.py` and `models_decor.py`. The lab building
  (`Plot_Lab`) is in `sam/models_building.py`.
  The mythic pack is in `sam/bodies_angelic.py`, `bodies_mythic_a.py`, `bodies_mythic_b.py` and `traits_mythic.py`.
* **Adding a body or trait:** `sam/mutant_base.py` explains what a body must report (head position, wing and tail anchors,
  footprint, ...) so that every trait fits it. Put new ones in a `bodies_*.py` / `traits_*.py` module, list it in
  `EXTRA_MODULES` in `models_mutants.py`, and give traits a `TRAIT_INFO` entry (slot, rarity, bonus).

## Not included (on purpose)

* **Animations and rigs.** Mutants are static meshes. `MutantWander.lua` moves them around with a hop. For more life,
  add TweenService squash and stretch, which suits this style and costs nothing.
* **Player characters and NPCs.** Use normal Roblox avatars.
* **2D UI art, particle textures, sounds and music.** The renders in `previews/icons` work fine as first-pass UI icons.

## Every model

### Mutant bodies (16)

![MutantBodies](previews/sheets/MutantBodies.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Body_Blob` | 3.3 × 3.34 × 3.09 | 3,738 | – | Tier 1 body (shop 10 Biomass) - mint gumdrop slime |
| `Body_Slug` | 2.1 × 4.57 × 3.76 | 4,332 | – | Tier 2 body (shop 60) - lilac slug with eye stalks |
| `Body_Crab` | 5.1 × 3.54 × 3.08 | 8,324 | – | Tier 3 body (shop 400) - coral crab with big mitten claws |
| `Body_Frog` | 3.2 × 2.68 × 2.58 | 6,964 | – | Tier 4 body (shop 2,500) - chubby green frog |
| `Body_Bat` | 4.57 × 2.31 × 3.21 | 4,480 | – | Tier 5 body (shop 15,000) - round plum bat with tiny fangs |
| `Body_Worm` | 2 × 3.86 × 3.61 | 5,922 | – | Tier 6 body (shop 90,000) - pink banded worm rising up |
| `Body_Axolotl` | 4.16 × 5 × 2.89 | 9,394 | – | VIP Lab exclusive body - pink axolotl with feathery gills |
| `Body_Yeti` | 3.24 × 3.24 × 3.3 | 8,636 | – | Tier 7 body (shop 550,000) - fluffy ice-blue snow buddy with a big white face patch and round feet |
| `Body_Kraken` | 3.87 × 3.74 × 3.14 | 8,172 | – | Tier 8 body (shop 3.3M) - round little kraken with eight curly tentacles |
| `Body_Griffin` | 2.87 × 3.77 × 3.11 | 8,298 | `BodySlot_wings`, `BodySlot_tail` | Tier 9 body (shop 20M) - chubby baby griffin: feathery head, round beak, lion body, folded wings |
| `Body_Kitsune` | 3.71 × 4.17 × 3.9 | 7,342 | `BodySlot_tail` | Tier 10 body (shop 120M) - white spirit fox with pink markings and three fluffy tails |
| `Body_Dragon` | 3.12 × 3.02 × 3.56 | 8,106 | `BodySlot_horns`, `BodySlot_wings`, `BodySlot_tail`, `BodySlot_spine` | Tier 11 body (shop 700M) - chubby teal baby dragon with nub horns, little wings and a curled tail |
| `Body_Unicorn` | 2.52 × 4.31 × 3.43 | 8,724 | `BodySlot_forehead`, `BodySlot_spine`, `BodySlot_tail` | MYTHIC body (rare shop restock or Robux) - pastel unicorn pony with a rainbow mane and tail and a golden horn |
| `Body_Phoenix` | 2.8 × 3.07 × 3.38 | 6,918 | `BodySlot_hat`, `BodySlot_hat__Neon_Yellow`, `BodySlot_wings`, `BodySlot_tail`, `BodySlot_tail__Neon_Yellow` | MYTHIC body (rare shop restock or Robux) - round orange firebird chick with a flame crest and flame tail fan |
| `Body_Angel` | 3.42 × 2.43 × 4.03 | 8,356 | `BodySlot_halo__Neon_Gold`, `BodySlot_wings` | EVENT body (limited-time event, pairs with the Demon) - chubby cream cherub with golden curls, a floating halo and feathered flank wings |
| `Body_Demon` | 3.32 × 2.77 × 3.4 | 5,510 | `BodySlot_horns`, `BodySlot_wings`, `BodySlot_tail` | EVENT body (limited-time event, pairs with the Angel) - cute little red devil with tiny horns, bat-wing nubs and a heart-tipped tail |

### Mutant traits (25)

![MutantTraits](previews/sheets/MutantTraits.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Trait_Horns` | 3.63 × 0.69 × 1.68 | 1,816 | – | common +15% - ivory horns (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_ExtraEyes` | 2.06 × 0.87 × 1.11 | 2,496 | – | common +20% - three extra eyes on stalks (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Tail` | 0.47 × 1.34 × 1.35 | 788 | – | common +22% - curly tail with a tuft (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Slime` | 4.46 × 4.43 × 1.81 | 4,340 | `Trait_Slime__Glass_Bubble_45` | common +25% - slime puddle, drips and bubbles (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Glow` | 3.25 × 2.9 × 2.92 | 1,528 | `Trait_Glow__Neon_Star` | uncommon +30% - glowing angler lure and glowing freckles (Neon) (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Spikes` | 0.48 × 1.28 × 1.92 | 472 | – | uncommon +35% - soft yellow back spikes (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Fungus` | 1.41 × 1.28 × 1.27 | 1,908 | – | uncommon +40% - three red mushrooms (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Wings` | 2.73 × 0.9 × 1.39 | 2,608 | `Trait_Wings__Glass_Sky_50` | rare +45% - fairy wings (Glass membrane) (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Crystal` | 1.12 × 1.2 × 1.32 | 170 | – | rare +60% - crystal cluster (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Void` | 2.44 × 1.85 × 1.1 | 1,758 | `Trait_Void__Neon_Magenta` | legendary +120% - floating void halo with shards (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Pumpkin` | 1.24 × 1.24 × 1.25 | 2,880 | – | EVENT - pumpkin hat (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Frostbite` | 3.8 × 3.78 × 0.99 | 2,742 | – | EVENT - snowy icicle ring (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Cosmic` | 5.18 × 1.01 × 1.56 | 940 | `Trait_Cosmic__Neon_Star` | EVENT - orbiting mini planet and stars (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_DevilTail` | 1.66 × 0.87 × 1.85 | 748 | – | common +18% - thin devil tail with a heart tip (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_DemonHorns` | 2.05 × 0.58 × 1.32 | 920 | – | uncommon +32% - curled little demon horns (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Mane` | 0.7 × 2.76 × 2.53 | 1,848 | – | uncommon +38% - rainbow pony mane (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Tentacles` | 4.32 × 3.92 × 0.76 | 2,384 | – | uncommon +34% - four curly tentacles (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Halo` | 2.05 × 2.01 × 0.85 | 948 | `Trait_Halo__Neon_Gold`, `Trait_Halo__Neon_GoldLight` | rare +50% - glowing golden halo (Neon) (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Cloud` | 4.68 × 4.73 × 0.62 | 2,896 | – | rare +48% - sits on a fluffy cloud (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_DragonWings` | 3.99 × 1.08 × 1.76 | 1,220 | – | rare +55% - violet dragon wings (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Flame` | 1.47 × 1.05 × 1.46 | 468 | `Trait_Flame__Neon_Yellow` | rare +50% - flame hair (Neon core) (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_FoxTails` | 2.56 × 1.73 × 2.37 | 1,488 | – | epic +75% - three fluffy fox tails (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_UnicornHorn` | 0.55 × 0.96 × 1.77 | 458 | `Trait_UnicornHorn__Neon_EyeWhite` | epic +85% - golden spiral unicorn horn (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_AngelWings` | 5.91 × 1.26 × 1.49 | 5,832 | – | epic +90% - fluffy feathered angel wings (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Crown` | 1.31 × 1.31 × 0.85 | 1,262 | – | legendary +110% - golden jewelled crown (fitted to the Blob; use the Kit_* files to get it fitted to every body) |

### Mutant auras (5)

![MutantAuras](previews/sheets/MutantAuras.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Aura_Gold` | 4.5 × 4.5 × 3.2 | 1,896 | `Aura_Gold__Neon_Gold`, `Aura_Gold__Neon_GoldLight` | x2.5 - gold sparkle ring (sized for the Blob) |
| `Aura_Rainbow` | 4.52 × 4.52 × 3.2 | 1,452 | `Aura_Rainbow__Neon_Red`, `Aura_Rainbow__Neon_Orange`, `Aura_Rainbow__Neon_Yellow`, `Aura_Rainbow__Neon_Green`, `Aura_Rainbow__Neon_Blue`, `Aura_Rainbow__Neon_Purple` | x6 - rainbow ring with hearts and stars (sized for the Blob) |
| `Aura_Toxic` | 4.52 × 4.52 × 2.91 | 2,592 | `Aura_Toxic__Neon_ToxicGreen`, `Aura_Toxic__Glass_ToxicGreen_40` | x14 - toxic bubble ring (sized for the Blob) |
| `Aura_Void` | 4.79 × 4.79 × 3.16 | 2,936 | `Aura_Void__Neon_Magenta`, `Aura_Void__Neon_Purple` | x35 - void ring with floating shards (sized for the Blob) |
| `Aura_Cosmic` | 4.58 × 4.58 × 3.33 | 3,096 | `Aura_Cosmic__Neon_Cyan`, `Aura_Cosmic__Neon_Star` | x90 - cosmic ring with stars and planets (sized for the Blob) |

### Mutant kits (body + every trait + every aura, pre-fitted) (16)

![MutantKits](previews/sheets/MutantKits.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Kit_Blob` | 5.91 × 5.57 × 4.01 | 60,628 | 51 parts: Body, Trait_*, Aura_* | Blob with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Slug` | 5.62 × 6.96 × 3.83 | 61,222 | 51 parts: Body, Trait_*, Aura_* | Slug with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Crab` | 5.91 × 5.13 × 3.48 | 65,214 | 51 parts: Body, Trait_*, Aura_* | Crab with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Frog` | 5.91 × 4.87 × 3.54 | 63,854 | 51 parts: Body, Trait_*, Aura_* | Frog with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Bat` | 5.91 × 4.18 × 3.78 | 61,370 | 51 parts: Body, Trait_*, Aura_* | Bat with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Worm` | 5.62 × 6.39 × 4.66 | 62,812 | 51 parts: Body, Trait_*, Aura_* | Worm with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Axolotl` | 5.62 × 5.96 × 3.45 | 66,284 | 51 parts: Body, Trait_*, Aura_* | Axolotl with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Yeti` | 6.21 × 5.2 × 4.4 | 65,526 | 51 parts: Body, Trait_*, Aura_* | Yeti with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Kraken` | 6.21 × 5.6 × 4.41 | 65,062 | 51 parts: Body, Trait_*, Aura_* | Kraken with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Griffin` | 5.62 × 5.1 × 3.89 | 65,188 | 53 parts: Body, Trait_*, Aura_* | Griffin with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Kitsune` | 5.62 × 4.89 × 4.16 | 64,232 | 52 parts: Body, Trait_*, Aura_* | Kitsune with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Dragon` | 5.62 × 4.91 × 4.35 | 64,996 | 55 parts: Body, Trait_*, Aura_* | Dragon with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Unicorn` | 5.62 × 5.39 × 3.84 | 65,614 | 54 parts: Body, Trait_*, Aura_* | Unicorn with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Phoenix` | 5.91 × 4.48 × 3.68 | 63,808 | 56 parts: Body, Trait_*, Aura_* | Phoenix with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Angel` | 5.44 × 4.45 × 4.32 | 65,246 | 53 parts: Body, Trait_*, Aura_* | Angel with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Demon` | 5.2 × 4.04 × 4.18 | 62,400 | 54 parts: Body, Trait_*, Aura_* | Demon with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |

### Lab machines & lab decor (13)

![Lab](previews/sheets/Lab.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Lab_Tank` | 6.5 × 7.2 × 8.68 | 5,030 | `Lab_Tank__Glass_GlassTint_30`, `Lab_Tank__Neon_Biomass` | Glass mutant tank - holds one mutant that produces Biomass. Mutant floor is at z=1.07 (top of the inner disc). Glass is a separate Glass part; the neon pipe/gauge/top light can pulse when Biomass is produced. |
| `Lab_TankSlot_Locked` | 6.46 × 6.46 × 4.27 | 4,396 | `Lab_TankSlot_Locked_Lock` | Empty / locked tank slot (same footprint as Lab_Tank). Swap for a Lab_Tank when bought. The padlock is its own part (Lab_TankSlot_Locked_Lock) so it can bob/spin; add a ProximityPrompt for 'Buy tank slot'. |
| `Lab_Splicer` | 16.2 × 8.88 × 11.87 | 12,204 | `Lab_Splicer__Neon_ScreenGlow`, `Lab_Splicer__Glass_GlassTint_28`, `Lab_Splicer_Helix`, `Lab_Splicer_Screen`, `Lab_Splicer_Button` | The Splicer. Parent mutants stand in the two pods (floors: left (-5.2,0,1.9) pink, right (5.2,0,1.9) blue); the child appears in the centre chamber (floor (0,0.6,2.1)). Lab_Splicer_Screen = flat timer screen high on the front (SurfaceGui Face=Front). Lab_Splicer_Button = the big red button on the console (ClickDetector / ProximityPrompt). Lab_Splicer_Helix = DNA helix + star on top (spin it while a splice is running). |
| `Lab_Dissolver` | 7.35 × 5.16 × 6.08 | 7,454 | `Lab_Dissolver__Glass_GlassTint_35`, `Lab_Dissolver_Liquid__Neon_Biomass`, `Lab_Dissolver__Neon_Biomass`, `Lab_Dissolver__Neon_Hazard` | Dissolver: drop a spare mutant into the funnel, DNA Shards come out of the chute into the tray on the right. Lab_Dissolver_Liquid is the bubbling goo behind the window. |
| `Lab_ShardCrafter` | 7.2 × 3.35 × 7.4 | 6,292 | `Lab_ShardCrafter__Neon_Orange`, `Lab_ShardCrafter__Glass_GlassTint_35`, `Lab_ShardCrafter__Neon_Magenta`, `Lab_ShardCrafter_Button` | Shard Crafter workbench: shards go in the tray (left), the alembic bubbles, a Catalyst / Rainbow Serum pops out on the output pedestal (right, top at z~4.35). Lab_ShardCrafter_Button = craft button. |
| `Lab_DexTerminal` | 5.97 × 2.89 × 8.22 | 4,816 | `Lab_DexTerminal_Screen` | Dex (collection) computer kiosk. Lab_DexTerminal_Screen is the big flat screen (SurfaceGui Face=Front, ~4.4 x 3 studs). The keyboard shelf is decorative. |
| `Lab_Pedestal` | 6.2 × 6.2 × 3.15 | 4,112 | `Lab_Pedestal_Nameplate` | Show-off pedestal for the player's best mutant (top surface ~5 studs wide at z=3.12). Lab_Pedestal_Nameplate = flat plate on the front (SurfaceGui Face=Front for the owner / mutant name). |
| `Lab_PrestigePortal` | 9.72 × 9.03 × 9.45 | 7,716 | `Lab_PrestigePortal_Portal__Neon_Violet`, `Lab_PrestigePortal__Neon_Magenta` | Prestige portal (reset tanks, keep Dex, +25% forever). The inner disc (Lab_PrestigePortal_Portal, Neon) can spin / be semi-transparent; walk-through Touched trigger. |
| `Lab_BiomassCollector` | 4.84 × 8.15 × 7.34 | 6,626 | `Lab_BiomassCollector__Glass_GlassTint_30`, `Lab_BiomassCollector_Liquid__Neon_Biomass`, `Lab_BiomassCollector__Neon_Biomass`, `Lab_BiomassCollector_Pad` | Biomass silo + collect pad. Lab_BiomassCollector_Liquid (Neon) can be scaled in Y (Roblox up) to show how full it is. Lab_BiomassCollector_Pad = step-on collect pad (Touched). Pipes at the back are the Auto-Collect look. |
| `Lab_BeakerTable` | 4 × 2.2 × 4.31 | 2,572 | `Lab_BeakerTable__Glass_GlassTint_35` | Decor: small lab table with colourful flasks and a test-tube rack. |
| `Lab_GooBarrel` | 2.92 × 2.93 × 2.46 | 3,746 | `Lab_GooBarrel__Neon_Biomass` | Decor: cute barrel of glowing green goo with drips and a drop sticker. |
| `Lab_PipeSet` | 4.93 × 1.61 × 6.38 | 3,080 | – | Decor: modular pipe run with an elbow, a red valve wheel and a pressure gauge. Butt several together along walls. |
| `Lab_FloorLamp` | 2.2 × 2.2 × 6.69 | 2,172 | `Lab_FloorLamp__Neon_Yellow` | Decor: chunky standing lab lamp. The bulb (Neon) can hold a PointLight. |

### Specimen shop (2)

![Shop](previews/sheets/Shop.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Shop_Stall` | 14.54 × 5.44 × 11.25 | 10,040 | `Shop_Stall_Tag1`, `Shop_Stall_Tag2`, `Shop_Stall_Tag3`, `Shop_Stall_Tag4`, `Shop_Stall_Tag5`, `Shop_Stall_Tag6`, `Shop_Stall_Sign`, `Shop_Stall_Screen` | Specimen Shop stall (~14.5 x 5.4 x 10.3). 6 display spots on the counter (spot-top positions in manifest meta 'slots', left to right). Shop_Stall_Screen = restock-timer strip under SHOP on the roof sign (SurfaceGui Face=Front). Shop_Stall_Tag1..6 = price tags in front of each spot (SurfaceGui Face=Front). Shop_Stall_Sign = the SHOP sign board. Decorative restock clock on the back wall. |
| `Shop_SpecimenJar` | 2.12 × 2.12 × 3.13 | 3,626 | `Shop_SpecimenJar__Glass_GlassTint_30`, `Shop_SpecimenJar_Specimen` | Display jar for a shop slot (~2x3 studs). The cute blob inside is a separate placeholder part (Shop_SpecimenJar_Specimen) - delete it and put the real specimen (scaled ~0.35) inside. Glass part = Glass material. |

### Items, currencies & developer products (9)

![Items](previews/sheets/Items.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Item_Catalyst` | 2.2 × 1.59 × 2.88 | 2,518 | `Item_Catalyst__Glass_GlassTint_30` | Catalyst vial (dev product: guaranteed new trait). Neon magenta liquid; glass vial; DNA wrap. |
| `Item_RainbowSerum` | 2.73 × 2.3 × 4 | 2,130 | `Item_RainbowSerum__Glass_GlassTint_28` | Rainbow Serum flask (dev product: aura up one tier). Rainbow liquid is palette-painted, star stopper. |
| `Item_SpecimenCrate` | 2.58 × 2.78 × 2.56 | 3,488 | – | Specimen Crate (dev product: random specimen). Wooden crate, purple '?' badge, slime drips. |
| `Item_InstantSplice` | 2.73 × 2.02 × 2.58 | 1,104 | – | Instant Splice (dev product: finish the current splice). Teal battery with a big lightning bolt. |
| `Item_ShopReroll` | 3.25 × 1.94 × 3.54 | 3,190 | – | Shop Reroll (dev product: new stock now). Chunky dice inside a green refresh arrow. |
| `Item_Boost2x` | 2.34 × 2.21 × 2.8 | 2,766 | `Item_Boost2x__Glass_GlassTint_18` | 2x Boost potion (dev product: double income 30 min). Neon orange liquid, '2X' label band. |
| `Item_DNAShard` | 2.26 × 1.41 × 2.5 | 1,056 | `Item_DNAShard__Glass_Crystal_50` | DNA Shard currency (dissolve spares -> shards; 150 = Catalyst). Glass crystal with a pink helix inside. |
| `Item_Biomass` | 2.48 × 2.07 × 2.09 | 2,836 | – | Biomass currency glob (~2 studs). Happy slime droplet; use as pickup / currency icon. |
| `Item_DNAHelix` | 1.9 × 1.9 × 3.6 | 2,580 | – | Chunky DNA helix on a stand - logo / branding / decor (~3.6 studs tall). |

### Game-pass icon props (6)

![PassIcons](previews/sheets/PassIcons.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Icon_ExtraSplicer` | 4.06 × 2.17 × 3.01 | 3,564 | `Icon_ExtraSplicer__Glass_GlassTint_30`, `Icon_ExtraSplicer__Neon_Biomass` | Game-pass icon prop: Extra Splicer (twin splice pods + x2 badge). |
| `Icon_AutoCollect` | 2.38 × 1.04 × 3.46 | 2,780 | – | Game-pass icon prop: Auto-Collect (magnet pulling Biomass globs). |
| `Icon_OfflineStorage` | 4.06 × 2.25 × 4.21 | 3,314 | `Icon_OfflineStorage__Glass_GlassTint_30` | Game-pass icon prop: 24h Offline Storage (big biomass jar + sleepy moon + Zz, '24H' label). |
| `Icon_2xBiomass` | 3.49 × 2.54 × 2.4 | 2,720 | – | Game-pass icon prop: 2x Biomass (biomass glob + big 2X). |
| `Icon_ExtraTanks` | 3.77 × 2.91 × 3.54 | 4,146 | `Icon_ExtraTanks__Glass_GlassTint_30`, `Icon_ExtraTanks__Neon_Biomass` | Game-pass icon prop: +12 Tank Slots (mini tank with creature + '+12'). |
| `Icon_VIP` | 2.87 × 3.26 × 2.5 | 4,576 | – | Game-pass icon prop: VIP Lab (gold crown on a velvet pillow + VIP plate). |

### Player lab plot pieces (6)

![Plot](previews/sheets/Plot.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Plot_FloorTile` | 8 × 8 × 0.6 | 600 | – | 8x8 stud lab floor tile, top surface at 0.6 studs. Tile on an 8-stud grid to build each player's lab floor. Anchored, CanCollide on. |
| `Plot_Fence` | 8.9 × 0.9 × 3.68 | 3,216 | – | 8-stud lab fence segment (along X), ~3.4 tall. Posts sit exactly on both ends, so tiled segments share posts; cap a run with Plot_FenceCorner. |
| `Plot_FenceCorner` | 1.1 × 1.1 × 4.13 | 656 | `Plot_FenceCorner__Neon_Biomass` | Corner / end post for Plot_Fence with a glowing Biomass lamp on top. |
| `Plot_Gate` | 13 × 2.66 × 11.7 | 8,744 | `Plot_Gate__Neon_Biomass`, `Plot_Gate_Sign` | Lab entrance arch (12.7 wide, opening 8.8 x 7.6). Plot_Gate_Sign is a flat board part: put a SurfaceGui on its Front face for the owner's name. |
| `Plot_NameSign` | 5.6 × 1 × 6.62 | 1,528 | `Plot_NameSign__Neon_Biomass`, `Plot_NameSign_Sign` | Standalone sign post. Plot_NameSign_Sign is a flat board part: SurfaceGui on its Front face (player name, lab rank...). |
| `Plot_Lab` | 68.7 × 107.95 × 15.1 | 52,676 | `Plot_Lab_Floor`, `Plot_Lab_MutantZone`, `Plot_Lab_MutantSpawn`, `Plot_Lab_MutantSpawn__Neon_Biomass`, `Plot_Lab_Slime`, `Plot_Lab_Pillars`, `Plot_Lab_Pillars__Neon_Biomass`, `Plot_Lab_Entrance`, `Plot_Lab_Entrance__Neon_Biomass`, `Plot_Lab_Sign`, `Plot_Lab_SplicerPad1`, `Plot_Lab_SplicerPad1__Neon_DNA`, `Plot_Lab_SplicerPad2`, `Plot_Lab_SplicerPad2__Neon_DNA`, `Plot_Lab_Divider`, `Plot_Lab_Divider__Glass_GlassTint_35`, `Plot_Lab_ZoneSign`, `Plot_Lab_Divider__Neon_Biomass`, `Plot_Lab_GateLeft`, `Plot_Lab_GateRight`, `Plot_Lab_Decor` | The player's lab: entrance porch at the front (-Y), a splicer room with two round Splicer pads (Plot_Lab_SplicerPad1 at (-21,-36), Plot_Lab_SplicerPad2 at (21,-36), r 10, top z 1.2: put a Lab_Splicer on each, turned to face the middle aisle; pad 2 suits the Extra Splicer game pass), a glass divider at y=-24 with a MUTANT ZONE gate (Plot_Lab_GateLeft / _GateRight swing on the gate pillars), and the open MUTANT ZONE lawn (Plot_Lab_MutantZone, x -32..32, y -24..48, top z 0.6) where mutants walk around on their own (roblox/MutantWander.lua). New mutants appear on Plot_Lab_MutantSpawn (0,-17). Plot_Lab_Sign = owner name board (SurfaceGui, Front); Plot_Lab_ZoneSign = MUTANT ZONE lettering. |

### Lobby / plaza / social (10)

![Plaza](previews/sheets/Plaza.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Plaza_SpawnPad` | 16 × 16 × 1.79 | 5,316 | `Plaza_SpawnPad__Neon_Cyan` | Round spawn platform (16 wide, 1 tall) with a DNA logo inlay and a glowing ring. Put the SpawnLocation (invisible) on top. |
| `Plaza_TradeBooth` | 8.9 × 5.9 × 10.35 | 7,060 | – | Trading table for two players (stand at the front and back). Each player's offer is shown on a pedestal on the table (left = player A, right = player B). |
| `Plaza_Leaderboard` | 12.4 × 2.5 × 13.61 | 2,052 | `Plaza_Leaderboard_Screen` | Big leaderboard (12.4 wide). Plaza_Leaderboard_Screen is a flat dark board part: SurfaceGui on its Front face for the top-10 list. |
| `Plaza_Podium` | 17.6 × 6.4 × 4.68 | 4,236 | – | Showcase Arena top-3 podium: 1st centre (top at 4.3), 2nd left, 3rd right. Each step is 5.6 wide for a mutant on display. |
| `Plaza_ShowcasePedestal` | 5 × 5 × 3.61 | 1,736 | `Plaza_ShowcasePedestal__Neon_Violet`, `Plaza_ShowcasePedestal_Nameplate` | Showcase Arena pedestal for places 4-10 (top at 3.45). Plaza_ShowcasePedestal_Nameplate is a flat part: SurfaceGui on its Front face. |
| `Plaza_ShowcaseArch` | 17.4 × 2.5 × 16.5 | 7,304 | `Plaza_ShowcaseArch__Neon_Yellow` | Showcase Arena entrance arch (16.6 wide, 14 tall, walk-through opening 13 wide x 8.4 tall under the banner). Yellow marquee bulbs are Neon. |
| `Plaza_VIPDoor` | 12.2 × 7.63 × 14.9 | 7,094 | `Plaza_VIPDoor_Doors` | VIP Lab entrance with crown sign and red carpet. Plaza_VIPDoor_Doors is its own part so a script can open it (CanCollide off / tween) for VIP pass owners. |
| `Plaza_VelvetRope` | 6.8 × 1.6 × 3.73 | 1,908 | – | Two gold stanchions with a sagging velvet rope (posts 5.2 apart). Chain several for queues around the VIP door or showcase. |
| `Plaza_CodesTerminal` | 3.9 × 2.8 × 7.65 | 4,176 | `Plaza_CodesTerminal_Screen` | Friendly 'CODES' redeem kiosk with a gift on top. Plaza_CodesTerminal_Screen is a flat part: SurfaceGui (or ProximityPrompt + GUI) on its Front face. |
| `Plaza_Fountain` | 15.4 × 15.4 × 8.7 | 10,844 | `Plaza_Fountain__Glass_SlimeGreen_45`, `Plaza_Fountain__Neon_Biomass`, `Plaza_Fountain__Neon_Bubble` | Lobby centrepiece: slime fountain (15 wide) with the mascot blob statue. Slime water is Glass; the streams and bubbles are Neon. |

### Environment decor (15)

![Decor](previews/sheets/Decor.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Decor_TreeRound` | 9 × 6.9 × 11.2 | 2,254 | – | Round cloud tree (~11 studs) with chunky trunk and a few apples |
| `Decor_TreePine` | 6.8 × 6.63 × 11.32 | 838 | – | Stylised stacked-cone pine tree (~12 studs) |
| `Decor_MutantTree` | 7.27 × 4.8 × 11.38 | 4,014 | `Decor_MutantTree__Neon_ToxicGreen`, `Decor_MutantTree__Neon_Cyan`, `Decor_MutantTree__Neon_Magenta` | Whimsical mutated tree: curly purple trunk, mint canopy, glowing bulbs (neon) |
| `Decor_Bush` | 5.5 × 3.85 × 3.2 | 2,400 | – | Round bush cluster with red berries |
| `Decor_Rocks` | 4.62 × 3.07 × 1.98 | 248 | – | Cluster of three chunky faceted rocks with a moss cap |
| `Decor_Flowers` | 4.8 × 4.8 × 2.23 | 2,554 | – | Flower patch: six cartoon flowers on a little grass mound |
| `Decor_GrassTuft` | 1.67 × 1.35 × 1.54 | 452 | – | Small grass tuft clump |
| `Decor_MushroomBig` | 7.46 × 6.13 × 6.15 | 2,536 | – | Giant cute mushroom (~6 studs) with a smiley stem, plus a small one |
| `Decor_LampPost` | 2.72 × 2 × 9.53 | 2,218 | `Decor_LampPost__Neon_Star` | Teal lamppost (~9 studs) with a glowing bulb (neon) |
| `Decor_Bench` | 5 × 2.3 × 3.47 | 1,700 | – | Park bench: wooden planks on a teal metal frame |
| `Decor_Signpost` | 6.26 × 1.8 × 7.7 | 460 | – | Wooden signpost with three arrow boards (flat fronts for SurfaceGui: SHOP / LABS / PLAZA) |
| `Decor_Crate` | 3.04 × 3.07 × 3 | 2,068 | – | Wooden lab supply crate (3x3x3) |
| `Decor_SlimePuddle` | 5.74 × 4.82 × 0.65 | 1,460 | `Decor_SlimePuddle__Neon_Biomass`, `Decor_SlimePuddle__Glass_SlimeMintLight_60` | Glowing green slime puddle with bubbles (flat ground decal) |
| `Decor_PathTile` | 8 × 8 × 0.4 | 2,056 | – | 8x8 path tile with rounded stepping stones (tiles seamlessly) |
| `Decor_Cloud` | 16.5 × 7.2 × 5.9 | 2,216 | – | Puffy floating cloud for the sky (~16 wide, flat bottom at z=0) |

