# Grow a Mutant v0.6 update pack

Everything the code session needs for the owner's v0.6 spec (8 changes: level 300, Frozen Wild and Abyss Wild,
Upgrader instead of the Splicer, doors lock again at rebirth, no egg odds in the Inventory, performance,
1.5 s mutant cooldown, 19 R$ cooldown skip).

**Give the code session two files first:**

1. `0_Spec/GrowAMutant_Update_Spec.md`: the owner's spec (what to build).
2. `UPDATE_v0.6_FOR_DEVELOPER.md`: every number, model, screen and decision (what the spec left open).

Then the folders:

| Folder | What |
|---|---|
| `1_Config/ReplicatedStorage/Config/` | the config ModuleScripts (numbers only), ready for Studio |
| `2_Islands/` | Frozen Wild and Abyss Wild art, portals, boss gear, maps, `ISLANDS.md` |
| `3_Upgrader_and_Props/` | Upgrader machine, door barrier, effects, `UPGRADER.md` |
| `4_UI/` | 12 screen mockups and icons |
| `5_Performance_LOD/` | low-detail meshes for all 64 bodies, `PERF_LOD.md` |
| `6_Simulator/` | economy simulator, results and charts |
| `tools/` | scripts that made the numbers, config and mockups |

Models: FBX, front faces -Z, pivot at the bottom centre, sizes in studs, `__Neon_<Colour>` and `__Glass_` suffixes,
as in earlier packs. The Blender scripts that build them are in `../blender/` (`build.py --modules ...`).
