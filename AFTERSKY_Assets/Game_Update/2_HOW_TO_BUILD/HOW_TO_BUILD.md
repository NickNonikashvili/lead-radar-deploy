# How to build the update

Work through these steps in order. Each one ends with a check. Don't start the next step until the check passes, and note
the result in `PROGRESS.md`. Rule numbers (F1, S2...) point to `1_UPDATE_RULES/UPDATE_RULES.md`.

Nothing in this folder has run inside Roblox Studio yet. The scripts of this update were tested in a stand-in that finds
crashes and logic mistakes, not in the real engine. Expect small first-run fixes, and trust Studio over any document here.

| Step | What | Milestone in `BUILD_ORDER.md` |
|---|---|---|
| 0 | Look at what exists, make a safe copy | M0 |
| 1 | Install the scripts | M0 |
| 2 | Connect the save | M0 |
| 3 | Loading, title, wake up | M0 |
| 4 | Models and real size | M9 (do it now: combat depends on size) |
| 5 | Movement and the 34 bugs | M1 |
| 6 | Combat feel | M1, M3 |
| 7 | Settings, keys, pause, death | M6 |
| 8 | Beasts and bosses | M2 |
| 9 | HUD and the other screens | M6 |
| 10 | World pass | M9 |
| 11 | Sound | M11 |
| 12 | Speed, safety, release | M11 |

If the game is already past one of the older milestones, keep that work. This guide improves it; it doesn't restart it.

---

## Step 0. Look first

1. Read `UPDATE_RULES.md` once, completely.
2. In the place, write down what exists: services in ServerScriptService, scripts in StarterPlayerScripts, remotes, HUD
   ScreenGuis, the profile service, folders of monsters and map models, and which models are still missing.
3. Save a version (**File > Save to Roblox**) and work on a copy of the place, not on the live one.
4. Start `PROGRESS.md` with the steps above and the owner's list (what only the owner can do).

**Check:** you can say, for every folder in the place, what it does and whether this update touches it.

---

## Step 1. Install the scripts

There are two packs in `3_SCRIPTS/`:

| Pack | What it is | When |
|---|---|---|
| `AFTERSKY_Update.rbxmx` | The 27 scripts of this update | Always |
| `AFTERSKY_Base_v3.rbxmx` | The earlier v3 scripts (services, formulas, constellation catalog, hotbar, mission tracker, region light) | Only for what the place doesn't have yet. It never overwrites yours |

1. Drag the pack into Workspace.
2. Run `3_SCRIPTS/Install.lua` in the command bar, in Edit mode. It moves everything to its service. Anything it replaces
   goes to `ServerStorage.AFTERSKY_Backup`.
3. Copy your own changes and image ids from the backup into the new scripts.
4. If the animation pack isn't there yet: drag `6_ANIMATIONS/AFTERSKY_Animations.rbxmx` into ReplicatedStorage and follow
   `BUILD_POWER_ANIMATIONS.md`, step 1. **If it is there, replace `PowerVFX`** with the new one: it now obeys the camera
   shake, flash and other-players settings.

Where everything goes:

| Script | Place |
|---|---|
| `AfterskyLoading` with its child `LoadingConfig` | ReplicatedFirst |
| `RealScale`, `SettingsSchema`, `Bindings`, `GameInfo`, `Theme` | ReplicatedStorage.Shared |
| `SettingsService`, `SessionService`, `CodesService` | ServerScriptService.Services |
| `ScaleAudit` | ServerScriptService.Tools |
| `AfterskyServer` | ServerScriptService |
| `UIKit`, `GameFlow`, `Dialog`, `Toasts`, `Transitions`, `Pages`, `SettingsClient`, `SettingsMenu`, `MainMenu`, `PauseMenu`, `DeathScreen`, `Feel`, `AfterskyBoot` | StarterPlayerScripts.AfterskyUI |
| `InputController`, `JumpFeel` | StarterPlayerScripts |

**Only one of each may exist.** Look for these older ones and move them to the backup: another InputController, another
loading screen, another settings or pause menu, another script that respawns players, and `LightingController` (replaced
by `RegionLighting`).

