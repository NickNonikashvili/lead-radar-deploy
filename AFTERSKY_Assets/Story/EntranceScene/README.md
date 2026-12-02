# AFTERSKY entrance scene: "The Voice in the Dark"

The speech a new player hears the first time they join. It explains the universe (the stars, the legends, why the sky
is empty), how everything works (finding and bonding stars, the four grades of light, the Living Sky and the Count,
the Forgotten and star dust, the forge, levels with no top, classes, other Strays, the Rust Choir, and no hints) and
it tours every region from the Graveyard of Trucks to the Starfall Rifts.

**Watch it:** `AFTERSKY_Entrance_Preview.mp4` (with the narration).
**Read it:** `AFTERSKY_Entrance_Script.md` (screenplay with voice direction).
**See it:** `Entrance_Storyboard.png` and `Mockups/`.

## Two voices
- **NARRATOR:** an old wizard storyteller. Deep, slow, warm, a little gravel, dry humour. He tells the world, the
  rules and the regions.
- **VOICE (Wren):** soft, tired, kind. Only the first three lines (*"Hey. ...Hey. You're okay..."*) and the last
  three (*"That one's yours. Out of all of them. ...Okay. Open your eyes."*). The GDD reveals later that the tutorial
  voice was W., so these lines must match the cab tutorial's voice.
- `EntranceConfig.Settings.Narration = "NarratorOnly"` gives every line to the wizard instead (per-line sounds only).

The voices in `VO/` are **generated** with a local neural text-to-speech model (Kokoro-82M) and post-processing:
pitch, tempo, an age tremble and a stone-hall echo for the wizard; soft and close for Wren. A speech-recognition
check of every line came back at a 1.7% word error rate. They're placeholder quality, good for a test build;
replace them with recorded actors later using `VO_Recording_Sheet.csv`.

## Where it plays
Loading screen, then **PRESS ANY KEY TO WAKE**, then black, a heartbeat, another, the truck horn, then **this scene**.
It ends on *"Open your eyes."*; the world fades in on the waking cab and the GDD tutorial lines carry on from there.
- First join only (the loading screen's `FirstJoin` attribute). Returning players go straight in.
- Hold **Space**, **B**, or the screen for 1.2 s to skip.
- Full cut about 5 minutes; short cut about 2¼ minutes (`EntranceConfig.Settings.Cut = "Short"`).

## Install
1. Drag **`AFTERSKY_EntranceScene.rbxmx`** into **ReplicatedFirst**, next to `AfterskyLoading`. Use the updated
   `UI/LoadingScreen/AFTERSKY_LoadingScreen.rbxmx`, which calls it. That alone runs it: subtitles over dark plates.
2. Upload the 21 plates in `Images/` (Asset Manager, Bulk Import) and paste their ids into `EntranceConfig.Images`.
   `sky` is the same image as the loading screen key art; `Star` is the same as `Loading_Star.png`.
3. Voice, the easy way: upload **`VO/Narration_Full.ogg`** and **`VO/Narration_Short.ogg`** and paste their ids into
   `EntranceConfig.Tracks`. That's two uploads; the subtitles, plates and cards follow the cue times built into
   `EntranceScript`.
   Or one sound per line: `VO/Narrator/*.ogg` into `EntranceConfig.NarratorVO`, `VO/Voice/*.ogg` into `EntranceConfig.VO`.
   Roblox limits monthly audio uploads, so the two tracks are the practical choice.
4. Optional: a quiet music bed and wind in `EntranceConfig.Sounds`. The server can save
   `player:GetAttribute("EntranceSeen")`, and a settings menu can rewatch it with `require(ReplicatedFirst.EntranceScene).Play()`.

## Editing the speech
The speech lives in `_Source/scenes/entrance/entrance_script.py`. After editing it, run:
```
python3 _Source/scenes/entrance/make_narration.py      # re-voice (pip install kokoro-onnx soundfile scipy)
python3 _Source/scenes/entrance/make_entrance.py       # script data, cues, subtitles, sheet, screenplay, package
python3 _Source/scenes/entrance/make_preview_video.py  # the preview video
```
`make_entrance.py` never overwrites `EntranceConfig.lua`, so your pasted ids are safe; a new line's slot is added by hand.
After re-voicing, re-upload the two narration tracks (their cue times change).

Not yet tested inside Roblox Studio; the scripts pass a syntax check.
