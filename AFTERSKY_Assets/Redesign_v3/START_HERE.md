# AFTERSKY v3: start here (for the Claude session building the game)

You are building **AFTERSKY v3** in Roblox Studio. The designer liked the world, the map, the models and the
renders, but found the gameplay boring. v3 keeps all of that, and rebuilds the game around a fast, flashy loop,
the kind that makes Roblox hits like Blox Fruits work, with this game's own world, story and identity. Read this page,
then `AFTERSKY_v3_Design.md` (the full spec), then `BUILD_ORDER.md` (what to build first). Before
building combat, read `BUILD_POWER_ANIMATIONS.md` (how to wire every constellation move's animation, effects, hit and
movement) with its design file `AFTERSKY_Power_Animations.pdf`.

## The game in one paragraph
You wake up in the ash around Kindle, the last town, and step out into a vivid, colorful world. You level up by
fighting (monsters 5+ levels above you are a real wall), earn **Star Dust**, and pay the **Star Seer** in Kindle
for **rumors**. A rumor names a random fallen star and shows roughly where it fell, with clues. You go there, solve
or fight through one of that star's **4 randomized missions**, and get the star as a **physical item**. Bond it to
gain its full moveset (Z X C V F), master it, and take it into open-world PvP or the **Colosseum**, a separate
place where duelists fight and spectators bet. Who you are is three things: your **Race** (rolled), your **Class**
(chosen) and your **Constellation** (found, or bought permanently with Robux).

## What changed from v2 (the old GDD)
| v2 | v3 |
|---|---|
| The whole world is ashy and dark | Only Kindle and the Graveyard of Trucks stay ashy. Every other region is vivid (see `Art/Regions`) |
| Constellations are permanent once earned | **Physical** stars (from missions) are lost when you bond another. **Permanent** stars are Robux-only and live in a Vault |
| Fixed secret triggers, no clues anywhere | The **Star Seer** sells random rumors (Star Dust, odds shown); each star has **4 random mission variants** with **3 clues** |
| Powers: passive + 3-4 abilities | Full kits built on a **unique signature mechanic** from each star's story: passive, M1 combo, **Z X C V F** with tap and hold versions, mastery unlocks, an **Awakening** (56 kits plus the ???, an **Outer God** with his own grade, in `data/`, printed in `AFTERSKY_Constellation_Abilities.pdf`) |
| Titles | **Removed**. The three pillars are Race, Class, Constellation (stats matter less) |
| No races | **8 races** (Human, Elf, Dwarf, Wildkin, Tideborn, Sylph, Ashen, Starborn), each evolving V1 to V4 |
| Forge is a menu | Forge is a **place**: walk to an anvil, choose items, heat, hammer, quench |
| Colosseum inside Kindle | The Colosseum is a **separate Roblox place**: duelists and betting spectators |
| A low level could kill far higher monsters | **Level-gap scaling**: +5 levels is a struggle, +8 is a wall, and upsets pay out huge XP |
| Blender-style map | A **painted 2D map** (`Art/Map`) with tiles and label data for the in-game map |
| Plain inventory icons | **Rounded rarity cards** rendered from the real models (`Art/Icons/cards`) |
| Older UI kit | A new **rounded, modern fantasy UI** (`UI_Mockups/png` + `Luau/Shared/Theme.lua`) |

## Keep from the existing pack (don't rebuild these)
- All 1,053 models in `AFTERSKY_Assets/` (weapons, wearables, monsters, NPCs, environment, skyscrapers, landmarks).
- The world layout, terrain tiles and coordinates (`World_Build/`). Only the lighting and colors change (v3 palettes).
- The loading screen (`UI/LoadingScreen`) and the entrance scene (`Story/EntranceScene`).
- The animation pack (`Animations/`): core and combat animations as they are, plus the **v3 constellation powers**: every v3 ability, M1 string and Awakening has its own individually choreographed clips (the v4 animation pack: no shared base animations; quick presses 2.5-4.5 s, F ultimates 5-9 s, Awakenings 6-10 s; `Animations/Spec/Constellation_Powers.md`, look-up module `PowerAnimationMap`, sources in `_Source/animation/authoring/v4/kits/`), and every one of them has its own **particles and effects** recipe played on the animation's markers by `PowerVFX` (`Animations/Spec/Powers_VFX.md`; showcase reels `<Kit>_Showcase.mp4`: each kit in an arena with training dummies, every move at its real range, big moves with set-pieces such as serpents, colossi and falling peaks). The v2 kit animations moved to `Animations/_Legacy_v2/`.
- The story (Wren, the Pages, the Count, the Living Sky): it continues through the Fable missions.

