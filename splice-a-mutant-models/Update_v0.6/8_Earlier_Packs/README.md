# Earlier packs that v0.6 builds on

v0.6 assumes the game already has these. **Phase 0 checks which are live.** Install only what is missing, oldest
first. Each pack has its own `README.md` and `CODE_SESSION_BRIEF.md` (or developer guide) with the import steps.

The folders sit side by side here, as they do in the repo (`splice-a-mutant-models/`), so the links between them
work.

**The zip comes in two parts** (an upload limit). Unzip both into the same place: they share the top folder
`GrowAMutant_v0.6_Update/`. Part 2 holds only `8_Earlier_Packs/Walk_Animations/` (the 64 mutant kits and walks).

| Order | Folder | What | v0.6 needs it for |
|---|---|---|---|
| 1 | `World_Redesign/` | the world layout and model kit, including the **Feral Wilds** island, its placement data and maps | the new islands copy the Feral Wilds layout; `Portal_ToFrozen` goes at the end of its Storm area |
| 2 | `Roster_Expansion_v0.4/` | the 64-body roster: species data (`1_Data/`), body, trait and mutation icons (`2_Icons/`) | the new stands sell v0.4 species (Chronowyrm, Worldroot, Quasar, Sentinel ...) |
| 3 | `Walk_Animations/` | the **64 rigged mutant kits** (`2_Rigged_Kits/Kit_<Body>.fbx`), their walk animations and the RigSetup tool | island monsters and bosses are these kits, recoloured, with boss gear; the LOD meshes line up with them |
| 3 | `fbx/MutantTraits/`, `fbx/MutantMutations/` | stand-alone trait and mutation models (the v0.4 roster guide uses them for Dex previews) | optional |
| 4 | `Mutant_Reveal_v3/` | the 3D obtain (hatch) animation: spec, models, storyboards, preview videos | new eggs hatch with this reveal; no change in v0.6 |
| 5 | `Big_Update_v0.5/` | v0.5: luck, 1-in-X rarity, rebirth, Inventory, luck items, mockups, simulator | everything in v0.6 builds on it |

Left out to keep the zip smaller (all are in the repo):

- `Walk_Animations/1_Previews/gif/` and `mp4/`: one preview clip per mutant. `1_Previews/All_Walks.mp4` (included)
  shows all 64 walking.
- `World_Redesign/5_Tools/World_Assembled.blend`: the Blender scene used to render the concept shots.
- The source bodies `fbx/MutantBodies/`: only needed to rebuild the LOD meshes (`blender/make_lods_v06.py`).
- Older packs that the ones above replace: `Mutant_Reveal/` (the v2 reveal; v3 replaces it), `v0.3_Update/` and
  `UI_Design_Package/` (v0.5 and v0.6 supersede them).
