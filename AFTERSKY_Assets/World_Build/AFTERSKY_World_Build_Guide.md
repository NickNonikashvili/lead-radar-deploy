# AFTERSKY: World & Setting Build Guide
### For the Claude session that builds the game in Roblox Studio

You are building the **in-game world** of AFTERSKY so that it looks and feels like the location design
pictures. This guide explains how. Follow it top to bottom the first time, then use the per-location
sections (Part 6) as recipes. Every number here comes from the asset pack and the location designs, so
don't invent new layouts. If something is missing, follow the art direction rules in Part 1 and note
the gap.

> **What "done" looks like:** for every location, a Studio screenshot taken from the angle of shot A or B
> in its design sheet should read as the same place: the same landmarks in the same directions, the same
> light colours, and the same density and mood.

---

## Part 0: Read these first, in this order

1. `World_Build/AFTERSKY_World_Build_Guide.md`: this file.
2. `Location_Designs/00_World_Map/00_World_Map.png` and `MAP_LAYOUT.md`: the whole world, coordinates, and what each place sees on its horizon.
3. `Location_Designs/<NN>_<Name>/<NN>_<Name>_DesignSheet.png`: one sheet per location. **Open each sheet image with your Read tool before building that location.** Each one has 2-3 renders plus levels, PvP, landmarks, light, palette and the asset folders to use.
4. `README.md` and `ASSET_LIST.csv` in the pack root: how to import models, every model's size in studs, glow and glass meshes, and usage notes.
5. `_ContactSheets/*.jpg`: pictures of every model by category. Use them to find pieces.
6. Optional: `UI/README.md` (HUD) and `Animations/README.md` (animations). These are separate systems; this guide covers only the world.
7. The GDD (`AFTERSKY Game Design Document v2`), sections 2 (The World), 13 (Discovery rules), 14 (PvP/physics) and 19 (Technical notes).

The asset pack folders you will use:

| Folder | What it is |
|---|---|
| `Environment/<Region>/<Asset>/` | FBX + PBR textures for every environment kit piece (12 region kits plus `Skyscrapers`, `Landmarks` and `Sky`) |
| `Monsters/`, `NPCs/`, `Missions/`, `Constellations/` | Rigged creatures and NPCs, mission props, Living Sky star maps |
| `Location_Designs/` | The design sheets and renders you are matching, plus `WORLD_LAYOUT.md` and `MAP_LAYOUT.md` |
| `World_Build/Terrain/` | **Ready-made terrain**: heightmap and colormap import tiles cut from the exact world-map heightfield, plus `terrain_tiles.json` |
| `World_Build/Luau/` | Drop-in scripts: `WorldConfig` (layout and lighting presets), `TerrainSetup`, `DayNightCycle`, `LightingController`, `SkyDome` |
| `_Source/scenes/locations/*.py` | The Blender scripts that composed each design render. Read them to see exactly which pieces were used, how densely, and with what rotations |

---

## Part 1: The ten rules of the setting ("Ash and Starlight")

1. **The world is desaturated:** greys, rust, bone, faded paint, wet concrete. **Colour comes only from light.** If something is bright and saturated and doesn't emit light, it's wrong.
2. **Light colours carry meaning:**
   - Kindle's lamps and campfires: **amber** (`#FFB347`)
   - Historical: **amber and bronze**
   - Fable and silver things: **silver-blue** (`#9CC7FF`)
   - God Tier, the Wound and stars: **white-gold** (`#FFF1C1`)
   - Rifts and anything ???: **black void with a thin white edge**
   - The only red: aviation lamps and danger
3. **Night is the signature look.** The sky is **black with no stars** (`Sky.StarCount = 0`). Day is a pale, overcast ash-grey. Players should prefer night screenshots.
4. **The broken moon** is three drifting fragments, always in the **ESE** (bearing 112.5°, about 30° up). `SkyDome` handles it.
5. **The Wound glows white-gold on the horizon** in its direction from wherever you stand. That is north from the south of the map, WNW from the Glasslands and ENE from the Frostbound Reach. The dark **Skyfall Isles** float above it. `SkyDome` adds the glow; the isles are real geometry, set as persistent streaming.
6. **Kindle's Lantern is the only steady warm light in the south.** It must be visible as a small amber point from the Graveyard (looking up north), Old Babel and the Rootwild. Make it persistent, with a strong Neon head and a PointLight.
7. **Ruins are believable:** real-world scale (door about 8 studs, storey 13 studs, lane 12 studs). Things lean, stack, topple, flood and get overgrown. Nothing floats unless the lore says so (the Skyfall Isles).
8. **Density sells it.** The design renders are dense: stacked trucks, repeated kit pieces at varied rotations, clutter, foliage. An empty plain with three props does not match.
9. **No markers, no hint signs** (GDD section 13). Secrets look ordinary. Don't add glowing arrows or signage with readable text. The single allowed in-world prompt is the faint glow on the waking cab's door handle.
10. **No blood or gore.** Wounds are ash and ink.

---

## Part 2: Coordinates and world layout

**Conversion (use it everywhere):** `Roblox X = map x (east)`, `Roblox Z = -map y (north is -Z)`, `Roblox Y = elevation`.
The origin is the Lantern of Kindle at `(0, 120, 0)`. `WorldConfig.MapToWorld(x, y, z)` does this for you.

| Region | Map centre (x, y) | Roblox centre (X, Z) | Extent x / y (map) | Elevation | Levels / PvP |
|---|---|---|---|---|---|
| Kindle | (0, 0) | (0, 0) | -450..450 / -330..330 | +120 ridge | Haven / Off |
| Graveyard of Trucks | (0, -1800) | (0, 1800) | -850..850 / -3250..-480 | floor +20, walls to +230 | 1-15 / Off |
| Old Babel | (-3500, 1200) | (-3500, -1200) | -4950..-2200 / 150..2350 | bay floor -45, water 0, towers to +440 | 15-80 / On |
| The Rootwild | (3800, 800) | (3800, -800) | 2200..6400 / -1600..3000 | +40..+70, canopy +230..+330 | 40-150 / On |
| The Drowned Coast | (-6500, -500) | (-6500, 500) | -7950..-5000 / -2950..700 | -8..+12, hills +265 | 60-200 / On |
| The Glasslands | (4500, 6000) | (4500, -6000) | 2300..7700 / 4000..8400 | plateau +180..+260 | 150-400 / On |
| The Frostbound Reach | (-4500, 6500) | (-4500, -6500) | -7900..-2300 / 4300..9700 | pass +520, summit +1650 | 250-600 / On |
| The Wound | (0, 7500) | (0, -7500) | rim radius 1150 | rim +280, floor -350 | 500-1,200 / Deadzone |
| The Skyfall Isles | (0, 7500) | (0, -7500) | radius ~1000 | +1,100..+2,300 | 900-2,000 / Deadzone |
| The Endless Descent | (0, 7500) | (0, -7500) | shaft r 140 | below -1,100 (reserved place) | 1,500+ / Deadzone |
| The Underway | - | - | whole map | 40-420 below ground | 100-300 / On |
| Ash Sea | (-10200, 2500) | (-10200, -2500) | west of x -7600 | sea level 0 | boundary |

Key landmarks (map x, y → Roblox X, Z): Lantern (0,0 → 0,0) · Colosseum of Ash (260,120 → 260,-120) · waking cab
(40,-2350 → 40,2350) · World Tree (4200,1200 → 4200,-1200), ~900 tall · dead lighthouse (-7720,-2420 → -7720,2420) ·
broadcast tower (-5560,-1520 → -5560,1520) on the +265 hill · peak observatory (-4740,8600 → -4740,-8600) at +1650 ·
crashed sky-ship (-3950,7050 → -3950,-7050) · pass of helmets (-3050,5150 → -3050,-5150) at +520 · Descent shaft (0,7500 → 0,-7500).

**Underway stations** (map; depth below local ground): Kindle Central (0,-180; 90) · Old Babel (-2350,760; 60) · Drowned Coast
(-6150,-650; 40) · Rootwild (3350,650; 80) · Glasslands (3950,5150; 120) · Frostbound Pass (-2900,4900; 150) · Wound Rim (380,6280; 110) ·
Dead Station (-700,3550; 420, the deepest point). Lines: Lantern (Coast–Babel–Kindle–Rootwild), Starfall (Kindle–Dead–Rim),
Frost (Babel–Pass–Rim), Glass (Rootwild–Glasslands–Rim). See `00_World_Map_Underway.png`.

**Old highways** (broken roads that connect regions) follow the polylines in `_Source/scenes/map/world_data.py` (`HIGHWAYS`):
Graveyard→Kindle (north–south up the valley), Kindle→Wound rim, Kindle→Old Babel shore, Kindle→Rootwild (it becomes the **canopy highway**),
Babel→Coast, Rootwild→Glasslands, and the road to the pass. Each has 1-2 deliberate gaps (a snapped span).

**Horizon checks** (bearing from the region centre): from the Graveyard, the Lantern is N on the ridge and the Wound glow is N behind it ·
from Kindle, Old Babel's towers are WNW · from the Coast, Old Babel is NE · from the Glasslands, the Wound is WNW ·
from the Frostbound Reach, the Wound is ENE · the moon is always ESE. `MAP_LAYOUT.md` has the full table, with distances and sprint times
(sprint is 26 studs/s).

**Place structure (GDD section 19):** the main place holds the open world, Kindle and all Historical and Fable missions.
**Reserved places** (TeleportService:ReserveServer) hold the Endless Descent, the God Tier finales, Rip Van Winkle's
"Changed World", the **Firmament Observatory** and the Witness Duel arena. Their assets must never exist in the main
place, so they can't be datamined.

---

## Part 3: Studio setup (do this once)

**Place settings**
- Workspace: `StreamingEnabled = true`, `StreamingTargetRadius = 1024`, `StreamingMinRadius = 256`,
  `StreamOutBehavior = Opportunistic`, `SignalBehavior = Deferred`.
- **Lighting:** `Technology = Future`. Scripts can't change this; set it in Properties. Then set `GlobalShadows = true`
  and `ShadowSoftness = 0.35`. `LightingController` sets everything else.
- Add `Atmosphere`, `ColorCorrectionEffect` ("AfterskyGrade") and `BloomEffect` ("AfterskyBloom") under Lighting. `LightingController` creates them if they're missing.
- Add a `Sky` with `StarCount = 0` and `CelestialBodiesShown = false`. `SkyDome` enforces this.

**Explorer hierarchy**
```
Workspace
  World
    Terrain            (Roblox Terrain: imported from World_Build/Terrain)
    Regions
      Graveyard / Kindle / OldBabel / Rootwild / Coast / Glasslands / Frostbound / Wound / Skyfall / Underway
        Landmarks      (persistent or atomic hero pieces)
        Structures     (buildings and kit assemblies, ModelStreamingMode = Atomic)
        Dressing       (clutter and foliage: CanCollide false, CastShadow false if under 4 studs)
        Lights         (PointLights and SpotLights; few, and shadowed only where they matter)
        Spawns         (monster spawn markers, invisible Parts tagged "Spawn_<Monster>")
    Horizon            (low-detail persistent silhouettes: Skyfall Isles, Old Babel skyline, World Tree crown)
ReplicatedStorage
  AFTERSKY.WorldConfig       (World_Build/Luau/WorldConfig.lua)
  AssetLibrary               (one Model per imported asset; client needs Sky + Constellations)
ServerStorage
  AssetLibrary               (everything else: kit pieces, monsters, mission rigs; cloned in by server code)
ServerScriptService: DayNightCycle (World_Build/Luau/DayNightCycle.server.lua)
StarterPlayerScripts: LightingController, SkyDome (World_Build/Luau/*.client.lua)
```