**Check:** Play starts with no red text in the output.

---

## Step 2. Connect the save

`AfterskyServer` contains a stand-in profile that forgets everything. Replace it with the game's real one. All services
use the same small shape: `Profiles.Get(player)` returns the player's table, or nil while it is still loading.

| Give this | To | What it must do |
|---|---|---|
| `Profiles.Get(player)` | Settings, Codes, Session | Return the live save table. Never return an empty table because loading failed (rule F4) |
| `Session.GetSpawn(player)` | SessionService | CFrame of the last lit campfire |
| `Session.OnDeath(player)` | SessionService | Drop the dust (v3 design 7.4) and return the facts for the death screen: see the comment at the top of `DeathScreen.lua` |
| `Session.EndProtection(player)` | Call it from combat | When the player attacks |
| Attribute `InCombat` on the player | Set it from combat | True while fighting and 10 s after; it blocks "Leave to title" and "I'm stuck" |
| `C.Codes` | `CodesService` | The owner's gift codes. Empty by default |

If there is no profile service yet, use one with session locking (ProfileStore or ProfileService). Don't write your own.

Rule F4 has no finished script, because it depends on your profile service: after 3 failed tries, show a message with
"Try again" and let nothing be saved for that player.

**Check:** change a setting, stop, play again in a published test place: the setting is still there. Join from a second
device while the first is still in: the first is released cleanly and nothing is lost.

---

## Step 3. Loading, title, wake up

1. Pictures, all in `7_GAME_CONTENT/UI/LoadingScreen/`; their ids go in `LoadingConfig.Images`:
   - The background: upload the **six pieces** in `KeyArt_Tiles/` as `KeyArt1` to `KeyArt6`. Roblox shrinks every picture to
     1024 pixels, so one big picture would look soft. The script joins the pieces. The loading and the title screen both use it.
   - `Loading_Logo.png`, `Loading_Star.png`, `Loading_Vignette.png`.
   - `alternates/` has a second background (the town of Kindle by night), if the owner prefers it.
2. Entrance scene for new players: `7_GAME_CONTENT/Story/EntranceScene/README.md`. It goes in ReplicatedFirst, next to
   `AfterskyLoading`.
3. Fill in `GameInfo.lua` (news, credits).
4. Make every monster's target search skip players with the attribute `InMenu` or `Protected`.
5. Send every teleport in the game through `Transitions.Through(function() ... end, "Place name")`.

The state of the player is always in the attribute `GameState`: Loading, Title, Play, Menu, Dead or Travel. Ask that; don't
invent a second flag.

**Check:** compare with `4_SCREENS/00_loading` to `02_title`. Join as a new player and as a returning player. Stand still
on the title screen for 5 minutes next to monsters: nothing happens to you.

---

## Step 4. Models and real size

**Import** (skip models the place already has):
1. `5_MODELS/ASSET_LIST.csv` lists all 1,053 models. `5_MODELS/README.md` explains the import settings (Scale Unit = Stud).
   `_ContactSheets/` and `_Previews/` show what each one looks like.
2. The importer can take many files at once. Work folder by folder. If you can't click in Studio yourself, ask the owner to
   import, or use Roblox's Open Cloud asset upload with a key **the owner** sets up. Never ask for a key in chat.
3. Keep the file name as the model's name. The size tool finds models by name.
4. **Import these 8 again, even if you have them.** Their tails were torn and are now repaired: The Big Bad Wolf,
   Ashborn Alpha, Great Grey Wolf, The Kitsune, The Headless Horseman, Three Headed Hound, Sun Swallowing Wolf, Giants
   Stallion. Their bones didn't change, so all animations still fit.
5. Monsters go in `ServerStorage.Monsters` as templates.

**Scale:**
1. Save a version. Then in the command bar:
   ```lua
   local A = require(game.ServerScriptService.Tools.ScaleAudit)
   A.Report(game.ServerStorage.Monsters)   -- only prints
   A.Fix(game.ServerStorage.Monsters)      -- templates first
   ```
