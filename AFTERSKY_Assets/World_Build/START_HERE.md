# Start here (builder session)

Paste this as the first message to the Claude Code session that's connected to Roblox Studio:

> You are building the world of my Roblox game AFTERSKY in Roblox Studio. The full asset pack is in the
> `AFTERSKY_Assets` folder. Read `AFTERSKY_Assets/World_Build/AFTERSKY_World_Build_Guide.md` completely first,
> then open `Location_Designs/00_World_Map/00_World_Map.png` and each location's `_DesignSheet.png` with your Read
> tool before you build that location.
>
> Follow the guide's order:
> 1. Studio setup (Part 3).
> 2. Terrain import from `World_Build/Terrain` (Part 4).
> 3. Install the sky, lighting and day/night scripts from `World_Build/Luau` (Part 5).
> 4. Build Kindle, then the Graveyard of Trucks, then the remaining locations in the guide's build order (Part 8).
>
> After each location, take a night screenshot (workspace attribute `FreezeClock` = 1) from the angle of the
> design sheet's shot A, compare it with the sheet, fix any differences, and run the Part 9 checklist. Save the
> place often. Ask me before you delete or overwrite anything I built myself.

Files in this folder:
- `AFTERSKY_World_Build_Guide.md`: the full guide (art rules, coordinates, Studio setup, terrain, sky and lighting, a recipe per location, performance, QA).
- `Terrain/`:
  - heightmap and colormap import tiles of the exact world map
  - `terrain_tiles.json` with each tile's Position and Size
  - full-size versions and previews
- `Luau/`: `WorldConfig`, `TerrainSetup`, `DayNightCycle`, `LightingController` and `SkyDome`. Each script's header says where it goes.
