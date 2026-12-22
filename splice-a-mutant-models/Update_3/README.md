# Grow a Mutant · Update 3 pack

Everything the code session needs for the owner's Update 3 spec (14 items): mutants that wander and look better,
pets that follow and animate, full animation sets for all 64 bodies, attack types, Feral Wild bosses with 3 phases,
swords and pistols, Essence powers with mastery, the Monster Arena, balance, design and animation quality, reel
spins for the Upgrader and the Splicer, and 3 free Quick Skips a day.

**The zip comes in 3 parts** (an upload limit). Unzip all three into the same place: they share the top folder
`GrowAMutant_Update3/`.

| Part | Holds |
|---|---|
| 1 | the docs, config, mutant animations, close-view mutant models, effects, weapons and props, player animations, first UI files |
| 2 | the rest of the UI mockups, balance, tools, Blender scripts, and the earlier packs (Update 2 / v0.6, v0.5, world redesign, v0.4 roster, Mutant Reveal v3) |
| 3 | the 64 rigged mutant kits and walks (`9_Earlier_Packs/Walk_Animations/`) and the trait and mutation models |

**Give the code session two files first:**

1. `0_Spec/GrowAMutant_Update3_Spec.md`: the owner's spec (what to build).
2. `UPDATE_3_FOR_DEVELOPER.md`: every number, model, animation, screen and decision (what the spec left open).

Then the folders:

| Folder | What |
|---|---|
| `1_Config/ReplicatedStorage/Config/Update3/` | 10 config ModuleScripts, ready for Studio (`Balance.lua` also has the formulas) |
| `2_Mutant_Animations/` | animation sets for all 64 bodies, attachment points, previews, `ANIMATIONS.md` |
| `3_Mutant_Models_LOD0/` | polished close-up mutant kits (same rig), before/after renders, `LOD0_MODELS.md` |
| `4_VFX/` | effect textures and flipbooks, telegraphs, hazard pools, projectiles, weak points, ability and essence icons, `VFX.md` |
| `5_Weapons_and_Props/` | 25 swords, 15 pistols, icons, weapon effects, Sword and Pistol Stands, Essence Shop machine, Arena Gate |
| `6_Player_Animations/` | R15 player animations: sword, pistol, all 20 abilities |
| `7_UI/` | 20 screen mockups at phone size (844 x 390) |
| `8_Balance/` | `BALANCE.md`: every balance table and check, with charts and the simulator |
| `tools/` | scripts that made the numbers, config and mockups (`data_u3.py` is the single source of numbers) |
| `blender/` | Blender scripts for the models (only needed to change the art) |
| `9_Earlier_Packs/` | the packs Update 3 builds on (Update 2 / v0.6, v0.5, mutant kits and walks, v0.4 roster, world redesign, Mutant Reveal v3), for anything not live in the game yet |
| `DESIGN_DECISIONS.md` | the shared design brief: body and attack type table, animation names, weapon, ability and boss lists |

Models: FBX, front faces -Z, pivot at the bottom centre, sizes in studs, `__Neon_<Colour>` and `__Glass_` suffixes,
as in earlier packs. Run `ImportFixup.lua` (in `9_Earlier_Packs/Walk_Animations/4_Tools/`) once in Studio after
importing.

All art is original. Player text never says "kill" or "defeat" (monsters are calmed) and shows the top tier as
`?@$73.gndkx!`.
