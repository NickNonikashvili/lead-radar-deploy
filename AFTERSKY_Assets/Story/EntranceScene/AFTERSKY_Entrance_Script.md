# AFTERSKY: Entrance Scene, "The Voice in the Dark"

The speech a new player hears the first time they join. It explains the universe and how everything works, and it tours every region. An old wizard **NARRATOR** tells the story of the world; **the VOICE** (Wren, though the player has no way to know that) opens and closes it.

| | |
|---|---|
| Speakers | NARRATOR (O.S.): an old wizard storyteller. VOICE (O.S.): Wren, the first three and last three lines. No name tags, no speaker labels on subtitles |
| Placement | Loading screen, then **WAKE**, then black, a heartbeat, another, the truck horn, then **this scene**, then the cab and the GDD tutorial |
| Length | 52 lines, 625 words. Full cut about **5:03**; short cut about **2:13** (lines marked ★) |
| Plays | First join only. Hold Space / B / the screen to skip. Can be replayed from a settings menu |
| Visuals | Illustrated plates (the location design renders plus two new frames) with slow drift, letterboxed. Region name cards. A grade-light card |

## Casting and delivery

**NARRATOR, the old wizard.** Deep, slow, warm, with a little gravel. A storyteller by a fire who has told this story many times and still loves it. Dry humour (*"Yes. Trucks. ...I know."*, the noodles, the observatory). Never booming; he leans in.

**VOICE, Wren.** Soft, tired, kind. Close to the mic. Talking a friend down from a nightmare at 4 a.m. Written without pronouns; any gender. It must be the **same voice as the cab tutorial**, because a Fable Page later reveals the tutorial voice was W.

- Pace: slow. Silences are part of the script; the `after` pauses are written in.
- **Generated voices are included** (`VO/`): a synthetic old-wizard narrator and a soft Wren, made with a local neural TTS. They're good enough for a test build; replace them with recorded actors later, using `VO_Recording_Sheet.csv` (one file per line, OGG/MP3, mono, peaks at -3 dB).

## The script

*FADE IN from the loading screen's black. The truck horn is still dying away.*

### 01 · In the dark  <sub>0:01</sub>
*BLACK. Nothing to see yet.*

> **VOICE** *(Barely above a whisper. Close to the mic. Like waking someone you love.)*   ★  
> Hey. ...Hey.

> **VOICE** *(Gentle. Certain.)*   ★  
> You're okay. You're not there anymore.

> **VOICE** *(A small breath first.)*   ★  
> Don't open your eyes yet. Let me show you where you are.

### 02 · The empty sky  <sub>0:11</sub>
*PLATE: `Loading_KeyArt.png`. Slow pull out.*

> **NARRATOR** *(Quiet. Looking at it with them.)*   ★  
> This is the sky now. Black, all the way up.

> **NARRATOR** *(Warm, a little wistful.)*   ★  
> It used to be full. Every light up there was a story someone refused to forget.

> **NARRATOR** *(Listing treasures. A tiny pause before 'Gods', almost amused.)*    
> Legends. Bedtime stories. Gods.