## What's in this folder
| Path | What it is |
|---|---|
| `AFTERSKY_v3_Design.md` | **The spec.** Every system, rule and number |
| `BUILD_ORDER.md` | Milestones with acceptance checks, in order |
| `BUG_FIXES.md` | The playtester's 34 bugs (translated) with a fix for each. Fix them in milestone 1 |
| `data/constellations_v3.json` | All 56 constellation kits + 224 missions (4 per star) with rumors and clues, and the ??? (Outer God, earned through the hidden ending: spec 3.3) |
| `AFTERSKY_Constellation_Abilities.pdf` / `.md` | Every kit, readable: legend, signature mechanic, passive, moves (tap and hold, story link), awakening |
| **`BUILD_POWER_ANIMATIONS.md`** | **How to build the constellation moves in Roblox**: install, the PowerCombat service you write (input, tap/hold, hits, knock, CC, movement), M1 strings, Awakenings, the ???, per-kit checks, known issues |
| `BUILDER_PROMPT_HUD.md` | Install the slim hotbar and the collapsible mission tracker: wiring, removing the old ones, checks |
| `AFTERSKY_Power_Animations.pdf` / `.md` | The design file of every power animation (399): 3 reel frames per move plus clips, markers, hit, movement, set-piece and effects; the data is `data/power_animations.json`, the frames `Power_Animations/stills/` |
| `data/races.json`, `data/region_palettes.json` | The 8 races; lighting presets for every region |
| `Luau/Shared/` | `Progression` (levels, XP, level-gap damage), `ConstellationCatalog` + `Constellations/` (the kits as ModuleScripts), `Races`, `RegionPalettes`, `Theme` (UI tokens and builders) |
| `Luau/Server/` | `ConstellationService` (physical/permanent stars, pouch, vault, bonding, Robux), `StarSeerService` (rumors, odds, pity), `MissionDirector` (vicinity, clues, triggers, templates), `ForgeStationService`, `RaceService`, `OuterGodService` (the ???: one holder in the whole game, hidden ending, Throne Duel) |
| `Luau/Client/` | `InputController` (every key bound: fixes "keys do nothing"), `RegionLighting` (ash vs color per region), `Hotbar` (the slim hotbar UI), `MissionTracker` (the collapsible mission tracker) |
| `Luau/Colosseum/` | `ColosseumService` for the separate Colosseum place (queue, pool betting, prizes, rating) |
| `Art/Regions/` | Colorful concept art for 10 regions, made from the existing renders (same composition) |
| `Art/Map/` | `AFTERSKY_World_Map_v3.png` (labelled), `tiles/` (3x2 Roblox tiles, 1024 each), `map_labels.json` |
| `Art/Races/` | Concept portraits of the 8 races; `cutout/` has transparent versions for the UI |
| `Art/Icons/` | `cards/`: inventory icons for the 18 consumables (rarity cards); `raw/`: transparent renders |
| `UI_Mockups/png/` | 10 screens: HUD, Bag, Constellations, Star Seer, Forge, Character, Colosseum, Map, and the Hotbar and Mission tracker spec sheets. `html/` is their source |

The Luau modules are **reference implementations**: complete and syntax-checked, but they expect a profile store,
an economy and remotes to be passed into `Init`. Wire them into your own framework (ProfileService or similar).
They have not been run inside Roblox Studio.

## Rules for building
1. **Server authority.** Damage, XP, Star Dust, rolls, mission progress and forge results are decided on the
   server. The client sends inputs and timestamps only.
2. **Secrets stay on the server.** Mission anchors, triggers and rigs live in ServerStorage and are cloned only for
   the player holding that rumor.
3. **Roblox policy.** Show odds before every paid random item (rumors, race rerolls). Don't let players wager a
   currency that can be bought with Robux (see the spec, section 12). Fill in the experience questionnaire honestly.
4. **Readable combat.** Every big move has a telegraph that matches its power; no hard stun over 1.2 s; no one-shots
   at full health between same-level players.
5. **Mobile and gamepad are first-class.** Every action in `InputController` has a gamepad button and (for combat)
   a touch button.