**Import every asset once into the AssetLibrary, then place clones.** Never re-import an asset to place it again;
cloning shares mesh and texture memory.
1. Use File → Import 3D and select `<Asset>/<Asset>.fbx`. In File Geometry, set **Scale Unit = Stud**. Check the size against `ASSET_LIST.csv`.
2. Textures: the importer usually creates the `SurfaceAppearance` itself. If a model comes in grey, add a SurfaceAppearance and set `ColorMap`, `NormalMap`, `RoughnessMap` and (if present) `MetalnessMap` from the PNGs.
3. Meshes named `*_Glow` get `Material = Neon` and `Color` = the hex in `ASSET_LIST.csv`. Tag them `Glow`.
4. Meshes named `*_Glass` get `Material = Glass`, with the Transparency from the usage note. Tag them `Glass`.
5. Group the result as a **Model named exactly like the asset folder**. Set the PrimaryPart to the body mesh. The model pivot is the asset origin: bottom centre for props and buildings, the grip for weapons, the centre for floating or sky pieces. Anchor everything.
6. **Facing:** models were built facing −Y in Blender. If an imported model faces backwards compared with its preview, rotate the *Model* 180° once in the library, never per placement.
7. **Collision:**
   - `CollisionFidelity = Box` for decoration and `Hull` for vehicles and rocks.
   - `PreciseConvexDecomposition` only for walkable or enterable structures, as the usage notes say.
   - Foliage, cables, hanging vines and small clutter get `CanCollide = false`, `CanQuery = false` and `CanTouch = false`.
8. Rigged creatures and NPCs keep their bones. Add an `AnimationController` + `Animator` (creatures) or a `Humanoid` (NPCs). Their clips are in `Animations/Creatures/`.

**Placing:** `local m = ServerStorage.AssetLibrary.Bus_On_Side:Clone(); m:PivotTo(CFrame.new(x, y, z) * CFrame.Angles(0, math.rad(yaw), 0)); m.Parent = workspace.World.Regions.Graveyard.Structures`.
For the dense regions (the Graveyard, Old Babel, the Rootwild), write one **placement Script per region** that clones from the library with a seeded RNG. This mirrors `scatter()` in `_Source/scenes/scene_kit.py`. Then sample the terrain height with a downward `workspace:Raycast` before pivoting, so pieces sit on the ground with 0.3-0.8 studs of sink and 0-4° of random tilt. Run it in edit mode through the Studio MCP, inspect the result, and save.

---

## Part 4: Terrain

The macro shape of the whole world is already done: `World_Build/Terrain/` holds the **exact heightfield behind the world map**.

1. Open Terrain Editor → Import. For each tile in `terrain_tiles.json` (9 tiles, `r0` = the northern row, `c0` = the western column):
   - set **Position** = `roblox_position` and **Size** = `roblox_size` (6,144 × 2,100 × 6,144 studs; edge tiles are smaller)
   - Heightmap = `heightmap_tile_rRcC.png` (16-bit; use `heightmap8_tile_rRcC.png` if 16-bit is refused)
   - Colormap = `colormap_tile_rRcC.png`
   - The colormap uses Roblox's default material colours: Ground, Rock, Snow, Glacier, Salt, Mud, Sand, LeafyGrass, Grass, Basalt, CrackedLava, Slate, Asphalt and Ice. If your Studio version maps colours differently, import the heightmap alone and paint materials with `colormap_preview.png` as a guide.
   - Black = −400 and white = +1,700 studs.
