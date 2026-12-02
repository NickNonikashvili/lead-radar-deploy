# AFTERSKY entrance scene: "Remember Them" (v2, the 2-minute cut)

The scene a new player sees the first time they join, cut like a trailer. An old wizard narrator explains the
universe (the stars, the legends, why the sky is empty), how everything works (finding and bonding stars, the four
grades of light, the Lantern's count, the Forgotten, star dust and the forge, endless growth, other Strays, no
hints), tours every region from the Graveyard of Trucks to the Starfall Rifts, and ends on the title.

**Watch it:** `AFTERSKY_Entrance_Trailer.mp4`. That's 2:15 at 1080p, with the narration, an original score, depth-parallax
camera moves through the paintings, effects and the title slam.
**Read it:** `AFTERSKY_Entrance_Script.md`.

## What's generated (and how)
- **Narrator:** OpenAI gpt-4o-mini-tts, voice "ash", directed as a very old, deep, gravelly British wizard. It's read
  in four continuous takes (so the voice never resets between lines), then cut into lines at the natural pauses
  using word timestamps. Pronunciations ("Wound" = WOOND, "tear open" = TAIR, "Babel" = BAY-bul) are set in the
  direction and verified with a phoneme recognizer. It's dry, with no reverb and no pitch processing. For release you
  can still cast a voice actor using `VO_Recording_Sheet.csv` (don't imitate a specific actor).
- **Score:** MusicGen (medium) in five sections that continue from each other: a dark intro, a build, danger, the
  epic region montage, and the climax into the title. The sections are timed to the narration.
- **Motion:** each painting gets a depth map (Depth Anything V2), so the camera can move through it with real parallax.

## Install (in game)
1. Drag **`AFTERSKY_EntranceScene.rbxmx`** into **ReplicatedFirst**, next to `AfterskyLoading` (use the updated
   `UI/LoadingScreen/AFTERSKY_LoadingScreen.rbxmx`, which calls it on first join).
2. Upload the plates in `Images/` and paste their ids into `EntranceConfig.Images`. `fall` is the loading key art,
   `Star` and `Logo` are `Loading_Star.png` and `Loading_Logo.png`.
3. Upload **`VO/Narration_Full.ogg`** (and `Narration_Short.ogg`) into `EntranceConfig.Tracks`, and
   **`Music/AFTERSKY_Entrance_Score.ogg`** into `EntranceConfig.Sounds.Score`. That's three audio uploads; the subtitles, plates and
   cards follow the cue times. (Per-line files are in `VO/Narrator/` if you prefer `EntranceConfig.NarratorVO`.)
4. Hold Space / B / the screen to skip. `Settings.Cut = "Short"` gives a 1:10 version (lines marked short).
   A settings menu can rewatch it with `require(ReplicatedFirst.EntranceScene).Play()`.

The in-game version is the same speech, score and region cards over the plates with a slow drift; the parallax
moves and particle effects are in the trailer video only. Roblox can also play the video itself in a `VideoFrame`
if you upload it as a video asset.

## Editing
The speech lives in `_Source/scenes/entrance/entrance_script.py`. After changing it:
```
python3 _Source/scenes/entrance/make_narration.py    # re-voice (kokoro-onnx, soundfile, scipy, faster-whisper)
python3 _Source/scenes/entrance/make_entrance.py     # in-game data, cues, subtitles, sheet, screenplay, package
HF_HUB_DISABLE_XET=1 python3 _Source/scenes/entrance/make_music.py   # the score (torch, transformers; ~40-60 min CPU)
python3 _Source/scenes/entrance/make_trailer.py      # the trailer video (shot list at the top of the file)
```
`make_entrance.py` never overwrites `EntranceConfig.lua` once it exists, so pasted ids are safe.

Not yet tested inside Roblox Studio; the scripts pass a syntax check.
