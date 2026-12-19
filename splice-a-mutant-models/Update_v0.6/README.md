# Grow a Mutant v0.6 update pack

Everything the code session needs for the owner's v0.6 spec (8 changes: level 300, Frozen Wild and Abyss Wild,
Upgrader instead of the Splicer, doors lock again at rebirth, no egg odds in the Inventory, performance,
1.5 s mutant cooldown, 19 R$ cooldown skip).

**Two zips:** Part 1 (everything else) and Part 2 (the 64 mutant kits and walks, in `8_Earlier_Packs/Walk_Animations/`).
Unzip both into the same place.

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
| `7_Eggs/` | the new eggs: models and Inventory icons (Frost, Abyss, Trench, Helix Gift, Static) |
| `8_Earlier_Packs/` | the earlier packs v0.6 builds on (v0.5, mutant kits and walks, v0.4 roster, world redesign, Mutant Reveal v3), for anything not live in the game yet |
| `blender/` | Blender scripts for the models (only needed to change the art) |

**From earlier packs** the game should already have the 64 mutant kits (island monsters are made from them), the
Feral Wilds island, the v0.4 roster, v0.5 and the Catalyst, Rainbow Serum and Essence items. Phase 0 checks them;
anything missing is in `8_Earlier_Packs/` (see its `README.md`).

Models: FBX, front faces -Z, pivot at the bottom centre, sizes in studs, `__Neon_<Colour>` and `__Glass_` suffixes,
as in earlier packs. Run `tools/ImportFixup.lua` once in Studio after importing (it sets Neon and Glass from the names).

The Blender scripts that build the models are in `blender/` in the zip (in the repo: `splice-a-mutant-models/blender/`).
Rebuild with `build.py --modules v06_upgrader,v06_frost,v06_abyss,v06_portals,v06_gear,v06_eggs --render`; the mutant LODs
come from `make_lods_v06.py`. The code session does not need these: they are only for changing the art.

Start order for the code session: Phase 0 discovery in the spec, then section 12 of the developer file.
