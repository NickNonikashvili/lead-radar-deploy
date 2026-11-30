# AFTERSKY 3D Asset Pack for Roblox Studio

Everything needed to build AFTERSKY (Game Design Document v2) in Roblox Studio: **1,053 near-realistic 3D
models**, a complete **HUD and menu UI**, and **1,770 animations**. Every model was built in Blender and ships
with baked PBR textures for Roblox's `SurfaceAppearance`.

| Folder | What's inside | Count |
|---|---|---|
| `Weapons/` | Swords, katanas, greatswords/axes/hammers, daggers, spears, scythes, gauntlets (L/R), bows, guns, staffs/lanterns/tomes, shields | 117 |
| `Wearables/` | Hats, helmets and masks; chest armour; cloaks; gloves and boots (L/R pairs) | 88 |
| `Accessories/` | Rings, amulets, relics | 32 |
| `Items/` | Starstones (8 gems × 6 qualities), crafting materials, boss trophies, Star Dust and currency, consumables | 125 |
| `Monsters/` | Every monster and region boss, Depth Lords, world bosses (Myth Engines, Starfall Behemoth, the Cantor), factions. All rigged | 69 |
| `NPCs/` | Two-Hands Ozzie, Lamplighters, noodle cook, the Collector, Wren. All rigged | 6 |
| `Environment/` | Graveyard of Trucks, Kindle, Old Babel, Underway, Rootwild, Drowned Coast, Glasslands, Frostbound Reach, The Wound, Skyfall Isles, Endless Descent, Starfall Rifts, the broken moon, **Skyscrapers** (modular kits, full skyline towers, the Leaning Tower) and **Landmarks** (every mission building) | 330 |
| `Missions/` | Props and unique figures for all 57 constellation missions (Historical, Fable, God Tier, ???) | 229 |
| `Constellations/` | Living Sky star maps for all 57 constellations | 57 |
| `UI/` | HUD and menu mockups, a 203-image UI kit, working Luau UI (`AFTERSKY_UI.rbxmx`). See `UI/README.md` | |
| `Animations/` | 782 R15 player animations (movement, parkour, combat, 14 weapon movesets, 10 classes, all 57 constellations) as data and Luau (`AFTERSKY_Animations.rbxmx`), plus 988 creature, boss and NPC clips (FBX). See `Animations/README.md` | 1,770 |

The quickest way to browse everything is `_ContactSheets/`: one picture per category.

## What's in each asset folder

```
Weapons/Swords/Rust_Machete/
    Rust_Machete.fbx              <- the model (import this)
    Rust_Machete_Color.png        <- SurfaceAppearance.ColorMap
    Rust_Machete_Normal.png       <- SurfaceAppearance.NormalMap
    Rust_Machete_Roughness.png    <- SurfaceAppearance.RoughnessMap
    Rust_Machete_Metalness.png    <- SurfaceAppearance.MetalnessMap (only on assets with metal)
```

- `ASSET_LIST.csv` / `manifest.json` list every asset with its size in studs, triangle count, glow meshes,
  rig bones and a usage note.
- `_ContactSheets/` has one picture per category, so you can browse everything at a glance.
- `_Previews/` has one render per asset.
- `_Source/` holds the Blender Python scripts that generated everything. Rerun them to tweak or regenerate.

## Importing into Roblox Studio

1. **Import the model.** In Studio, open **File → Import 3D** (or Home → Import 3D) and choose the `.fbx`.
   - In the importer, open the file's geometry settings and set **Scale Unit = Stud**.
   - Check the size against `ASSET_LIST.csv`. A Rust Machete is about 4 studs long and a truck cab about
     11 studs tall. If it comes in 100× too big or too small, change the scale unit and re-import.
2. **Textures.** The FBX points at the PNGs in the same folder, and the importer usually creates the
   `SurfaceAppearance` automatically. If the model comes in grey:
   - Upload the PNGs (Asset Manager → Bulk Import, or drag them in).
   - Select the MeshPart and **Insert Object → SurfaceAppearance**.
   - Set `ColorMap` to `_Color`, `NormalMap` to `_Normal`, `RoughnessMap` to `_Roughness` and
     `MetalnessMap` to `_Metalness` (if the asset has one).
3. **Glow parts.** Meshes named `<Asset>_Glow` are the lights: eyes, lanterns and constellation
   starlight. Set **Material = Neon** and **Color** to the hex value listed in `ASSET_LIST.csv`. Add a
   PointLight if you want them to light their surroundings.
   **Glass parts.** Meshes named `<Asset>_Glass` (riot shield, lantern glass, vials, watch faces)
   are see-through. Set **Material = Glass** and the Transparency given in the usage column of
   `ASSET_LIST.csv` (about 0.3–0.6).
