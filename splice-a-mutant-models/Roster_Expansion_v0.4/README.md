# Grow a Mutant: Roster Expansion v0.4

**32 new bodies, 16 new traits and 12 mutations**, built to match the live game (GAME_STATE.md): its 12 tiers,
its numbers and its names.

- **64 mutants** now, at least two in every tier. **Divine finally has bodies of its own** (Qilin, Haloray,
  Sunscarab), and **Null** joins Glitch at tier 12.
- **16 traits** with 4 new slots (face, jaw, neck, shoulders), so more of them can show at once, and 10 new
  secret combos.
- **12 mutations**, in the spirit of the 4 event marks: weather and events leave a lasting look on a mutant in
  the garden and multiply its income (Frozen ×1.5 up to Corrupted ×10). They come with 4 new weathers and a
  new lab event, Haunted Hour.
- **Kits, icons and walks** for every new body: the Roblox kit with every trait, aura and mutation part, a 512 px
  icon, and a rig with a walk cycle.

## Start here

| File | For |
|---|---|
| `3_Sheets/Roster_64.png` | all 64 mutants at a glance, the new ones marked |
| `3_Sheets/Tier_Sheet_64.png` | the mutants tier by tier |
| `3_Sheets/Traits_v04.png`, `3_Sheets/Mutations_v04.png` | the 16 traits and the 12 mutations |
| `3_Sheets/Mutations_Showcase.png` | each mutation on a few different bodies |
| `Roster_Spec.md` | the design: every number, rule and source |
| `CODE_SESSION_BRIEF.md` | what the game code has to do (give this to the game-code Claude session) |

## What is in the folder

| Folder | Contents |
|---|---|
| `1_Data/` | `RosterV04Data.lua` (ModuleScript) and `roster_v04.json`: every number in the spec |
| `2_Icons/` | `Bodies/` 64 body icons, `Traits/` the 16 new trait icons, `Mutations/` the 12 mutation icons (512 px, transparent) |
| `3_Sheets/` | roster, tier, new-body, trait, mutation and showcase sheets |

The models live next to this folder, where the earlier updates put them:

| Folder | Contents |
|---|---|
| `../Walk_Animations/2_Rigged_Kits/` | the 64 rigged kits, `Kit_<Body>.fbx` (import these into the game) |
| `../Walk_Animations/3_Animations/` | the 64 walk animations and their data |
| `../Walk_Animations/1_Previews/` | a walk clip of every mutant, and `All_Walks.mp4` |
| `../fbx/MutantKits/`, `../fbx/MutantBodies/` | the same kits unrigged, and the bare bodies |
| `../fbx/MutantTraits/`, `../fbx/MutantMutations/` | stand-alone trait and mutation models |

In the zip, all of these are in one folder.

## Notes

- **Colours.** The shared palette texture is full, so the new bodies use colours already on it. No texture
  changes, and every exported model keeps working.
- **Kits.** The 32 old kits were re-exported too: they gained the new trait and mutation parts. The old Toxic
  and Void aura parts are gone from the kits, because the live game has neither aura (the stand-alone aura
  models stay).
- **Walks.** The 32 old walk animations are unchanged, so their published ids stay valid; only the 32 new ones
  need publishing.
- **Open decisions** for the owner are at the end of `Roster_Spec.md`: a 36-body shop, Null's odds, the top
  incomes and Corrupted's ×10.

## Rebuilding

Everything is generated from `blender/`:

- `sam/roster_v04.py`: the design data.
- `sam/bodies_v04_a.py` to `sam/bodies_v04_d.py`, `sam/traits_v04.py` and `sam/mutations_v04.py`: the models.
- `anim/rigs_v04_a.py` to `anim/rigs_v04_d.py`: the rigs and walk settings.
- `make_spec_v04.py` and `make_roster_sheets_v04.py`: the spec, the data files and the sheets.
