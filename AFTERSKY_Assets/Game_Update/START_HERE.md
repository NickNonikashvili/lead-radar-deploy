# AFTERSKY: start here

**For the Claude session that builds the game.** This folder is everything you need to turn AFTERSKY into a finished,
professional-feeling Roblox game: the rules, the steps, the scripts, the models, the animations and the whole design.

## What the owner asked for
1. The game should feel like a professional, polished game: loading screen, main menu, settings, and everything else a
   finished game has.
2. The mechanics should feel polished too: movement, combat, enemies, camera, menus.
3. Beasts and map items should be the size they would be in real life.

## Read in this order
1. This page.
2. `1_UPDATE_RULES/UPDATE_RULES.md`: what "finished" means, as rules you can check.
3. `2_HOW_TO_BUILD/HOW_TO_BUILD.md`: the 13 steps, in order, each with a check.
4. When a step needs it: `7_GAME_CONTENT/Redesign_v3/AFTERSKY_v3_Design.md` (the full game design) and the other files it names.

Don't read everything first. The folder is large, and the steps tell you when each file matters.

## What's in the folder

| Folder | What's inside |
|---|---|
| `1_UPDATE_RULES/` | The rules (also as PDF), the size of all 1,053 models (`REAL_SCALE_TABLE.csv`), pictures of beasts and props beside a person |
| `2_HOW_TO_BUILD/` | The guide |
| `3_SCRIPTS/` | The new scripts, packed for Studio (`AFTERSKY_Update.rbxmx`), the earlier v3 scripts (`AFTERSKY_Base_v3.rbxmx`), `Install.lua`, and every new script as a readable file |
| `4_SCREENS/` | How each new screen looks on PC, phone and tablet |
| `5_MODELS/` | All 1,053 models (FBX and textures), the list, contact sheets, one preview each |
| `6_ANIMATIONS/` | 2,059 player and power clips in one Studio file, 988 creature clips (FBX), the effects and sound cue data, one showcase video per rarity |
| `7_GAME_CONTENT/` | The v3 design, bug list, build order, all 57 constellations with abilities and missions, races, prices, story and entrance scene, world map and terrain, location designs, UI kit and mockups, icons, store pictures |

**It comes as 12 zip files.** Unzip all of them in the same place; they join into this one folder. If something is missing, a part is missing:

| Part | Contains |
|---|---|
| 01 | `1_UPDATE_RULES`, `2_HOW_TO_BUILD`, `3_SCRIPTS`, `4_SCREENS`, `7_GAME_CONTENT/Location_Designs`, `7_GAME_CONTENT/Redesign_v3` |
| 02 | `7_GAME_CONTENT/Redesign_v3`, `7_GAME_CONTENT/Reference`, `7_GAME_CONTENT/Story`, `7_GAME_CONTENT/UI`, `7_GAME_CONTENT/World_Build`, `6_ANIMATIONS` |
| 03 | `6_ANIMATIONS` |
| 04 | `6_ANIMATIONS`, `5_MODELS/ASSET_LIST.csv`, `5_MODELS/Accessories`, `5_MODELS/Constellations`, `5_MODELS/Environment` |
| 05 | `5_MODELS/Environment` |
| 06 | `5_MODELS/Environment` |
| 07 | `5_MODELS/Environment` |
| 08 | `5_MODELS/Environment`, `5_MODELS/Items`, `5_MODELS/Missions` |
| 09 | `5_MODELS/Missions` |
| 10 | `5_MODELS/Missions`, `5_MODELS/Monsters` |
| 11 | `5_MODELS/Monsters`, `5_MODELS/NPCs`, `5_MODELS/README.md`, `5_MODELS/Weapons`, `5_MODELS/Wearables` |
| 12 | `5_MODELS/Wearables`, `5_MODELS/_ContactSheets`, `5_MODELS/_Previews`, `5_MODELS/manifest.json` |

**Old names.** Older documents were updated to this folder's paths, but PDFs and pictures still use the old ones: `Animations/` is now
`6_ANIMATIONS/`; `Weapons/`, `Monsters/`, `Environment/` and the other model folders are in `5_MODELS/`; `Redesign_v3/`, `UI/`, `Story/`,
`World_Build/` and `Location_Designs/` are in `7_GAME_CONTENT/`. Paths that begin with `_Source/` are the tools that made the files. They aren't included, and you don't need them.

**Left out on purpose:** files this update replaces (the first loading screen, the v3 `InputController`, the v2 `SettingsMenu`): use the ones in `3_SCRIPTS/`.
Showcase videos of the other 53 kits: every kit has an animated picture in `6_ANIMATIONS/Previews/Constellations/` instead.

## How to work

1. **Look before you build.** The game may already have parts of this. Keep what works, and replace only what the rules replace.
2. **Never delete the owner's work.** Move old things to a backup folder. Ask before you remove or restart anything big.
3. **Save a version of the place before each step,** and work on a copy until the owner says it can go live.
4. **Finish a step before the next one.** A step is done when its check passes in Studio, not when the code is written.
5. **Test in the real thing.** Press Play, look at the screen, read the output. Say honestly what you couldn't test
   (a real phone, 8 players) and ask the owner to try it.
6. **Reuse the scripts here.** If one has a fault, fix it; don't write a second one beside it.
7. **Keep `PROGRESS.md`:** each step, its check, what's open, and why you skipped a SHOULD rule.
8. **Never put a password or key in chat, code or a file.** The owner enters those themselves.
9. If something here is wrong or impossible in Roblox, do what works, and tell the owner what you changed.

## What only the owner can do (ask early, all at once)

- Upload pictures and sounds, or approve that you do it. Ids that are 0 are waiting for this.
- Choose sounds and music. The only audio here is for the entrance scene.
- The entrance scene's music was made with MusicGen, an AI model with a non-commercial licence. Replace it or
  clear it before the game earns money.
- Avatar limits (rule S4), age questionnaire, prices, products, gift codes, studio name in the credits.
- Play on a real phone, and with friends.

## Known limits, so nothing surprises you

- **None of this has run in Roblox Studio.** The scripts of this update passed about 360 automatic checks (PC and phone) in
  a stand-in for Roblox, plus 797 checks of the size tool. The older v3 scripts and the 5,900-line effects script
  were only checked for syntax. Expect some first-run fixes.
- Sizes were calculated from the model files. Whether Roblox scales a rigged monster's animation correctly must be tested once,
  in step 4, before you scale all of them.
- Limits like frame rate and memory in the rules are targets. Nobody has measured them yet.
- Larger than life on purpose: bosses, gods, giants, myths. Weapons also keep their size. The owner can change that.

## The first message for the other session
The owner can paste this:

> Read START_HERE.md in the AFTERSKY_Game_Update folder and follow it. First look at my current place and tell me what
> already exists, what this update will change, and what you need from me. Don't change anything until I say go. After that,
> work through HOW_TO_BUILD.md step by step, and show me the result of each step's check.
