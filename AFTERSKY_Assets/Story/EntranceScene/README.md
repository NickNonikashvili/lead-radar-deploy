# AFTERSKY entrance scene: "The Voice in the Dark"

The speech a new player hears the first time they join. It explains the universe (the stars, the legends, why the sky
is empty), how everything works (finding and bonding stars, the four grades of light, the Living Sky and the Count,
the Forgotten and star dust, the forge, levels with no top, classes, other Strays, the Rust Choir, and no hints) and
it tours every region from the Graveyard of Trucks to the Starfall Rifts.

**Read the speech:** `AFTERSKY_Entrance_Script.md` (screenplay with voice direction).
**See it:** `Entrance_Storyboard.png` and `Mockups/`.

## Where it plays
Loading screen, then **PRESS ANY KEY TO WAKE**, then black, a heartbeat, another, the truck horn, then **this scene**.
The Voice says *"Hey. ...Hey. You're okay. You're not there anymore."* in the dark, shows the player the world, and
ends on *"Open your eyes."* The world fades in on the waking cab and the GDD tutorial lines carry on from there.
- First join only (the loading screen's `FirstJoin` attribute). Returning players go straight in.
- Hold **Space**, **B**, or the screen for 1.2 s to skip.
- Full cut about 6 minutes (625 words); short cut about 2½ minutes (`EntranceConfig.Settings.Cut = "Short"`).

## Install
1. Drag **`AFTERSKY_EntranceScene.rbxmx`** into **ReplicatedFirst**, next to `AfterskyLoading`. Use the updated
   `UI/LoadingScreen/AFTERSKY_LoadingScreen.rbxmx`, which calls it. That's all it needs to run: subtitles on estimated
   timings over dark fallback plates.
2. Upload the 21 plates in `Images/` (Asset Manager, Bulk Import) and paste their ids into `EntranceConfig.Images`.
   `sky` is the same image as the loading screen key art; `Star` is the same as `Loading_Star.png`.
3. Record the voice lines from `VO_Recording_Sheet.csv` (one file per line id), upload them, and paste the ids into
   `EntranceConfig.VO`. Subtitles then follow the real audio length. Add a quiet music bed and wind in `EntranceConfig.Sounds`.
4. Optional: the server saves `player:GetAttribute("EntranceSeen")`. A settings menu can rewatch it with
   `require(ReplicatedFirst.EntranceScene).Play()`.

`EntranceConfig.Settings.TextToSpeechFallback = true` tries Roblox's built-in text-to-speech as a placeholder voice
for lines with no recording. It's untested, and it's wrapped so it can't break the scene.

## Editing the speech
The speech lives in `_Source/scenes/entrance/entrance_script.py`. Edit it there, then run
`python3 _Source/scenes/entrance/make_entrance.py`. That rebuilds `EntranceScript.lua`, the subtitles, the recording
sheet, the screenplay, the storyboard, the mockups and the package. It never overwrites `EntranceConfig.lua`, so
your pasted ids are safe. To pick up a new line's VO slot, add it to `EntranceConfig.VO` by hand.

Not yet tested inside Roblox Studio; the scripts pass a syntax check.