2. **Test one animated monster now** (Thorn Wolf, 0.787): play its walk and attack. If its limbs drift apart, Roblox isn't
   scaling that rig's animation; then scale the FBX at import instead (importer scale = the factor) and continue that way
   for rigged models.
3. Buildings: put each finished shanty or residential tower into one Model, and give it the attribute `RealScaleKit` =
   `Shanty_` or `Sky_Resi_`.
4. `A.Report(workspace)`, read it, then `A.Fix(workspace)`.
5. Fix what the change moved: picket fences every 8.6 studs, furniture on floors, stairs that meet doors, map edges.
6. Set the avatar limits (rule S4).
7. For each monster, in its settings: `Reach = A.Reach(name, oldReach)`, and `A.AddHitbox(model)` for the small ones. Spawn
   small beasts in groups (`RealScale.Get(name).GroupMin`, `GroupMax`) and split health and reward.

**Check:** `A.Report(workspace)` says 0 wrong. Stand next to one of each and compare with `1_UPDATE_RULES/scale_charts/`.

---

## Step 5. Movement and the 34 bugs

Fix the four root causes in `BUG_FIXES.md` first: A movement physics, B collision shapes, C monsters, D camera and sky.
Then go through all 34 one by one. `JumpFeel` adds the late and early jump. If your own movement script already does that,
remove one of the two.

**Check:** run, dash and climb for 10 minutes through Old Babel, Kindle and the Underway. Never stuck, never flung.

---

## Step 6. Combat feel

1. **On press (client):** play the animation at once, then send the action. If the server refuses, blend out in 0.1 s.
2. **Remember early presses (rule C2).** `InputController` sends every press at once, so the memory belongs in your combat
   script: if a press can't be used now, store `{ action, time }`. When the current move ends, use the newest one if it is
   at most 0.15 s old. The constellation stage presses already have their own window in `PowerStages`.
3. **On hit (server):** decide the hit, then
   ```lua
   Hitstop.Confirm(attacker, victims, tier, payoff, clipName)                 -- freeze, impact sound, payoff flash
   Remotes.DamageShown:FireClient(player, target, amount, "Crit", true)       -- number; true = theirs
   ```
   Kinds: Normal, Crit, Blocked, Weak (shows TOO STRONG), Taken, Heal. Send with `false` to other players nearby.
4. **Shake:** only `PowerVFX.Shake(amount, seconds)` or `Feel.Shake`. Remove every other camera shake.
5. **Field of view:** a push during a dash or finisher returns to `player:GetAttribute("BaseFieldOfView")`.
6. Draw the hitboxes and check rule C7 for each weapon type, then for each constellation as in
   `BUILD_POWER_ANIMATIONS.md`, step 7. Where a hit is late, move the hit time, not the animation.

`Feel` sets the quality of `PowerVFX` from the settings. Don't set `PowerVFX.Quality` anywhere else.

**Check:** record 10 s of each weapon type and watch it slowly: rules C4 to C7. Play with 150 ms of simulated lag.

---

## Step 7. Settings, keys, pause, death

These already work by themselves: volumes, camera shake, sensitivity, distance, field of view, shadows, glow and depth, effects detail,
other players' effects, reduce flashes, reduced motion, damage numbers, number style, vibration, block mode, larger text
and high contrast in the new screens.

**These must be connected in your own scripts.** Each is an attribute on the player, `S_<name>`. Read it, and watch it with
`GetAttributeChangedSignal`:

| Attribute | Who must obey it |
|---|---|
| `S_SprintMode`, `S_AimAssist` | Movement, ranged moves |
| `S_TouchSize`, `S_TouchOpacity`, `S_LeftHanded` | Touch combat buttons |
| `S_HudScale`, `S_HudOpacity`, `S_HighContrast`, `S_TextSize` | HUD: one UIScale and one CanvasGroup. For the hotbar: `Hotbar:SetScale` |
| `S_ControlHints`, `S_PickupFeed`, `S_MinimapRotates`, `S_ShowPing`, `S_AutoFoldTracker` | Hints, pickup list, minimap, corner display, mission tracker |
| `S_Weather` | Ash, snow, rain, leaves |
| `S_TutorialTips` | Tips |
| `S_Subtitles`, `S_SoundCaptions` | Voices, warnings from outside the screen |
| `S_ColorHelp` | Rarity, warnings, health and team colours |
| `S_HoldInsteadOfMash` | Every "press quickly" moment |
| `S_PartyInvites`, `S_DuelRequests`, `S_TradeRequests`, `S_ShowProfile` | Server: `SettingsService.Allows(target, asker, id)` before a request is shown |

