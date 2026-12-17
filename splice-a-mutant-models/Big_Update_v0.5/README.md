# Grow a Mutant: Big Update v0.5

**Start with `UPDATE_v0.5_FOR_DEVELOPER.md`.** It is the full design for the game-code Claude session:
"1 in X" rarity in place of Power and Rank, the luck system (potions, totems, charms, giving luck, Wilds
drops), the new economy and curve, the rebirth revamp (Prestige removed), the Inventory and HUD hierarchy,
save migration, extra ideas, analytics and tests.

| Folder | What |
|---|---|
| `UPDATE_v0.5_FOR_DEVELOPER.md` | the design, with every table |
| `1_Data/` | all numbers: `update_v05.json`, `UpdateV05Data.lua` (drop-in ModuleScript data) and `tables.md` |
| `2_Simulator/` | the model player that checked the pacing, its results and charts |
| `3_Luck_Items/` | 14 new models (5 Luck Potions, Clover Leaf, 4 Clover Charms, 3 Totems, Potion Mixer): FBX, icons, sheet |
| `4_UI_Mockups/` | 9 phone mockups (844 x 390 points, 2x) in the game's UI kit, and their HTML |
| `tools/` | scripts that make the data, mockups and the MD; change numbers in `update_data.py` |

The 3D obtain animation is in `../Mutant_Reveal_v3/`; the 64 mutants, traits, mutations and walks are in
`../Roster_Expansion_v0.4/` and `../Walk_Animations/`.

To change a number: edit `tools/update_data.py`, then run `python3 update_data.py`, then
`python3 ../2_Simulator/simulate.py` (optional check), then `python3 make_md.py`.
