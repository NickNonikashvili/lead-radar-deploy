# Splice a Mutant – 3D model kit

Every model the *Splice a Mutant* GDD needs (92 models), built in Blender in a chunky, bright, toy-like
style similar to Grow a Garden and made for young players: big shiny eyes, blush cheeks, rounded shapes, candy colours, nothing
scary.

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
| `roblox/ImportFixup.lua` | Command Bar script: sets Neon / Glass / SmoothPlastic after import |
| `roblox/MutantKits.lua` | ModuleScript: builds a mutant from DNA (Body + Traits + Aura) using the kits |
| `blender/` | The Python generator that builds all of the above (edit and re-run) |
| `manifest.json` | Machine-readable list: sizes, triangle counts, part names |

## How the models are built (read this first)

* **Units:** 1 Blender unit = 1 stud. A Roblox character is about 5 studs tall; a tank is 8.7 studs tall.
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
   In the import preview, check the size: the tank should be about 6.5 × 8.7 studs. If it isn't, set
   **File Dimensions → Studs**, or adjust the scale, before importing. Keep it as a Model, not merged into one part.
   For many files at once, use the Asset Manager's **Bulk Import**.
2. **Fix materials:** select the imported model(s), paste `roblox/ImportFixup.lua` into the **Command Bar**, and press Enter.
   If a model comes in without its texture, upload `textures/Palette_Normal.png` once, paste its id into
   `PALETTE_TEXTURE` at the top of the script, and run it again.
3. **Facing:** if a model faces the wrong way after import, rotate it 180°. All models share the same convention, so
   once you know the rotation it's the same for everything.

## Mutants: bodies, traits, auras and kits

The GDD's DNA system is *Body + up to 4 Traits + Aura*. Each mutant body gets a **kit** (`fbx/MutantKits/Kit_<Body>.fbx`):
the body with **every trait and every aura already fitted to that body**, each as its own named part:

```
Kit_Crab
├─ Body                          (+ Body__Glass_… / Body__Neon_… if the body has any)
├─ Trait_Horns, Trait_ExtraEyes, Trait_Tail, Trait_Slime, Trait_Glow (+ Trait_Glow__Neon_Star),
│  Trait_Spikes, Trait_Fungus, Trait_Wings (+ __Glass_Sky_50), Trait_Crystal, Trait_Void (+ __Neon_Magenta),
│  Trait_Pumpkin, Trait_Frostbite, Trait_Cosmic (+ __Neon_Star)          ← event traits
└─ Aura_Gold, Aura_Rainbow, Aura_Toxic, Aura_Void, Aura_Cosmic (rings, sparkles, bubbles, shards)
```

To build a mutant, clone its body's kit and **delete every `Trait_*` / `Aura_*` part its DNA doesn't have**.
`roblox/MutantKits.lua` does exactly that:

```lua
local MutantKits = require(ReplicatedStorage.SpliceShared.MutantKits)
local m = MutantKits.Build({ Body = "Frog", Traits = { "Wings", "ExtraEyes", "Giant" }, Aura = "Rainbow" })
m:PivotTo(CFrame.new(0, 3, 0)); m.Parent = workspace
```

* **Tiny / Giant** are scale traits and have no mesh: `Model:ScaleTo(0.75 / 1.35)`.
* **Aura colour = texture swap.** Gold, Toxic, Void and Cosmic mutants use the matching `Palette_<Aura>.png`; eyes and mouths
  keep their colours. Rainbow cycles `Palette_Rainbow1..6`. Upload the textures and paste their ids into `PALETTE_IDS`.
* **Rare auras are huge:** `AURA_SCALE` grows the mutant with its aura (×1.1 Gold up to ×1.6 Cosmic), and a Highlight adds a
  glow outline. For extra sparkle, spin the `Aura_*` parts and add ParticleEmitters. `MutantKits.StartEffects` shows the
  pattern.
* The stand-alone `Body_*`, `Trait_*` and `Aura_*` files are the same parts (traits and auras fitted to the Blob). Use them for
  icons or for your own assembly code.
* Each tank's mutant floor is at z ≈ 1.07 inside `Lab_Tank`. The Splicer's pod floors are listed in its description below.

## Regenerating or changing models in Blender

Everything is generated by Python, so you can tweak a number and rebuild in seconds.

* **In Blender 4.2+:** open the *Scripting* workspace, open `blender/build.py`, then **Run Script**. It builds every model into a
  new scene called `SpliceAMutant` and exports the FBX files next to the `blender` folder.
* **From a terminal:** run `blender -b -P blender/build.py -- --render`. Useful options:
  `--only Lab_Tank,Kit_Blob`, `--modules mutants,lab`, `--no-export`, `--blend out.blend`, `--list`.
* **Other scripts:** `blender/showcase.py` renders example mutants, `blender/make_roblox.py` rewrites the Lua helpers, and
  `blender/make_docs.py` rewrites this README and the contact sheets.
