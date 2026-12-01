"""Generate World_Build/AFTERSKY_World_Build_Guide.md from hand-written build recipes + the location sheet data.
    python3 _Source/scenes/make_build_guide.py
"""
import os, json, glob

ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets"
OUT = os.path.join(ROOT, "World_Build", "AFTERSKY_World_Build_Guide.md")
LD = os.path.join(ROOT, "Location_Designs")


def W(x, y, z=None):
    """map (x east, y north, z up) -> Roblox Vector3 text"""
    return f"({x:g}, {'~' if z is None else ''}{(z if z is not None else 0):g}, {-y:g})" if z is not None else f"(X {x:g}, Z {-y:g})"


HEAD = r"""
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

"""


def region_table():
    rows = [
        ("Kindle", (0, 0), "-450..450 / -330..330", "+120 ridge", "Haven / Off"),
        ("Graveyard of Trucks", (0, -1800), "-850..850 / -3250..-480", "floor +20, walls to +230", "1-15 / Off"),
        ("Old Babel", (-3500, 1200), "-4950..-2200 / 150..2350", "bay floor -45, water 0, towers to +440", "15-80 / On"),
        ("The Rootwild", (3800, 800), "2200..6400 / -1600..3000", "+40..+70, canopy +230..+330", "40-150 / On"),
        ("The Drowned Coast", (-6500, -500), "-7950..-5000 / -2950..700", "-8..+12, hills +265", "60-200 / On"),
        ("The Glasslands", (4500, 6000), "2300..7700 / 4000..8400", "plateau +180..+260", "150-400 / On"),
        ("The Frostbound Reach", (-4500, 6500), "-7900..-2300 / 4300..9700", "pass +520, summit +1650", "250-600 / On"),
        ("The Wound", (0, 7500), "rim radius 1150", "rim +280, floor -350", "500-1,200 / Deadzone"),
        ("The Skyfall Isles", (0, 7500), "radius ~1000", "+1,100..+2,300", "900-2,000 / Deadzone"),
        ("The Endless Descent", (0, 7500), "shaft r 140", "below -1,100 (reserved place)", "1,500+ / Deadzone"),
        ("The Underway", None, "whole map", "40-420 below ground", "100-300 / On"),
        ("Ash Sea", (-10200, 2500), "west of x -7600", "sea level 0", "boundary"),
    ]
    s = "| Region | Map centre (x, y) | Roblox centre (X, Z) | Extent x / y (map) | Elevation | Levels / PvP |\n|---|---|---|---|---|---|\n"
    for n, c, ext, el, lv in rows:
        mc = f"({c[0]}, {c[1]})" if c else "-"
        rc = f"({c[0]}, {-c[1]})" if c else "-"
        s += f"| {n} | {mc} | {rc} | {ext} | {el} | {lv} |\n"
    return s


LAYOUT_TAIL = r"""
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

"""


