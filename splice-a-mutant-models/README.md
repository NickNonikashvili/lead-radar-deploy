# Grow a Mutant – 3D model kit

Every model the *Grow a Mutant* GDD needs (212 models), built in Blender. The world is chunky, bright and
toy-like. Since v0.3 the **mutants are cool creatures** rather than cute toys: angular shapes and longer limbs, slit or glowing
eyes, fangs, claws, horns and plates, deep colours with neon accents. They are still bold and readable on a phone, and
there is nothing gory.

**New for v0.3:** 32 mutant bodies in **12 rarity tiers**, from Common to the glitched `?@$73.gndkx!` tier
(`design/specs/Rarity_Tiers_and_Bodies.md`). Every body, trait and aura was redone in the new style. There is also a
splice animation where you toss your parents into the Splicer (`design/specs/Splice_Animation.md`,
`roblox/ui/SpliceToss.lua`, preview video in `marketing/splice/`).

**New for v0.2:** the [`design/`](design/README.md) folder explains the whole v0.2 game: how every system works
(`design/logic/`), how every model, screen and sound should look and where it goes (`design/specs/`), and the
island maps. It also adds the v0.2 models (breakables, zone gates, the Mutant Wheel, the Dealer, boss arenas,
island decor, items and icons), Diamond and Shadow auras, element badges and feral brows on every kit, and
two scripts that plug the art into the v0.2 code (`roblox/v02/`).

![Showcase](previews/showcase/showcase.png)

## What's in this folder

| Path | What |
|---|---|
| `fbx/<Category>/<Model>.fbx` | Roblox-ready FBX files, palette texture embedded |
| `SpliceAMutant_AllModels.blend` | Every model in one Blender file (one collection per category) |
| `design/` | **v0.2 design folder**: game logic, specs (world layout, integration, mutants, art style, UI, audio), model catalog, maps |
| `textures/Palette_*.png` | The shared 512 px colour palette + aura variants (Gold, Diamond, Shadow, Cosmic, Rainbow1–6, and the spares Toxic, Void) |
| `previews/icons/<Model>.png` | 512 px transparent render of every model (use as Dex / shop / pass icons) |
| `previews/sheets/*.png` | Contact sheet per category |
| `previews/showcase/*.png` | Example mutants assembled from the kits with an aura |
| `previews/lab/*.png` | The lab building (`Plot_Lab`): labelled plan and furnished views |
| `marketing/GameIcon.png` | Experience icon, 512 × 512 (also `GameIcon_1024.png` and `GameIcon_NoText.png`) |
| `marketing/Thumbnail_1920x1080.png` | Game page thumbnail / banner, 1920 × 1080 |
| `marketing/Logo.png` | The title logo on a transparent background (loading screen, UI, group banner) |
| `marketing/Logo_OnBright.png` | The same logo with a soft dark backing, for bright backgrounds such as a title or loading screen over gameplay |
| `marketing/Tier_Sheet.png` | The 32 bodies grouped by their 12 rarity tiers, with power |
| `marketing/Roster_32.png` | All 32 bodies in one grid, weakest to strongest |
| `marketing/intro/` | The story intro video |
| `marketing/splice/` | Preview video and storyboard of the splice animation (toss into the Splicer) |
| `roblox/ui/` | UI and animation modules: `UIAnim.lua` (panels, toasts, reveals), `SpliceToss.lua` (the splice animation), `GlitchName.lua` (the scrambled glitched tier name) |
| `v0.3_Update/` | **Everything for the v0.3 update in one folder**: the code changes and their tests, the 32 mutant kits, icons, branding, the splice video, the specs, and `CLAUDE_HANDOFF.md`, the instructions for the code session ([README](v0.3_Update/README.md)) |
| `UI_Design_Package/` | **The UI redesign in one folder**: every board as a picture, clips of the animations, the intro video, `UIAnim.lua`, the icons and step-by-step Roblox Studio build notes ([README](UI_Design_Package/README.md)) |
| `roblox/ImportFixup.lua` | Command Bar script: sets Neon / Glass / SmoothPlastic after import |
| `roblox/MutantKits.lua` | ModuleScript: builds a mutant from DNA (Body + Traits + Aura) using the kits |
| `roblox/MutantWander.lua` | ModuleScript: lets mutants roam the lab's Mutant Zone on their own (hop, turn, rest) |
| `roblox/v02/MutantFactory_KitBuild.lua` | v0.2: makes the game's `MutantFactory.build` use the kits (built-in shapes stay as the fallback) |
| `roblox/v02/WorldProps.lua` | v0.2: every prop position on the three islands, a `place()` helper, sign labels |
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
  SurfaceGui on the model's **front side**, see *Facing* below), `*_Button`, `*_Pad`, `*_Lock`, `*_Doors`, `*_Liquid`,
  `*_Portal`, `*_Helix`, `*_Specimen`, `*_Main`, `*_Timer`, `*_Slot1..4`. Each model's extra parts are listed in the tables below.
* **Triangle budgets:** props are mostly 1–8k triangles, and no single MeshPart is over 10k (Roblox allows 20k).

## Importing into Roblox Studio

1. **Import:** use **File → Import 3D** and pick an `.fbx`. The palette texture is embedded and uploads with the model.
   In the import preview, check the size: the Splicer should be about 12.2 studs wide and 8.9 studs tall. If it isn't, set
   **File Dimensions → Studs**, or adjust the scale, before importing. Keep it as a Model, not merged into one part.
   For many files at once, use the Asset Manager's **Bulk Import**.
2. **Fix materials:** select the imported model(s), paste `roblox/ImportFixup.lua` into the **Command Bar**, and press Enter.
   If a model comes in without its texture, upload `textures/Palette_Normal.png` once, paste its id into
   `PALETTE_TEXTURE` at the top of the script, and run it again.
3. **Facing:** the models are exported to come in facing **+Z**, so a SurfaceGui for a board goes on the part's
   `Back` face (`NormalId.Back`). Check once with `World_IslandSign`: its cream board should be on the +Z side.
   If it is on the −Z side, every model came in turned round: flip the three switches listed in
   `design/specs/Integration_Spec.md` (section 1) and use `NormalId.Front` instead.
4. **v0.2 game:** `design/specs/Integration_Spec.md` says where each model goes and what code to change.

## The lab (`Plot_Lab`)

![Lab plan](previews/lab/Lab_Plan.png)

![Furnished lab](previews/lab/Lab_Furnished.png)

`Plot_Lab` is the player's whole lab in one model (about 39.5 × 54.7 studs: built at 0.75 of its design so three
fit along each side of the short Splice Lab street, six per server). The `Lab_Splicer` is built at the same 0.75.
The entrance is at the front. Behind it is the **splicer room** with two round Splicer pads. A glass divider with a
gate separates that room from the **Mutant Zone** lawn behind it. **There are no tanks:** mutants live loose in the
zone and walk around on their own.

| Part | Where (studs, Blender x, y, z; the entrance faces −Y) | Use |
|---|---|---|
| `Plot_Lab_SplicerPad1` | centre (−10.2, −15.4), radius 6.45, top z = 0.9 | Stand a `Lab_Splicer` on it, turned so it faces the centre aisle (splice slot 1) |
| `Plot_Lab_SplicerPad2` | centre (10.2, −15.4), same size | The second Splicer: splice slots 2 and 3 with the **Triple Splicer** pass. Show it see-through until bought |
| `Plot_Lab_MutantZone` | x −18..18, y −7.5..22.5, top z = 0.45 (a 36 × 30 lawn) | The lawn. `MutantWander` picks random spots on it |
| `Plot_Lab_MutantSpawn` | (0, −3.75), just inside the gate | New mutants (fresh from the Splicer) appear here |
| `Plot_Lab_GateLeft`, `Plot_Lab_GateRight` | the 6-stud gate in the divider at y = −7.5 | Saloon doors. Turn off CanCollide, or swing them open with a Tween when a player is near |
| `Plot_Lab_Sign` | board over the entrance | Owner's name (SurfaceGui on its front side) |
| `Plot_Lab_ZoneSign` | over the gate | The "MUTANT ZONE" lettering |

* **Making mutants walk:** build one (v0.2: `Factory.build(m, { scale = 0.75, weld = true })`), then call `MutantWander.Spawn(mutant, lab)` and
  `MutantWander.Start(mutant, lab)`. Each mutant turns, hops to a random spot on the lawn, rests a few seconds and
  repeats. It always picks targets inside the zone, so it never wanders out through the gate.
  Call `MutantWander.Stop(mutant)` before the player picks it up or puts it in the Splicer.
  Speed, hop height, rest time and the distance kept from the walls are settings at the top of the file.
* **Tanks are no longer used.** The code's "tank slots" are **zone slots**: each filled slot is one mutant walking in
  the zone. `Lab_Tank`, `Lab_TankSlot_Locked` and `Icon_ExtraTanks` are left over from the first design; the v0.2
  "+4 Tanks" pass uses `Icon_ExtraZoneSlots`.
* The modular plot pieces (`Plot_FloorTile`, `Plot_Fence`, `Plot_Gate`, `Plot_NameSign`) are still there for building
  other areas.
* `blender/render_lab.py` renders the pictures above, with Splicers on both pads and mutants in the zone.

![Splice Lab island](previews/lab/Lab_Island_Overview.png)

* The Splice Lab island (v0.2 layout): one short street, 3 labs on each side, the Mutant Market and the Lucky Plaza
  at the two ends. `blender/render_hub.py` renders it from the same positions as `roblox/v02/WorldProps.lua`.

## Mutants: bodies, traits, auras and kits

The DNA system is *Body + up to 4 Traits + Aura + Element*. Each mutant body gets a **kit** (`fbx/MutantKits/Kit_<Body>.fbx`):
the body with **every trait, aura and element badge already fitted to that body**, each as its own named part.
The full visual rules are in `design/specs/Mutant_Visual_Spec.md`.

![Example mutants](design/images/Mutant_Examples.png)