* **Where things live:** `sam/core.py` holds the palette, primitives and export code. The models are in
  `sam/models_mutants.py`, `models_lab.py`, `models_items.py`, `models_world.py` and `models_decor.py`.

## Not included (on purpose)

* **Animations and rigs.** Mutants are static meshes. Bring them to life with TweenService (bob, squash and stretch,
  hop), which suits this style and costs nothing.
* **Player characters and NPCs.** Use normal Roblox avatars.
* **2D UI art, particle textures, sounds and music.** The renders in `previews/icons` work fine as first-pass UI icons.

## Every model

### Mutant bodies (7)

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

### Mutant traits (13)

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

### Mutant auras (5)

![MutantAuras](previews/sheets/MutantAuras.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Aura_Gold` | 4.5 × 4.5 × 3.2 | 1,896 | `Aura_Gold__Neon_Gold`, `Aura_Gold__Neon_GoldLight` | x2.5 - gold sparkle ring (sized for the Blob) |
| `Aura_Rainbow` | 4.52 × 4.52 × 3.2 | 1,452 | `Aura_Rainbow__Neon_Red`, `Aura_Rainbow__Neon_Orange`, `Aura_Rainbow__Neon_Yellow`, `Aura_Rainbow__Neon_Green`, `Aura_Rainbow__Neon_Blue`, `Aura_Rainbow__Neon_Purple` | x6 - rainbow ring with hearts and stars (sized for the Blob) |
| `Aura_Toxic` | 4.52 × 4.52 × 2.91 | 2,592 | `Aura_Toxic__Neon_ToxicGreen`, `Aura_Toxic__Glass_ToxicGreen_40` | x14 - toxic bubble ring (sized for the Blob) |
| `Aura_Void` | 4.79 × 4.79 × 3.16 | 2,936 | `Aura_Void__Neon_Magenta`, `Aura_Void__Neon_Purple` | x35 - void ring with floating shards (sized for the Blob) |
| `Aura_Cosmic` | 4.58 × 4.58 × 3.33 | 3,096 | `Aura_Cosmic__Neon_Cyan`, `Aura_Cosmic__Neon_Star` | x90 - cosmic ring with stars and planets (sized for the Blob) |

### Mutant kits (body + every trait + every aura, pre-fitted) (7)

![MutantKits](previews/sheets/MutantKits.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Kit_Blob` | 5.34 × 5.21 × 4.01 | 40,156 | 36 parts: Body, Trait_*, Aura_* | Blob with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Slug` | 3.73 × 6.96 × 3.83 | 40,750 | 36 parts: Body, Trait_*, Aura_* | Slug with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Crab` | 5.82 × 4.77 × 3.34 | 44,742 | 36 parts: Body, Trait_*, Aura_* | Crab with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Frog` | 4.97 × 4.68 × 3.47 | 43,382 | 36 parts: Body, Trait_*, Aura_* | Frog with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Bat` | 4.78 × 3.77 × 3.77 | 40,898 | 36 parts: Body, Trait_*, Aura_* | Bat with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Worm` | 3.87 × 6.39 × 4.62 | 42,340 | 36 parts: Body, Trait_*, Aura_* | Worm with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |
| `Kit_Axolotl` | 4.39 × 5.96 × 3.45 | 45,812 | 36 parts: Body, Trait_*, Aura_* | Axolotl with every trait and aura pre-fitted as separate named parts (delete what the DNA lacks) |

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

### Player lab plot pieces (5)

![Plot](previews/sheets/Plot.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Plot_FloorTile` | 8 × 8 × 0.6 | 600 | – | 8x8 stud lab floor tile, top surface at 0.6 studs. Tile on an 8-stud grid to build each player's lab floor. Anchored, CanCollide on. |
| `Plot_Fence` | 8.9 × 0.9 × 3.68 | 3,216 | – | 8-stud lab fence segment (along X), ~3.4 tall. Posts sit exactly on both ends, so tiled segments share posts; cap a run with Plot_FenceCorner. |
| `Plot_FenceCorner` | 1.1 × 1.1 × 4.13 | 656 | `Plot_FenceCorner__Neon_Biomass` | Corner / end post for Plot_Fence with a glowing Biomass lamp on top. |
| `Plot_Gate` | 13 × 2.66 × 11.7 | 8,744 | `Plot_Gate__Neon_Biomass`, `Plot_Gate_Sign` | Lab entrance arch (12.7 wide, opening 8.8 x 7.6). Plot_Gate_Sign is a flat board part: put a SurfaceGui on its Front face for the owner's name. |
| `Plot_NameSign` | 5.6 × 1 × 6.62 | 1,528 | `Plot_NameSign__Neon_Biomass`, `Plot_NameSign_Sign` | Standalone sign post. Plot_NameSign_Sign is a flat board part: SurfaceGui on its Front face (player name, lab rank...). |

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

