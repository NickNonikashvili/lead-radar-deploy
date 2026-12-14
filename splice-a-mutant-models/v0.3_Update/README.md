# Grow a Mutant v0.3: everything for this update

This folder has everything for the v0.3 update:

- the new game rules and code
- the 32 mesh mutants
- the splice animation
- the new name and logo
- the design documents

## What's in it

| Folder | What | Size |
|---|---|---|
| `CLAUDE_HANDOFF.md` | **Instructions for the Claude session that writes the game code.** Give it this first. | small |
| `1_Code/` | the code changes, ready to paste in, and their tests | small |
| `2_Models/` | 32 mutant kits (`.fbx`), the Splicer, aura palette textures, previews | 62 MB |
| `3_Icons/` | 512 px icons, including all 32 bodies | |
| `4_Branding/` | Grow a Mutant logo, game icon, thumbnail, tier sheet, full roster picture | |
| `5_Splice_Video/` | the "toss into the Splicer" animation video + storyboard | |
| `6_Specs/` | design documents (tiers, bodies, splice animation, UI) | small |
| `7_UI_Boards/` | UI design pictures with the 12 tiers | |

## Step 1: give the code session its files

The code session only needs the text files:

- `CLAUDE_HANDOFF.md`
- everything in `1_Code/`
- everything in `6_Specs/`

`GrowAMutant_v0.3_ForCodeSession.zip` holds exactly those (next to this folder in the delivery, or
make it by zipping those three). Upload it together with the v0.2.0 handoff that session already uses,
and say:

> Read CLAUDE_HANDOFF.md and do the v0.3 update, phase by phase. Give me a new installer at the end.

It does the code in phases A–E and tells you when it needs you in Studio.

## Step 2: what you do in Studio

The code session can't import 3D models, so these are yours. `CLAUDE_HANDOFF.md` section 6 has the
details.

1. **Import the 32 kits** from `2_Models/MutantKits/` into `ReplicatedStorage/MutantAssets/Kits`.
   Don't rotate them.
2. Select them and run `1_Code/ImportFixup.lua` in the Command Bar.
3. **Upload the palette pictures** in `2_Models/textures/`. Give their ids to the code session.
4. **Facing check:** drag `Kit_Wolf` into the world. Its face should point along the blue Z arrow.
   Tell the code session if it doesn't.
5. If your plots don't have the new Splicer yet, import `2_Models/Lab_Splicer.fbx`.
6. Optional: upload the 9 splice sounds (list in `6_Specs/Splice_Animation.md` section 7).
7. **On the Roblox website:**
   - rename the game to **Grow a Mutant**
   - upload `4_Branding/GameIcon_1024.png` as the icon
   - upload `4_Branding/Thumbnail_1920x1080.png` as a thumbnail

Player saves are safe. The save name stays the same, and everyone keeps their mutants.

## Step 3: test

The test list is in `CLAUDE_HANDOFF.md` section 7. Most of it takes a few minutes in Play mode, using
a Studio-only test code that gives you every body. Messages to every server only work in the
published game, so try that one with a friend after you publish.

## Decisions for you

1. **Income at the very top.** A top mutant earns about 4.1 million coins a second, against about
   1,600 for the best v0.2 mutant. You could leave it (it takes a long time to get there), or add a
   soft cap so the top earns about 100k a second. Section 9 of the handoff explains it.
2. **Reaper and Golem bosses, Axolotl as a VIP reward:** now, or in a later update?
3. **The intro video** still shows the old name and old mutants. I can remake it.