RECIPES = {
    "01_Graveyard_of_Trucks": """**Centre (X, Z):** (0, 1800) · valley floor about Y 20, walls to 230 · Kindle's ridge to the north (−Z).
**Terrain:** imported. Asphalt valley floor, Ground walls, a few Mud hollows. Smooth a 40-stud-wide old highway running the valley's length north to Kindle, with one snapped gap (35-40% of the way) to jump.
**Layout:**
- **Spawn and tutorial path:** the waking cab (`Truck_Cab_Waking`, with the faint glow on its door handle) sits at about (40, 22, 2350). Within the first 300 studs, in order: mantle over `Bus_On_Side` → slide down `Trailer_Box_Tilted` → jump the gap between two `Trailer_Flatbed` → wall-run along `Train_Boxcar_Derailed` → the first Paper Shade fight between two buses → the ridge path up to Kindle.
- **The sea of trucks:** fill the floor with all 16 vehicle and container pieces, one piece per 24-28 studs, at random yaw, sunk 0.6 studs and tilted up to 4°.
  - Every 70-110 studs, place a "fallen domino" set piece (`Domino_Trailers`, `Domino_Cabovers`, `Domino_Container_Stack`). Stack cabs and trailers 2-3 high along the walls.
  - The GDD says a player wakes in one of about 4,000 trucks. Store those as spawn CFrames on the cab instances (streaming keeps them cheap). You don't need 4,000 unique models.
- **Derailed freight train** along the east wall. **The Tow-King's arena** (boss, Lv 15) is a clearing ringed by crushed cars at the valley's north end, below the ridge.
**Light:** night preset `Graveyard`. A few `Barrel_Burn`s with amber PointLights. Looking north, Kindle's Lantern glows on the ridge with the Wound glow and the Skyfall Isles behind it.
**Encounters:** Paper Shade 1-5 (near spawn), Rust Rat 2-8 (under trucks), Hollowed Scavenger 5-12, Glass Crow 8-15 (on top of stacks).""",
    "02_Kindle": """**Centre:** the Lantern at (0, 120, 0) on the ridge crest. The town covers about 900 × 660 studs.
**Terrain:** imported ridge; flatten the top to a ~60-stud plaza around the Lantern; Ground and packed-dirt streets (Ground, colour 92,84,74).
**Layout:**
- **The Lantern** sits on its plinth at the centre of the plaza, with `ModelStreamingMode = Persistent`. The Count window gets a SurfaceGui.
- **Around the plaza:** the Star Shop, Ozzie's Forge (with `Forge_Anvil`, `Forge_Quench_Trough`, `Forge_Workbench` and glowing coals), the Hall of Classes (banners for the 8 open classes and 2 bare hooks), the Lamplighters' hall with `Ledger_Lectern`, the `Noodle_Stall` and the `Bounty_Board`. Put the Bounty Board beside the stairs down to **Kindle Central** station at about (0, 120, 180).
- **The Colosseum of Ash** is in the NE quarter at about (260, ~125, −120), built from `Colosseum_Wall_Straight`/`Curve`, `Gate`, `Stands` and `Brazier` in a ring.
- **The market street** climbs from the south gate (the Graveyard road) up to the plaza, lined with `Market_Stall_Tarp`/`Hood`, crates, barrels and lamp posts every 20-30 studs.
- **Shanty quarters** use the 12-stud-grid shanty kit (`Shanty_Wall_*`, `Roof`, `Deck`, `Stairs`), 1-3 storeys, inside a `Fence_Scrap`/`Fence_Pallet` perimeter with a south gate.
- **NPCs:** Two-Hands Ozzie at the anvil, the Lamplighters, the noodle cook and the Collector (Star Shop), all on their work loops.
**Light:** the `Kindle` preset (a warmer grade). Many small amber lights: the town is the warm heart of a cold world. Old Babel's towers are visible WNW.
**Rules:** a haven, with no PvP (server-side volume). Ash storms can roll over, but the Lantern always shows through.""",
    "03_Old_Babel": """**Centre:** (−3500, −1200). The bay floor is at −45 (Mud) with water at 0, and it opens west through a channel to the Ash Sea.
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
**Light:** the `OldBabel` preset (sea haze). The moon sits ESE above Kindle's tiny amber point, laying a silver path on the water. The Wound glow is NNE.""",
    "04_The_Underway": """**Where:** under everything. Tunnels run 40-150 studs below ground; the Dead Station is 420 deep. Use the 4 lines and 8 stations in Part 2 and the diagram.
**Build:**
- **Carving:** carve tunnel voids in the terrain along each line (FillBlock with Air), then place `Underway_Tunnel_Straight`, `Curve` and `Junction` modules end to end, with `Underway_Track_Straight` inside them.
- **Stations:** each one has `Underway_Platform_Straight` + `Underway_Platform_Stairs` up to the surface, `Underway_Station_Wall_Tiled`, `Underway_Turnstile`, `Underway_Ticket_Machine`, `Underway_Bench`, `Underway_Sign_Hanging` and `Underway_Sign_Line_Map` (no readable text).
- **Trains and fittings:** stopped `Underway_Metro_Carriage` and `Underway_Metro_Cab_Car` units, plus an `Underway_Maintenance_Locomotive`. `Underway_Floor_Grate`, `Underway_Maintenance_Ladder`, and `Underway_Track_Buffer_Stop` at dead ends.
- **Flooding:** at the Coast and Babel stations, put shallow water on the tracks (terrain water in a carved void, or a water Part).
- **The flooded theater** (`Landmarks/Underway_*`, Houdini) branches off a tunnel. One working spotlight is the only light in it.
**Light:** the `Underway` preset (nearly dark). Red emergency lamps (Neon `#FF3B3B` + PointLight Range 18) every 60-80 studs, some flickering. The Last Train boss's ghost-blue glow (`#A9C8FF`). Players' lanterns matter here.
**Encounters:** Tunnel Rat Swarm, Echo Bat, Signal Wraith, Train Ghoul, Stationmaster; the boss is The Last Train (fight on, inside and on top of it).""",
    "05_The_Rootwild": """**Centre:** (3800, −800). The forest floor is at +40 to +70; the canopy is at +230 to +330.
**Build:**
- **Giant trees:** stack `Rootwild_Giant_Trunk_Section_A` / `_B_Branch` ×N on a `Rootwild_Giant_Trunk_Root_Flare`, topped with `Rootwild_Giant_Trunk_Crown_Fork` and `World_Tree_Canopy_Cluster`s, every 60-120 studs. The trees must stand taller than the overgrown towers between them (`Rootwild_Overgrown_Building_Shell` + `_Top`, `Rootwild_Root_Wrapped_Building`, `Sky_Skyline_Overgrown`).
- **The canopy highway:** at +200 above the ground, following the Kindle→World Tree highway line ((0,0)→(4200,−1000) in X, Z). Use `Rootwild_Canopy_Highway_Deck`, `Rootwild_Canopy_Highway_Deck_Broken` and `Rootwild_Highway_Support_Branch`, plus `Rootwild_Branch_Platform`s to step on and off.
- **The World Tree** at (4200, ~70, −1200), about 900 tall: `World_Tree_Root_Base`, several `World_Tree_Great_Root`s, `World_Tree_Trunk_Section`s stacked with **24° of yaw per section**, `World_Tree_Lowest_Branch` (the Nine Nights hang point), `World_Tree_Crown_Bough`s and `World_Tree_Canopy_Cluster`s, plus the `World_Tree_Root_Well`. Its crown silhouette is persistent.
- **The floor:** `Rootwild_Fern_Cluster`, `Rootwild_Undergrowth_Cluster`, `Rootwild_Fallen_Log_Fungus`, `Rootwild_Fungus_Shelf_Cluster`, `Rootwild_Hanging_Vines` and `Rootwild_Hanging_Roots`, plus mist. Lantern Moths (glowing) drift.
- **Landmarks:** the covered bridge (`Missions/Fable/The_Headless_Horseman/Covered_Bridge` on `Rootwild_Covered_Bridge_Abutment`s), `Rootwild_Old_Churchyard_Chapel` / `_Wall` / `_Wall_Gate` with nine graves, `Rootwild_Grandmothers_Cottage` at the end of the overgrown path, `Rootwild_Ruined_City_Gate` (Boudica) and `Rootwild_Narrow_Bridge_Span` / `_End` (Tomoe Gozen).
**Light:** the `Rootwild` preset. Thick haze and a darker floor; moonlight only in canopy gaps. The Wound glow is NNW, and Kindle's Lantern is a tiny point to the west.""",
    "06_The_Drowned_Coast": """**Centre:** (−6500, 500). A low plain at −8 to +12 with water at 0, so streets are flooded knee- to roof-deep. The Ash Sea is to the west.
**Build:**
- **Suburbs:** a grid of drowned suburban streets made of `Drowned_Coast_Flooded_House_A`, `_B_Tilted` and `_Roof`, plus `Drowned_Coast_Flooded_Porch`, `Drowned_Coast_Picket_Fence_Section` / `_Picket_Fence_Broken` and `Drowned_Coast_Half_Sunk_Car`. Leave tide lines and waterline stains visible.
- **The dead lighthouse** on the SW headland at (−7720, ~20, 2420), stacked from `Drowned_Coast_Lighthouse_Tower_Base`, `_Tower_Upper` and `_Lantern_Room`, with the `_Lens`. The lens **turns but casts no light**, so rotate it with a script and add no light.
- **The broadcast tower** on the +265 hill at (−5560, 265, 1520), made of `Drowned_Coast_Broadcast_Tower_Base`, `_Segment` ×N and `_Top` (with the emergency siren).
- **Waterfront:** `Drowned_Coast_Pier_Section` / `_Pier_End`, `Drowned_Coast_Channel_Buoy`, and `Drowned_Coast_Beached_Rowboat` with its `_Rowboat_Oar`.
- **Coast landmarks:** Cleopatra's flooded palace (pylon gate, colonnade, throne hall), King Arthur's ruined plaza and plinth, Nzinga's flooded mansion, Tesla's power-station turbine hall, and the Ogre Island fortress gate (`Landmarks/Coast_*`).
**Light:** the `Coast` preset. Old Babel's tilted towers on the NE horizon (persistent), the Wound glow NE, thunderstorms off the Ash Sea, and drifting ash on the water.""",
    "07_The_Glasslands": """**Centre:** (4500, −6000). A raised plateau at +180 to +260.
**Build:**
- **Terrain:** Glacier (the glass) with Salt at the edges. Optionally add a `MaterialVariant` in MaterialService for Glacier with a glassier, more reflective look.
- **Glass dunes and spires:** `Glasslands_Mirror_Dune_A` / `_B`, `Glasslands_Glass_Spire_Tall`, `Glasslands_Glass_Spire_Cluster` and `Glasslands_Glass_Shard_Field` scattered across the plateau.
- **Star-impact craters:** at map (3300,5000), (5600,6700), (4300,7400), (6600,5200), (2900,7000) and (5200,4600), with `Glasslands_Star_Impact_Fulgurite` and `Glasslands_Star_Impact_Splash`.
- **Buried ruins** poke out of the glass: `Glasslands_Buried_Car_Roof`, `_Buried_Road_Sign` and `_Buried_Columns`.
- **Landmarks:** Scheherazade's half-buried palace (`Glasslands_Buried_Palace_Dome` / `_Iwan` / `_Throne_Room`) with one burning brazier, `Glasslands_Hall_of_Two_Truths_Bay` + `_Buried_Temple_Pylon`, `Glasslands_Buried_Pyramid_Tier`, and Mansa Musa's `Glasslands_Mudbrick_Library_*` and `Glasslands_Golden_City_Gate`. The golden-city **mirage** is a distant semi-transparent model that fades as you approach.
**Light:** the `Glasslands` preset (high glare). Mirrored glints under the moon; the Wound glow is **WNW**. Weather: glass rain and sandstorms that hide whole squads.""",
    "08_The_Frostbound_Reach": """**Centre:** (−4500, −6500). Mountains rise to +1650; the pass is at +520.
**Build:**
- **Terrain:** Snow, Rock on steep slopes, and Ice flats. Carve **the narrow pass** at (−3050, 520, −5150) as a canyon, and line it with `Frostbound_Frozen_Helmet_Wall` and `_Cluster`.
- **The crashed sky-ship** at (−3950, ~600, −7050): `Frostbound_Sky_Ship_Hull_Bow` / `_Midship` / `_Stern` (they join every 34 studs), `_Deck_Section`, `_Broken_Mast`, `_Wheel_Helm` and `_Rigging`. Captain Hoarfrost's arena is on the deck.
- **The abandoned observatory** on the highest peak at (−4740, 1650, −8600): `Frostbound_Observatory_Base`, `_Dome` and `_Telescope`, and the **`_Dusty_Chair` and `_Thermos`**. It's a red herring; there's nothing else there.
- **Dressing:** `Frostbound_Snowy_Pine_Tall` / `_Small`, `Frostbound_Ice_Spike_Cluster`, `Frostbound_Frozen_Ice_Fall` and `Frostbound_Frozen_Rock_Outcrop`, plus the "bowling" thunder glen. Landmarks: `Reach_Snow_Queen_Palace_*`, `Reach_Snowbound_Palace_*` (Rasputin) and `Reach_Old_Mill`.
**Light:** the `Frostbound` preset (cold tint). At night, the **aurora** (green, silver and violet Beams). The Wound glow is **ENE**, and the Skyfall Isles are visible from the peak.""",
    "09_The_Wound": """**Centre:** (0, −350, −7500). The rim is radius 1150 with its crest at +280; the floor is radius 650 at −350; the central pit is the Descent shaft.
**Build:**
- **Terrain:** imported (Basalt rim, CrackedLava floor, Slate apron).
- **Rim and floor:** `Wound_Crater_Rim_Segment_A` / `_B` around the rim (glowing veins); `Wound_Glowing_Fissure_Straight` / `_Branch` **radiating down the walls and converging on the centre**; `Wound_Star_Fused_Rubble` and `Wound_Crater_Debris` everywhere. The Smith's `Landmarks/Wound_Volcanic_Forge_Hall` sits in the crater wall. The snapped highway enters from the south rim.
- **The Crater Heart arena** at the centre (boss, Lv 1,200): a fused-rubble ring with a column of starlight (a Neon cylinder with a transparency gradient, or Beams).
- **Updraft columns** (`Skyfall_Updraft_Column_Emitter` + vertical light Beams + a lift force zone) carry players up to the Skyfall Isles at Lv 900+.
- **Wound Rim station** at about (380, ~280, −6280).
**Light:** the `Wound` preset (white-gold haze, strong bloom). The fissures are the light source: brighter toward the centre, never a uniform white web. It's a deadzone with doubled rewards and thick monster spawns.""",
    "10_The_Skyfall_Isles": """**Where:** floating 1,100-2,300 studs above the Wound (centre X 0, Z −7500).
**Build:**
- **Isles:** `Skyfall_Floating_Isle_Small`, `Medium` and `Large` plus `Skyfall_Floating_Road_Chunk`, arranged in 3-4 tiers. Rotate and offset them so there are clear grapple lines.
- **Connections:** chains between isles (`Skyfall_Chain_Span_Segment` + `Skyfall_Chain_Mooring_Bracket`), grapple anchors (`Skyfall_Grapple_Anchor_Point`), and updraft columns (`Skyfall_Updraft_Column_Emitter`) linking the tiers.
- **Background isles:** the isles have props built in (lamps, guard rails), so don't scale them more than about 3×. For huge background isles, use bare `rock` blobs or low-detail silhouettes in `Horizon`.
- **The Throne Room of the Twelve** on the highest isle (`Skyfall_Throne_Room_of_the_Twelve`), plus `Skyfall_Jade_Palace_*`, `Skyfall_Cloud_Castle_Gate` and `Skyfall_Labyrinth_Debris_Wall` on their own isles. **The Star-Eater** (a sky-whale boss) patrols a loop around the tiers.
- **Visibility:** make a low-detail copy of the main isles persistent in `Horizon`, so every region sees their silhouettes above the Wound glow.
**Light:** the `Skyfall` preset (thin air, less haze). The Wound glows below; the moon is ESE. Falling means fall damage or death (GDD fall rules).""",
    "11_The_Endless_Descent": """**Where:** a **reserved place** (TeleportService), entered from the shaft at the Wound's centre at Lv 1,500.
**Build:** one floor template from `Environment/Endless_Descent`: `Descent_Floor_Slab` and `Descent_Wall_Segment` on a 32-stud grid, `Descent_Wall_Doorway`, `Descent_Stairwell` going down, a **`Descent_Warden_Gate` every 10 floors** and a **Depth Lord arena every 100** (`Descent_Depth_Lord_Arena_Centrepiece`; the Lord Below uses `Landmarks/Descent_Underworld_Palace_Hall`). Generate floor N by cloning the template with seeded variation: layout, debris and lighting.
- **The view down:** the open shaft gives the vertigo. Each floor is a ring around the void, with dim lights receding into the dark.
- **Monsters:** Lv 1,500 + 30 × N, the "Deep" versions of every region's monsters (darker, ink-stained recolours), and the Descent Warden and the five Depth Lords.
**Light:** the `Descent` preset (warm ember lamps on the floors, black below).""",
    "12_Starfall_Rifts": """**What:** a dynamic event. A tear in the air opens anywhere in the world, weighted toward region centres. Monsters inside scale to the highest-level player who enters.
**Build:**
- **The tear:** spawn `Starfall_Rift_Tear` or `Starfall_Rift_Tear_Small` with a **matte black core** (not Neon), a white Neon edge, silver-blue cracks and `Starfall_Rift_Debris_Cluster`s floating around it. Add a low hum and an Atmosphere dip nearby.
- **The interior:** a private pocket (a sealed area far below the map, or a reserved server). Set the player attribute `InRift`, which switches `LightingController` to the `Rift` preset: almost black, with silver-white light. Fill it with familiar debris from the host region, floating.
- Sample placements are the six rift icons on the world map.""",
    "13_The_Firmament_Observatory": """**Where:** a **reserved place**: the secret Grade ??? finale. Its assets must never be in the main place.
**Build:**
- **The hall:** 8 copies of each sector (`Firmament_Observatory_Floor_Sector`, `_Wall_Sector`, `_Dome_Lower_Sector`, `_Dome_Upper_Sector`) **rotated 45° about the hall centre**, plus `Firmament_Observatory_Great_Doors` and `Firmament_Observatory_Engine_Dais`.
- **Engine and props:** `Missions/Grade_Unknown/Firmament_Engine` (with its chair) on the dais, and `Witness_Note` on the seat; `The_Unwritten` is the final boss.
- **The dome:** the inside shows only the few stars still lit (small Neon points).
- **Characters:** The Unwritten (final boss) breaks in through the Great Doors; Wren appears as a light figure.
- Set the player attribute `InFirmament` (the `Firmament` preset).
**Light:** a near-black hall, white-gold starlight from the dome, and the Engine's glow. It's an absence, so keep it restrained.""",
}


