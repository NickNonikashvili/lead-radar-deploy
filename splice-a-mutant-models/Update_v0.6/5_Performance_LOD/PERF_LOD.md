# Mutant performance LODs (v0.6, spec Change 6)

Every one of the 64 mutant bodies now has two cheap stand-ins: **LOD1** and **LOD2**. Each is **one MeshPart** with one shared palette texture. The client shows them instead of the full rigged kit when a mutant is far away, which cuts parts, triangles and animators per client by a large factor.

## What is in this folder

| File | What it is |
|---|---|
| `fbx/LOD1_<Body>.fbx` (64) | The body's visible parts merged into **one mesh**, with hidden faces removed and decimated to about 42 % of the body's triangles. Colours are kept on the palette texture; neon parts get their bright colour. Same size, pivot and facing as the kit. |
| `fbx/LOD2_<Body>.fbx` (64) | A very cheap silhouette of **148–214 tris** (average 175), flat shaded, same palette texture. |
| `MutantPalette.png` | The shared palette texture, 512 px, 16 × 16 swatches. It is identical to `textures/Palette_Normal.png`. Upload it **once**; every LOD uses it. |
| `aura_palettes/MutantPalette_<Aura>.png` (12) | Aura versions for the LODs: Gold, Diamond, Shadow, Cosmic, Rainbow1–6, plus the spares Toxic and Void. They match `Palette_<Aura>`, except that the neon swatches keep their own colour, as the neon parts do on the full model. |
| `LOD_Data.lua` | ModuleScript data: for every body, the LOD1/LOD2 `Size`, the `PivotOffset` that puts the LOD on the kit's pivot, and the tri counts. |
| `lod_stats.csv` / `lod_stats.json` | For every body: the kit's base parts and tris, hidden tris removed, LOD1 and LOD2 tris, the LOD2 method and how well its outline matches, the sizes and the pivot offsets. |
| `LOD_Sheet.png` | Full body vs LOD1 vs LOD2 for 8 bodies, rendered from the exported FBX files. |
| `LOD_AllBodies.png` | Full body, LOD1 and LOD2 for all 64 bodies (small), as a quick check. |

The source scripts are `blender/make_lods_v06.py` (build: `--out DIR [--only A,B]`), `blender/render_lod_sheet_v06.py` and `blender/render_lod_qa_v06.py`.

## How they were made

- **Source:** `fbx/MutantBodies/Body_<Body>.fbx`, the same mesh as the base body of `Walk_Animations/2_Rigged_Kits/Kit_<Body>.fbx` (bounds checked). Traits, mutation overlays and aura rings are **not** in the LODs; they stay on the full model.
- **Hidden faces removed:** a dense ray test from every direction down to about 15° below the horizon, plus a one-face safety ring round every visible face. On average **37 %** of a body's triangles are buried inside other parts or face the ground, and they are dropped.
- **LOD1:** each piece is decimated on its own to hit about 42 % in total. Small pieces of 60 tris or fewer keep at least 60 %, so eyes, teeth, claws and neon stripes never vanish. Every LOD1 keeps the body's exact bounding box (checked for all 64).
- **LOD2:** built four ways, and the one whose outline from the front, side and top best matches the body is kept (`lod2_method` and `lod2_silhouette_match` in the stats; the mean match is 0.78):
  - a voxel remesh of the mass, plus thin parts collapsed separately (39 bodies);
  - the same with thin clusters welded first (11);
  - wings and fins as flat two-sided panels (10);
  - per-piece collapse (4).

  Each face takes the palette colour covering most of the surface under it. The weakest outlines are Phoenix, Angel and Wyvern (thin, feathery wings) and Glasswing (stained-glass wings turn mostly dark). If these look poor at the LOD2 distance in game, give these four LOD1 instead (`lod2Tris` → use `LOD1` in the band logic).

## How to use them (client-side distance LOD, spec Change 6)

Garden mutants are client-side visuals (spec Change 6, step 1). Each client decides per mutant what to show. Measure the distance from the camera to the mutant's pivot:

| Distance (studs) | Show | Animation |
|---|---|---|
| under 120 | full rigged kit, with traits, aura ring, mutation overlays, stars and the name billboard | yes, but only for the nearest **60** mutants (the per-client cap). Past the cap, show LOD1 even when near. |
| 120 – 300 | **LOD1** (one static MeshPart) | none |
| optional 220 – 300, or in Performance mode, or when more than ~150 LOD1s are visible | **LOD2** | none |
| over 300 | nothing (hide it) | none |

