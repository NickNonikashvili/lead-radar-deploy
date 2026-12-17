# Grow a Mutant – 3D model kit

Every model the *Grow a Mutant* GDD needs (%MODEL_COUNT% models), built in Blender. The world is chunky, bright and
toy-like. Since v0.3 the **mutants are cool creatures** rather than cute toys: angular shapes and longer limbs, slit or glowing
eyes, fangs, claws, horns and plates, deep colours with neon accents. They are still bold and readable on a phone, and
there is nothing gory.

**New for v0.4:** the roster grows to **64 bodies** (32 new, at least two in every tier), with **16 new traits** in
4 new slots and **12 mutations**: lasting looks from weather and events that multiply income. Every kit carries
all of them. The design, numbers, icons and sheets are in [`Roster_Expansion_v0.4/`](Roster_Expansion_v0.4/README.md);
the 64 rigged kits and walk animations are in [`Walk_Animations/`](Walk_Animations/README.md).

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
| `marketing/Roster_32.png` | All 32 bodies in one grid, weakest to strongest (v0.3; the 64-body sheets are in `Roster_Expansion_v0.4/3_Sheets/`) |
| `Roster_Expansion_v0.4/` | **v0.4**: 32 new bodies, 16 traits, 12 mutations: spec, data, icons, sheets and the code-session brief |
| `Walk_Animations/` | The 64 rigged kits (**the kits the game uses**), a walk cycle for every body, previews and the RigSetup tool |
| `marketing/intro/` | The story intro video |
| `marketing/splice/` | Preview video and storyboard of the splice animation (toss into the Splicer) |
| `roblox/ui/` | UI and animation modules: `UIAnim.lua` (panels, toasts, reveals), `SpliceToss.lua` (the splice animation), `GlitchName.lua` (the scrambled glitched tier name) |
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

The DNA system is *Body + up to 4 Traits + Aura + Element*, plus up to 3 *Mutations* since v0.4. Each mutant body
gets a **kit**: the body with **every trait, aura, element badge and mutation already fitted to that body**, each as
its own named part. Since v0.4 the kits ship **rigged**, in `Walk_Animations/2_Rigged_Kits/Kit_<Body>.fbx`, with the
same parts and part names once `RigSetup.lua` has run. The unrigged copies are no longer kept in `fbx/MutantKits/`
(they would only duplicate the same geometry); `build.py --only Kit_<Body>` makes one if you need it.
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
├─ Trait_Antennae, Trait_Tusks, Trait_Bolts, Trait_Goggles, Trait_Shell, Trait_TeslaCoil, Trait_GooTank,
│  Trait_MothWings, Trait_Antlers, Trait_Scythes, Trait_Visor, Trait_Armor, Trait_Storm, Trait_Jetpack,
│  Trait_BlackHole, Trait_RuneRing                                      ← v0.4 traits
├─ Aura_Gold, Aura_Diamond, Aura_Rainbow, Aura_Shadow, Aura_Cosmic     ← the live auras
├─ Element_Water, Element_Fire, Element_Acid, Element_Lightning         ← badge beside the head
├─ Mutation_Frozen, Mutation_Overgrown, Mutation_Fossilized, Mutation_Shocked, Mutation_Moonlit,
│  Mutation_Molten, Mutation_Crystallized, Mutation_Ghostly, Mutation_Cursed, Mutation_Radiant,
│  Mutation_Galactic, Mutation_Corrupted                                ← v0.4 mutations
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
* The stand-alone `Body_*`, `Trait_*`, `Aura_*` and `Mutation_*` files are the same parts (traits, auras and
  mutations fitted to the Blob; Overgrown to the grey Rat, so its moss shows). Use them for icons or for your own
  assembly code. `Aura_Toxic` and `Aura_Void` are kept as stand-alone models only: the live game has neither aura.
* A kit's lowest point is at z = 0, so a mutant stands straight on the Mutant Zone lawn. The Splicer's pod floors are
  listed in its description below.

## Bodies and traits at a glance

There are **64 bodies** in 12 tiers, weakest first:

- 8 each for Epic and Legendary
- 7 each for Common and Rare
- 6 each for Uncommon and Mythic
- 5 each for Chromatic and Celestial
- 4 for Cosmic
- 3 each for Divine and Eternal
- 2 for Glitched (Glitch and Null)

The v0.4 powers, incomes, shop, eggs and body-mutation pools are in `Roster_Expansion_v0.4/Roster_Spec.md` (the
v0.3 ones in `design/specs/Rarity_Tiers_and_Bodies.md`). The game also uses
**10 mesh traits** (Horns to Void, plus the scale traits Tiny and Giant), 3 event traits and the 12 mythic-pack traits.
v0.4 adds 16 traits; their slots, rarities, bonuses and perks are in `Roster_Expansion_v0.4/1_Data/`. Trait rarities
and bonuses are **suggestions**; tune them to your economy. The pre-v0.4 values live in `MutantKits.TraitInfo` in
`roblox/MutantKits.lua`.

![Legendary and up](previews/showcase/showcase_mythic.png)

%BODY_TABLE%

%TRAIT_TABLE%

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
  legs) are in `mutant_base.py`. v0.4: the design data is in `sam/roster_v04.py`, the 32 new bodies in
  `bodies_v04_a.py` to `bodies_v04_d.py`, the new traits in `traits_v04.py` and the mutations in `mutations_v04.py`.
* **Adding a body or trait:** `sam/mutant_base.py` explains what a body must report (head position, wing and tail anchors,
  footprint, ...) so that every trait fits it. Put new ones in a `bodies_*.py` / `traits_*.py` module, list it in
  `EXTRA_MODULES` in `models_mutants.py`, and give traits a `TRAIT_INFO` entry (slot, rarity, bonus).

## Not included (on purpose)

* **Animations other than walking.** Every body has a walk cycle (`Walk_Animations/`); idles, attacks and emotes are
  not made yet.
* **Player characters and NPCs.** Use normal Roblox avatars.
* **2D UI art, particle textures, sounds and music.** The renders in `previews/icons` work fine as first-pass UI icons.
  `design/specs/UI_Spec.md` (section 22) lists the 2D art still to make and `design/specs/Audio_Spec.md` every sound.

## Every model

%MODEL_TABLES%