```
Kit_Crab
├─ Body                          (+ Body__Glass_… / Body__Neon_… if the body has any)
├─ Trait_Horns, Trait_ExtraEyes, Trait_Tail, Trait_Slime, Trait_Glow (+ Trait_Glow__Neon_Star),
│  Trait_Spikes, Trait_Fungus, Trait_Wings (+ __Glass_Sky_50), Trait_Crystal, Trait_Void (+ __Neon_Magenta),
│  Trait_Pumpkin, Trait_Frostbite, Trait_Cosmic (+ __Neon_Star)          ← event traits
├─ Trait_Halo, Trait_AngelWings, Trait_DemonHorns, Trait_DevilTail, Trait_DragonWings, Trait_UnicornHorn,
│  Trait_Flame, Trait_Crown, Trait_FoxTails, Trait_Mane, Trait_Tentacles, Trait_Cloud   ← mythic traits
├─ Aura_Gold, Aura_Diamond, Aura_Rainbow, Aura_Shadow, Aura_Cosmic     ← the v0.2 auras
│  Aura_Toxic, Aura_Void                                                ← spares
├─ Element_Water, Element_Fire, Element_Acid, Element_Lightning         ← badge beside the head
└─ Feral                                                               ← grumpy brows for wild enemies
```

To build a mutant, clone its body's kit and **delete every part its DNA doesn't have**. In the v0.2 game,
`roblox/v02/MutantFactory_KitBuild.lua` does this inside the game's own `Factory.build`. For other tools,
`roblox/MutantKits.lua` does the same from a plain table:

```lua
local MutantKits = require(ReplicatedStorage.SpliceShared.MutantKits)
local m = MutantKits.Build({ Body = "Frog", Traits = { "Wings", "ExtraEyes", "Giant" }, Aura = "Rainbow",
                             Element = "Water", Feral = false })
m:PivotTo(CFrame.new(0, 3, 0)); m.Parent = workspace
```

Both expect the kits in `ReplicatedStorage.MutantAssets.Kits`.

* **One trait per slot is shown.** Every trait sits in a slot (head top, wings, tail, ...). If a mutant has two traits in the
  same slot, they would overlap, so `Build` only shows the better one: higher rarity first, then higher bonus. Both still
  count for income. Use `MutantKits.VisibleTraits(traits)` if your UI needs the same list. See the trait table below.
