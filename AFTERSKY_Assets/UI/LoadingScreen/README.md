> **Newer version:** the loading screen that also opens the main menu is in `Game_Update/3_SCRIPTS/ReplicatedFirst/` (in the
> hand-off folder: `3_SCRIPTS/`). Use that one. This page describes the first version, but the pictures are current.

# AFTERSKY loading screen

The screen a player sees from the moment they join, until they "wake" in the world.

## What it does
1. **Joining:**
   - the key art (the Graveyard of Trucks at night, the broken moon in the ESE, one star falling) with a slow drift
   - the **AFTERSKY** wordmark and the tagline *"The stars fell. You woke up. Remember them."*
   - a thin white-gold progress line with a star riding it
   - cycling status lines ("Remembering…", "Counting the fallen stars…")
   - a rotating lore line (mood only, never a hint)
   - the Lantern's **Count** of stars remembered, top right
2. **Loaded:** a pulsing **PRESS ANY KEY TO WAKE**. It shows **TAP TO WAKE** on touch and **PRESS [A] TO WAKE** on gamepad, using Roblox's own button glyph. Returning players see **CONTINUE**.
3. **Waking (GDD opening):** the screen goes black, a heartbeat, another, then the long, low truck horn. The world fades in over 3 seconds. Returning players skip the heartbeat and horn and get a quick fade.
4. **Entrance scene (first join):** if `Story/EntranceScene/AFTERSKY_EntranceScene.rbxmx` is in ReplicatedFirst, the Voice's speech about the world plays between the horn and the fade-in (`LoadingConfig.PlayEntranceScene`). The `PlayerWoke` remote fires before it, so the server can put the character in the cab behind it.

Loading really waits for:
- the loading images
- `game.Loaded`
- your extra preload list
- the player's character
- streaming around the spawn

It stays up for at least 4 s, and the wake prompt appears after 25 s even if something hangs. The player's controls are frozen until they wake, and the Roblox core GUI is hidden while it's up.

## Install
1. Drag **`AFTERSKY_LoadingScreen.rbxmx`** into **ReplicatedFirst**. It's a LocalScript `AfterskyLoading` with its `LoadingConfig` inside. It works immediately with built-in fallback graphics.
2. Upload `Loading_KeyArt.png`, `Loading_Logo.png` and `Loading_Star.png` (and optionally `Loading_Vignette.png`), plus three sounds (heartbeat, truck horn, wind). Paste their ids into `LoadingConfig`.
3. Optional server hooks:
   - `ReplicatedStorage:SetAttribute("StarsRemembered", n)` shows the Count.
   - `player:SetAttribute("FirstJoin", false)` for returning players, from their saved profile.
   - A RemoteEvent at `ReplicatedStorage.AFTERSKY.Remotes.PlayerWoke` receives `FireServer(firstJoin)` when they wake. Start the waking-cab sequence there.
4. **Other client systems** (the HUD in `UI/AFTERSKY_UI.rbxmx`, music) should wait for the player attribute `LoadingDone == true` before they appear:
   ```lua
   local p = game.Players.LocalPlayer
   if not p:GetAttribute("LoadingDone") then p:GetAttributeChangedSignal("LoadingDone"):Wait() end
   ```

## Files
| File | What it is |
|---|---|
| `AFTERSKY_LoadingScreen.rbxmx` | Drag-in package (LocalScript + LoadingConfig) |
| `AfterskyLoading.client.lua` / `LoadingConfig.lua` | The same scripts as plain files |
| `Loading_KeyArt.png` | 2559×1440 key art, painted for the loading and title screen (`_Source/redesign/make_title_art.py`) |
| `KeyArt_Tiles/` | the same picture in six pieces that stay sharp in Roblox (three on top, three below) |
| `alternates/` | a second painted background (Kindle by night) and the first Blender render |
| `Loading_Logo.png` | Transparent AFTERSKY wordmark (Cinzel), with a soft white-gold glow and a star on the rule |
| `Loading_Star.png`, `Loading_Vignette.png` | The progress star; an optional vignette |
| `Mockups/` | PC loading, PC ready, PC returning, mobile ready, and the 4-step join-sequence storyboard |

Not yet tested inside Roblox Studio; it passes a syntax check. Expect a quick visual pass on text sizes.