4. **Weapons (Tools).** Put the MeshPart inside a `Tool` and rename it `Handle`. The pivot is the grip:
   blades and shafts point up along the mesh, guns point forward. Adjust `Tool.Grip` once per weapon
   type, or use a Tool Grip editor plugin.
5. **Wearables (accessories).** Select the imported MeshPart and open **Avatar → Accessory Fitting
   Tool**. Pick the type (Hat, Face, Front, Back, Shoulder, Waist) and generate the Accessory. Gloves,
   boots and gauntlets come as `_L` / `_R` pairs. The attachment each piece was built for is in the
   usage column of `ASSET_LIST.csv`.
6. **Creatures, bosses and NPCs** are **rigged** with bones; humanoids use R15-style bone names. When
   importing, keep the rig and choose the custom rig type if the importer asks. Add an
   `AnimationController` + `Animator` (or a `Humanoid`) and animate them in the Animation Editor.
7. **Environment kits** are modular pieces at real-world scale: a door is about 8 studs, a storey
   12–14 studs. **Anchor** them, snap them together on a stud grid, and use Roblox **Terrain** for
   ground, water, mountains and sand. Set `CollisionFidelity` to `Box` or `Hull` on big decorative
   pieces, and turn on `StreamingEnabled` (the GDD already requires it).

## Art direction recap ("Ash and Starlight")
The world is desaturated (rust, bone, ash, faded paint), and colour comes only from light:
- Historical grade is amber/bronze.
- Fable is silver-blue.
- God Tier is white-gold.
- ??? is black light with a white edge.

Rarity shows in the build quality. Common items are scavenged scrap, Mythic items glow, and Celestial
items are white-gold with starlight. There is no blood or gore anywhere, to stay within Roblox guidelines.

## Technical notes
- 1 Blender unit = 1 stud. Models were built Z-up and exported to FBX as Y-up.
- Triangle limit: every mesh is under Roblox's 20,000-triangle limit (capped at 18.5k).
- Textures are 512×512 for small assets and 1024×1024 (Roblox's maximum) for large ones. Normal maps
  are tangent-space, OpenGL (+Y).
- The models are procedurally generated (built by code, not hand-sculpted). They're intended as a
  complete, consistent, production-usable base set. Hero assets, such as major bosses and key
  characters, can be refined or replaced by hand later. The generator scripts in `_Source/` make
  that easy.
- To regenerate: install Blender 4.0, then run
  `blender -b --factory-startup --python _Source/generators/<file>.py`. Set `AK_OUT` to choose
  the output folder.

## UI (HUD and menus)
Drag `UI/AFTERSKY_UI.rbxmx` into **StarterPlayer > StarterPlayerScripts** and press Play. A demo runs on sample data:
- HUD: health, stamina and posture, level and XP, Star Dust carried and banked, and the hotbar (1–4, Z X C V, F) with cooldowns.
- Menu bar: Inventory, Stats, Skill Tree, Constellations, Titles, Journal, Star Shop, Forge and Settings.
- Control hints switch between keyboard, gamepad and touch automatically; Settings has a toggle, on by default.
- Mobile: touch controls.

To ship, replace the mock `DataProvider` with your server calls. `UI/README.md` has the controls map and every data hook.

## Animations
- **Player (R15):** drag `Animations/AFTERSKY_Animations.rbxmx` into ReplicatedStorage. There are two ways to use it:
  - `DataAnimator` plays any animation straight from data in a live game, with no publishing.
  - `InstallAnimations` builds KeyframeSequences that you load in the Animation Editor and publish.
- **Creatures, bosses and NPCs:** in the Animation Editor, use *Import → From FBX Animation* on the imported rig with
  `Animations/Creatures/<category>/<Asset>/<Asset>_<Action>.fbx`. Hit and event timings are in `<Asset>_Events.json` and
  `CreatureAnimEvents.lua`.
- The design spec and style guide are in `Animations/Spec/`: the overall design, the index of all animations, classes,
  each constellation grade, and creatures. Filmstrip previews of every animation are in `Animations/Previews/`.

## Tested vs. not yet tested
- Every FBX was re-imported in Blender to check scale, textures and rigs.
- All Luau (UI and animation runtime) passes a syntax check and was run headless against a stand-in for the Roblox API.
- **None of it has been run inside Roblox Studio yet.** Expect a short first pass in Studio:
  - import scale: use Stud
  - facing: rotate the model 180° if it faces backwards
  - UI spacing
  - easing direction on published animations (see `Animations/README.md`)