* **Body features that sit in a slot** (the Angel's halo and little wings, the Demon's horns and tail, the Dragon's wings, ...)
  are separate `BodySlot_<slot>` parts. They are shown unless a trait takes that slot, so an Angel with Angel Wings
  doesn't get four wings. `Build` handles this.
* **Tiny / Giant** are scale traits and have no mesh: × 0.7 / × 1.45, as in the v0.2 code.
* **Aura colour = texture swap.** Gold, Diamond, Shadow and Cosmic mutants use the matching `Palette_<Aura>.png`; eyes,
  mouths, the aura ring and the element badge keep their colours. Rainbow cycles `Palette_Rainbow1..6`. Upload the
  textures and paste their ids into `PALETTE_IDS`.
* **Element badge:** a round coin beside the head, showing the mutant's element (drop, flame, bubbling splat, bolt).
* **Feral brows** turn a pet into a wild enemy: same kit, grumpy face. The v0.2 drop-in shows them with `opts.feral`.
* `MutantKits.lua` can also grow mutants with their aura (`AURA_SCALE`); the v0.2 game keeps every aura the same size.
* The stand-alone `Body_*`, `Trait_*` and `Aura_*` files are the same parts (traits and auras fitted to the Blob). Use them for
  icons or for your own assembly code.
* A kit's lowest point is at z = 0, so a mutant stands straight on the Mutant Zone lawn. The Splicer's pod floors are
  listed in its description below.

## Bodies and traits at a glance

There are **32 bodies** in 12 tiers, weakest first:

- 4 each for Common, Uncommon and Rare
- 3 each for Epic, Legendary, Mythic and Secret
- 2 each for Divine, Celestial and Cosmic
- 1 each for Eternal and Glitched

Powers, the shop, spins and body mutation are in `design/specs/Rarity_Tiers_and_Bodies.md`. The game also uses
**10 mesh traits** (Horns to Void, plus the scale traits Tiny and Giant), 3 event traits and the 12 mythic-pack traits.
Trait rarities and bonuses are **suggestions**; tune them to your economy. Every value lives in `MutantKits.TraitInfo`
in `roblox/MutantKits.lua`.

![Legendary and up](previews/showcase/showcase_mythic.png)

*(run make_docs.py with Blender's Python to fill in the body table)*



## Regenerating or changing models in Blender

Everything is generated by Python, so you can tweak a number and rebuild in seconds.

* **In Blender 4.2+:** open the *Scripting* workspace, open `blender/build.py`, then **Run Script**. It builds every model into a
  new scene called `SpliceAMutant` and exports the FBX files next to the `blender` folder.
* **From a terminal:** run `blender -b -P blender/build.py -- --render`. Useful options:
  `--only Plot_Lab,Kit_Blob`, `--modules mutants,lab`, `--no-export`, `--blend out.blend`, `--list`.
* **Other scripts:** `blender/showcase.py` renders example mutants, `blender/make_roblox.py` rewrites the Lua helpers,
  `blender/make_design_maps.py` draws the island maps and writes `roblox/v02/WorldProps.lua`,
  `blender/make_catalog.py` writes `design/specs/Model_Catalog.md`,
  `blender/make_marketing.py` renders the icon, thumbnail and logo, `blender/render_lab.py` renders the lab pictures, `blender/render_hub.py` the island overview, and `blender/make_docs.py` rewrites this README and the
  contact sheets. The logo font is Titan One (`blender/fonts`, SIL Open Font License, free for commercial use).
* **Where things live:** `sam/core.py` holds the palette, primitives and export code. The models are in
  `sam/models_mutants.py`, `models_lab.py`, `models_items.py`, `models_world.py` and `models_decor.py`. The lab building
  (`Plot_Lab`) is in `sam/models_building.py`. The v0.2 models are in `sam/models_v02_sim.py` (breakables, Sim gates,
  items, icons) and `sam/models_v02_world.py` (Lab street and shops, Wilds, decor, pass icons); `sam/elements.py` draws the element
  symbols for badges, flasks and icons.
  The bodies are in `sam/bodies_tier_a.py` (Common, Uncommon), `bodies_tier_b.py` (Rare, Epic), `bodies_tier_c.py`
  (Legendary, Mythic), `bodies_tier_d.py` (Secret, Divine) and `bodies_tier_e.py` (Celestial to Glitched). The
  mythic-pack traits are in `traits_mythic.py`, and the shared creature parts (eyes, fangs, maws, horns, claws, plates,
  legs) are in `mutant_base.py`.
* **Adding a body or trait:** `sam/mutant_base.py` explains what a body must report (head position, wing and tail anchors,
  footprint, ...) so that every trait fits it. Put new ones in a `bodies_*.py` / `traits_*.py` module, list it in
  `EXTRA_MODULES` in `models_mutants.py`, and give traits a `TRAIT_INFO` entry (slot, rarity, bonus).

## Not included (on purpose)

* **Animations and rigs.** Mutants are static meshes. `MutantWander.lua` moves them around with a hop. For more life,
  add TweenService squash and stretch, which suits this style and costs nothing.
* **Player characters and NPCs.** Use normal Roblox avatars.
* **2D UI art, particle textures, sounds and music.** The renders in `previews/icons` work fine as first-pass UI icons.
  `design/specs/UI_Spec.md` (section 22) lists the 2D art still to make and `design/specs/Audio_Spec.md` every sound.

## Every model

### Mutant bodies (32)

![MutantBodies](previews/sheets/MutantBodies.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Body_Blob` | 4.04 × 3.89 × 3 | 7,576 | `Body_Blob__Neon_NeonYellow`, `Body_Blob__Neon_NeonGreen`, `BodySlot_spine` | Common, power 1 - toxic ooze leaning forward, jagged maw, glowing cracks, swallowed bones |
| `Body_Beetle` | 3.75 × 4.2 × 3.16 | 11,176 | `Body_Beetle__Neon_NeonGreen`, `BodySlot_horns`, `Body_Beetle__Neon_NeonWhite` | Common, power 1.5 - armoured rhino beetle, glossy split wing cases with a neon seam, big forked horn |
| `Body_Rat` | 2.83 × 4.04 × 2.87 | 10,632 | `Body_Rat__Neon_NeonRed`, `Body_Rat__Neon_NeonWhite`, `BodySlot_spine`, `BodySlot_tail` | Common, power 2 - hunched sewer rat, yellowed incisors, torn ear, red glowing eyes, whip tail |
| `Body_Slug` | 1.68 × 3.94 × 2.82 | 10,726 | `Body_Slug__Neon_NeonOrange` | Common, power 2.5 - spiny sea-slug, rows of neon-tipped cerata, stalk eyes, ridged rhinophores |
| `Body_Scorpion` | 3.77 × 4.65 × 3.38 | 13,980 | `BodySlot_spine`, `Body_Scorpion__Neon_NeonGreen`, `Body_Scorpion__Neon_NeonWhite`, `BodySlot_tail`, `BodySlot_tail__Neon_NeonGreen` | Uncommon, power 4 - sand scorpion, plated back, big pincers, arched tail with a neon stinger |
| `Body_Crab` | 4.43 × 3.64 × 3.54 | 10,614 | `Body_Crab__Neon_NeonOrange`, `Body_Crab__Neon_NeonYellow` | Uncommon, power 6 - armoured crab, one huge crusher claw, spiked shell edge, eyes on stalks |
| `Body_Axolotl` | 3.22 × 4.02 × 2.86 | 13,980 | `Body_Axolotl__Neon_NeonPink`, `Body_Axolotl__Neon_NeonYellow`, `BodySlot_spine`, `BodySlot_tail`, `BodySlot_tail__Neon_NeonPink` | Uncommon, power 8 - sleek axolotl, neon gill fronds, jagged crest, finned tail, toothy mouth |
| `Body_Spider` | 4.01 × 4.47 × 3.06 | 10,678 | `Body_Spider__Neon_NeonRed`, `Body_Spider__Neon_NeonWhite` | Uncommon, power 10 - long-legged widow, neon hourglass, glowing eye cluster, fangs, bristles |
| `Body_Frog` | 3.28 × 3.09 × 2.82 | 11,704 | `Body_Frog__Neon_NeonYellow`, `BodySlot_spine` | Rare, power 15 - crouched poison-dart frog with slit eyes, toxin glands, black spots and neon stripes |
| `Body_Mantis` | 2.44 × 3.4 × 4.09 | 10,476 | `Body_Mantis__Neon_NeonGreen`, `Body_Mantis__Neon_NeonWhite`, `BodySlot_hat`, `BodySlot_wings` | Rare, power 22 - tall mantis with serrated scythe arms, a triangle head and glowing compound eyes |
| `Body_Shark` | 2.43 × 3.77 × 3.53 | 9,386 | `Body_Shark__Neon_NeonCyan`, `Body_Shark__Neon_NeonWhite`, `BodySlot_spine`, `BodySlot_tail` | Rare, power 30 - land shark on two clawed legs, open jaw with rows of teeth, gills and a scar |
| `Body_Bat` | 4.58 × 1.85 × 3.57 | 8,932 | `Body_Bat__Neon_NeonRed`, `Body_Bat__Neon_NeonWhite`, `BodySlot_wings` | Rare, power 40 - crouched vampire bat with raised leathery wings, huge ears, fangs and red glowing eyes |
| `Body_Wolf` | 1.48 × 4.41 × 3.21 | 11,120 | `Body_Wolf__Neon_NeonCyan`, `Body_Wolf__Neon_NeonWhite`, `BodySlot_tail` | Epic, power 60 - dire wolf with a spiked mane, glowing eyes, shoulder plates and neon scars |
| `Body_Worm` | 3 × 3.95 × 4.09 | 9,170 | `Body_Worm__Neon_NeonOrange`, `BodySlot_eyes`, `BodySlot_eyes__Neon_NeonOrange`, `BodySlot_spine`, `BodySlot_ground`, `BodySlot_tail` | Epic, power 100 - armoured sandworm rearing out of the sand, round maw ringed with teeth, back spikes |
| `Body_Yeti` | 4.07 × 2.42 × 3.69 | 12,458 | `Body_Yeti__Neon_NeonCyan`, `Body_Yeti__Neon_NeonWhite`, `BodySlot_horns`, `BodySlot_spine` | Epic, power 130 - hulking horned yeti with ice-crystal shoulder armour, long clawed arms and glowing eyes |
| `Body_Kraken` | 3.8 × 3.76 × 4.06 | 12,832 | `Body_Kraken__Neon_NeonYellow`, `Body_Kraken__Neon_NeonPink`, `BodySlot_spine` | Legendary, power 180 - abyssal octopus with a bone beak, hooked tentacles and glowing pink suckers |
| `Body_Griffin` | 2.32 × 4.17 × 3.87 | 11,464 | `Body_Griffin__Neon_NeonOrange`, `BodySlot_wings`, `BodySlot_wings__Neon_NeonOrange`, `BodySlot_tail` | Legendary, power 280 - eagle-headed lion with a hooked gold beak, big folded wings and gold talons |
| `Body_Hydra` | 3.73 × 3.9 × 4.16 | 12,812 | `Body_Hydra__Neon_NeonGreen`, `BodySlot_horns`, `BodySlot_spine`, `BodySlot_tail` | Legendary, power 420 - three fanged serpent heads with frills and horns on a squat clawed body |
| `Body_Kitsune` | 3 × 4.27 × 4.16 | 13,796 | `Body_Kitsune__Neon_NeonCyan`, `Body_Kitsune__Neon_NeonWhite`, `BodySlot_forehead__Neon_NeonCyan`, `BodySlot_spine__Neon_NeonCyan`, `BodySlot_tail`, `BodySlot_tail__Neon_NeonCyan`, `BodySlot_orbit__Neon_NeonCyan` | Mythic, power 600 - sleek spirit fox, red war paint, three tails tipped with cyan spirit flames |
| `Body_Unicorn` | 1.24 × 4.09 × 4.21 | 11,654 | `Body_Unicorn__Neon_NeonCyan`, `Body_Unicorn__Neon_NeonWhite`, `BodySlot_forehead`, `BodySlot_forehead__Neon_NeonCyan`, `BodySlot_spine`, `BodySlot_tail` | Mythic, power 850 - armoured war unicorn in royal and gold barding with a crystal horn and blade mane |
| `Body_Dragon` | 4.22 × 4.51 × 4.52 | 13,088 | `Body_Dragon__Neon_NeonOrange`, `BodySlot_horns`, `BodySlot_spine`, `BodySlot_wings`, `BodySlot_tail` | Mythic, power 1,200 - royal-blue dragon with gold horns, a glowing furnace chest and huge wings |
| `Body_Reaper` | 3.8 × 3.76 × 4.38 | 8,890 | `Body_Reaper__Neon_NeonCyan`, `Body_Reaper__Neon_NeonWhite`, `BodySlot_ground` | Secret, power 1,800 - floating hooded wraith in a tattered cloak, glowing eyes in the dark hood, bony claws and a scythe |
| `Body_Golem` | 4.16 × 2.23 × 3.72 | 4,018 | `Body_Golem__Neon_NeonOrange`, `Body_Golem__Neon_NeonYellow`, `Body_Golem__Neon_NeonWhite`, `BodySlot_spine`, `BodySlot_spine__Neon_NeonOrange` | Secret, power 2,600 - hulking obsidian golem of faceted rock, lava cracks, a glowing chest core and obsidian shards |
| `Body_Demon` | 3.7 × 2.49 × 4.44 | 13,478 | `Body_Demon__Neon_NeonOrange`, `Body_Demon__Neon_NeonWhite`, `BodySlot_horns`, `BodySlot_wings`, `BodySlot_tail`, `BodySlot_tail__Neon_NeonOrange` | Secret, power 3,600 - horned demon on hooves with bat wings, a spade tail, black armour and burning eyes |
| `Body_Angel` | 4.51 × 2.18 × 4.36 | 12,028 | `Body_Angel__Neon_NeonGold`, `Body_Angel__Neon_NeonWhite`, `BodySlot_wings`, `BodySlot_halo__Neon_NeonGold` | Divine, power 5,500 - armoured seraph with a glowing visor, four blade-feathered wings, a sun halo, a radiant sword and an orb of light |
| `Body_Phoenix` | 3.81 × 3.44 × 4.51 | 12,278 | `Body_Phoenix__Neon_NeonYellow`, `Body_Phoenix__Neon_NeonWhite`, `BodySlot_hat__Neon_NeonOrange`, `BodySlot_hat__Neon_NeonYellow`, `BodySlot_wings`, `BodySlot_wings__Neon_NeonOrange`, `BodySlot_wings__Neon_NeonYellow`, `BodySlot_tail`, `BodySlot_tail__Neon_NeonOrange`, `BodySlot_tail__Neon_NeonYellow` | Divine, power 8,000 - fire bird with a flaming crest, swept burning wings and long blazing tail plumes |
| `Body_Moonmoth` | 4.39 × 2.81 × 4.29 | 14,682 | `Body_Moonmoth__Neon_NeonCyan`, `Body_Moonmoth__Neon_NeonWhite`, `Body_Moonmoth__Neon_NeonYellow`, `BodySlot_wings`, `BodySlot_wings__Neon_NeonYellow`, `BodySlot_wings__Neon_NeonWhite` | Celestial, power 14,000 - furry lunar moth with huge night wings, neon crescent moons, feathery antennae and glowing compound eyes |
| `Body_Starwhale` | 3.91 × 4.43 × 3.87 | 11,248 | `Body_Starwhale__Neon_NeonCyan`, `Body_Starwhale__Neon_NeonWhite`, `BodySlot_forehead`, `BodySlot_forehead__Neon_NeonCyan`, `BodySlot_tail`, `BodySlot_tail__Neon_NeonWhite`, `Body_Starwhale__Glass_Crystal_45`, `Body_Starwhale__Glass_Crystal_35` | Celestial, power 20,000 - floating whale with neon constellations, a crystal horn, stern toothy jaw and a stardust trail to the ground |
| `Body_Leviathan` | 3.34 × 3.49 × 4.56 | 11,374 | `Body_Leviathan__Neon_NeonPink`, `Body_Leviathan__Neon_NeonWhite`, `Body_Leviathan__Glass_NeonPink_45`, `Body_Leviathan__Glass_NeonPurple_42`, `BodySlot_tail__Glass_NeonPurple_50`, `BodySlot_tail__Neon_NeonPink` | Cosmic, power 35,000 - coiled cosmic sea-serpent rearing up, horned fanged head, nebula fins, neon pink markings and star specks |
| `Body_Sentinel` | 3.88 × 1.9 × 4.31 | 11,628 | `Body_Sentinel__Neon_NeonWhite`, `Body_Sentinel__Neon_NeonPurple`, `Body_Sentinel__Glass_NeonPurple_45`, `Body_Sentinel__Neon_NeonMagenta`, `Body_Sentinel__Neon_NeonCyan` | Cosmic, power 50,000 - floating armoured titan around a black-hole core, one cyan visor, big clawed gauntlets and hovering legs |
| `Body_Ouroboros` | 4.5 × 1.21 × 4.36 | 13,480 | `Body_Ouroboros__Neon_NeonGold`, `Body_Ouroboros__Neon_NeonRed`, `Body_Ouroboros__Neon_NeonWhite`, `Body_Ouroboros__Glass_AurumLight_40` | Eternal, power 90,000 - golden horned serpent biting its own tail, an upright living ring of scutes and glowing runes around a floating sun orb |
| `Body_Glitch` | 2.3 × 4.78 × 3.8 | 5,028 | `Body_Glitch__Neon_NeonCyan`, `Body_Glitch__Neon_NeonMagenta`, `Body_Glitch__Neon_NeonWhite`, `BodySlot_tail`, `BodySlot_tail__Neon_NeonCyan`, `BodySlot_tail__Neon_NeonMagenta` | Glitched (?@$73.gndkx!), power 250,000 - corrupted voxel beast of shifted slices, cyan/magenta RGB ghosts, a missing-texture patch and broken cubes coming off it |

### Mutant traits (25)

![MutantTraits](previews/sheets/MutantTraits.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Trait_Horns` | 2.41 × 2.4 × 1.92 | 1,616 | `BodySlot_spine` | common +15% - swept-back black ridged horns with bone tips (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_ExtraEyes` | 1.25 × 2.53 × 1.46 | 2,952 | `BodySlot_spine`, `Trait_ExtraEyes__Neon_NeonMagenta` | common +20% - three extra glowing eyes opened in the head (a vertical third eye) (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Tail` | 0.69 × 2.88 × 2.57 | 804 | `BodySlot_spine` | common +22% - armoured tail with bone spikes and a blade tip (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Slime` | 4.73 × 4.7 × 2.9 | 4,410 | `BodySlot_spine`, `Trait_Slime__Neon_NeonGreen` | common +25% - toxic acid pool, drips and glowing bubbles (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Glow` | 3.27 × 3.28 × 3.19 | 1,838 | `BodySlot_spine`, `Trait_Glow__Neon_NeonCyan` | uncommon +30% - angler lure with a glowing hooked bulb and glowing spots (Neon) (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Spikes` | 1.32 × 1.67 × 1.93 | 184 | `BodySlot_spine` | uncommon +35% - big bone spikes down the back (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Fungus` | 1.74 × 1.4 × 1.56 | 2,112 | `BodySlot_spine`, `Trait_Fungus__Neon_NeonCyan` | uncommon +40% - three dark toadstools with glowing spots and gills (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Wings` | 3.09 × 1.87 × 1.52 | 2,680 | `BodySlot_spine`, `Trait_Wings__Glass_GlassTint_35`, `Trait_Wings__Neon_NeonCyan` | rare +45% - two pairs of pointed insect wings (smoky Glass, dark veins) (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Crystal` | 2.11 × 1.38 × 1.64 | 228 | `BodySlot_spine`, `Trait_Crystal__Neon_NeonCyan` | rare +60% - dark crystal cluster with a glowing core (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Void` | 2.35 × 2.64 × 2.71 | 1,782 | `BodySlot_spine`, `Trait_Void__Neon_Magenta` | legendary +120% - floating void halo with shards (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Pumpkin` | 1.2 × 1.98 × 2.39 | 2,536 | `BodySlot_spine`, `Trait_Pumpkin__Neon_NeonOrange` | EVENT - jack-o'-lantern helmet with a glowing carved face (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Frostbite` | 3.86 × 3.94 × 2.75 | 2,766 | `BodySlot_spine` | EVENT - snowy icicle ring (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Cosmic` | 4.98 × 2.19 × 2.17 | 964 | `BodySlot_spine`, `Trait_Cosmic__Neon_Star` | EVENT - orbiting mini planet and stars (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_DevilTail` | 1.83 × 2.11 × 2.47 | 504 | `BodySlot_spine`, `Trait_DevilTail__Neon_NeonOrange` | common +18% - whip tail with a barbed, glowing arrowhead (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_DemonHorns` | 1.52 × 2.31 × 2.5 | 1,864 | `BodySlot_spine`, `Trait_DemonHorns__Neon_NeonOrange` | uncommon +32% - big ridged black horns with red-hot tips (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Mane` | 0.71 × 2.38 × 2.41 | 936 | `BodySlot_spine`, `Trait_Mane__Neon_NeonPurple` | uncommon +38% - swept-back blade mane with neon edges (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Tentacles` | 4.72 × 4.17 × 2.92 | 2,760 | `BodySlot_spine`, `Trait_Tentacles__Neon_NeonPink` | uncommon +34% - four hooked abyss tentacles with glowing suckers (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Halo` | 2.24 × 2.71 × 2.57 | 1,536 | `BodySlot_spine`, `Trait_Halo__Neon_NeonGold` | rare +50% - burning gold halo with sharp rays (Neon) (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Cloud` | 4.92 × 5.06 × 2.9 | 2,592 | `BodySlot_spine`, `Trait_Cloud__Neon_NeonCyan` | rare +48% - rides a dark storm cloud with neon lightning (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_DragonWings` | 4.42 × 1.89 × 2.19 | 1,664 | `BodySlot_spine` | rare +55% - dark membrane dragon wings with bone claws (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Flame` | 1.67 × 1.94 × 2.77 | 704 | `BodySlot_spine`, `Trait_Flame__Neon_NeonOrange`, `Trait_Flame__Neon_NeonYellow`, `Trait_Flame__Neon_NeonRed` | rare +50% - crown of sharp neon flames (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_FoxTails` | 2.32 × 2.93 × 2.45 | 1,314 | `BodySlot_spine`, `Trait_FoxTails__Neon_NeonCyan` | epic +75% - three spirit-fox tails with cold blue flame tips (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_UnicornHorn` | 0.68 × 3.05 × 2.36 | 604 | `BodySlot_spine`, `Trait_UnicornHorn__Glass_Crystal_55`, `Trait_UnicornHorn__Neon_NeonCyan` | epic +85% - twisted crystal horn with a glowing core (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_AngelWings` | 6.22 × 2.02 × 1.79 | 3,268 | `BodySlot_spine` | epic +90% - armoured seraph wings with gold-edged blade feathers (fitted to the Blob; use the Kit_* files to get it fitted to every body) |
| `Trait_Crown` | 1.19 × 2.25 × 2.19 | 206 | `BodySlot_spine`, `Trait_Crown__Neon_NeonRed` | legendary +110% - dark-gold crown of thorns with a burning gem (fitted to the Blob; use the Kit_* files to get it fitted to every body) |

### Mutant auras (7)

![MutantAuras](previews/sheets/MutantAuras.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Aura_Gold` | 4.76 × 4.76 × 3.2 | 1,920 | `BodySlot_spine`, `Aura_Gold__Neon_Gold`, `Aura_Gold__Neon_GoldLight` | v0.2 aura 2 (power x1.8) - gold sparkle ring (sized for the Blob) |
| `Aura_Diamond` | 4.81 × 4.74 × 3.28 | 2,308 | `BodySlot_spine`, `Aura_Diamond__Neon_Ice`, `Aura_Diamond__Neon_EyeWhite` | v0.2 aura 3 (power x3) - ice ring with floating diamonds (sized for the Blob) |
| `Aura_Rainbow` | 4.78 × 4.78 × 3.45 | 1,190 | `BodySlot_spine`, `Aura_Rainbow__Neon_Red`, `Aura_Rainbow__Neon_Orange`, `Aura_Rainbow__Neon_Yellow`, `Aura_Rainbow__Neon_Green`, `Aura_Rainbow__Neon_Blue`, `Aura_Rainbow__Neon_Purple` | v0.2 aura 4 (power x5) - rainbow ring with tumbling prism shards (sized for the Blob) |
| `Aura_Shadow` | 5.23 × 5 × 2.93 | 3,192 | `BodySlot_spine`, `Aura_Shadow__Neon_Purple`, `Aura_Shadow__Neon_Violet` | v0.2 aura 5 (power x8) - dark ring with purple flames (sized for the Blob) |
| `Aura_Cosmic` | 4.9 × 4.84 × 3.37 | 3,072 | `BodySlot_spine`, `Aura_Cosmic__Neon_Cyan`, `Aura_Cosmic__Neon_Star` | v0.2 aura 6 (power x13) - cosmic ring with stars and planets (sized for the Blob) |
| `Aura_Toxic` | 4.78 × 4.78 × 2.91 | 2,968 | `BodySlot_spine`, `Aura_Toxic__Neon_ToxicGreen`, `Aura_Toxic__Glass_ToxicGreen_40`, `Aura_Toxic__Neon_NeonGreen` | Spare aura from the first GDD (not in v0.2) - toxic bubble ring (sized for the Blob) |
| `Aura_Void` | 5.08 × 5.08 × 3.16 | 2,960 | `BodySlot_spine`, `Aura_Void__Neon_Magenta`, `Aura_Void__Neon_Purple` | Spare aura from the first GDD (not in v0.2) - void ring with floating shards (sized for the Blob) |

### Mutant kits (body + every trait + every aura, pre-fitted) (32)

![MutantKits](previews/sheets/MutantKits.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Kit_Blob` | 6.22 × 5.7 × 4.27 | 68,882 | 80 parts: Body, Trait_*, Aura_* | Blob with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Beetle` | 5.28 × 5.4 × 3.47 | 72,482 | 80 parts: Body, Trait_*, Aura_* | Beetle with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Rat` | 5.28 × 4.05 × 3.61 | 71,938 | 81 parts: Body, Trait_*, Aura_* | Rat with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Slug` | 4.97 × 5.53 × 3.47 | 72,032 | 78 parts: Body, Trait_*, Aura_* | Slug with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Scorpion` | 5.6 × 5.53 × 3.47 | 75,286 | 82 parts: Body, Trait_*, Aura_* | Scorpion with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Crab` | 6.22 × 4.69 × 3.75 | 71,920 | 79 parts: Body, Trait_*, Aura_* | Crab with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Axolotl` | 5.6 × 5.82 × 3.47 | 75,286 | 82 parts: Body, Trait_*, Aura_* | Axolotl with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Spider` | 5.62 × 6.27 × 4.68 | 71,984 | 79 parts: Body, Trait_*, Aura_* | Spider with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Frog` | 5.28 × 4.57 × 3.53 | 73,010 | 79 parts: Body, Trait_*, Aura_* | Frog with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Mantis` | 4.66 × 5.19 × 4.12 | 71,782 | 81 parts: Body, Trait_*, Aura_* | Mantis with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Shark` | 5.6 × 4 × 4.17 | 70,692 | 81 parts: Body, Trait_*, Aura_* | Shark with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Bat` | 5.28 × 3.57 × 3.6 | 70,238 | 80 parts: Body, Trait_*, Aura_* | Bat with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Wolf` | 5.28 × 5.53 × 3.79 | 72,426 | 80 parts: Body, Trait_*, Aura_* | Wolf with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Worm` | 6.22 × 4.76 × 4.64 | 70,292 | 82 parts: Body, Trait_*, Aura_* | Worm with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Yeti` | 6.53 × 4.49 × 4.44 | 73,764 | 81 parts: Body, Trait_*, Aura_* | Yeti with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Kraken` | 6.22 × 5.68 × 4.48 | 74,138 | 80 parts: Body, Trait_*, Aura_* | Kraken with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Griffin` | 5.6 × 5.68 × 3.96 | 72,770 | 81 parts: Body, Trait_*, Aura_* | Griffin with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Hydra` | 5.91 × 5.68 × 4.17 | 74,118 | 81 parts: Body, Trait_*, Aura_* | Hydra with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Kitsune` | 5.28 × 5.53 × 4.16 | 75,102 | 84 parts: Body, Trait_*, Aura_* | Kitsune with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Unicorn` | 5.91 × 5.68 × 4.24 | 72,960 | 83 parts: Body, Trait_*, Aura_* | Unicorn with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Dragon` | 6.22 × 5.96 × 4.52 | 74,394 | 82 parts: Body, Trait_*, Aura_* | Dragon with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Reaper` | 5.91 × 4.03 × 4.69 | 70,196 | 80 parts: Body, Trait_*, Aura_* | Reaper with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Golem` | 6.84 × 4.26 × 4.48 | 65,324 | 82 parts: Body, Trait_*, Aura_* | Golem with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Demon` | 5.91 × 3.45 × 4.47 | 74,784 | 83 parts: Body, Trait_*, Aura_* | Demon with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Angel` | 5.91 × 3.52 × 4.65 | 73,150 | 80 parts: Body, Trait_*, Aura_* | Angel with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Phoenix` | 6.22 × 4.02 × 4.51 | 73,584 | 87 parts: Body, Trait_*, Aura_* | Phoenix with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Moonmoth` | 5.6 × 4.77 × 4.32 | 75,988 | 83 parts: Body, Trait_*, Aura_* | Moonmoth with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Starwhale` | 6.22 × 6.01 × 4.59 | 72,554 | 85 parts: Body, Trait_*, Aura_* | Starwhale with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Leviathan` | 6.22 × 5.27 × 4.58 | 72,680 | 83 parts: Body, Trait_*, Aura_* | Leviathan with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Sentinel` | 6.53 × 3.62 × 4.52 | 72,750 | 81 parts: Body, Trait_*, Aura_* | Sentinel with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Ouroboros` | 6.22 × 3.56 × 5.87 | 74,786 | 81 parts: Body, Trait_*, Aura_* | Ouroboros with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |
| `Kit_Glitch` | 6.22 × 5.23 × 4.79 | 66,150 | 82 parts: Body, Trait_*, Aura_* | Glitch with every trait, aura and element badge pre-fitted as separate named parts (delete what the DNA lacks). Element_<E> = small badge floating by the head (keep only the mutant's element). Feral = grumpy brows, shown only on wild enemies and bosses. |

### Lab machines & lab decor (13)

![Lab](previews/sheets/Lab.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Lab_Tank` | 6.5 × 7.2 × 8.68 | 5,030 | `Lab_Tank__Glass_GlassTint_30`, `Lab_Tank__Neon_Biomass` | Glass mutant tank - holds one mutant that produces Biomass. Mutant floor is at z=1.07 (top of the inner disc). Glass is a separate Glass part; the neon pipe/gauge/top light can pulse when Biomass is produced. |
| `Lab_TankSlot_Locked` | 6.46 × 6.46 × 4.27 | 4,396 | `Lab_TankSlot_Locked_Lock` | Empty / locked tank slot (same footprint as Lab_Tank). Swap for a Lab_Tank when bought. The padlock is its own part (Lab_TankSlot_Locked_Lock) so it can bob/spin; add a ProximityPrompt for 'Buy tank slot'. |
| `Lab_Splicer` | 12.15 × 6.66 × 8.9 | 12,204 | `Lab_Splicer__Neon_ScreenGlow`, `Lab_Splicer__Glass_GlassTint_28`, `Lab_Splicer_Helix`, `Lab_Splicer_Screen`, `Lab_Splicer_Button` | The Splicer, about 12.2 wide x 6.7 deep x 8.9 tall (built at the lab's LAB_SCALE 0.75 so it fits a Plot_Lab Splicer pad). Parent mutants stand in the two pods (floors: left (-3.9,0,1.43) pink, right (3.9,0,1.43) blue); the child appears in the centre chamber (floor (0,0.45,1.58)). Lab_Splicer_Screen = flat timer screen high on the front (SurfaceGui on its front side). Lab_Splicer_Button = the big red button on the console (ClickDetector / ProximityPrompt). Lab_Splicer_Helix = DNA helix + star on top (spin it while a splice is running). |
| `Lab_Dissolver` | 7.35 × 5.16 × 6.08 | 7,454 | `Lab_Dissolver__Glass_GlassTint_35`, `Lab_Dissolver_Liquid__Neon_Biomass`, `Lab_Dissolver__Neon_Biomass`, `Lab_Dissolver__Neon_Hazard` | Dissolver: drop a spare mutant into the funnel, DNA Shards come out of the chute into the tray on the right. Lab_Dissolver_Liquid is the bubbling goo behind the window. |
| `Lab_ShardCrafter` | 7.2 × 3.35 × 7.4 | 6,292 | `Lab_ShardCrafter__Neon_Orange`, `Lab_ShardCrafter__Glass_GlassTint_35`, `Lab_ShardCrafter__Neon_Magenta`, `Lab_ShardCrafter_Button` | Shard Crafter workbench: shards go in the tray (left), the alembic bubbles, a Catalyst / Rainbow Serum pops out on the output pedestal (right, top at z~4.35). Lab_ShardCrafter_Button = craft button. |
| `Lab_DexTerminal` | 5.97 × 2.89 × 8.22 | 4,816 | `Lab_DexTerminal_Screen` | Dex (collection) computer kiosk. Lab_DexTerminal_Screen is the big flat screen (SurfaceGui on its front side, ~4.4 x 3 studs). The keyboard shelf is decorative. |
| `Lab_Pedestal` | 6.2 × 6.2 × 3.15 | 4,112 | `Lab_Pedestal_Nameplate` | Show-off pedestal for the player's best mutant (top surface ~5 studs wide at z=3.12). Lab_Pedestal_Nameplate = flat plate on the front (SurfaceGui on its front side for the owner / mutant name). |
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
| `Shop_Stall` | 14.54 × 5.44 × 11.25 | 10,040 | `Shop_Stall_Tag1`, `Shop_Stall_Tag2`, `Shop_Stall_Tag3`, `Shop_Stall_Tag4`, `Shop_Stall_Tag5`, `Shop_Stall_Tag6`, `Shop_Stall_Sign`, `Shop_Stall_Screen` | Specimen Shop stall (~14.5 x 5.4 x 10.3). 6 display spots on the counter (spot-top positions in manifest meta 'slots', left to right). Shop_Stall_Screen = restock-timer strip under SHOP on the roof sign (SurfaceGui on its front side). Shop_Stall_Tag1..6 = price tags in front of each spot (SurfaceGui on its front side). Shop_Stall_Sign = the SHOP sign board. Decorative restock clock on the back wall. |
| `Shop_SpecimenJar` | 2.12 × 2.12 × 3.13 | 3,626 | `Shop_SpecimenJar__Glass_GlassTint_30`, `Shop_SpecimenJar_Specimen` | Display jar for a shop slot (~2x3 studs). The cute blob inside is a separate placeholder part (Shop_SpecimenJar_Specimen) - delete it and put the real specimen (scaled ~0.35) inside. Glass part = Glass material. |

### Items, currencies & developer products (20)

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
| `Item_Essence_Water` | 2.3 × 2.19 × 2.4 | 2,036 | `Item_Essence_Water__Glass_GlassTint_15`, `Item_Essence_Water__Neon_Sky` | Water Essence (~2.4 tall): round glass flask of water-coloured liquid with glowing bubbles (Neon) and a droplet badge. Dropped by Water enemies; put into a splice it forces the Water element. Use as the world drop and the inventory icon. |
| `Item_Essence_Fire` | 2.3 × 2.23 × 2.4 | 1,968 | `Item_Essence_Fire__Glass_GlassTint_15`, `Item_Essence_Fire__Neon_Yellow` | Fire Essence (~2.4 tall): round glass flask of fire-coloured liquid with glowing bubbles (Neon) and a flame badge. Dropped by Fire enemies; put into a splice it forces the Fire element. Use as the world drop and the inventory icon. |
| `Item_Essence_Acid` | 2.3 × 2.2 × 2.4 | 2,516 | `Item_Essence_Acid__Glass_GlassTint_15`, `Item_Essence_Acid__Neon_Bubble` | Acid Essence (~2.4 tall): round glass flask of acid-coloured liquid with glowing bubbles (Neon) and a acid splat badge. Dropped by Acid enemies; put into a splice it forces the Acid element. Use as the world drop and the inventory icon. |
| `Item_Essence_Lightning` | 2.3 × 2.19 × 2.4 | 1,692 | `Item_Essence_Lightning__Glass_GlassTint_15`, `Item_Essence_Lightning__Neon_Star` | Lightning Essence (~2.4 tall): round glass flask of lightning-coloured liquid with glowing bubbles (Neon) and a lightning bolt badge. Dropped by Lightning enemies; put into a splice it forces the Lightning element. Use as the world drop and the inventory icon. |
| `Item_EssencePack` | 3.24 × 2.44 × 2.02 | 7,380 | `Item_EssencePack__Glass_GlassTint_15`, `Item_EssencePack__Neon_Sky`, `Item_EssencePack__Neon_Yellow`, `Item_EssencePack__Neon_Star` | Essence Pack (dev product: 3 random essences): open wooden crate with three essence flasks and an 'x3' badge, ~3 tall. Store icon. |
| `Item_Coin` | 2.17 × 0.85 × 2.12 | 4,128 | – | Coin, the v0.2 currency (~2 studs across): chunky gold coin with a DNA-helix emblem on both faces. Use for the HUD coin icon, coin pickups / burst effects from breakables (spin it) and price tags. |
| `Item_CoinBag` | 3.23 × 3.15 × 2.85 | 6,032 | – | Sack of coins (~2.8 tall): tied cloth bag with a coin badge and coins spilling out. Use for coin rewards, the 2x Coins boost product and quest coin rewards. |
| `Item_SpinTicket` | 2.95 × 0.73 × 1.72 | 1,708 | – | Spin ticket (dev product '1 Spin', also the free daily spin / spin credit icon): pink ticket with a rarity-colour wheel and 'SPIN', ~2.7 wide. |
| `Item_SpinTicket10` | 3.54 × 1.83 × 1.57 | 5,342 | – | Ten spins bundle (dev product '10 Spins'): fanned stack of spin tickets with a big 'x10', ~3.4 wide. |
| `Item_StatReset` | 2.27 × 2.44 × 2.5 | 1,862 | `Item_StatReset__Glass_GlassTint_28` | Stat Reset potion (dev product: re-spend every stat point): swirly violet potion with a circular 'rewind' arrow badge, ~2.6 tall. |
| `Item_XPBoost` | 2.63 × 2.21 × 2.93 | 3,026 | `Item_XPBoost__Glass_GlassTint_18`, `Item_XPBoost__Neon_Blue` | 2x XP boost potion (dev product '2x XP (30m)', also the code reward WILDS): same bottle as Item_Boost2x so they read as a pair, blue glowing liquid, '2X' label band and a gold XP star. ~3.4 tall. |

### Game-pass icon props (12)

![PassIcons](previews/sheets/PassIcons.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Icon_ExtraSplicer` | 4.06 × 2.17 × 3.01 | 3,564 | `Icon_ExtraSplicer__Glass_GlassTint_30`, `Icon_ExtraSplicer__Neon_Biomass` | Game-pass icon prop: Extra Splicer (twin splice pods + x2 badge). |
| `Icon_AutoCollect` | 2.38 × 1.04 × 3.46 | 2,780 | – | Game-pass icon prop: Auto-Collect (magnet pulling Biomass globs). |
| `Icon_OfflineStorage` | 4.06 × 2.25 × 4.21 | 3,314 | `Icon_OfflineStorage__Glass_GlassTint_30` | Game-pass icon prop: 24h Offline Storage (big biomass jar + sleepy moon + Zz, '24H' label). |
| `Icon_2xBiomass` | 3.49 × 2.54 × 2.4 | 2,720 | – | Game-pass icon prop: 2x Biomass (biomass glob + big 2X). |
| `Icon_ExtraTanks` | 3.77 × 2.91 × 3.54 | 4,146 | `Icon_ExtraTanks__Glass_GlassTint_30`, `Icon_ExtraTanks__Neon_Biomass` | Game-pass icon prop: +12 Tank Slots (mini tank with creature + '+12'). |
| `Icon_VIP` | 2.87 × 3.26 × 2.5 | 4,576 | – | Game-pass icon prop: VIP Lab (gold crown on a velvet pillow + VIP plate). |
| `Icon_TripleSplicer` | 5.85 × 2.17 × 3.2 | 4,908 | `Icon_TripleSplicer__Glass_GlassTint_30`, `Icon_TripleSplicer__Neon_Biomass` | Game-pass icon prop: Triple Splicer (Config.Passes ExtraSplicer, 199 R$: run 3 splices at once) - three splice pods + x3 badge. |
| `Icon_AutoTarget` | 3.54 × 2.4 × 3.97 | 2,636 | – | Game-pass icon prop: Auto Target (Config.Passes AutoTarget, 349 R$: pets pick their own targets) - red crosshair with a paw print. |
| `Icon_ExtraEquip` | 3.84 × 2.97 × 2.61 | 3,600 | – | Game-pass icon prop: +1 Equip Slot (Config.Passes ExtraEquip, 249 R$) - happy mutant with a collar and tag + '+1'. |
| `Icon_ExtraZoneSlots` | 4.47 × 2.84 × 2.22 | 4,412 | – | Game-pass icon prop: +4 Zone Slots (Config.Passes ExtraTanks, 199 R$: four more earning slots in the lab's Mutant Zone; replaces the old +12 tanks icon) - grass patch, white fence, happy mutant + '+4'. |
| `Icon_2xCoins` | 3.79 × 2.39 × 2.53 | 2,860 | – | Game-pass icon prop: 2x Coins (Config.Passes DoubleCoins, 399 R$) - two chunky gold coins + '2X'. |
| `Icon_2xXP` | 4.01 × 1.62 × 2.93 | 1,828 | – | Game-pass icon prop: 2x XP (Config.Passes DoubleXP, 299 R$) - chunky blue XP star + '2X'. |

### Player lab plot pieces (6)

![Plot](previews/sheets/Plot.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Plot_FloorTile` | 8 × 8 × 0.6 | 600 | – | 8x8 stud lab floor tile, top surface at 0.6 studs. Tile on an 8-stud grid to build each player's lab floor. Anchored, CanCollide on. |
| `Plot_Fence` | 8.9 × 0.9 × 3.68 | 3,216 | – | 8-stud lab fence segment (along X), ~3.4 tall. Posts sit exactly on both ends, so tiled segments share posts; cap a run with Plot_FenceCorner. |
| `Plot_FenceCorner` | 1.1 × 1.1 × 4.13 | 656 | `Plot_FenceCorner__Neon_Biomass` | Corner / end post for Plot_Fence with a glowing Biomass lamp on top. |
| `Plot_Gate` | 13 × 2.66 × 11.7 | 8,744 | `Plot_Gate__Neon_Biomass`, `Plot_Gate_Sign` | Lab entrance arch (12.7 wide, opening 8.8 x 7.6). Plot_Gate_Sign is a flat board part: put a SurfaceGui on its front side for the owner's name. |
| `Plot_NameSign` | 5.6 × 1 × 6.62 | 1,528 | `Plot_NameSign__Neon_Biomass`, `Plot_NameSign_Sign` | Standalone sign post. Plot_NameSign_Sign is a flat board part: SurfaceGui on its front side (player name, lab rank...). |
| `Plot_Lab` | 39.52 × 54.71 × 11.32 | 50,300 | `Plot_Lab_Floor`, `Plot_Lab_MutantZone`, `Plot_Lab_MutantSpawn`, `Plot_Lab_MutantSpawn__Neon_Biomass`, `Plot_Lab_Slime`, `Plot_Lab_Pillars`, `Plot_Lab_Pillars__Neon_Biomass`, `Plot_Lab_Entrance`, `Plot_Lab_Entrance__Neon_Biomass`, `Plot_Lab_Sign`, `Plot_Lab_SplicerPad1`, `Plot_Lab_SplicerPad1__Neon_DNA`, `Plot_Lab_SplicerPad2`, `Plot_Lab_SplicerPad2__Neon_DNA`, `Plot_Lab_Divider`, `Plot_Lab_Divider__Glass_GlassTint_35`, `Plot_Lab_ZoneSign`, `Plot_Lab_Divider__Neon_Biomass`, `Plot_Lab_GateLeft`, `Plot_Lab_GateRight`, `Plot_Lab_Decor` | The player's lab (6 per server: 3 on each long side of the Splice Lab street), about 39.5 wide x 54.7 deep x 11.3 tall (studs; built at LAB_SCALE 0.75 of the design): entrance porch at the front (-Y), a splicer room with two round Splicer pads (Plot_Lab_SplicerPad1 at (-10.2,-15.38), Plot_Lab_SplicerPad2 at (10.2,-15.38), r 6.45, top z 0.9: put a Lab_Splicer on each, turned to face the middle aisle; pad 2 is the Triple Splicer pass), a glass divider at y=-7.5 with a MUTANT ZONE gate (Plot_Lab_GateLeft / _GateRight swing on the gate pillars), and the open MUTANT ZONE lawn (Plot_Lab_MutantZone, x -18..18, y -7.5..22.5, top z 0.45) where the mutants in the player's zone slots walk around on their own (roblox/MutantWander.lua). New mutants appear on Plot_Lab_MutantSpawn (0,-3.75). Plot_Lab_Sign = owner name board (SurfaceGui on its front side); Plot_Lab_ZoneSign = MUTANT ZONE lettering. |

### Lobby / plaza / social (10)

![Plaza](previews/sheets/Plaza.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Plaza_SpawnPad` | 16 × 16 × 1.79 | 5,316 | `Plaza_SpawnPad__Neon_Cyan` | Round spawn platform (16 wide, 1 tall) with a DNA logo inlay and a glowing ring. Put the SpawnLocation (invisible) on top. |
| `Plaza_TradeBooth` | 8.9 × 5.9 × 10.35 | 7,060 | – | Trading table for two players (stand at the front and back). Each player's offer is shown on a pedestal on the table (left = player A, right = player B). |
| `Plaza_Leaderboard` | 12.4 × 2.5 × 13.61 | 2,052 | `Plaza_Leaderboard_Screen` | Big leaderboard (12.4 wide). Plaza_Leaderboard_Screen is a flat dark board part: SurfaceGui on its front side for the top-10 list. |
| `Plaza_Podium` | 17.6 × 6.4 × 4.68 | 4,236 | – | Showcase Arena top-3 podium: 1st centre (top at 4.3), 2nd left, 3rd right. Each step is 5.6 wide for a mutant on display. |
| `Plaza_ShowcasePedestal` | 5 × 5 × 3.61 | 1,736 | `Plaza_ShowcasePedestal__Neon_Violet`, `Plaza_ShowcasePedestal_Nameplate` | Showcase Arena pedestal for places 4-10 (top at 3.45). Plaza_ShowcasePedestal_Nameplate is a flat part: SurfaceGui on its front side. |
| `Plaza_ShowcaseArch` | 17.4 × 2.5 × 16.5 | 7,304 | `Plaza_ShowcaseArch__Neon_Yellow` | Showcase Arena entrance arch (16.6 wide, 14 tall, walk-through opening 13 wide x 8.4 tall under the banner). Yellow marquee bulbs are Neon. |
| `Plaza_VIPDoor` | 12.2 × 7.63 × 14.9 | 7,094 | `Plaza_VIPDoor_Doors` | VIP Lab entrance with crown sign and red carpet. Plaza_VIPDoor_Doors is its own part so a script can open it (CanCollide off / tween) for VIP pass owners. |
| `Plaza_VelvetRope` | 6.8 × 1.6 × 3.73 | 1,908 | – | Two gold stanchions with a sagging velvet rope (posts 5.2 apart). Chain several for queues around the VIP door or showcase. |
| `Plaza_CodesTerminal` | 3.9 × 2.8 × 7.65 | 4,176 | `Plaza_CodesTerminal_Screen` | Friendly 'CODES' redeem kiosk with a gift on top. Plaza_CodesTerminal_Screen is a flat part: SurfaceGui (or ProximityPrompt + GUI) on its front side. |
| `Plaza_Fountain` | 15.4 × 15.4 × 8.7 | 10,844 | `Plaza_Fountain__Glass_SlimeGreen_45`, `Plaza_Fountain__Neon_Biomass`, `Plaza_Fountain__Neon_Bubble` | Lobby centrepiece: slime fountain (15 wide) with the mascot blob statue. Slime water is Glass; the streams and bubbles are Neon. |

### v0.2 Lab island plaza (spin wheel, dealer, travel pads, quest board, signs) (7)

![LabIsland](previews/sheets/LabIsland.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Lab_SpinWheel` | 10.1 × 6.13 × 13.38 | 12,984 | `Lab_SpinWheel__Neon_Star`, `Lab_SpinWheel__Neon_HotPink`, `Lab_SpinWheel_Wheel`, `Lab_SpinWheel_Wheel__Neon_Star`, `Lab_SpinWheel_Pointer`, `Lab_SpinWheel_Sign`, `Lab_SpinWheel_Button`, `Lab_SpinWheel__Neon_Cyan` | The Mutant Wheel (spin / gacha machine) for the Splice Lab plaza, ~10.1 wide x 6.1 deep x 13.4 tall; replaces World.buildLab's 'Spin' machine (Config.Islands.Lab, c + (-17, 0, 6), facing the plaza centre). Six equal segments in the rarity colours (Common grey, Uncommon green, Rare blue, Epic purple, Legendary gold, Mythic pink) - decorative, the real odds are on the Sign. Lab_SpinWheel_Wheel (+ its __Neon_Star bulb ring) = the wheel: hub at (0, -0.5, 6.5), symmetric about the hub so the MeshPart pivot IS the axle; weld the neon part to it and rotate about the part's LookVector axis (Blender Y). Lab_SpinWheel_Pointer = the flapper at the top (wobble it as segments pass). Lab_SpinWheel_Sign = flat screen on the console front (SurfaceGui on its front side: odds with luck applied, price, free-spin timer). Lab_SpinWheel_Button = big red button on the console (ProximityPrompt 'Spin'). |
| `Shop_DealerStall` | 19.23 × 7.19 × 11.3 | 18,124 | `Shop_DealerStall__Neon_Star`, `Shop_DealerStall_Slot1`, `Shop_DealerStall_Tag1`, `Shop_DealerStall_Slot2`, `Shop_DealerStall_Tag2`, `Shop_DealerStall_Slot3`, `Shop_DealerStall_Tag3`, `Shop_DealerStall_Slot4`, `Shop_DealerStall_Tag4`, `Shop_DealerStall__Glass_Crystal_45`, `Shop_DealerStall__Neon_Violet`, `Shop_DealerStall__Neon_HotPink`, `Shop_DealerStall_Sign`, `Shop_DealerStall_Timer` | The Mutant Dealer booth (Config.Dealer: 4 slots, same stock on every server, new stock every hour), ~19.2 wide x 7.2 deep x 11.3 tall. Goes next to the Specimen Shop in the Splice Lab plaza. Shop_DealerStall_Slot1..Slot4 = the velvet pedestal tops, left to right, top surface at z = 2.14, centres x = -5.7, -1.9, 1.9, 5.7, y = -0.4 (stand the stock mutants there, scale ~0.75; positions also in manifest meta 'slots'). Shop_DealerStall_Tag1..Tag4 = price tags on the pedestal fronts (SurfaceGui on the front side). Shop_DealerStall_Timer = screen strip under the sign (SurfaceGui on its front side: 'New stock in 23:10'). Shop_DealerStall_Sign = the DEALER sign board with the top-hat emblem. |
| `World_TravelPad` | 9.34 × 10.27 × 7.85 | 4,756 | `World_TravelPad__Neon_Star`, `World_TravelPad_Pad`, `World_TravelPad_Pad__Neon_SlimeMint`, `World_TravelPad_Pad__Neon_Star`, `World_TravelPad_Rings__Neon_SlimeMint`, `World_TravelPad_Rings__Neon_Cyan`, `World_TravelPad_Sign`, `World_TravelPad__Neon_SlimeMint` | Travel pad (disc radius 4.5, like World.travelPad) with a glowing ring, swirl chevrons, two hovering rings and a sign post behind it. ~9.3 wide x 10.3 deep x 7.9 tall; one per destination on every island (Lab: to Sim / Wilds; Sim: to Lab / Wilds; Wilds: to Lab / Sim). World_TravelPad_Pad (+ __Neon ring) = the pad top at z = 0.8 (put the ProximityPrompt 'Travel' here; tint the neon part per destination). World_TravelPad_Sign = destination board on the post (SurfaceGui on its front side: '-> Feral Wilds (Lv. 5+)'). World_TravelPad_Rings = two hovering neon rings (bob / spin them). |
| `World_QuestBoard` | 9.71 × 3.25 × 9.33 | 9,862 | `World_QuestBoard_Board`, `World_QuestBoard__Neon_Star` | Quest board (Blox Fruits style) for the Mutant Simulator and the Feral Wilds (World.questBoard), ~9.7 wide x 3.3 deep x 9.3 tall: wooden notice board on two posts under a little roof, pinned notes, QUESTS header and a lantern. World_QuestBoard_Board = the clean cream poster in the middle, 4.6 x 3.4 (SurfaceGui on its front side, and the ProximityPrompt 'Quests'); the notes around it are decoration. |
| `World_IslandSign` | 15.79 × 3.11 × 11.9 | 5,456 | `World_IslandSign__Neon_SlimeMint`, `World_IslandSign_Sign` | Big welcome sign for an island arrival point (one per island: 'SPLICE LAB', 'MUTANT SIMULATOR', 'FERAL WILDS'), ~15.8 wide x 3.1 deep x 11.9 tall: two lab pillars with glowing tops, a framed board, a DNA ornament and flower beds. World_IslandSign_Sign = the flat cream board, 11 x 3, centre z = 6.6 (SurfaceGui on its front side for the island name and its level range). |
| `Shop_StoreStall` | 15.8 × 7.19 × 13.6 | 12,614 | `Shop_StoreStall_Counter`, `Shop_StoreStall_Tag1`, `Shop_StoreStall_Tag2`, `Shop_StoreStall_Tag3`, `Shop_StoreStall_Screen`, `Shop_StoreStall__Neon_Cyan`, `Shop_StoreStall__Neon_Star`, `Shop_StoreStall_Sign` | The Robux Store booth for the Lucky Plaza (east end of the Splice Lab island), ~15.8 wide x 7.2 deep x 13.6 tall: blue-and-white awning, a big faceted gem on the STORE sign, and three counter displays: a gift box (game passes), a potion (boosts) and a mini wheel (spins). Opens the Store panel. Shop_StoreStall_Sign = the STORE sign board. Shop_StoreStall_Screen = the screen on the back wall (SurfaceGui on its front side: today's featured deal). Shop_StoreStall_Tag1..Tag3 = labels in front of the three displays, left to right (SurfaceGui on its front side: 'Passes', 'Boosts', 'Spins'). Shop_StoreStall_Counter = the counter top (put the ProximityPrompt 'Store' here). |
| `Plaza_MarketArch` | 36.8 × 4.71 × 20.7 | 9,864 | `Plaza_MarketArch__Glass_GlassTint_45`, `Plaza_MarketArch__Neon_SlimeMint`, `Plaza_MarketArch_Sign`, `Plaza_MarketArch_SignBack` | Entrance arch over the street at each short end of the Splice Lab island, ~36.8 wide x 4.7 deep x 20.7 tall, opening 29 studs wide and 9.8 clear under the flags: two lab pillars topped with glowing goo orbs, rarity-coloured bunting, a DNA ornament on top. One model, two texts: 'MUTANT MARKET' (west end) and 'LUCKY PLAZA' (east end). Plaza_MarketArch_Sign = the cream board on the front, 22.6 x 3.4, centre z = 15.4 (SurfaceGui on its front side); Plaza_MarketArch_SignBack = the same board on the back (SurfaceGui on its back side), so the name reads from both directions. |

### v0.2 Mutant Simulator island (zone gates, fences, unlock kiosks) (3)

![SimIsland](previews/sheets/SimIsland.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Sim_ZoneGate` | 25.2 × 3.2 × 18.4 | 3,928 | `Sim_ZoneGate__Neon_Crystal`, `Sim_ZoneGate_Sign`, `Sim_ZoneGate__Neon_Cyan`, `Sim_ZoneGate_Barrier__Glass_Cyan_35`, `Sim_ZoneGate_Lock` | Mutant Simulator zone entrance arch (~25 wide, 18 tall, opening 19 x 13). Put one at each paid zone border (Goo Marsh at z=-300, Treasure Vault at z=-385) in place of the code's plain wall; line the rest of the border with Sim_ZoneFence. Parts: Sim_ZoneGate_Barrier = the panel filling the opening (Glass in the FBX; set Material ForceField, CanCollide on until the zone is bought, then hide it). Sim_ZoneGate_Sign = flat board, SurfaceGui on Front ("Goo Marsh - 2,500"). Sim_ZoneGate_Lock = big padlock in front of the barrier: hide it on unlock (or tween it away). The crystals on the pillars are Neon. |
| `Sim_ZoneFence` | 17.5 × 1.5 × 4.7 | 3,772 | `Sim_ZoneFence__Neon_Crystal` | 16-stud Mutant Simulator border fence along X (~4.3 tall). Posts sit exactly on both ends, so segments tile end to end; use it to line zone borders and the island edge, with Sim_ZoneGate at the openings. Small crystals on the posts (Neon tips). |
| `Sim_UnlockKiosk` | 4.2 × 2.85 × 6.65 | 3,984 | `Sim_UnlockKiosk_Screen`, `Sim_UnlockKiosk_Button` | Zone unlock pay terminal (~4.2 wide, 5.6 tall, 2.4 deep), placed just outside each zone gate (the code puts its kiosk at the gate's z + 4). Sim_UnlockKiosk_Screen = flat screen, SurfaceGui on Front (zone name and price). Sim_UnlockKiosk_Button = big green button: put the ProximityPrompt ("Unlock") on it. A gold coin sits half-way into the coin slot; the coin on top is decoration (spin it). |

### v0.2 breakables (crystals, goo, coins, vault chest) (6)

![Breakables](previews/sheets/Breakables.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Breakable_Crystal` | 2.42 × 1.58 × 2.52 | 198 | `Breakable_Crystal_Main` | Crystal Field breakable (Config.Breakables.Crystal: hp 8, size 2.6). Three chunky ice-blue crystals on a little rock, ~2.7 tall, 2.4 wide. Breakable_Crystal_Main = the crystals (flash / shake on hit; Material Glass like the code); the rock base is Breakable_Crystal. Pivot: base centre. |
| `Breakable_BigCrystal` | 4.41 × 3.76 × 5.03 | 666 | `Breakable_BigCrystal__Neon_Cyan`, `Breakable_BigCrystal_Main` | Crystal Field big breakable (Config.Breakables.BigCrystal: hp 70, size 4.5). Geode: a split rock bowl with five blue crystals, ~4.6 tall, 4.2 wide. Breakable_BigCrystal_Main = the crystals (flash on hit, Material Glass); the rock is Breakable_BigCrystal; a glowing core sits in the middle (Neon). |
| `Breakable_GooPod` | 3.56 × 3 × 3.22 | 1,788 | `Breakable_GooPod__Neon_Biomass`, `Breakable_GooPod_Main__Glass_SlimeGreen_55` | Goo Marsh breakable (Config.Breakables.GooPod: hp 220, size 3). A wobbly see-through green goo bulb with bubbles inside and a curly tip, on a goo puddle, ~3.1 tall, 3.2 wide. Breakable_GooPod_Main is the bulb (Glass part, ~45% see-through); the glowing core inside is Neon; puddle = Breakable_GooPod. |
| `Breakable_GooMound` | 7.35 × 6.06 × 6.04 | 5,636 | `Breakable_GooMound_Main`, `Breakable_GooMound__Glass_SlimeMintLight_55`, `Breakable_GooMound__Neon_Biomass` | Goo Marsh big breakable (Config.Breakables.GooMound: hp 1500, size 5.5). Big blobby goo mound with bubbles on its skin and three goo sprouts on top, ~5.4 tall, 6.2 wide. Breakable_GooMound_Main = the mound (flash on hit); bubbles are Glass; glowing sprout tips are Neon. |
| `Breakable_CoinPile` | 4.27 × 4.52 × 3.49 | 6,236 | `Breakable_CoinPile_Main` | Treasure Vault breakable (Config.Breakables.CoinPile: hp 3500, size 3.5). Heap of chunky gold coins with a big pink gem on top, ~3.5 tall, 4.2 wide. Breakable_CoinPile_Main = the heap and coins (flash on hit, Material Metal like the code); the gem is a separate part (Breakable_CoinPile). |
| `Breakable_VaultChest` | 5.36 × 4.45 × 4.59 | 4,820 | `Breakable_VaultChest_Main`, `Breakable_VaultChest_Lid` | Treasure Vault big breakable (Config.Breakables.VaultChest: hp 22000, size 5). Treasure chest with gold trim, a padlock and coins peeking out, ~5.0 wide, 3.4 deep, 4.6 tall. Breakable_VaultChest_Main = the box (flash on hit). Breakable_VaultChest_Lid = the lid: its hinge is the back top edge of the box (Blender y = +1.7, z = 2.6); rotate it about that edge (up to ~110 degrees) to pop it open when it breaks. |

### v0.2 Wilds island (area signs, boss arenas) (3)

![Wilds](previews/sheets/Wilds.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Wilds_AreaSign` | 6.74 × 1.2 × 5.92 | 1,204 | `Wilds_AreaSign_Sign` | Rustic area signpost for the Feral Wilds areas (Config.Areas: 'Shore · Lv. 1–10', 'Jungle · Lv. 10–25', 'Crater · Lv. 25–40'); stand one at the edge of each area facing the path from the Lab. ~6.7 wide x 1.2 deep x 5.9 tall. Wilds_AreaSign_Sign = the plank board, 5.6 x 2.0, centre z = 4.2 (SurfaceGui on its front side). |
| `Wilds_BossAltar_BigGoo` | 30.31 × 30.91 × 6.7 | 11,072 | `Wilds_BossAltar_BigGoo__Neon_Biomass`, `Wilds_BossAltar_BigGoo_Spawn`, `Wilds_BossAltar_BigGoo__Glass_SlimeMintLight_55`, `Wilds_BossAltar_BigGoo_Timer` | Boss arena marker for Big Goo (Config.Bosses.BigGoo: Shore, Lv. 12, every 6 min, lives 4 min), radius ~14 (~30 wide x 31 deep x 6.7 tall): a ring of goo puddles, six slimy stone pillars and a countdown board at the back. Wilds_BossAltar_BigGoo_Spawn = the bubbling centre disc (radius 4, top z = 0.22): the boss spawns here. Wilds_BossAltar_BigGoo_Timer = board behind the arena (SurfaceGui on its front side: 'Big Goo in 2:41' / 'BOSS FIGHT!'). Floor parts are thin (<= 0.25) so players and the boss walk over them; CanCollide off except pillars. |
| `Wilds_BossAltar_Abomination` | 34.47 × 36.4 × 6.78 | 4,612 | `Wilds_BossAltar_Abomination__Neon_Violet`, `Wilds_BossAltar_Abomination__Neon_Purple`, `Wilds_BossAltar_Abomination_Spawn`, `Wilds_BossAltar_Abomination_Timer` | Boss arena for The Abomination (Config.Bosses.Abomination: Crater, Lv. 40, every 12 min, lives 5 min), radius ~16 (~34 wide x 36 deep x 6.8 tall): a cracked stone ring with glowing purple runes, spiky rock clusters and a countdown board at the back. Wilds_BossAltar_Abomination_Spawn = centre disc (radius 4.5, top z = 0.25). Wilds_BossAltar_Abomination_Timer = board behind the arena (SurfaceGui on its front side). Runes and cracks are Neon (pulse them while the boss is up). |

### v0.2 UI icon props (stats, elements) (7)

![UIIcons](previews/sheets/UIIcons.png)

| Model | Size W×D×H (studs) | Tris | Extra parts | What it is |
|---|---|---|---|---|
| `Icon_Stat_Power` | 3.79 × 2.06 × 3.2 | 2,288 | – | Stat icon: Power (+punch, +pet damage). A chunky red boxing glove punching out of an impact star. For the Stats panel (Config.Stats.Power is coral red). |
| `Icon_Stat_Vitality` | 2.67 × 1.14 × 2.29 | 1,288 | – | Stat icon: Vitality (+max health). A big glossy red heart with a green plus badge (Config.Stats.Vitality green). |
| `Icon_Stat_Fortune` | 2.82 × 1 × 2.49 | 5,956 | – | Stat icon: Fortune (+coins, +luck). A four-leaf clover with a gold coin in front (Config.Stats.Fortune gold). |
| `Icon_Element_Water` | 2.6 × 0.66 × 2.6 | 760 | – | Element badge: Water (round badge with its symbol, ~2.6 across). Use in the UI next to a mutant's name, on enemy nameplates and in the element-cycle help. Same geometry as the badges fitted to the mutant kits (sam/elements.py). |
| `Icon_Element_Fire` | 2.6 × 0.75 × 2.6 | 692 | – | Element badge: Fire (round badge with its symbol, ~2.6 across). Use in the UI next to a mutant's name, on enemy nameplates and in the element-cycle help. Same geometry as the badges fitted to the mutant kits (sam/elements.py). |
| `Icon_Element_Acid` | 2.6 × 0.67 × 2.6 | 1,240 | – | Element badge: Acid (round badge with its symbol, ~2.6 across). Use in the UI next to a mutant's name, on enemy nameplates and in the element-cycle help. Same geometry as the badges fitted to the mutant kits (sam/elements.py). |
| `Icon_Element_Lightning` | 2.6 × 0.64 × 2.6 | 416 | – | Element badge: Lightning (round badge with its symbol, ~2.6 across). Use in the UI next to a mutant's name, on enemy nameplates and in the element-cycle help. Same geometry as the badges fitted to the mutant kits (sam/elements.py). |

### Environment decor (26)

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
| `Decor_CrystalRock` | 4.78 × 3.03 × 4.37 | 344 | – | Crystal Field decor (not breakable): mossy rock with a big blue and pink crystal cluster, ~4.4 tall, 4.6 wide. Scatter around the Crystal Field edges. |
| `Decor_GooLily` | 4.38 × 4.25 × 4.54 | 2,556 | `Decor_GooLily__Neon_Biomass` | Goo Marsh decor: a bulb flower on a curly stem dripping goo over lily pads in a small goo pool, ~4.2 tall. Bulb glow is Neon. |
| `Decor_TreasurePillar` | 3.2 × 3.2 × 7.7 | 2,872 | – | Treasure Vault decor: sandstone column with gold bands and a bowl of coins and a gem on top, ~7.6 tall. Line the vault path with them. |
| `Decor_GemPile` | 1.74 × 2.21 × 0.87 | 1,416 | – | Treasure Vault floor scatter: a few gems and coins, ~0.9 tall, 3.2 wide. Sprinkle on the vault floor. |
| `Decor_PalmTree` | 7.94 × 8.04 × 8.96 | 2,996 | – | Shore palm tree (~9 studs tall, ~8 wide): curved ringed trunk, eight drooping fronds, coconuts, on a little sand mound. Feral Wilds Shore (and any beach). |
| `Decor_BeachShells` | 3.71 × 3 × 1.27 | 1,398 | – | Shore ground decor (~3.7 x 3.0): sand patch with a scallop shell, a spiral conch, two starfish and pebbles. |
| `Decor_JungleTree` | 12.99 × 13.33 × 16.62 | 3,858 | – | Jungle tree (~16 studs tall, ~13 wide): thick trunk with buttress roots, layered leaf canopy, big drooping leaves and hanging vines. Feral Wilds Jungle. |
| `Decor_Fern` | 5.08 × 5.01 × 1.76 | 732 | – | Jungle fern (~1.8 studs tall, ~5 wide): nine arching fronds from a small mound. |
| `Decor_VolcanicRock` | 4.64 × 3.2 × 2.8 | 270 | `Decor_VolcanicRock__Neon_OrangeDark` | Crater boulder (~4.6 x 3.2 x 2.8): dark faceted rock with glowing orange cracks (Neon) and a small rock beside it. Feral Wilds Crater. |
| `Decor_LavaPool` | 7.85 × 6.45 × 0.84 | 788 | `Decor_LavaPool__Neon_OrangeDark`, `Decor_LavaPool__Neon_Orange`, `Decor_LavaPool__Neon_Yellow` | Crater lava pool (~7.9 x 6.5, 0.8 tall): glowing lava (Neon) inside a rim of dark rocks, with two lava bubbles. Damage-free decor; make it CanCollide off. |
| `Decor_SmokingVent` | 2.95 × 2.84 × 5.5 | 1,506 | `Decor_SmokingVent__Neon_Orange` | Crater steam vent (~3 wide, ~5.5 tall): rocky cone with a glowing mouth (Neon) and puffs of smoke. Add a Smoke/ParticleEmitter at the mouth (top z ~1.6) for motion. |