def sheet_section(folder):
    m = json.load(open(os.path.join(LD, folder, "sheet.json")))
    s = f"\n### {folder.split('_', 1)[0]} · {m['title']}: *{m.get('epithet', '')}*\n\n"
    s += f"**Design sheet:** `Location_Designs/{folder}/{folder}_DesignSheet.png`  \n"
    s += f"**Levels:** {m.get('levels', '')} · **PvP:** {m.get('pvp', '')} · **Map:** {m.get('map_position', '')}\n\n"
    if folder in RECIPES:
        s += "#### Roblox build recipe\n" + RECIPES[folder] + "\n\n"
    s += "#### Design intent (from the sheet)\n" + m.get("summary", "") + "\n\n"
    if m.get("landmarks"):
        s += "**Landmarks that must be present and recognisable:**\n" + "".join(f"- {x}\n" for x in m["landmarks"]) + "\n"
    if m.get("gameplay"):
        s += "**Gameplay and layout:**\n" + "".join(f"- {x}\n" for x in m["gameplay"]) + "\n"
    s += "**Light and weather:** " + m.get("lighting_weather", "") + "\n\n"
    if m.get("palette"):
        s += "**Palette:** " + " · ".join(f"`#{p['hex'].upper()}` {p.get('name', '')}" for p in m["palette"]) + "\n\n"
    if m.get("asset_kits"):
        s += "**Asset kits used in the design:**\n" + "".join(f"- `{x}`\n" for x in m["asset_kits"]) + "\n"
    shots = m.get("shots", [])
    if shots:
        s += "**Shots to match:** " + " / ".join(f"`{x['file']}`: {x.get('caption', '')}" for x in shots) + "\n\n"
    s += "**Match check:** take a Studio screenshot from the shot A angle at night (`FreezeClock = 1`), open it next to the sheet, and check the landmarks, their directions, the light colours, the density and the mood.\n\n---\n"
    return s


TAIL = r"""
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
"""


def main():
    s = HEAD.lstrip() + region_table() + LAYOUT_TAIL
    for f in sorted(os.listdir(LD)):
        if os.path.exists(os.path.join(LD, f, "sheet.json")) and not f.startswith("00"):
            s += sheet_section(f)
    s += TAIL
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w").write(s)
    print("guide ->", OUT, len(s.splitlines()), "lines")


main()