2. **Check orientation.** The Wound's crater must sit at Roblox `(0, ~-350, -7500)` and the Frostbound mountains at negative X and negative Z (north-west). If the world is mirrored, flip the tile order or rotation and re-import.
3. Run `World_Build/Luau/TerrainSetup.server.lua` once. It sets the desaturated material colours and the calm grey Ash Sea water, and floods open air below sea level with Water (the Ash Sea, Old Babel's bay and the drowned coast), skipping the Wound crater.
4. Hand passes per region (Part 6): smooth the valley floors, carve paths and the pass, add rock outcrops, and carve **tunnel voids for the Underway** (`Terrain:FillBlock(cf, size, Enum.Material.Air)` along each tunnel before placing tunnel modules).
5. Terrain is for ground, water, sand, snow and mountains. Everything built (buildings, ruins, vehicles, trees, spires, isles) comes from the asset pack.

---

## Part 5: Sky, light, atmosphere, weather

Install the four scripts from `World_Build/Luau/`:
- `WorldConfig` (ModuleScript) in `ReplicatedStorage.AFTERSKY`
- `DayNightCycle` in ServerScriptService. A 20-minute day: 14 minutes day, 6 night. The game starts at night. Set the workspace attribute `FreezeClock` to pin the time while building or taking screenshots.
- `LightingController` in StarterPlayerScripts. It blends `Lighting`, `Atmosphere`, `ColorCorrection` and `Bloom` to the preset of the player's region, for day or night, over 3 s.
- `SkyDome` in StarterPlayerScripts. No stars; the three moon fragments ESE; the Wound's glow on the correct horizon. It hides itself underground.

The presets are in `WorldConfig.Base` (Night and Day) and `WorldConfig.RegionOverrides`. Tune values there, not in scripts. Baseline night values:
- Lighting: `Brightness 1.4`, `Ambient 20,21,26`, `OutdoorAmbient 58,62,72`, `ExposureCompensation 0.35`
- Atmosphere: `Density 0.34`, `Haze 1.6`, `Color 112,120,132`
- Colour grade: `Saturation −0.35`, `Contrast 0.12`, `Tint 232,236,246`
- Bloom: `0.75 / 28 / 1.5`, so only Neon and strong lights bloom

**Lights (in-world)**
- **Lamps, fires and windows:** Neon part plus a `PointLight`, colour `#FFB347` or `#FFC46B`, `Range 24-40`, `Brightness 1-2`. Enable `Shadows` only on the few lights that frame a focal point. Shadowed lights are expensive, and the design renders became slow when every lamp cast shadows.
- **The Lantern:** Neon head, `PointLight Range 60, Brightness 3`, plus a `SurfaceGui` on the Count window showing the global count. `ModelStreamingMode = Persistent`.
- **Rifts:** the core is matte black (SmoothPlastic, `Color 0,0,0`, not Neon, which glows), with a white Neon edge and silver-blue Neon cracks.
- **Wound fissures:** white-gold Neon. Brightness fades with distance from the crater heart. Don't make the whole floor a uniform white web.

**Weather** (GDD; implement as client systems driven by a replicated server state):

| Weather | Where | How |
|---|---|---|
| Ash Storm | anywhere | Atmosphere `Density 0.7`, `Haze 4`, Color 120,116,110; ash ParticleEmitter on a part around the camera; muffled audio |
| Thunderstorm | Coast, Reach | rain particles; lightning = Lighting `Brightness` spike for 0.1 s plus a white Atmosphere flash; delayed thunder; the GDD has lightning interact with water and the Lightning-Rod Lance |
| Glass Rain | Glasslands | glittering falling-shard particles; tinkling SFX; puddles of glint on the Glacier terrain |
| Aurora | Reach, at night only | green, silver and violet Neon `Beam`s with a slow `TextureSpeed` between invisible anchors 800-1200 studs up, client-side |
| Sunshower | rare, anywhere | rain particles during the day with normal light |
| Starshower | very rare | shooting streaks using `Environment/Sky/Sky_Shooting_Star_Streak` with a Trail; they fall toward the Wound. Secretly important (GDD) |

**The Living Sky:** at night, show one constellation from `Constellations/Living_Sky/<Name>` for each constellation owned by
a player in the server.
- Set each model's parts to Neon in its grade colour. Place it on the sky dome at a fixed bearing and elevation derived
  from its name (elevation 25-70°), kept clear of the moon's ±25° around the ESE, at a distance of 2,500, scaled ×5-6.
- When anyone bonds a new one, fade it in with a soft server-wide chime. No name and no announcement.

---

## Part 6: Location recipes

Each recipe has the Roblox build specifics, followed by the design data from that location's sheet: the summary,
landmarks, gameplay, light, palette and kits. **Open the sheet image first.**


### 01 · The Graveyard of Trucks: *where every Stray wakes up*

**Design sheet:** `Location_Designs/01_Graveyard_of_Trucks/01_Graveyard_of_Trucks_DesignSheet.png`  
**Levels:** 1-15 · **PvP:** Off · **Map:** Spawn valley south of Kindle, centre (0, -1800); Kindle's ridge (+120) closes the valley to the north

#### Roblox build recipe
**Centre (X, Z):** (0, 1800) · valley floor about Y 20, walls to 230 · Kindle's ridge to the north (−Z).
**Terrain:** imported. Asphalt valley floor, Ground walls, a few Mud hollows. Smooth a 40-stud-wide old highway running the valley's length north to Kindle, with one snapped gap (35-40% of the way) to jump.
**Layout:**
- **Spawn and tutorial path:** the waking cab (`Truck_Cab_Waking`, with the faint glow on its door handle) sits at about (40, 22, 2350). Within the first 300 studs, in order: mantle over `Bus_On_Side` → slide down `Trailer_Box_Tilted` → jump the gap between two `Trailer_Flatbed` → wall-run along `Train_Boxcar_Derailed` → the first Paper Shade fight between two buses → the ridge path up to Kindle.
- **The sea of trucks:** fill the floor with all 16 vehicle and container pieces, one piece per 24-28 studs, at random yaw, sunk 0.6 studs and tilted up to 4°.
  - Every 70-110 studs, place a "fallen domino" set piece (`Domino_Trailers`, `Domino_Cabovers`, `Domino_Container_Stack`). Stack cabs and trailers 2-3 high along the walls.
  - The GDD says a player wakes in one of about 4,000 trucks. Store those as spawn CFrames on the cab instances (streaming keeps them cheap). You don't need 4,000 unique models.
- **Derailed freight train** along the east wall. **The Tow-King's arena** (boss, Lv 15) is a clearing ringed by crushed cars at the valley's north end, below the ridge.
**Light:** night preset `Graveyard`. A few `Barrel_Burn`s with amber PointLights. Looking north, Kindle's Lantern glows on the ridge with the Wound glow and the Skyfall Isles behind it.
**Encounters:** Paper Shade 1-5 (near spawn), Rust Rat 2-8 (under trucks), Hollowed Scavenger 5-12, Glass Crow 8-15 (on top of stacks).

#### Design intent (from the sheet)
The spawn valley. Thousands of rusted trucks, buses and trains lie stacked like fallen dominoes, jammed along a dead highway that climbs north to the ridge. Every Stray wakes in the driver's seat of one of about 4,000 cabs (the game silently records which). The terrain itself is the tutorial: mantle a bus, slide a tilted trailer, jump between flatbeds, wall-run a derailed boxcar. Above it all, one steady light on the ridge: the Lantern of Kindle. Follow the only light.

**Landmarks that must be present and recognisable:**
- The waking truck: a long-nose semi with the driver door open and the faintest glow on the handle
- The jammed highway: four lanes of frozen traffic leading up the ridge to Kindle
- Domino rows of toppled trailers, boxcars and buses; container stacks with wrecks on top
- The derailed freight line crossing the valley, its level-crossing pile-up
- Crushed-car walls and tyre heaps between the stacks
- Hollowed scavenger camps round burn barrels
- The Tow-King's clearing (region boss, Lv 15)
- Kindle's Lantern on the ridge: the only warm light on the horizon

**Gameplay and layout:**
- No PvP. Lv 1-15. Spawn point: the player's own truck cab (one of ~4,000)
- Tutorial taught by terrain: mantle a bus on its side, slide a tilted trailer, jump the flatbed gap, wall-run a derailed boxcar
- First fight: a Paper Shade rises between two buses (block, parry, attack by timing)
- Monsters: Paper Shade 1-5, Rust Rat 2-8, Hollowed Scavenger 5-12, Glass Crow 8-15
- Boss: the Tow-King (Lv 15), a tow truck rebuilt into a crawling scrap giant
- The highway is the critical path north; container stacks and domino rows give vertical routes and vantage points
- Drops: Rusted Bolt, Paper Scrap, Crow Glass, Hollowed Tag (rare), starter gear (Rust Machete, Car-Door Shield, Hi-Vis Vest)

**Light and weather:** Night by default. Cold silver moonlight from the broken moon in the east-south-east throws long shadows across the stacks. Low ash haze pools on the valley floor; the only warm colour comes from Hollowed burn barrels and from Kindle's Lantern on the ridge. A faint white-gold glow of the Wound sits on the north horizon behind Kindle, with the Skyfall Isles as dark shapes above it. Ash storms cut visibility to a few stacks.

**Palette:** `#2C2B2A` Ash floor · `#6B6560` Ash dust · `#8A4A2A` Rust · `#B5651D` Faded orange · `#3F5F7A` Faded blue · `#C9C2B0` Bone paint · `#FFB347` Lantern amber · `#FFF1C1` Wound glow

**Asset kits used in the design:**
- `Environment/Graveyard_of_Trucks (all 21 pieces)`
- `Environment/Underway/Underway_Track_Straight (rail line)`
- `Environment/Kindle (Lantern, shanties, colosseum on the ridge; Barrel_Burn)`
- `Environment/Sky/Sky_Broken_Moon_Fragment_A/B/C`
- `Environment/Skyfall_Isles (distant silhouettes)`
- `Monsters/Graveyard_of_Trucks (Paper_Shade, Rust_Rat, Hollowed_Scavenger, Glass_Crow, The_Tow_King)`
- `Terrain: ash ground, asphalt highway ribbon with lane paint`

**Shots to match:** `01_Graveyard_of_Trucks_A.png`: A - The valley of fallen dominoes, looking north up the dead highway to Kindle's Lantern on the ridge. / `01_Graveyard_of_Trucks_B.png`: B - Player's-eye on the jammed highway: the climb to the ridge and the only light. A Paper Shade waits between two buses.

**Match check:** take a Studio screenshot from the shot A angle at night (`FreezeClock = 1`), open it next to the sheet, and check the landmarks, their directions, the light colours, the density and the mood.

---

### 02 · Kindle: *the only town, round the light that never went out*

**Design sheet:** `Location_Designs/02_Kindle/02_Kindle_DesignSheet.png`  
**Levels:** Haven · **PvP:** Off (duels by mutual request) · **Map:** World origin (0, 0) on the ridge at +120, above the Graveyard of Trucks; Old Babel's towers on the WNW horizon

#### Roblox build recipe
**Centre:** the Lantern at (0, 120, 0) on the ridge crest. The town covers about 900 × 660 studs.
**Terrain:** imported ridge; flatten the top to a ~60-stud plaza around the Lantern; Ground and packed-dirt streets (Ground, colour 92,84,74).
**Layout:**
- **The Lantern** sits on its plinth at the centre of the plaza, with `ModelStreamingMode = Persistent`. The Count window gets a SurfaceGui.
- **Around the plaza:** the Star Shop, Ozzie's Forge (with `Forge_Anvil`, `Forge_Quench_Trough`, `Forge_Workbench` and glowing coals), the Hall of Classes (banners for the 8 open classes and 2 bare hooks), the Lamplighters' hall with `Ledger_Lectern`, the `Noodle_Stall` and the `Bounty_Board`. Put the Bounty Board beside the stairs down to **Kindle Central** station at about (0, 120, 180).
- **The Colosseum of Ash** is in the NE quarter at about (260, ~125, −120), built from `Colosseum_Wall_Straight`/`Curve`, `Gate`, `Stands` and `Brazier` in a ring.
- **The market street** climbs from the south gate (the Graveyard road) up to the plaza, lined with `Market_Stall_Tarp`/`Hood`, crates, barrels and lamp posts every 20-30 studs.
- **Shanty quarters** use the 12-stud-grid shanty kit (`Shanty_Wall_*`, `Roof`, `Deck`, `Stairs`), 1-3 storeys, inside a `Fence_Scrap`/`Fence_Pallet` perimeter with a south gate.
- **NPCs:** Two-Hands Ozzie at the anvil, the Lamplighters, the noodle cook and the Collector (Star Shop), all on their work loops.
**Light:** the `Kindle` preset (a warmer grade). Many small amber lights: the town is the warm heart of a cold world. Old Babel's towers are visible WNW.
**Rules:** a haven, with no PvP (server-side volume). Ash storms can roll over, but the Lantern always shows through.

#### Design intent (from the sheet)
The only town in the Afterworld, built by early Strays around the Lantern, a streetlight that has never gone out. Shanties of corrugated sheet and pallets crowd the ridge top inside a scrap fence; a market street climbs from the Graveyard road to the plaza. Round the Lantern stand the Collector's Star Shop, Two-Hands Ozzie's Forge, the Hall of Classes, the Lamplighters' hall with the Ledger, a noodle stall and the bounty board; the Colosseum of Ash rings the north-west quarter. Kindle is the warm heart of a cold, dark world.

**Landmarks that must be present and recognisable:**
- The Lantern: shows the Count (stars remembered across all servers) and holds the Star Dust bank
- The Star Shop (the Collector), right next to the Lantern; the Fallen Shelf constellation
- Two-Hands Ozzie's Forge: craft, fuse, temper
- The Hall of Classes: choose a class at Lv 10; banners of the eight open classes, two bare hooks
- The Lamplighters' hall: brick fire station, hose-tower lantern, the Ledger of every Stray's name
- The Colosseum of Ash: ranked arenas inside a ring of crushed cars and Jersey barriers
- Noodle stall, bounty and hunting-contract board, scavenger market street
- Shanty quarters and the scrap-fence perimeter with the south gate to the Graveyard road

**Gameplay and layout:**
- Haven: no PvP, duels by mutual request; respawn point and Star Dust bank (deposit at the Lantern)
- Lv 10: choose a class at the Hall of Classes; class switches done here
- Star Shop: consumables, rotating rares, one Historical constellation a day; shelf opens at Lv 50
- Ozzie's Forge: Craft, Fuse (odds shown), Temper
- Lamplighter Contracts and player bounties on the board, paid in Star Dust
- Colosseum of Ash: ranked Even Ground / Open / Pure arenas, Renown and seasons
- Stat presets and constellation loadouts can be swapped anywhere in town

**Light and weather:** The only steady warm light in the world: amber from the Lantern, caged jar lamps on pipe posts, burn barrels, stall lanterns, the forge hearth and the colosseum braziers, all hazed by ash and woodsmoke. Cold silver moonlight from the broken moon in the ESE rims the roofs; the Wound's faint white-gold glow sits on the north horizon. Ash storms roll over the ridge but the Lantern always shows through.

**Palette:** `#4A3B2C` Packed dirt · `#6B6560` Ash grey · `#8A4A2A` Rust sheet · `#9B3B2E` Fire brick · `#C9C2B0` Civic stone · `#2F4A5E` Faded tarp · `#FFB347` Lantern amber · `#FF7A1F` Forge fire

**Asset kits used in the design:**
- `Environment/Kindle (all 33 pieces: Lantern, Star Shop, Ozzie_Forge, Hall_of_Classes, Lamplighters_Hall, Colosseum, shanty kit, stalls, lamps, fences, props)`
- `NPCs (Lamplighter_Female/Male, The_Collector, Two_Hands_Ozzie, Noodle_Stall_Cook)`
- `Environment/Graveyard_of_Trucks (wrecks on the ridge slopes, tyre stacks)`
- `Environment/Skyscrapers/Sky_Skyline_* (Old Babel silhouettes, WNW)`
- `Environment/Skyfall_Isles (distant silhouettes over the Wound)`
- `Environment/Sky/Sky_Broken_Moon_Fragment_A/B/C`
- `Terrain: dirt ridge with packed-ash street and plaza paths`

**Shots to match:** `02_Kindle_A.png`: A - Kindle from the south-east: the Lantern plaza, shanty roofs and the Colosseum of Ash, Old Babel's towers far to the west-north-west. / `02_Kindle_B.png`: B - Player's-eye up the market street to the Lantern: stalls, lamp posts, Lamplighters and Strays. / `02_Kindle_C.png`: C - The Lantern under the broken moon: the Lamplighters' hall and its hose-tower lantern to the left, the Star Shop's awning to the right.

**Match check:** take a Studio screenshot from the shot A angle at night (`FreezeClock = 1`), open it next to the sheet, and check the landmarks, their directions, the light colours, the density and the mood.

---

### 03 · Old Babel: *the sunken megacity*

**Design sheet:** `Location_Designs/03_Old_Babel/03_Old_Babel_DesignSheet.png`  
**Levels:** 15-80 · **PvP:** On (Wilds rules: level-gap protection) · **Map:** Drowned bay west of Kindle, centre (-3500, 1200); the Ash Sea beyond to the west

#### Roblox build recipe
**Centre:** (−3500, −1200). The bay floor is at −45 (Mud) with water at 0, and it opens west through a channel to the Ash Sea.
**Build:**
- **Towers:** stack the modular kits from `Environment/Skyscrapers` (Base → Mid ×N → Top, snapping every 26 studs, as each piece's notes say) and from `Environment/Old_Babel` (13-stud storeys, 24 × 16 bays). Make towers 150-440 tall.
  - Tilt whole towers 5-20° and sink the bases into the water, so lower floors are flooded to the tide band.
  - Use `Sky_Skyline_Tired_Giants`, `Leaning`, `Snapped` and `Flooded` for distant towers. Set 5-6 of them persistent so the skyline reads from Kindle and the Coast.
- **Connections:** `Babel_Crane_Jib_Bridge` and `Babel_Crane_Mast_Segment` as rooftop bridges (sit the walkway on the roofs; its pivot is the hook block, about 9 studs below the walkway). `Babel_Cable_Line` between roofs. The `Babel_Highway_*` elevated highway snaps off in mid-air.
- **Landmarks** (`Environment/Landmarks`):
  - the flooded cathedral and bell tower inside the drowned plaza ramparts (west-centre of the bay)
  - the sunken museum, the drowned stadium, the mall atrium and the grand hotel
  - the fox shrine on a rooftop
  - the twisted Spire with a **blinking red aviation lamp** (Neon red, the only red light)
- **Rooftop clutter:** water tanks, AC units, antennae, billboards with no text. Strays' rooftop campfires are the only warm lights.
- Use `Model.LevelOfDetail = StreamingMesh` on big towers.
**Underway station:** Old Babel, on the east shore at about (−2350, −760), with its lower platforms flooded.
**Light:** the `OldBabel` preset (sea haze). The moon sits ESE above Kindle's tiny amber point, laying a silver path on the water. The Wound glow is NNE.

#### Design intent (from the sheet)
A megacity sunk into a drowned bay. Skyscrapers lean against each other like tired giants, their lower floors flooded to the tide band; an elevated highway snaps off in mid-air. Rooftops are linked by fallen tower-crane jibs and sagging cables, making Old Babel the best movement playground in the game. The flooded Gothic cathedral rises from the water inside the drowned ramparts of an older fortified town; the sunken museum, the drowned stadium, the grand hotel and a tiny rooftop fox shrine hide secret missions.

**Landmarks that must be present and recognisable:**
- The flooded cathedral: west front, collapsed nave vault, and the bell tower whose bell lies in the water (The Siege Bell)
- Drowned plaza ramparts and corner towers of the old fortified town
- Tilted skyscrapers and the Tired Giants leaning crown to crown
- Fallen crane jibs and cable lines bridging the rooftops
- The elevated highway that snaps off in mid-air
- The rooftop fox shrine (The Kitsune), sunken museum (Medusa), drowned stadium (Spartacus)
- The twisted Spire with its still-burning red aviation lamp
- Kindle's Lantern: a tiny amber point on the ESE horizon under the broken moon

**Gameplay and layout:**
- PvP on, Lv 15-80. Movement playground: wall-run, grapple, cross jib bridges and cables between roofs
- Swimming and diving in flooded streets and floors; the sunken bell rings underwater (The Siege Bell)
- Monsters: Faceless Clerk 15-30, Drowned Commuter 20-45, Spire Gargoyle 35-60, Cable Serpent 50-75, Crane Stalker 60-80
- Boss: the Spire Warden (Lv 80), fought down the outside of a falling skyscraper
- Secret missions: Siege Bell (cathedral), fox wedding (shrine), Gorgon gallery (museum), stadium shackles, hotel ballroom, leaning-tower drop
- Drops: Office Ink, Gargoyle Ash, Copper Cable, Faceless Mask (rare), Warden's Keystone

**Light and weather:** Night over black water. The broken moon hangs in the ESE right above the tiny amber point of Kindle, laying a silver path across the flooded streets; towers stand as backlit silhouettes. Low sea haze hugs the water and climbs the lower floors; Strays' rooftop fires are the only warm light. The Wound's white-gold glow and the Skyfall Isles sit on the NNE horizon. Thunderstorms and sunshowers roll in from the Ash Sea.

**Palette:** `#17242A` Bay water · `#3A4A44` Algae band · `#5B5752` Wet concrete · `#C9C2B0` Limestone · `#2E4A55` Dead glass · `#C7A03A` Crane yellow · `#FF3B3B` Aviation red · `#FFB347` Campfire amber

**Asset kits used in the design:**
- `Environment/Old_Babel (crane jib bridges, masts and cabs, highway decks and piers, rooftop props, tower floor modules)`
- `Environment/Skyscrapers (Glass/Brut/Resi/Skel/Deco modular towers; Sky_Skyline_* giants)`
- `Environment/Landmarks/Babel_Flooded_Cathedral_* and Babel_Cathedral_Plaza_*`
- `Environment/Landmarks/Babel_Rooftop_Fox_Shrine, Babel_Sunken_Museum_*, Babel_Drowned_Stadium_*`
- `Missions/Historical/Joan_of_Arc/Sunken_Siege_Bell, Missions/Fable/The_Kitsune/Fox_Shrine`
- `Monsters/Old_Babel (Spire_Gargoyle, Cable_Serpent, Crane_Stalker, Drowned_Commuter, Faceless_Clerk)`
- `Environment/Kindle/Barrel_Burn; Environment/Sky moon; Environment/Skyfall_Isles`
- `Terrain water at z 0 (flooded lower storeys)`

**Shots to match:** `03_Old_Babel_A.png`: A - The drowned city looking ESE from a Stray camp on a rooftop: tilted towers and the Spire silhouetted under the broken moon, black water in the flooded streets. / `03_Old_Babel_B.png`: B - Player's-eye on a rooftop: a fallen crane jib, sagging cables, a water tank and a Spire Gargoyle; the Wound's glow and the Skyfall Isles to the NNE.

**Match check:** take a Studio screenshot from the shot A angle at night (`FreezeClock = 1`), open it next to the sheet, and check the landmarks, their directions, the light colours, the density and the mood.

---

### 04 · The Underway: *the old metro under everything*

**Design sheet:** `Location_Designs/04_The_Underway/04_The_Underway_DesignSheet.png`  
**Levels:** 100-300 · **PvP:** On (Wilds rules) · **Map:** Under the whole map: stations under Kindle, Old Babel, the Coast, the Rootwild, the Glasslands, the Frostbound pass and the Wound's rim

#### Roblox build recipe
**Where:** under everything. Tunnels run 40-150 studs below ground; the Dead Station is 420 deep. Use the 4 lines and 8 stations in Part 2 and the diagram.
**Build:**
- **Carving:** carve tunnel voids in the terrain along each line (FillBlock with Air), then place `Underway_Tunnel_Straight`, `Curve` and `Junction` modules end to end, with `Underway_Track_Straight` inside them.
- **Stations:** each one has `Underway_Platform_Straight` + `Underway_Platform_Stairs` up to the surface, `Underway_Station_Wall_Tiled`, `Underway_Turnstile`, `Underway_Ticket_Machine`, `Underway_Bench`, `Underway_Sign_Hanging` and `Underway_Sign_Line_Map` (no readable text).
- **Trains and fittings:** stopped `Underway_Metro_Carriage` and `Underway_Metro_Cab_Car` units, plus an `Underway_Maintenance_Locomotive`. `Underway_Floor_Grate`, `Underway_Maintenance_Ladder`, and `Underway_Track_Buffer_Stop` at dead ends.
- **Flooding:** at the Coast and Babel stations, put shallow water on the tracks (terrain water in a carved void, or a water Part).
- **The flooded theater** (`Landmarks/Underway_*`, Houdini) branches off a tunnel. One working spotlight is the only light in it.
**Light:** the `Underway` preset (nearly dark). Red emergency lamps (Neon `#FF3B3B` + PointLight Range 18) every 60-80 studs, some flickering. The Last Train boss's ghost-blue glow (`#A9C8FF`). Players' lanterns matter here.
**Encounters:** Tunnel Rat Swarm, Echo Bat, Signal Wraith, Train Ghoul, Stationmaster; the boss is The Last Train (fight on, inside and on top of it).

#### Design intent (from the sheet)
The old metro network: dark, fast, and full of Forgotten. Tiled stations sit dead under every region, their trains stopped with the doors jammed open, linked by bored tunnels that are the quickest way between regions if you know the lines. Moonlight leaks down vent shafts, Strays leave lanterns on the benches, and somewhere a ghost train still runs: the Last Train. Off the lines lie stranger places: an old computing hall and a flooded Victorian theater with one working spotlight.

**Landmarks that must be present and recognisable:**
- Dead stations: tiled walls, island pillars, stairs to the surface, turnstiles, line maps
- Stopped metro trains with their doors jammed open
- Bored tunnels and cut-and-cover junctions with one emergency lamp still burning
- The Last Train: a silver-blue ghost locomotive and carriage (region boss)
- The flooded Victorian theater: torn curtains, drowned stalls, one working spotlight on a pair of handcuffs (Locked In)
- The old computing hall with the brass engine (Note G)
- The dead station at the deepest point of the network (The Thirteen Chambers)

**Gameplay and layout:**
- PvP on, Lv 100-300. Fast travel between regions along the lines (title: Conductor for walking every line)
- Tight, dark corridors: stealth routes, ambushes from carriages and refuge recesses under the platform edge
- Monsters: Tunnel Rat Swarm 100-150, Echo Bat 120-180, Signal Wraith 160-230, Train Ghoul 200-270, Stationmaster 250-300
- Boss: the Last Train (Lv 300), fought on, inside and on top of the ghost train
- Secret missions: Locked In (theater), Note G (computing hall), Thirteen Chambers, the Pied Piper's ticket machine, Sun Tzu, John Henry's tunnel
- Drops: Tunnel Fur, Signal Coil, Ticket Stub, Stationmaster's Watch (rare), Last Train Bell

**Light and weather:** No sky. Near-black with dusty haze: thin cold moonlight shafts through surface vent grates, red emergency lamps, and Strays' amber lanterns left on benches. The Last Train floods its tunnel with silver-blue ghost light. In the flooded theater a single amber followspot cuts through the dust onto the stage, reflected in the black water of the stalls.

**Palette:** `#2B2A28` Soot concrete · `#8D8778` Cream tile · `#2F5A46` Tile band · `#6E7378` Stainless · `#3A1A18` Theater velvet · `#A9C8FF` Ghost blue · `#FF3B3B` Emergency red · `#FFB347` Lantern amber

**Asset kits used in the design:**
- `Environment/Underway (platforms, tiled walls, tracks, tunnels, metro cab car and carriages, stairs, signs, benches, turnstiles, ticket machines, ladder, grates, maintenance loco)`
- `Environment/Landmarks/Underway_Flooded_Theater_* (stage, proscenium, stalls, balcony)`
- `Missions/Historical/Houdini (Stage_Handcuffs, Water_Torture_Cell, Forgotten_Spirit_Medium)`
- `Monsters/Underway (The_Last_Train_Locomotive/Carriage, Stationmaster, Signal_Wraith, Train_Ghoul, Echo_Bat, Tunnel_Rat_Swarm)`
- `Blockout boxes: station ceiling, pillars, headwall, theater shell`

**Shots to match:** `04_The_Underway_A.png`: A - The dead station under Kindle: tiled platforms, a stopped metro train, Strays' lanterns and the silver-blue light of the Last Train in the north tunnel. / `04_The_Underway_B.png`: B - Player's-eye on the platform: the stalled carriage, a tunnel rat swarm, a Stray's lantern and the red emergency lamp down the line. / `04_The_Underway_C.png`: C - The flooded theater: one working spotlight on a pair of handcuffs, centre stage (Locked In).

**Match check:** take a Studio screenshot from the shot A angle at night (`FreezeClock = 1`), open it next to the sheet, and check the landmarks, their directions, the light colours, the density and the mood.

---

### 05 · The Rootwild: *a forest grown over a city*

**Design sheet:** `Location_Designs/05_The_Rootwild/05_The_Rootwild_DesignSheet.png`  
**Levels:** 40-150 · **PvP:** On · **Map:** EAST OF KINDLE · MAP (3800, 800) · WORLD TREE AT (4200, 1200)

#### Roblox build recipe
**Centre:** (3800, −800). The forest floor is at +40 to +70; the canopy is at +230 to +330.
**Build:**
- **Giant trees:** stack `Rootwild_Giant_Trunk_Section_A` / `_B_Branch` ×N on a `Rootwild_Giant_Trunk_Root_Flare`, topped with `Rootwild_Giant_Trunk_Crown_Fork` and `World_Tree_Canopy_Cluster`s, every 60-120 studs. The trees must stand taller than the overgrown towers between them (`Rootwild_Overgrown_Building_Shell` + `_Top`, `Rootwild_Root_Wrapped_Building`, `Sky_Skyline_Overgrown`).
- **The canopy highway:** at +200 above the ground, following the Kindle→World Tree highway line ((0,0)→(4200,−1000) in X, Z). Use `Rootwild_Canopy_Highway_Deck`, `Rootwild_Canopy_Highway_Deck_Broken` and `Rootwild_Highway_Support_Branch`, plus `Rootwild_Branch_Platform`s to step on and off.
- **The World Tree** at (4200, ~70, −1200), about 900 tall: `World_Tree_Root_Base`, several `World_Tree_Great_Root`s, `World_Tree_Trunk_Section`s stacked with **24° of yaw per section**, `World_Tree_Lowest_Branch` (the Nine Nights hang point), `World_Tree_Crown_Bough`s and `World_Tree_Canopy_Cluster`s, plus the `World_Tree_Root_Well`. Its crown silhouette is persistent.
- **The floor:** `Rootwild_Fern_Cluster`, `Rootwild_Undergrowth_Cluster`, `Rootwild_Fallen_Log_Fungus`, `Rootwild_Fungus_Shelf_Cluster`, `Rootwild_Hanging_Vines` and `Rootwild_Hanging_Roots`, plus mist. Lantern Moths (glowing) drift.
- **Landmarks:** the covered bridge (`Missions/Fable/The_Headless_Horseman/Covered_Bridge` on `Rootwild_Covered_Bridge_Abutment`s), `Rootwild_Old_Churchyard_Chapel` / `_Wall` / `_Wall_Gate` with nine graves, `Rootwild_Grandmothers_Cottage` at the end of the overgrown path, `Rootwild_Ruined_City_Gate` (Boudica) and `Rootwild_Narrow_Bridge_Span` / `_End` (Tomoe Gozen).
**Light:** the `Rootwild` preset. Thick haze and a darker floor; moonlight only in canopy gaps. The Wound glow is NNW, and Kindle's Lantern is a tiny point to the west.

#### Design intent (from the sheet)
A forest has swallowed an old-world city. Giant trees, stacked from Rootwild trunk sections, stand 350-460 studs tall, taller than the skyscrapers they grew through. A cracked highway still runs through the branches 200 studs up. It rests on support boughs, is snapped at a parkour gap, and its lanes are now moss, ferns and wrecks. Below, the city floor lies under mist: root-wrapped storeys, overgrown towers and the old main road running downhill to a ruined city gate. At the heart stands the World Tree, about 850 studs tall and visible from anywhere in the region. Lantern Moths are the only warm light in the canopy.

**Landmarks that must be present and recognisable:**
- The World Tree: the region's heart, ~850 studs, great roots and the Nine Nights well
- The Canopy Highway, 200 studs up, with its snapped gap and fallen deck
- Overgrown skyline towers gripped by roots, crowned with trees
- The old main road and the Ruined City Gate at the bottom (The Chariot Wheel)
- The covered bridge where the headless rider crosses at midnight
- The old churchyard: chapel, lych-gate and nine graves
- Grandmother's cottage at the end of the overgrown path (Through the Woods)
- The flooded clearing with the beached rowboat (The Late Duel)

**Gameplay and layout:**
- Two layers: the forest floor (streets, ruins, roots) and the canopy highway 200 studs up, linked by branch platforms, hanging roots and climbable trunks
- Highway gap of ~20 studs: a parkour jump or grapple, with the fallen deck section as a scramble route
- Branch platforms (trunk-section stubs) make walkable routes between trunks 60-160 studs up
- Thorn Wolves patrol the highway, Barkback Boars the main road, Lantern Moths the canopy, Paper Dryads the churchyard, Root Hollowed the ruins
- Missions: The Chariot Wheel (main road to the gate), The Late Duel (rowboat), the Headless Horseman (bridge and churchyard), Through the Woods (cottage), Nine Nights (World Tree)
- Long sightlines along the highway favour ranged PvP; the misty floor favours ambushes

**Light and weather:** Night by default: black starless sky, the broken moon low in the ESE lighting the east faces of the trunks. Ground mist pools 0-190 studs deep, so from the highway the forest floor drops away into haze. The white-gold Wound glow and the Skyfall Isles show NNW through gaps in the canopy. Warm light comes only from Lantern Moths and the one lit window of grandmother's cottage; the Paper Dryads give off silver-blue. Weather: ash storms, rare sunshowers.

**Palette:** `#3F5230` Moss · `#5A4A3A` Bark · `#8A8C80` Lichen · `#9AA4B2` Floor mist · `#07080D` Night sky · `#FFC76B` Moth amber · `#9CC7FF` Dryad blue · `#FFF1C1` Wound gold

**Asset kits used in the design:**
- `Environment/Rootwild (trunks, crown forks, branches, highway deck + support boughs, World Tree kit, roots, vines, undergrowth)`
- `Environment/Skyscrapers (Sky_Skyline_Overgrown, Resi/Deco/Brut/Glass/Skel stacks)`
- `Environment/Landmarks (Rootwild_Ruined_City_Gate; bridge, churchyard and cottage modules are placed in the script's shot C)`
- `Environment/Graveyard_of_Trucks (bus, cabs, trailer, crushed cars as wrecks)`
- `Environment/Sky, Environment/Skyfall_Isles (moon, horizon isles)`
- `Monsters/Rootwild (Lantern Moth, Thorn Wolf, Barkback Boar, Root Hollowed)`
- `Missions/Fable/The_Headless_Horseman (Covered_Bridge, Churchyard_Grave: script shot C)`

**Shots to match:** `05_The_Rootwild_A.png`: A: the canopy highway, 200 studs up, between giant trunks. The World Tree rises beyond (centre-left, in haze), Wound glow NNW, moonlight from the ESE. / `05_The_Rootwild_B.png`: B: player's eye on the old main road. Ferns, Lantern Moths and root-wrapped ruins, giant trunks fading into the floor mist.

**Match check:** take a Studio screenshot from the shot A angle at night (`FreezeClock = 1`), open it next to the sheet, and check the landmarks, their directions, the light colours, the density and the mood.

---

### 06 · The Drowned Coast: *where the suburbs went under the Ash Sea*

**Design sheet:** `Location_Designs/06_The_Drowned_Coast/06_The_Drowned_Coast_DesignSheet.png`  
**Levels:** 60-200 · **PvP:** On · **Map:** FAR WEST · MAP (-6500, -500) · ASH SEA TO THE WEST, OLD BABEL NE

#### Roblox build recipe
**Centre:** (−6500, 500). A low plain at −8 to +12 with water at 0, so streets are flooded knee- to roof-deep. The Ash Sea is to the west.
**Build:**
- **Suburbs:** a grid of drowned suburban streets made of `Drowned_Coast_Flooded_House_A`, `_B_Tilted` and `_Roof`, plus `Drowned_Coast_Flooded_Porch`, `Drowned_Coast_Picket_Fence_Section` / `_Picket_Fence_Broken` and `Drowned_Coast_Half_Sunk_Car`. Leave tide lines and waterline stains visible.
- **The dead lighthouse** on the SW headland at (−7720, ~20, 2420), stacked from `Drowned_Coast_Lighthouse_Tower_Base`, `_Tower_Upper` and `_Lantern_Room`, with the `_Lens`. The lens **turns but casts no light**, so rotate it with a script and add no light.
- **The broadcast tower** on the +265 hill at (−5560, 265, 1520), made of `Drowned_Coast_Broadcast_Tower_Base`, `_Segment` ×N and `_Top` (with the emergency siren).
- **Waterfront:** `Drowned_Coast_Pier_Section` / `_Pier_End`, `Drowned_Coast_Channel_Buoy`, and `Drowned_Coast_Beached_Rowboat` with its `_Rowboat_Oar`.
- **Coast landmarks:** Cleopatra's flooded palace (pylon gate, colonnade, throne hall), King Arthur's ruined plaza and plinth, Nzinga's flooded mansion, Tesla's power-station turbine hall, and the Ogre Island fortress gate (`Landmarks/Coast_*`).
**Light:** the `Coast` preset. Old Babel's tilted towers on the NE horizon (persistent), the Wound glow NE, thunderstorms off the Ash Sea, and drifting ash on the water.

#### Design intent (from the sheet)
The grey Ash Sea has come in over an old-world suburb. Rows of clapboard houses stand half underwater along drowned streets. Porches, picket fences, traffic lights and nose-down cars break the surface, and some houses are sunk to the roof. A rocky headland to the north-north-west carries the lighthouse, which still turns but casts no light. East of the flooded grid the land rises into hills, with a flooded power station on the shore and the old broadcast tower on the highest hill. Out to sea are a drowned palace and Ogre Island's fortress. Old Babel's tilted towers stand on the north-east horizon.

**Landmarks that must be present and recognisable:**
- The lighthouse on the headland: turns, casts no light (Wardenclyffe: lamp room in a thunderstorm)
- The broadcast tower on the hills with its emergency siren (sound it three times)
- The flooded suburb: drowned street grid of half-sunk houses
- The pier below the lighthouse
- The drowned palace in the shallows (The Carpet: throne-room steps)
- The flooded power station on the shore (end of Wardenclyffe)
- Ogre Island fortress, far out in the Ash Sea
- Old Babel's tilted towers on the NE horizon

**Gameplay and layout:**
- Wade-and-climb traversal: knee-deep streets, swim channels between rows, walkable roofs and porches as islands
- Roofs, chimneys and power-line poles make a parkour route across the grid; the pier and headland are the high ground to the NNW
- Ash Crabs nest in half-sunk cars, Diver Hollowed and Kelp Horrors in the deep streets, Tide Wraiths in the fog, Lighthouse Echoes at the headland
- Boss: the Deep Crab Queen burrows under the flooded streets
- Missions: Wardenclyffe (lighthouse lamp room, power station), the broadcast tower siren, The Carpet (drowned palace)
- PvP on: open water exposes swimmers, so fights happen roof to roof

**Light and weather:** Night: black starless sky, the broken moon in the ESE behind the hills, so the houses and lighthouse are side-lit from the right. Sea fog lies flat on the water and drifting ash falls everywhere. The Wound's white-gold glow and the Skyfall Isles silhouettes are NE, over the hills and next to Old Babel. The lighthouse lamp is dark; warm light comes only from one lantern on the pier and a few windows where someone still lives. Weather: thunderstorms over the sea, ash storms.

**Palette:** `#40464A` Ash Sea · `#6E6A62` Wet ash · `#C9C4B8` Clapboard · `#8A4A3A` Rust brick · `#9BA2AA` Sea fog · `#FFB347` Lamp amber · `#39E6FF` Drowned glow · `#FFF1C1` Wound gold

**Asset kits used in the design:**
- `Environment/Drowned_Coast (flooded houses, roofs, porches, fences, sunk cars, buoys, pier, lighthouse, broadcast tower, rowboat)`
- `Environment/Landmarks (Coast palace gate/colonnade/throne hall, power station turbine hall, Ogre Island gate)`
- `Environment/Skyscrapers (Old Babel skyline towers on the NE horizon)`
- `Environment/Kindle (Lamp_Post_Traffic as dead drowned street lights)`
- `Missions/Historical/Tesla (White_Pigeon on the lamp-room railing)`
- `Environment/Sky, Environment/Skyfall_Isles (moon, horizon isles)`
- `Monsters/Drowned_Coast (Ash Crab, Diver Hollowed, Kelp Horror, Tide Wraith, Lighthouse Echo)`

**Shots to match:** `06_The_Drowned_Coast_A.png`: A: the flooded suburb looking NNE. The lighthouse headland is on the left; the broadcast tower, Old Babel's tilted towers and the Wound's glow (with the Skyfall Isles) are over the hills to the right. One window still lit. / `06_The_Drowned_Coast_B.png`: B: player's eye, wading a drowned street of half-sunk houses toward the dark lighthouse. Nose-down cars, fences and ash fall. / `06_The_Drowned_Coast_C.png`: C: the lighthouse that turns but casts no light, on its rocky headland. A Lighthouse Echo keeps the door.

**Match check:** take a Studio screenshot from the shot A angle at night (`FreezeClock = 1`), open it next to the sheet, and check the landmarks, their directions, the light colours, the density and the mood.

---

### 07 · The Glasslands: *a desert turned to glass by falling stars*

**Design sheet:** `Location_Designs/07_The_Glasslands/07_The_Glasslands_DesignSheet.png`  
**Levels:** 150-400 · **PvP:** On · **Map:** NORTH-EAST · MAP (4500, 6000) · THE WOUND CLOSE TO THE WNW

#### Roblox build recipe
**Centre:** (4500, −6000). A raised plateau at +180 to +260.
**Build:**
- **Terrain:** Glacier (the glass) with Salt at the edges. Optionally add a `MaterialVariant` in MaterialService for Glacier with a glassier, more reflective look.
- **Glass dunes and spires:** `Glasslands_Mirror_Dune_A` / `_B`, `Glasslands_Glass_Spire_Tall`, `Glasslands_Glass_Spire_Cluster` and `Glasslands_Glass_Shard_Field` scattered across the plateau.
- **Star-impact craters:** at map (3300,5000), (5600,6700), (4300,7400), (6600,5200), (2900,7000) and (5200,4600), with `Glasslands_Star_Impact_Fulgurite` and `Glasslands_Star_Impact_Splash`.
- **Buried ruins** poke out of the glass: `Glasslands_Buried_Car_Roof`, `_Buried_Road_Sign` and `_Buried_Columns`.
- **Landmarks:** Scheherazade's half-buried palace (`Glasslands_Buried_Palace_Dome` / `_Iwan` / `_Throne_Room`) with one burning brazier, `Glasslands_Hall_of_Two_Truths_Bay` + `_Buried_Temple_Pylon`, `Glasslands_Buried_Pyramid_Tier`, and Mansa Musa's `Glasslands_Mudbrick_Library_*` and `Glasslands_Golden_City_Gate`. The golden-city **mirage** is a distant semi-transparent model that fades as you approach.
**Light:** the `Glasslands` preset (high glare). Mirrored glints under the moon; the Wound glow is **WNW**. Weather: glass rain and sandstorms that hide whole squads.

#### Design intent (from the sheet)
Where stars fell, the desert melted and set as glass. Crescent dunes are fused into mirror-smooth slopes, and the troughs between them hold mirror flats that double the sky. Glass spires up to 200 studs tall stand everywhere, and fresh impact sites still hold specks of starlight. Old-world ruins stick out of the glass: a skyscraper half-drowned in a slumped glass flow, toppled towers, a buried highway with its painted starting line. A stepped pyramid and a half-buried palace with a blue onion dome sit in the dunes. Sun-bleached caravan posts mark the route across, and the mirage of a golden city floats on the horizon.

**Landmarks that must be present and recognisable:**
- The half-buried palace: blue onion dome, iwan portal, throne room under the dune
- The fused tower: a skyscraper drowned in a slumped flow of glass
- The mirage of the golden city (it becomes real at the end of the caravan route)
- The caravan route of sun-bleached posts (Mansa Musa)
- The buried highway with the faded starting line and the Forgotten hare (The Tortoise)
- The buried stepped pyramid and the black-glass temple pylon
- Star impact sites: fulgurites still flecked with starlight
- Mirror flats and spire forests

**Gameplay and layout:**
- Open dune sea with long sightlines: mirror slopes are fast slides, slip faces are cover
- Spire forests and fused ruins are the only hard cover; the palace and pyramid are the PvP strongholds
- Sandstorms cut visibility to tens of studs; glass rain is an ambient weather state
- Glass-backed Wolves hunt in packs on the crests; Shard Golems at impact sites; Mirage Stalkers along the caravan route; Sand Leviathan Hatchlings under the dunes
- Boss: the Mirror Sphinx (riddles mid-fight)
- Missions: Mansa Musa's caravan route, The Tortoise (starting line), Archimedes (glass harbour)

**Light and weather:** Night: the broken moon hangs ESE over the dunes, and the mirror glass throws its light back in long specular streaks; seen from the other side the dunes are bright and front-lit. The Wound is close to the WNW, a strong white-gold glow with the Skyfall Isles above it. Fulgurite cores give off starlight. Warm light only from a brazier in the palace iwan and the hot glow of Glass-backed Wolves. Weather: glass rain (thin silver streaks) and sandstorms, a low warm dust haze that hides whole squads.

**Palette:** `#C3C6C0` Fused glass · `#9FA6A9` Mirror flat · `#6F7473` Shadow glass · `#B3A690` Dust haze · `#3D6F9E` Dome tile · `#FFD59A` Mirage gold · `#FFB347` Ember · `#FFF1C1` Starlight

**Asset kits used in the design:**
- `Environment/Glasslands (mirror dunes, spires, shard fields, impacts, buried car, columns, road sign)`
- `Environment/Landmarks (buried palace, pyramid tier, temple pylon, golden city as mirage)`
- `Environment/Skyscrapers (Sky_Skyline_Glass_Fused and buried skyline towers)`
- `Missions/Historical/Mansa_Musa (Caravan_Post)`
- `Missions/Fable/The_Tortoise (Finish_Line, The_Hare, Broken_Highway_Sign)`
- `Environment/Sky, Environment/Skyfall_Isles (moon, horizon isles)`
- `Monsters/Glasslands`

**Shots to match:** `07_The_Glasslands_A.png`: A: looking ESE into the broken moon over spire forests and fused flats. The half-buried palace with its brazier is centre, the golden-city mirage on the left horizon, glass rain falling. / `07_The_Glasslands_B.png`: B: player's eye on the buried highway, past the faded starting line, the road sign and the spires, WNW toward the Wound's close glow and the Skyfall Isles. / `07_The_Glasslands_C.png`: C: the half-buried palace. Iwan portal and blue dome against the broken moon, a brazier still burning in the arch, a caravan post in front.

**Match check:** take a Studio screenshot from the shot A angle at night (`FreezeClock = 1`), open it next to the sheet, and check the landmarks, their directions, the light colours, the density and the mood.

---

### 08 · The Frostbound Reach: *frozen mountains under the aurora*

**Design sheet:** `Location_Designs/08_The_Frostbound_Reach/08_The_Frostbound_Reach_DesignSheet.png`  
**Levels:** 250-600 · **PvP:** On · **Map:** NORTH-WEST · MAP (-4500, 6500) · THE WOUND TO THE ENE

#### Roblox build recipe
**Centre:** (−4500, −6500). Mountains rise to +1650; the pass is at +520.
**Build:**
- **Terrain:** Snow, Rock on steep slopes, and Ice flats. Carve **the narrow pass** at (−3050, 520, −5150) as a canyon, and line it with `Frostbound_Frozen_Helmet_Wall` and `_Cluster`.
- **The crashed sky-ship** at (−3950, ~600, −7050): `Frostbound_Sky_Ship_Hull_Bow` / `_Midship` / `_Stern` (they join every 34 studs), `_Deck_Section`, `_Broken_Mast`, `_Wheel_Helm` and `_Rigging`. Captain Hoarfrost's arena is on the deck.
- **The abandoned observatory** on the highest peak at (−4740, 1650, −8600): `Frostbound_Observatory_Base`, `_Dome` and `_Telescope`, and the **`_Dusty_Chair` and `_Thermos`**. It's a red herring; there's nothing else there.
- **Dressing:** `Frostbound_Snowy_Pine_Tall` / `_Small`, `Frostbound_Ice_Spike_Cluster`, `Frostbound_Frozen_Ice_Fall` and `Frostbound_Frozen_Rock_Outcrop`, plus the "bowling" thunder glen. Landmarks: `Reach_Snow_Queen_Palace_*`, `Reach_Snowbound_Palace_*` (Rasputin) and `Reach_Old_Mill`.
**Light:** the `Frostbound` preset (cold tint). At night, the **aurora** (green, silver and violet Beams). The Wound glow is **ENE**, and the Skyfall Isles are visible from the peak.

#### Design intent (from the sheet)
The highest ground in the world: snow peaks, ice falls and pine valleys. A sky-ship crashed on the glacier shelf below the western shoulder. Its hull broke in three along a furrow of shattered ice, and its captain still stands at the wheel. East of the shelf, a narrow pass cuts between two ridges, its walls and floor packed with hundreds of frozen helmets and spears. Beyond it rises the highest peak, carrying the abandoned observatory: a dome that looks like the game's greatest secret and holds only a dusty chair, a telescope and a thermos. Old-world ruins (a frozen tower, a snowbound palace, a mill) lie half-buried in the valleys.

**Landmarks that must be present and recognisable:**
- The abandoned observatory on the highest peak (the Night-Shift Thermos)
- The crashed sky-ship on the glacier shelf, Captain Hoarfrost at the wheel
- The narrow pass of frozen helmets (Leonidas: stand still through an ash storm)
- The frozen elephant skeleton at the base of the Reach (Hannibal)
- The snowbound palace ruin and its cellar (The Cellar)
- The old mill by the frozen stream (Guess My Name)
- The frozen skyline tower in the valley
- The great lake and the glen where thunder sounds like bowling (off-shot)

**Gameplay and layout:**
- Vertical region: the valley floor, the glacier shelf with the ship, the pass, then a long climb to the peak
- The pass is a choke point a few players wide: PvP ambushes from the rims, Frozen Legionaries on the floor
- The wreck is a climbable arena: rigging, broken mast, quarterdeck; boss Captain Hoarfrost (Lv 600) at the wheel
- Rimehorn Rams on ledges, Aurora Foxes at night, Ice Wraiths over the snowfields, Avalanche Golems on the high slopes
- The observatory is a deliberate red herring: empty except the chair and the thermos (Night Shift title)
- Missions: Leonidas (pass), Hannibal (elephant), The Snow Queen (great lake), Rip Van Winkle (glen), The Cellar

**Light and weather:** Night with aurora (only here): green and silver curtains fold across the northern and eastern sky. The broken moon in the ESE and the Wound's white-gold glow in the ENE rise behind the peak's shoulder, so the hero view looks east into all three lights. Cold blue haze fills the valleys. Warm light only from a Strays' campfire in the lee of the wreck. Rime-glow from Frozen Legionaries and Captain Hoarfrost. Weather: aurora, thunderstorms, ash storms, light snow.

**Palette:** `#DFE5EA` Snow · `#9AA8BC` Cold haze · `#34312E` Rock · `#6A4A32` Ship timber · `#BFF4FF` Rime glow · `#6BFFC8` Aurora green · `#C9D6FF` Aurora silver · `#FF9A3C` Campfire

**Asset kits used in the design:**
- `Environment/Frostbound_Reach (sky-ship hull, mast, rigging, helm, observatory, helmet walls, pines, ice)`
- `Environment/Landmarks (Reach_Old_Mill, snowbound palace facade and cellar entrance)`
- `Environment/Skyscrapers (Sky_Skyline_Frozen)`
- `Missions/Historical/Leonidas (Frozen_Broken_Helmets, Broken_Helmet)`
- `Missions/Historical/Hannibal (Frozen_Elephant_Skeleton)`
- `Environment/Kindle (Fence_Scrap at the Strays' camp)`
- `Environment/Sky, Environment/Skyfall_Isles (moon, horizon isles)`
- `Monsters/Frostbound_Reach`

**Shots to match:** `08_The_Frostbound_Reach_A.png`: A: east across the glacier shelf. The crashed sky-ship's broken hull and mast, Captain Hoarfrost and a Strays' campfire, under the aurora, with the pass ridges and the peak beyond. / `08_The_Frostbound_Reach_B.png`: B: player's eye in the narrow pass. Ice walls studded with frozen helmets and spears, helmets underfoot, ice spikes, Frozen Legionaries ahead, the peak at the end. / `08_The_Frostbound_Reach_C.png`: C: the abandoned observatory near the summit, under the aurora, with the Wound's glow and the Skyfall Isles on the ENE horizon and an Ice Wraith overhead.

**Match check:** take a Studio screenshot from the shot A angle at night (`FreezeClock = 1`), open it next to the sheet, and check the landmarks, their directions, the light colours, the density and the mood.

---

### 09 · The Wound: *Where the first star fell*

**Design sheet:** `Location_Designs/09_The_Wound/09_The_Wound_DesignSheet.png`  
**Levels:** 500–1,200 · **PvP:** Deadzone · **Map:** Far north, map (0, 7500) · Skyfall Isles above, Endless Descent below

#### Roblox build recipe
**Centre:** (0, −350, −7500). The rim is radius 1150 with its crest at +280; the floor is radius 650 at −350; the central pit is the Descent shaft.
**Build:**
- **Terrain:** imported (Basalt rim, CrackedLava floor, Slate apron).
- **Rim and floor:** `Wound_Crater_Rim_Segment_A` / `_B` around the rim (glowing veins); `Wound_Glowing_Fissure_Straight` / `_Branch` **radiating down the walls and converging on the centre**; `Wound_Star_Fused_Rubble` and `Wound_Crater_Debris` everywhere. The Smith's `Landmarks/Wound_Volcanic_Forge_Hall` sits in the crater wall. The snapped highway enters from the south rim.
- **The Crater Heart arena** at the centre (boss, Lv 1,200): a fused-rubble ring with a column of starlight (a Neon cylinder with a transparency gradient, or Beams).
- **Updraft columns** (`Skyfall_Updraft_Column_Emitter` + vertical light Beams + a lift force zone) carry players up to the Skyfall Isles at Lv 900+.
- **Wound Rim station** at about (380, ~280, −6280).
**Light:** the `Wound` preset (white-gold haze, strong bloom). The fissures are the light source: brighter toward the centre, never a uniform white web. It's a deadzone with doubled rewards and thick monster spawns.

#### Design intent (from the sheet)
The crater where the first star fell, still glowing white-gold ten thousand years later. Monsters spawn thick here and rewards are doubled. A glassy rim veined with light rings a bowl of star-fused rubble and the scorched bones of the old world (girders, skeleton towers, a highway snapped off at the edge); glowing fissures run down the walls and converge on the Crater Heart, the still-beating core of the first fallen star. Its column of starlight lights the undersides of the Skyfall Isles floating overhead, and the Endless Descent opens beneath it at Lv 1,500.

**Landmarks that must be present and recognisable:**
- The Crater Heart: region boss arena at the centre, ringed by star-fused rubble
- The glowing rim: glassy ridges veined with white-gold fissures, seen from every region's north horizon
- Radial fissures running down the walls to the heart (natural paths and danger lines)
- The snapped highway at the south rim, the classic way in
- Updraft columns on the floor lifting players to the Skyfall Isles
- The reflecting pool (secret: Turn Your Face Back, 3:12 AM)
- The smooth stone egg on a rim boulder (secret: Havoc)
- Underway station at the Wound's rim; the Endless Descent's mouth below

**Gameplay and layout:**
- Deadzone: no rules, death drops 100% of carried Star Dust and materials; rewards doubled
- Monsters: Starburnt Hollowed 500–700, Myth Engine Drone 600–850, Crater Wyrm 750–950, Unwritten Knight 900–1,100, Ink Behemoth 1,000–1,200
- Boss: The Crater Heart (Lv 1,200), trophy Heart of the Crater; drops Craterheart, Bulwark of the Wound, Ember-Grip Gloves
- Materials: Starburnt Ash, Myth Gear, Unwritten Ink; rare Crater Heartstone
- Spawn density rises toward the heart; fissures mark the fast but exposed routes down
- Updraft columns lift players to the Skyfall Isles (Lv 900+); the Endless Descent opens beneath at Lv 1,500
- Secrets: Havoc (egg, 72 strikes), Turn Your Face Back (pool), the Forge-God's trial; Reaper class: 999 kills in one night without dying
- Thrown from Heaven: fall from the highest Skyfall Isle to the crater floor and survive

**Light and weather:** Night. The Wound is its own light source: white-gold fissures brightening toward the centre and the Crater Heart's column of starlight rising through warm ash haze, under-lighting the Skyfall Isles. The broken moon (ESE) adds a cold grey rim. Ash Storms cut visibility to a few dozen studs; during Starshowers streaks fall toward the crater.

**Palette:** `#0F0E0E` Crater black · `#3A302A` Scorch · `#5A4636` Star-glass · `#A39A8C` Ash haze · `#FFF1C1` White-gold · `#FFF8E0` Starlight · `#FF5A1F` Ember · `#6A5ACD` Ink

**Asset kits used in the design:**
- `Environment/The_Wound`
- `Monsters/The_Wound`
- `Environment/Skyfall_Isles`
- `Environment/Old_Babel (Highway_Deck_Broken / Straight, Highway_Pier)`
- `Environment/Skyscrapers (Sky_Skel_*)`
- `Environment/Sky (broken moon)`
- `NPCs (Lamplighters as player-scale figures)`
- `scene_kit terrain: crater + glow`

**Shots to match:** `09_The_Wound_A.png`: A · From the south rim at night: the glowing bowl, fissures converging on the Crater Heart, the Skyfall Isles above. / `09_The_Wound_B.png`: B · Player's eye on the crater floor: a hunting pack between you and the heart. / `09_The_Wound_C.png`: C · The Crater Heart's arena: fused-rubble ring, starlight column, isles overhead.

**Match check:** take a Studio screenshot from the shot A angle at night (`FreezeClock = 1`), open it next to the sheet, and check the landmarks, their directions, the light colours, the density and the mood.

---

### 10 · The Skyfall Isles: *Held up by the gravity of fallen stars*

**Design sheet:** `Location_Designs/10_The_Skyfall_Isles/10_The_Skyfall_Isles_DesignSheet.png`  
**Levels:** 900–2,000 · **PvP:** Deadzone · **Map:** Far north, 300–1,500 studs above the Wound (0, 7500)

#### Roblox build recipe
**Where:** floating 1,100-2,300 studs above the Wound (centre X 0, Z −7500).
**Build:**
- **Isles:** `Skyfall_Floating_Isle_Small`, `Medium` and `Large` plus `Skyfall_Floating_Road_Chunk`, arranged in 3-4 tiers. Rotate and offset them so there are clear grapple lines.
- **Connections:** chains between isles (`Skyfall_Chain_Span_Segment` + `Skyfall_Chain_Mooring_Bracket`), grapple anchors (`Skyfall_Grapple_Anchor_Point`), and updraft columns (`Skyfall_Updraft_Column_Emitter`) linking the tiers.
- **Background isles:** the isles have props built in (lamps, guard rails), so don't scale them more than about 3×. For huge background isles, use bare `rock` blobs or low-detail silhouettes in `Horizon`.
- **The Throne Room of the Twelve** on the highest isle (`Skyfall_Throne_Room_of_the_Twelve`), plus `Skyfall_Jade_Palace_*`, `Skyfall_Cloud_Castle_Gate` and `Skyfall_Labyrinth_Debris_Wall` on their own isles. **The Star-Eater** (a sky-whale boss) patrols a loop around the tiers.
- **Visibility:** make a low-detail copy of the main isles persistent in `Horizon`, so every region sees their silhouettes above the Wound glow.
**Light:** the `Skyfall` preset (thin air, less haze). The Wound glows below; the moon is ESE. Falling means fall damage or death (GDD fall rules).

#### Design intent (from the sheet)
Islands of debris (rock fused with snapped highway, street lamps and the corners of ruined buildings) floating above the Wound, held up by the leftover gravity of fallen stars. They are reached by updraft columns and grapple, and the glowing crater is always somewhere below. Isles stack in loose tiers joined by giant mooring chains; the higher you climb, the bigger the isles and the stronger the monsters, up to the highest isle and its throne room. This is vertical PvP at its most dangerous.

**Landmarks that must be present and recognisable:**
- The highest isle, crowned by the Throne Room of the Twelve (God Tier secret)
- The floating Jade Palace (Havoc, The Monkey King)
- The Cloud Castle gate (Jack and the Beanstalk)
- Updraft columns: stardust vents rising from the rim and between tiers
- Grapple anchor points: iron eye-bolts ringed in silver-blue
- Giant rusted mooring chains spanning the gaps
- Snapped highway spans with guardrails, lamps that still stand
- The Wound's light column, always below

**Gameplay and layout:**
- Deadzone: death drops 100% of carried Star Dust and materials; rewards doubled
- Traversal: updraft columns (force volume + particles over each vent), grapple to eye-bolt anchors, chain-walking, glide
- Vertical PvP: high ground wins; plunging attacks (Skyfall Halberd shockwave from 30+ studs)
- Monsters: Sky Ray 900–1,200, Gravity Wisp 1,100–1,400, Storm Harpy 1,300–1,600, Skyfall Sentinel 1,500–1,800, Driftstone Colossus 1,700–2,000
- Boss: The Star-Eater (Lv 2,000), a sky-whale that swallows falling stars; Star-Eater Fang trophy
- Materials: Sky Ray Membrane, Wisp Essence, Sentinel Plate; rare Driftstone
- Secrets: Too Close (Icarus, tip of the tallest isle at noon), Havoc's nine Peach Trees, the cloud staircase to the throne room
- Thrown from Heaven: fall from the highest isle to the Wound floor and survive

**Light and weather:** Night. The Wound lights every isle from below in white-gold; the broken moon (ESE) gives a cold top rim; updrafts and grapple marks glow silver-blue so routes read from far away. Thin haze between tiers sells the depth. Thunderstorms over the Reach can drift across; Starshowers rain toward the crater (the Star-Eater follows them).

**Palette:** `#06070B` Night · `#8A857A` Isle rock · `#34353A` Old asphalt · `#7A4A32` Chain rust · `#C9D8FF` Stardust · `#9CC7FF` Silver-blue · `#FFF1C1` White-gold · `#FFD28A` Under-glow

**Asset kits used in the design:**
- `Environment/Skyfall_Isles`
- `Monsters/Skyfall_Isles`
- `Environment/Landmarks (Skyfall_Throne_Room_of_the_Twelve, Skyfall_Jade_Palace_*, Skyfall_Cloud_Castle_Gate)`
- `Environment/The_Wound (crater below)`
- `Monsters/The_Wound (Crater Heart)`
- `Environment/Sky (broken moon)`
- `NPCs (Lamplighters as player-scale figures)`
- `scene_kit terrain: crater + glow`

**Shots to match:** `10_The_Skyfall_Isles_A.png`: A · Tiers of isles over the Wound, chains and updrafts, the Star-Eater crossing. / `10_The_Skyfall_Isles_B.png`: B · Player's eye on a snapped highway isle: the next grapple point across the gap. / `10_The_Skyfall_Isles_C.png`: C · The highest isle and the Throne Room of the Twelve under the broken moon.

**Match check:** take a Studio screenshot from the shot A angle at night (`FreezeClock = 1`), open it next to the sheet, and check the landmarks, their directions, the light colours, the density and the mood.

---

### 11 · The Endless Descent: *An infinite tower going down*

**Design sheet:** `Location_Designs/11_The_Endless_Descent/11_The_Endless_Descent_DesignSheet.png`  
**Levels:** 1,500+ (infinite) · **PvP:** Deadzone · **Map:** Beneath the Wound (0, 7500) · reserved place, opens at Lv 1,500

#### Roblox build recipe
**Where:** a **reserved place** (TeleportService), entered from the shaft at the Wound's centre at Lv 1,500.
**Build:** one floor template from `Environment/Endless_Descent`: `Descent_Floor_Slab` and `Descent_Wall_Segment` on a 32-stud grid, `Descent_Wall_Doorway`, `Descent_Stairwell` going down, a **`Descent_Warden_Gate` every 10 floors** and a **Depth Lord arena every 100** (`Descent_Depth_Lord_Arena_Centrepiece`; the Lord Below uses `Landmarks/Descent_Underworld_Palace_Hall`). Generate floor N by cloning the template with seeded variation: layout, debris and lighting.
- **The view down:** the open shaft gives the vertigo. Each floor is a ring around the void, with dim lights receding into the dark.
- **Monsters:** Lv 1,500 + 30 × N, the "Deep" versions of every region's monsters (darker, ink-stained recolours), and the Descent Warden and the five Depth Lords.
**Light:** the `Descent` preset (warm ember lamps on the floors, black below).

#### Design intent (from the sheet)
An infinite tower going down beneath the Wound. Every floor is harder than the last, forever: floor N holds monsters at Lv 1,500 + 30 × N, mixing 'Deep' versions of every region's monsters. A Warden waits behind a sealed gate every 10 floors, a Depth Lord every 100. Everything snaps to a 32-stud grid (floor slab, wall, doorway, spiral stairwell, Warden gate), so floors can be generated endlessly around a central shaft that drops out of sight.

**Landmarks that must be present and recognisable:**
- The Shaft: an open well ringed by ledges, burning sconces receding into the dark
- Spiral stairwells, one per floor, changing corner each floor
- Warden Gate (every 10 floors): braziers, iron doors sealed by a white-gold sigil
- The Descent Warden: cage helm with the sigil inside, lantern staff
- Depth Lord arena (every 100 floors): tiered dais, broken obelisks, five-faced spire over a void pool
- Bronze pedestal for the Depth Lord Crown
- Depth Lords rotate: Hollow Choir, Ink Leviathan, Clockless, Mirror Legion, Nameless
- Floor 50 ferry and the Underworld palace (secret: Eat Nothing Below)

**Gameplay and layout:**
- Floor N monsters: Lv 1,500 + 30 × N; 'Deep' versions of every region's monsters
- Warden every 10 floors (drops Warden Sigil); Depth Lord every 100 floors (Depth Lord Crown); Deep Ink every floor
- Depth Lord drops: Severance, Whisper, The Last Arrow, Starless Cloak, Locket with No Photo, Crown/Ring of the Depths
- Descent Ward (50,000) saves your floor if you die once
- Titles: Deepwalker (Floor 100, +5% dmg in the Descent), Abyss-Born (Floor 1,000)
- Secret: Eat Nothing Below, 50 floors without eating or healing, then a ferry on floor 50
- The Lord Below (God Tier) is found in the Underway and the Endless Descent
- Reserved place (TeleportService:ReserveServer); Deadzone rules; modular 32-stud grid

**Light and weather:** No sky. Iron sconces on every wall bay give pools of amber fire. Warden gates burn white-gold, and the Depth Lord arena has white-gold spire seams over a black void pool with a thin white edge. Haze thickens with depth so the shaft fades to black, with a faint white-gold glow far below.

**Palette:** `#7D776D` Tower stone · `#3A3733` Deep stone · `#8C5A2B` Bronze · `#FFA21F` Sconce fire · `#FFF1C1` Warden sigil · `#6A5ACD` Ink · `#050505` Void · `#FFFFFF` Void edge

**Asset kits used in the design:**
- `Environment/Endless_Descent`
- `Monsters/Endless_Descent`
- `Monsters/The_Wound (Deep versions: Unwritten Knight, Starburnt Hollowed)`
- `NPCs (Lamplighters as player-scale figures)`

**Shots to match:** `11_The_Endless_Descent_A.png`: A · Looking down the shaft from the top floor: ledges and sconces falling away forever. / `11_The_Endless_Descent_B.png`: B · Player's eye on a Warden floor: the sealed gate, the Warden and Deep monsters. / `11_The_Endless_Descent_C.png`: C · A Depth Lord arena (floor 100): the Nameless behind the void-pool spire.

**Match check:** take a Studio screenshot from the shot A angle at night (`FreezeClock = 1`), open it next to the sheet, and check the landmarks, their directions, the light colours, the density and the mood.

---

### 12 · Starfall Rifts: *Tears in the air that open anywhere*

**Design sheet:** `Location_Designs/12_Starfall_Rifts/12_Starfall_Rifts_DesignSheet.png`  
**Levels:** Any (scales) · **PvP:** On · **Map:** Anywhere · shown over Old Babel (-3500, 1200), facing NNE toward the Wound

#### Roblox build recipe
**What:** a dynamic event. A tear in the air opens anywhere in the world, weighted toward region centres. Monsters inside scale to the highest-level player who enters.
**Build:**
- **The tear:** spawn `Starfall_Rift_Tear` or `Starfall_Rift_Tear_Small` with a **matte black core** (not Neon), a white Neon edge, silver-blue cracks and `Starfall_Rift_Debris_Cluster`s floating around it. Add a low hum and an Atmosphere dip nearby.
- **The interior:** a private pocket (a sealed area far below the map, or a reserved server). Set the player attribute `InRift`, which switches `LightingController` to the `Rift` preset: almost black, with silver-white light. Fill it with familiar debris from the host region, floating.
- Sample placements are the six rift icons on the world map.

#### Design intent (from the sheet)
Tears in the air that open anywhere in the world: a jagged lens of black void with a thin white edge, silver-blue cracks spreading into the air, drifting splinters, and a slow ring of black-glass debris. Monsters inside scale to the highest-level player who enters, so any level can find a fair fight. Inside is a black void holding pieces torn out of the region where the rift opened (here, floors, roads and traffic from Old Babel) and a white-edged tear that leads back out.

**Landmarks that must be present and recognisable:**
- The Tear: void core (entry trigger), white edge, silver-blue cracks; big rifts scale up
- Small / closing tears nearby, and cracks that spread across the air
- Debris ring: torn rock and black-glass shards with void hearts, slowly orbiting
- Forgotten walking out onto the host region's streets
- Inside: torn-off fragments of the host region drifting in black
- Inside: the exit tear, the only bright thing in the dark
- Host shown: Old Babel's flooded avenue, elevated highway, leaning towers

**Gameplay and layout:**
- Any level: monsters inside scale to the highest-level player who enters
- Open at random anywhere; PvP follows the host region (On in the Wilds)
- The void core is the entry trigger; the debris ring spins slowly; small tears are closing rifts
- Interior built from the host region's own pieces, re-arranged in the void
- Drops: Nightglass Pair and Coat of the Long Night (night), Seven-League Boots, Wishbone
- Rift bosses: 1–3% Fallen Star Fragment
- Title Riftbreaker: close 100 rifts (+5% damage in Rifts, +5% Rift rewards)

**Light and weather:** The rift is a hole of black light with a hard white rim. It casts cold white and silver-blue light on wet streets and towers and reflects in floodwater, against the host region's own palette and the Wound's gold glow on the north horizon. Inside, the void is pitch black and every surface is lit only by white-edged tears and cracks.

**Palette:** `#050505` Void · `#FFFFFF` White edge · `#9CC7FF` Silver-blue · `#C9D8FF` Stardust · `#8C8A84` Concrete · `#10171A` Floodwater · `#8A4A2A` Rust · `#FFF1C1` Wound glow

**Asset kits used in the design:**
- `Environment/Starfall_Rifts`
- `Environment/Old_Babel`
- `Environment/Skyscrapers`
- `Environment/Graveyard_of_Trucks (traffic, car blocks)`
- `Monsters/Old_Babel (Faceless Clerk, Cable Serpent, Spire Gargoyle)`
- `Monsters/The_Wound (Unwritten Knight)`
- `Environment/Skyfall_Isles (horizon silhouettes)`
- `Environment/Sky (broken moon)`
- `NPCs (Lamplighters as player-scale figures)`
- `scene_kit water`

**Shots to match:** `12_Starfall_Rifts_A.png`: A · A rift opened over Old Babel's flooded avenue; the Wound glows on the north horizon. / `12_Starfall_Rifts_B.png`: B · Player's eye on the elevated highway, walking up to the tear. / `12_Starfall_Rifts_C.png`: C · Inside: fragments of Old Babel adrift in the void, the exit tear ahead.

**Match check:** take a Studio screenshot from the shot A angle at night (`FreezeClock = 1`), open it next to the sheet, and check the landmarks, their directions, the light colours, the density and the mood.

---

### 13 · The Firmament Observatory: *Grade ??? · The Last Night*

**Design sheet:** `Location_Designs/13_The_Firmament_Observatory/13_The_Firmament_Observatory_DesignSheet.png`  
**Levels:** 2,500+ (???) · **PvP:** Off · **Map:** Nowhere on the map · reserved place, reached from the truck you woke up in

#### Roblox build recipe
**Where:** a **reserved place**: the secret Grade ??? finale. Its assets must never be in the main place.
**Build:**
- **The hall:** 8 copies of each sector (`Firmament_Observatory_Floor_Sector`, `_Wall_Sector`, `_Dome_Lower_Sector`, `_Dome_Upper_Sector`) **rotated 45° about the hall centre**, plus `Firmament_Observatory_Great_Doors` and `Firmament_Observatory_Engine_Dais`.
- **Engine and props:** `Missions/Grade_Unknown/Firmament_Engine` (with its chair) on the dais, and `Witness_Note` on the seat; `The_Unwritten` is the final boss.
- **The dome:** the inside shows only the few stars still lit (small Neon points).
- **Characters:** The Unwritten (final boss) breaks in through the Great Doors; Wren appears as a light figure.
- Set the player attribute `InFirmament` (the `Firmament` preset).
**Light:** a near-black hall, white-gold starlight from the dome, and the Engine's glow. It's an absence, so keep it restrained.

#### Design intent (from the sheet)
The hidden, shielded observatory where the Firmament Engine anchored humanity's stories into the sky as stars. It is a windowless domed hall the size of a cathedral, and its dome is a sky of forty thousand stars, most of them dark. At the centre the archivist's chair is wired into a machine of brass and glass, where Wren kept the whole sky lit alone for ten thousand years. This is the secret ??? finale, The Last Night. It does not exist in the main world and its assets never ship in the main place.

**Landmarks that must be present and recognisable:**
- The Firmament Engine: chair, armillary rings, glass star tubes, cable crown
- The stepped Engine Dais: brass rings, sunburst, eight cable sockets feeding the floor
- The star dome: 8 lower + 8 upper sectors; most stars dark, a few lit (relit in the Recital)
- The Great Doors: bronze and brass, bulged and cracked; the Unwritten bursts through
- Wall sectors: star-map panels, instrument shelves, brass cable risers
- Floor: rings of dark stone tiles (each deletable for Erasure), brass inlays, conduits
- Wren: a figure made more of light than of body
- The Witness Note on the empty chair (for every Worthy player after the first)

**Gameplay and layout:**
- Hidden requirements: Lv 2,500+, all 24 Fables, 8 of 12 God Tier, your own truck's driver's seat at night, the Final Condition, the horn
- The Recital: retrace the twelve Fable constellations on the dome; Wren speaks each first line
- Phase 1 The Flood: blank Forgotten pour through the Great Doors; protect the Engine
- Phase 2 The Mirror: the Unwritten takes the Stray's own avatar, level and constellations
- Phase 3 Erasure: tiles, walls, then the HUD vanish; fight by sound and by Wren's light
- Ending: type WREN → CONSTELLATION BONDED · ??? · GRADE ???; one holder globally
- Later finishers find the chair empty and a note: title Worthy; Witness Duels decide succession
- One death anywhere in the mission sends you back to the truck

**Light and weather:** Interior, always night. The only warm light is the Engine's stored stars, plus the few stars still lit in the dome. The Unwritten brings black light with a thin white edge, and a cold white glow spills through the cracked doors. In the Erasure phase light is removed piece by piece until only Wren's light remains.

**Palette:** `#050505` Void · `#FFFFFF` White edge · `#FFF8E0` Starlight · `#FFF1C1` White-gold · `#A8863F` Brass · `#2E3236` Dark steel · `#1F1D22` Floor stone · `#D9D4C8` Blank

**Asset kits used in the design:**
- `Environment/Landmarks/Firmament_Observatory_* (8 rotated sectors + Engine_Dais)`
- `Missions/Grade_Unknown (Firmament_Engine, The_Unwritten, Witness_Note)`
- `NPCs/Wren`
- `Monsters/The_Wound, Monsters/Old_Babel (as blank Forgotten)`
- `NPCs (Lamplighters as player-scale figures)`

**Shots to match:** `13_The_Firmament_Observatory_A.png`: A · The Last Night: the Unwritten bursts through the Great Doors while Wren holds the Engine. / `13_The_Firmament_Observatory_B.png`: B · Player's eye: "...You came back." Wren at the Firmament Engine under the dark dome. / `13_The_Firmament_Observatory_C.png`: C · Worthy: the Engine gone dark, the chair empty; the Witness Note is placed on the seat (too small to read here).

**Match check:** take a Studio screenshot from the shot A angle at night (`FreezeClock = 1`), open it next to the sheet, and check the landmarks, their directions, the light colours, the density and the mood.

---

## Part 7: Performance and streaming budget

- **Streaming modes:**
  - `ModelStreamingMode = Atomic` for every building or set-piece Model, so it streams whole.
  - `Persistent` **only** for horizon landmarks: the Lantern, the 5-6 Old Babel skyline towers, the World Tree crown, the lighthouse, the broadcast tower, the peak observatory and the Skyfall silhouette set. Use their low-detail or skyline versions.
  - `Model.LevelOfDetail = StreamingMesh` on big structures, so a cheap proxy renders after they stream out.
- **Shadows:** `CastShadow = false` on anything under about 4 studs and on all foliage cards. Only a handful of lights per scene get `Shadows = true`.
- **Collision:** collision is the biggest physics cost. Decoration uses `CanCollide = false`. Big decorative set pieces get one invisible collision box instead of precise collision.
- **Memory:** clone from the AssetLibrary so meshes and SurfaceAppearances are shared. Keep each region under about 15-25k instances. The Graveyard and Old Babel are the heaviest; use the skyline and low-detail pieces for anything over about 600 studs away.
- **Players:** 30 per server (GDD), plus physics debris. Destructibles are pre-fractured and pooled, with at most 200 active debris pieces (GDD section 19).

## Part 8: Build order (follows GDD section 20)

1. **Core:** terrain import, TerrainSetup, sky, lighting and day/night scripts. Then **Kindle** and the **Graveyard** (the tutorial path) so the game is playable.
2. **The Loop:** Old Babel and the Rootwild (including the canopy highway).
3. **Historical:** the Drowned Coast and the Underway (lines and stations), plus the Historical mission landmarks.
4. **Fables:** the Glasslands and the Frostbound Reach, plus the Fable landmarks.
5. **Gods:** the Wound, the Skyfall Isles, the Endless Descent (reserved place) and the Rift event.
6. **???:** the Firmament Observatory (reserved place), released last and quietly.

## Part 9: QA checklist (every location)

- [ ] Its sheet image was opened and compared with a Studio screenshot from the same angle, at night.
- [ ] Every landmark listed in its recipe is present, in the right direction and at the right scale.
- [ ] The moon is ESE, the Wound glow sits on the correct horizon, the Skyfall Isles are visible above it (outside the Wound), and Kindle's Lantern is visible where the layout says.
- [ ] Colour comes only from lights; the materials and terrain are desaturated; the palette matches the sheet.
- [ ] Density matches the renders: no empty plains where the design is dense.
- [ ] No readable text, no markers, no hint signage; secrets look ordinary.
- [ ] Collision is sane: no invisible walls on paths, decoration not blocking movement, walkable roofs and cranes are actually walkable.
- [ ] Performance: Studio's MicroProfiler and memory stay in budget at max streaming radius; there are no shadowed light floods.
- [ ] PvP, haven and deadzone volumes match the region table.

## Appendix: the World_Build/Luau scripts

| File | Put it in | What it does |
|---|---|---|
| `WorldConfig.lua` | ReplicatedStorage → Folder `AFTERSKY` → ModuleScript `WorldConfig` | Regions, landmarks, stations, moon and Wound directions, lighting presets, terrain colours, day length |
| `TerrainSetup.server.lua` | run once (Command Bar or a temporary Script) | Material colours, water look, floods below sea level except in the Wound |
| `DayNightCycle.server.lua` | ServerScriptService | 20-minute day (14 day / 6 night); `Lighting:GetAttribute("IsNight")`; workspace attribute `FreezeClock` |
| `LightingController.client.lua` | StarterPlayerScripts | Per-region, day/night blend of Lighting, Atmosphere, grade and bloom; sets player attribute `Region` |
| `SkyDome.client.lua` | StarterPlayerScripts | No stars, the three moon fragments ESE, the Wound glow on the correct horizon; hidden underground |

These scripts haven't been run in Studio yet. They pass a syntax check. Fix any API surprise in place and keep the values.