- **Hysteresis:** switch up at 115 and down at 125 (and 295 / 305), so mutants on the border do not flicker.
- **One loop:** run the LOD checks from the one garden scheduler in `Config.Performance.Scheduler` (8 Hz, 40 mutants per batch). Do not use one loop per mutant.
- **Swap order:** show the new form first, then hide the old one, in the same frame. To hide a kit, stop its AnimationTracks and set the model's `Parent = nil`. Keep it in a pool, not destroyed. LOD parts are pooled the same way: one clone per mutant, reused.
- **Placement:** `lod:PivotTo(mutantPivotCFrame)`, using the same CFrame the kit uses (feet on the ground, front −Z). The `PivotOffset` from `LOD_Data.lua` makes this line up. LODs are anchored and static, so if a mutant wanders, update the LOD's CFrame on the same scheduler tick.
- **Performance mode** (spec Change 6, item 13; numbers in `Config.Performance.PerformanceMode`): full models within 60 studs, LOD1 to 150, LOD2 beyond that, 20 animated at most. Other players' gardens are hidden beyond 120 studs.
- **Other players' gardens out of view:** hide them (spec: "hidden beyond 300 or when in another player's garden outside view").

## How to import (once, in Studio)

1. Upload `MutantPalette.png` and the 12 `aura_palettes/*.png` as Images. Note the asset ids.
2. Import the 128 FBX files with the 3D Importer (bulk import works). Each file becomes **one MeshPart**; if the importer wraps it in a Model, keep only the MeshPart. Name them `LOD1_<Body>` / `LOD2_<Body>` and store them in `ReplicatedStorage.MutantLODs.LOD1` / `.LOD2`.
3. Set these on every LOD MeshPart (a command-bar loop is easiest):

   ```lua
   local LOD = require(game.ReplicatedStorage.MutantLODs.LOD_Data) -- LOD_Data.lua as a ModuleScript
   local PALETTE = "rbxassetid://<MutantPalette id>"
   for _, folder in { game.ReplicatedStorage.MutantLODs.LOD1, game.ReplicatedStorage.MutantLODs.LOD2 } do
   	for _, p in folder:GetChildren() do
   		local lod, body = p.Name:match("^(LOD%d)_(%w+)$")
   		local d = LOD[body]
   		p.TextureID = PALETTE                 -- one texture for all 128 meshes
   		for _, s in p:GetChildren() do if s:IsA("SurfaceAppearance") then s:Destroy() end end
   		p.Material = Enum.Material.SmoothPlastic
   		p.Color = Color3.new(1, 1, 1)
   		p.Anchored = true
   		p.CanCollide, p.CanTouch, p.CanQuery = false, false, false
   		p.CastShadow = false                  -- far away: shadows cost more than they show
   		p.CollisionFidelity = Enum.CollisionFidelity.Box
   		p.RenderFidelity = Enum.RenderFidelity.Automatic
   		p.PivotOffset = CFrame.new(lod == "LOD1" and d.lod1Pivot or d.lod2Pivot)
   	end
   end
   ```

4. **Check once:** put `Kit_Wolf` and `LOD1_Wolf` side by side with the same `PivotTo(cf)`. They must overlap exactly. The offsets assume the importer centres the mesh on its bounding box and keeps the kit's axes (front −Z). If the LOD sits mirrored front-to-back, negate the Z of every pivot offset.

## Sizes, auras, stars

- **Size scaling** (mutant size multiplier `s`): `lod.Size = template.Size * s` and `lod.PivotOffset = CFrame.new(pivot * s)`, using the `LOD_Data` values.
- **Auras:** a textured MeshPart cannot be tinted with `Color`. But the game's auras are already **palette swaps** (`Palette_Gold`, `Palette_Diamond`, …), so the LODs can show them too: set `lod.TextureID` to the matching `MutantPalette_<Aura>` id. For Rainbow, use one frame (e.g. `MutantPalette_Rainbow3`) on LODs, or cycle at most twice a second. Aura **rings, particles and Highlights** stay on the full model only.
- **Upgrade stars, name billboards, damage numbers:** full model only, under 120 studs.
- **Mutation overlays and traits:** full model only. At 120+ studs they are a few pixels.

## Totals

Averages over the 64 bodies (from `lod_stats.csv`). "Full kit" counts only the base-body parts of the rigged kit. A spawned mutant also has its traits and aura parts, so the real savings are larger. Each `Kit_<Body>` holds 344 parts on average once every optional trait, mutation and aura is included.

| Per mutant | Parts | Tris | Animated |
|---|---|---|---|
| Full kit, base body | 20.1 (5 to 52) | 11,887 | yes |
| LOD1 | **1** | **4,968** (−58 %) | no |
| LOD2 | **1** | **175** (−98.5 %) | no |

| A garden of 30 mutants | Parts | Tris |
|---|---|---|
| all full kits | 602 | 356,600 |
| all LOD1 | 30 | 149,000 |
| all LOD2 | 30 | 5,200 |

**One client on a server of 8 players with 30 mutants each (240 mutants):**

| | Parts | Tris | Animated rigs |
|---|---|---|---|
| before (every mutant a full animated kit) | 4,815 | 2.85 M | 240 |
| after (own 30 full, 60 neighbours in LOD1, 150 beyond 300 hidden) | 662 (−86 %) | 655 k (−77 %) | 30 (−88 %) |
| after, with LOD2 for those 60 neighbours | 662 (−86 %) | 367 k (−87 %) | 30 |

The memory cost is small: the 128 LOD meshes total 13.9 MB of FBX, all sharing one 512 px texture.