A setting for something the game doesn't have yet: take its line out of `SettingsSchema` until it exists (rule M1).

Keys: read every hint from `Bindings.Label(action)` and refresh on `Bindings.Changed`. Bag, Map and Journal open from
`ReplicatedStorage.ClientEvents.OpenBag`, `OpenMap`, `OpenJournal`.

**Check:** the settings and key lines of the release list (rules, section 13), on PC, gamepad and phone.

---

## Step 8. Beasts and bosses

One shared monster brain with the states of rule E1, and a small table per species for how it moves (rule E2). Clips for
every creature are in `6_ANIMATIONS/Creatures/`. Begin with one animal, one human-shaped enemy and one boss, finish those
three completely, and copy the pattern to the rest.

**Check:** fight 5 wolves at once: they circle, take turns, and turn naturally. It feels fair and you can read every attack.

---

## Step 9. HUD and the other screens

1. HUD from the mockups in `7_GAME_CONTENT/Redesign_v3/UI_Mockups/png/`, with `Hotbar` and `MissionTracker`
   (`BUILDER_PROMPT_HUD.md`). Give each HUD ScreenGui the tag `AfterskyHud`.
2. Bag, Constellations, Star Seer, Forge, Character, Colosseum and Map: build them with `UIKit` like `PauseMenu.lua` does.
   You get fades, back button, gamepad selection, phone size and sounds for free. Open: `GameFlow.Set("Menu")`; close:
   `GameFlow.Set("Play")`.
3. Notices: `Toasts.Push({ Text = "...", Kind = "Good" })` on the client, `Remotes.Notice:FireClient(player, { ... })` from the server.
4. Questions: `Dialog.Ask` before everything in rule M5.

**Check:** every screen at the four sizes of rule M14, with mouse, gamepad and touch.

---

## Step 10. World pass

One region at a time, in the order players meet them: Graveyard of Trucks, Kindle, Old Babel, then the rest. For each: rules
W1 to W7, V6, V7 and S14. Compare with `7_GAME_CONTENT/Location_Designs/` and `Redesign_v3/Art/Regions/`.

**Check:** walk through the region once only looking at size, once only for holes and floating things, once only for light.

---

## Step 11. Sound

The groups exist as `SoundService.Master.Music`, `.Effects`, `.Ambience`, `.Voice` and `.Interface`. Every Sound gets one of
them as its SoundGroup. Places for ids:

| Where | What |
|---|---|
| `LoadingConfig.Sounds` | Wind, heartbeat, horn, chime |
| `MainMenu.lua`, `MusicId` | Title music |
| `UIKit.lua`, `K.Sounds` | Hover, click, back, toggle, error, reward |
| `PowerSFX.Assets` | Ability sounds: the cue list is `6_ANIMATIONS/Spec/Powers_SFX.json` |
| Your own scripts | Weapons, footsteps, monsters, regions, bosses (rules A2, A3) |

Any id left at 0 is silent and causes no error.

**Check:** close your eyes and fight. You can tell a hit, a miss, a block and a parry apart.

---

## Step 12. Speed, safety, release

1. Measure with the MicroProfiler and the developer console (F9) on a real phone, in Kindle and in a boss fight. Fix the
   biggest number first. Usual causes: shadows on small props, precise collision, effects of far players, UI rebuilt every frame.
2. Send every remote wrong types, huge numbers, NaN, and 100 calls a second (rule D5).
3. Go through section 13 of the rules with the owner and tick every line.
4. Put it live for a small group first. Watch errors for a day, then open it to everyone.