> **NARRATOR** *(Let it land. Don't push.)*   ★  
> And one by one... they fell.

*(Beat. 1.4 s of silence.)*

### 03 · Where they went  <sub>0:30</sub>
*PLATE: `12_Starfall_Rifts_C.png`. Slow push in.*

> **NARRATOR** *(Hopeful, for the first time.)*   ★  
> A fallen star isn't gone. It's hiding somewhere in the ruins, waiting for someone to remember it.

> **NARRATOR**  ★  
> Find one. Earn it. And it'll bond with you. Its legend becomes your power...

> **NARRATOR** *(This is the part you care about.)*   ★  
> ...and its light goes back up into the sky, where it belongs.

### 04 · Four kinds of light  <sub>0:50</sub>
*BLACK. One by one, four lights appear in a row as they're named: amber, silver-blue, white-gold, then a hole in the dark with a thin white edge.*

> **NARRATOR**  ★  
> You'll know them by their light.

> **NARRATOR**  ★  
> Amber, for the people history couldn't let go of.

> **NARRATOR**  ★  
> Silver-blue, for the stories told at bedtime.

> **NARRATOR**  ★  
> White-gold, too bright to look at, for the gods.

> **NARRATOR** *(Slower.)*   ★  
> And one with no light at all. Only one of you can carry it at a time.

> **NARRATOR** *(Something unsaid here. Don't play it. Just say it.)*    
> Nobody knows whose story that one is.

*(Beat. 1.0 s of silence.)*

### 05 · The Lantern's Count  <sub>1:16</sub>
*PLATE: `02_Kindle_C.png`. Slow pull out.*

> **NARRATOR**   
> When a star comes home, everyone nearby hears it. A soft chime. One new light overhead. No name. Just light.

> **NARRATOR** *(Tired warmth. The faintest smile on the last part.)*    
> In town, the Lantern counts every star anyone has ever remembered. It's the closest thing we have to good news.

### 06 · The Forgotten  <sub>1:35</sub>
*PLATE: `Entrance_Forgotten.png`. Slow push in.*

> **NARRATOR** *(Calm. Not scary. Sad.)*   ★  
> The things out here are made of what the world forgot. Paper. Ink. Ash.

> **NARRATOR**   
> When they break, they leave star dust behind. Keep it.

> **NARRATOR**   
> Spend it in town. Take what they drop to the forge.

### 07 · Getting stronger  <sub>1:51</sub>
*PLATE: `02_Kindle_A.png`. Slow push in.*

> **NARRATOR** *(Half a joke. Half a warning.)*    
> You'll get stronger here, and there's no top. No last level. Climb as long as you can stand it.

> **NARRATOR** *('This time' is heavier than it sounds.)*    
> When you're ready, the Hall of Classes will ask who you want to be. You get to choose, this time.

### 08 · The world after  <sub>2:06</sub>
*PLATE: `00_World_Map_Terrain.png`. Slow push in.*

> **NARRATOR**  ★  
> This is what's left of the world.

### 09 · The Graveyard of Trucks  <sub>2:11</sub>
*PLATE: `01_Graveyard_of_Trucks_A.png`. Slow push in. Region card: **THE GRAVEYARD OF TRUCKS** · LV 1-15 · SAFE.*

> **NARRATOR**  ★  
> You're here. The Graveyard of Trucks.

> **NARRATOR** *(Dry. The faintest smile.)*   ★  
> Yes. Trucks. ...I know.

> **NARRATOR**   
> Everyone wakes up here. No one can hurt you here.

### 10 · Kindle  <sub>2:22</sub>
*PLATE: `02_Kindle_B.png`. Slow push in. Region card: **KINDLE** · THE ONLY TOWN · HAVEN.*

> **NARRATOR**  ★  
> Over the ridge, Kindle. The only town, built around a light that never went out.

> **NARRATOR**   
> The Lamplighters will write your name in their Ledger, so you're never forgotten.

> **NARRATOR** *(Genuinely fond.)*    
> There's a forge, a shop, an arena made of ash... and somehow, always noodles.

### 11 · Old Babel  <sub>2:42</sub>
*PLATE: `03_Old_Babel_A.png`. Slow pull out. Region card: **OLD BABEL** · LV 15-80 · PVP.*

> **NARRATOR**   
> West, Old Babel. A city sunk into the bay, its towers leaning on each other like tired giants.

> **NARRATOR** *(Not a threat. Advice from someone who's seen it.)*   ★  
> Past the ridge, other Strays can hurt you. Some will want what you want.

### 12 · The Rootwild  <sub>2:56</sub>
*PLATE: `05_The_Rootwild_A.png`. Slow push in. Region card: **THE ROOTWILD** · LV 40-150 · PVP.*

> **NARRATOR**   
> East, the Rootwild. A forest that swallowed a city, with a highway up in its branches.

### 13 · The Drowned Coast  <sub>3:03</sub>
*PLATE: `06_The_Drowned_Coast_C.png`. Slow push in. Region card: **THE DROWNED COAST** · LV 60-200 · PVP.*

> **NARRATOR**   
> Far west, the Drowned Coast. A lighthouse that still turns every night. It just doesn't shine.

### 14 · The Underway  <sub>3:11</sub>
*PLATE: `04_The_Underway_A.png`. Slow push in. Region card: **THE UNDERWAY** · LV 100-300 · PVP.*

> **NARRATOR**   
> Under all of it, the Underway. The old trains, in the dark. Learn the lines, and they'll take you anywhere.

### 15 · The Glasslands  <sub>3:20</sub>
*PLATE: `07_The_Glasslands_A.png`. Slow pull out. Region card: **THE GLASSLANDS** · LV 150-400 · PVP.*

> **NARRATOR**   
> North-east, the Glasslands. So many stars fell there, the desert turned to glass.

### 16 · The Frostbound Reach  <sub>3:27</sub>
*PLATE: `08_The_Frostbound_Reach_C.png`. Slow push in. Region card: **THE FROSTBOUND REACH** · LV 250-600 · PVP.*

> **NARRATOR**   
> North-west, the Frostbound Reach. A broken sky-ship on the ice, and an old observatory on the highest peak.

> **NARRATOR** *(Private amusement. Don't explain it.)*    
> Everyone climbs up there eventually.

### 17 · The Wound  <sub>3:40</sub>
*PLATE: `09_The_Wound_A.png`. Slow push in. Region card: **THE WOUND** · LV 500-1,200 · DEADZONE.*

> **NARRATOR** *(Lower. Respect, and a little fear.)*   ★  
> And north. Always north. The Wound, where the first star fell. It's still glowing.

> **NARRATOR**   
> Things gather there thick as ash. The rewards are richer. There are no rules.

### 18 · The Skyfall Isles  <sub>3:53</sub>
*PLATE: `10_The_Skyfall_Isles_A.png`. Slow push in. Region card: **THE SKYFALL ISLES** · LV 900-2,000 · DEADZONE.*

> **NARRATOR**   
> Above it, the Skyfall Isles. Ground held up by what's left of the stars.

### 19 · The Endless Descent  <sub>4:00</sub>
*PLATE: `11_The_Endless_Descent_A.png`. Slow push in. Region card: **THE ENDLESS DESCENT** · LV 1,500+ · DEADZONE.*

> **NARRATOR**   
> Below it, the Endless Descent. I've never seen the bottom. I don't think there is one.

### 20 · Starfall Rifts  <sub>4:06</sub>
*PLATE: `12_Starfall_Rifts_B.png`. Slow pull out. Region card: **STARFALL RIFTS** · ANY LEVEL · PVP.*

> **NARRATOR**   
> And sometimes the air itself tears open. Whatever's inside will be exactly as strong as you are.

### 21 · Strays, and the singing  <sub>4:16</sub>
*PLATE: `05_The_Rootwild_B.png`. Slow push in.*

> **NARRATOR**   
> You're not alone. Others woke up in cabs like yours. Some will help you. Some will hunt you.

> **NARRATOR** *(Quiet. This one hurts.)*    
> Some forgot who they were, and kept fighting anyway. Don't let that be you.

> **NARRATOR** *(Almost a whisper on the last four words.)*    
> At night, if you hear singing, and the stars start to dim... walk the other way.

### 22 · No one will show you  <sub>4:36</sub>
*PLATE: `06_The_Drowned_Coast_A.png`. Slow push in.*

> **NARRATOR**  ★  
> Nobody here will hold your hand. No arrows. No X on the map.

> **NARRATOR**  ★  
> If you find something, it'll be because you looked. So look at everything.

> **NARRATOR** *(Quieter. This one matters most.)*   ★  
> Especially the things that look like nothing.

*(Beat. 1.2 s of silence.)*

### 23 · Your truck  <sub>4:53</sub>
*PLATE: `Entrance_Cab.png`. Slow push in.*

> **VOICE** *(Tender. As if you'd been waiting a long time to say it.)*   ★  
> That one's yours. Out of all of them.

> **VOICE**  ★  
> ...Okay.

> **VOICE** *(Barely there.)*   ★  
> Open your eyes.

*(Beat. 1.2 s of silence.)*

*CUT TO BLACK. Then the loading screen's curtain lifts on the cab: cracked windshield, the valley of trucks beyond.*

## Hand-off to the GDD tutorial

The scene ends on *"Open your eyes."* The player wakes in the cab and the GDD's opening lines play on as written, triggered by gameplay:
*"I know. The last thing you remember is the light. Everyone remembers the light."* / *"Get out. Slowly. Your legs remember how."* / *"Look up."* ... through to *"Please don't forget me."* This speech deliberately doesn't use any of those lines, so nothing repeats.

## What it never says (GDD sections 3, 4 and 13)

- That this is Earth. The trucks are the joke *and* the first clue. *"Yes. Trucks. ...I know."* is as close as it gets.
- Who the Voice is, or anything about the Engine, the Firmament Project, Narrative Gravity or why the stars fell.
- Where any star fell, what triggers a mission, or that hidden level gates exist.
- Anything about the hidden observatory (Location 13). The Frostbound observatory **is** mentioned, on purpose: it's the red herring. *"Everyone climbs up there eventually."*
- *"That one's yours. Out of all of them."* is the only nod to the truck mattering. It reads as tenderness on day one, and as a confession at the end.

## Files

| File | What it is |
|---|---|
| `AFTERSKY_EntranceScene.rbxmx` | Drag-in package: ModuleScript `EntranceScene` + `EntranceConfig` + `EntranceScript` |
| `EntranceScene.lua` / `EntranceConfig.lua` / `EntranceScript.lua` | The same scripts as plain files |
| `Images/` | 21 plates, 1920×1080, to upload (names match the keys in `EntranceConfig.Images`) |
| `Subtitles_Full.srt` / `Subtitles_Short.srt` | Timed subtitles for editing or a trailer |
| `VO/` | Generated voices: `Narration_Full.ogg` / `Narration_Short.ogg` (whole scene, one upload each), plus `Narrator/` and `Voice/` per-line files |
| `AFTERSKY_Entrance_Preview.mp4` | The scene as a video, with the narration |
| `VO_Recording_Sheet.csv` | Every line with its speaker, id, direction, length and file names |
| `Entrance_Storyboard.png`, `Mockups/` | The whole scene beat by beat, and full-size frames |
| `Frames/` | The two new Blender renders (the Forgotten, your truck) |
