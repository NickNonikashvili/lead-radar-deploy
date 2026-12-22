# Earlier packs that Update 3 builds on

Update 3 assumes the game already has these. **Phase 0 checks which are live.** Install only what is missing,
oldest first. Each pack has its own `README.md` and developer guide (or `CODE_SESSION_BRIEF.md`) with the import
steps.

In the zip the folders sit side by side here, as they do in the repo (`splice-a-mutant-models/`), so links between
them work. (In the repo this folder holds only this file: the packs are its neighbours.)

| Order | Folder | What | Update 3 needs it for |
|---|---|---|---|
| 1 | `World_Redesign/` | the world layout and model kit: main islands, gardens, the Feral Wilds island, placement data, maps | garden areas for the wander system (item 1); boss arenas; where the stands go |
| 2 | `Roster_Expansion_v0.4/` | the 64-body roster: species data, body, trait and mutation icons | the body list that `MutantBodies` maps to body and attack types |
| 3 | `Walk_Animations/` | the **64 rigged mutant kits** (`2_Rigged_Kits/Kit_<Body>.fbx`), their walks, `RigSetup.lua`, `ImportFixup.lua` | the rig every new animation plays on; LOD0 kits in `3_Mutant_Models_LOD0` keep the same bones |
| 3 | `fbx/MutantTraits/`, `fbx/MutantMutations/` | trait and mutation models | optional (Dex previews) |
| 4 | `Mutant_Reveal_v3/` | the 3D obtain animation | no change in Update 3 |
| 5 | `Big_Update_v0.5/` | luck, 1-in-X rarity, rebirth, Inventory, levels, mutant damage stat | damage numbers, levels |
| 6 | `Update_v0.6/` | Update 2: level 300, Frozen Wild and Abyss Wild, bosses and boss gear, Upgrader, LOD meshes, performance rules | monster HP curve, boss list, LOD rules, Wild islands where pistols and bosses live |

Left out to keep the zip smaller (all are in the repo):

- `Walk_Animations/1_Previews/gif/` and `mp4/`: one preview clip per mutant. `1_Previews/All_Walks.mp4` (included)
  shows all 64 walking.
- Blender scenes (`*.blend`).
- Older packs that these replace: `Mutant_Reveal/` (v2), `v0.3_Update/`, `UI_Design_Package/`.
