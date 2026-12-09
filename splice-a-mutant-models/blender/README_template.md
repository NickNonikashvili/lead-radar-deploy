# Splice a Mutant – 3D model kit

Every model the *Splice a Mutant* GDD needs (%MODEL_COUNT% models), built in Blender in a chunky, bright, toy-like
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

%BODY_TABLE%

%TRAIT_TABLE%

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

%MODEL_TABLES%
