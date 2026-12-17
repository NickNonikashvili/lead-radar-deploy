# Luck items (v0.5)

14 new models for the luck system. Built in Blender from `blender/sam/models_luck.py` (module `luck` in
`blender/build.py`), the same way as every other model in the game.

| Folder | What |
|---|---|
| `fbx/LuckItems/` | 5 Luck Potions (x2, x5, x10, x25, x100), Clover Leaf, 4 Clover Charms (Bronze, Silver, Gold, Rainbow) |
| `fbx/LuckWorld/` | 3 Totems (Luck, Golden, Glitch) and the Potion Mixer for the Market Hall |
| `icons/` | 512 px icons for the Inventory (transparent background) |
| `Luck_Items_Sheet.jpg` | all 14 on one sheet |
| `manifest_luck.json` | sizes, triangle counts and parts of each model |

## Import

1. Import the FBX with the 3D Importer.
2. Select them and run `ImportFixup.lua` (in `../../World_Redesign/5_Tools/` or `../../Walk_Animations/4_Tools/`).
   It turns `<Part>__Neon_<Colour>` into Neon and `<Part>__Glass_<Colour>_<NN>` into Glass with NN% transparency.
   Every colour these models use is already in its palette.
3. Front faces -Z. Potions and charms are held items (pivot at the bottom centre). Totems stand on the ground
   (about 9 studs tall). The Mixer is about 7 x 7 x 6 studs.

## Moving parts (optional)

| Model | Part | Idea |
|---|---|---|
| Potions | `Liquid`, `Liquid__Neon_*` | slow bob; the x100 cubes spin |
| Totems | `Ring__Neon_*`, `Sparks__Neon_*` | rings spin slowly around the clover while the totem works; turn the Neon parts to SmoothPlastic when it runs out |
| Potion Mixer | `Goo__Neon_*` | bubbles; a short puff from the tap when a mix finishes |

Keep it slow and soft (rule 8): no flashing, and a still version for Reduced Motion.
