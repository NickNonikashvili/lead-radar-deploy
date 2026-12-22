# LOD0 mutant models (Update 3, item 1)

Better-looking garden mutants for the **close view only** (LOD0, under 120 studs). Far away, the LOD1 and LOD2
meshes from Update 2 (`Update_v0.6/5_Performance_LOD/`) stay exactly as they are.

## What is in this folder

| File | What |
|---|---|
| `fbx/Kit_<Body>_LOD0.fbx` (64) | The polished kits. Same structure as `Walk_Animations/2_Rigged_Kits/Kit_<Body>.fbx`: same parts, same part names (`<Group>@<Bone>`, `__Neon_<Colour>`, `__Glass_<Colour>_<NN>`), same `Rig_*` joint markers in the same places. `ImportFixup.lua` and `RigSetup.lua` work on them unchanged, and every walk and Update 3 animation plays on them. |
| `Palette_Gradient.png` | The new shared texture (512 px, the same 16 x 16 colour grid). |
| `aura_palettes/Palette_Gradient_<Aura>.png` (12) | The same for the aura palette swaps: Gold, Diamond, Shadow, Toxic, Void, Cosmic, Rainbow1-6. |
| `part_counts.json` | Per body: parts, neon parts, shadow-casting parts, triangles, size, what was hand-tuned. |
| `Before_After_Sheet.png` | All 64, before (left) and after (right). |
| `closeups/<Body>_Before_After.png` (8) | Large side-by-side views of the most improved bodies. |

FILLED_IN_BELOW
