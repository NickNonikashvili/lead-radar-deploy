-- AFTERSKY LoadingConfig (ModuleScript, child of the AfterskyLoading LocalScript in ReplicatedFirst)
-- Upload the PNGs in UI/LoadingScreen/ and paste their asset ids below. Any id left at 0 uses a built-in fallback,
-- so the screen works before anything is uploaded.
local C = {}

C.Images = {
	KeyArt = "rbxassetid://0",      -- Loading_KeyArt.png (2560x1440; Roblox stores it at 1024 max, which is fine)
	Logo = "rbxassetid://0",        -- Loading_Logo.png (transparent wordmark)
	Star = "rbxassetid://0",        -- Loading_Star.png (progress star)
	Vignette = "rbxassetid://0",    -- Loading_Vignette.png (optional; gradients are used when 0)
}

-- GDD opening: "BLACK. A heartbeat. Then a truck horn, stretched long and low, like a whale calling across a dead ocean."
C.Sounds = {
	Ambience = "rbxassetid://0",    -- low wind over the valley, loops while loading
	Heartbeat = "rbxassetid://0",   -- one heartbeat (played twice on wake)
	TruckHorn = "rbxassetid://0",   -- the long, low horn
	Chime = "rbxassetid://0",       -- soft chime when loading is done
}

C.Tagline = "The stars fell. You woke up. Remember them."

-- Status lines cycle under the progress bar while loading (no gameplay hints: GDD section 13).
C.StatusLines = {
	"Remembering",
	"Counting the fallen stars",
	"The Lantern is still burning",
	"Listening for the horn",
	"Waking the Strays",
}

-- Lore lines fade in and out at the bottom. Mood only: never a hint or a secret.
C.LoreLines = {
	"The sky is empty because every star has fallen, and each one was a legend.",
	"Everyone remembers the light.",
	"There used to be so many. You'd have loved it.",
	"There's a town over the ridge. Follow the only light.",
	"A forgotten story does not simply end.",
	"Somewhere, right now, a star is falling.",
}

C.UseMainMenu = true         -- after "press any key", show the title screen (AfterskyUI.MainMenu)
C.WakePrompt = { First = "wake", Returning = "continue" }

C.MinimumShowTime = 4        -- seconds the screen stays up even on a fast load
C.Timeout = 25               -- after this, the wake prompt appears even if loading isn't finished
C.StreamRadiusWait = 10      -- seconds to wait for StreamingEnabled content around the spawn
C.KenBurnsSeconds = 45

-- Content to preload (asset ids or instances). The four loading images are always preloaded first.
C.PreloadIds = {
	-- add UI kit image ids, the HUD font faces, the spawn area's key textures, ambience sounds...
}

local rgb = Color3.fromRGB
C.Colors = {
	Ink = rgb(8, 9, 12), Bone = rgb(232, 226, 212), BoneDim = rgb(170, 164, 152),
	WhiteGold = rgb(255, 241, 193), Amber = rgb(255, 179, 71), Track = rgb(70, 68, 64),
}

local function family(name, weight, style)
	local ok, f = pcall(function()
		return Font.fromName(name, weight or Enum.FontWeight.Regular, style or Enum.FontStyle.Normal)
	end)
	if ok and f then
		return f
	end
	return Font.fromEnum(Enum.Font.GothamMedium)
end
C.Fonts = {
	Title = family("Merriweather", Enum.FontWeight.Bold),
	Tagline = family("Merriweather", Enum.FontWeight.Light, Enum.FontStyle.Italic),
	Lore = family("Merriweather", Enum.FontWeight.Light, Enum.FontStyle.Italic),
	Status = family("Montserrat", Enum.FontWeight.SemiBold),
	Small = family("Montserrat", Enum.FontWeight.Medium),
}

-- The server can publish the Lantern's Count (stars remembered across all servers) as a ReplicatedStorage attribute.
C.CountAttribute = "StarsRemembered"
-- The server can set this player attribute (true / false) from the saved profile. If it's unset, the player is treated as new.
C.FirstJoinAttribute = "FirstJoin"
-- Optional RemoteEvent the screen fires when the player wakes (server can start the waking-cab sequence).
C.WokeRemotePath = { "Remotes", "PlayerWoke" }      -- under ReplicatedStorage; must match AfterskyServer
-- First join only: after the heartbeat and horn, play the entrance scene (Story/EntranceScene) if its
-- ModuleScript is in ReplicatedFirst. The world fades in on the cab when it ends.
C.PlayEntranceScene = true
C.EntranceModuleName = "EntranceScene"

return C
