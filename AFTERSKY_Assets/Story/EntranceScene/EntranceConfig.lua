-- AFTERSKY EntranceConfig (ModuleScript, child of the EntranceScene ModuleScript in ReplicatedFirst)
-- Upload the plates in Story/EntranceScene/Images/ and paste their ids here. Any id left at 0 falls back
-- (a dark plate, or subtitles without a voice), so the scene runs before anything is uploaded.
local C = {}

C.Images = {
	fall = "rbxassetid://0", -- Entrance_00_fall.jpg  -- same image as LoadingConfig.Images.KeyArt
	woke = "rbxassetid://0", -- Entrance_01_woke.jpg
	hidden = "rbxassetid://0", -- Entrance_02_hidden.jpg
	kindle = "rbxassetid://0", -- Entrance_04_kindle.jpg
	forgotten = "rbxassetid://0", -- Entrance_05_forgotten.jpg
	oldbabel = "rbxassetid://0", -- Entrance_06_oldbabel.jpg
	rootwild = "rbxassetid://0", -- Entrance_07_rootwild.jpg
	coast = "rbxassetid://0", -- Entrance_08_coast.jpg
	underway = "rbxassetid://0", -- Entrance_09_underway.jpg
	glass = "rbxassetid://0", -- Entrance_10_glass.jpg
	frost = "rbxassetid://0", -- Entrance_11_frost.jpg
	wound = "rbxassetid://0", -- Entrance_12_wound.jpg
	isles = "rbxassetid://0", -- Entrance_13_isles.jpg
	descent = "rbxassetid://0", -- Entrance_14_descent.jpg
	rifts = "rbxassetid://0", -- Entrance_15_rifts.jpg
	strays = "rbxassetid://0", -- Entrance_16_strays.jpg
	rules = "rbxassetid://0", -- Entrance_17_rules.jpg
	title = "rbxassetid://0", -- Entrance_18_title.jpg
	Star = "rbxassetid://0", -- UI/LoadingScreen/Loading_Star.png (same id as LoadingConfig.Images.Star)
	Logo = "rbxassetid://0", -- UI/LoadingScreen/Loading_Logo.png (same id as LoadingConfig.Images.Logo): the title at the end
}

-- EASIEST: the whole narration as one sound per cut (Story/EntranceScene/VO/Narration_Full.ogg and
-- Narration_Short.ogg). Two uploads; subtitles, plates and cards follow the cue times.
C.Tracks = {
	Full = "rbxassetid://0",  -- VO/Narration_Full.ogg
	Short = "rbxassetid://0", -- VO/Narration_Short.ogg
}

-- OR one sound per line. The old wizard narrator reads every line (VO/Narrator/VO_ENTxx.ogg) ...
C.NarratorVO = {
	ENT01 = "rbxassetid://0", -- Once, the sky was full.
	ENT02 = "rbxassetid://0", -- Every star was a story. Heroes. Fables. And gods.
	ENT03 = "rbxassetid://0", -- And then... the stars began to fall.
	ENT04 = "rbxassetid://0", -- You died, Stray... and woke at the end of the world.
	ENT05 = "rbxassetid://0", -- In a valley of rusted trucks. Yes. Trucks, indeed.
	ENT06 = "rbxassetid://0", -- Every fallen star hides somewhere in these ruins, waiting to be rememb
	ENT07 = "rbxassetid://0", -- Find one. Earn it. And its legend becomes your power.
	ENT08 = "rbxassetid://0", -- Amber, for the heroes of history.
	ENT09 = "rbxassetid://0", -- Silver, for the fables.
	ENT10 = "rbxassetid://0", -- White-gold, for the gods.
	ENT11 = "rbxassetid://0", -- And one star with no light at all... that only one soul may ever hold.
	ENT12 = "rbxassetid://0", -- In Kindle, the last town, an undying lantern counts every star remembe
	ENT13 = "rbxassetid://0", -- Beyond it, the Forgotten hunt. Paper, ink and ash.
	ENT14 = "rbxassetid://0", -- Break them. Take their star dust. Forge your weapons from their remain
	ENT15 = "rbxassetid://0", -- And grow stronger... without end.
	ENT16 = "rbxassetid://0", -- Run the sunken towers of Old Babel.
	ENT17 = "rbxassetid://0", -- Climb the forest that swallowed a city.
	ENT18 = "rbxassetid://0", -- Wade the Drowned Coast.
	ENT19 = "rbxassetid://0", -- Ride the dark rails of the Underway.
	ENT20 = "rbxassetid://0", -- Cross the Glasslands, where the desert burned to mirror...
	ENT21 = "rbxassetid://0", -- ...and the frozen peaks of the Frostbound Reach.
	ENT22 = "rbxassetid://0", -- And always, to the north... the Wound, where the first star fell.
	ENT23 = "rbxassetid://0", -- There are no rules there.
	ENT24 = "rbxassetid://0", -- Above it, islands float on broken starlight.
	ENT25 = "rbxassetid://0", -- Below it, a tower that descends... forever.
	ENT26 = "rbxassetid://0", -- And even the air itself can tear open.
	ENT27 = "rbxassetid://0", -- Others woke as you did. Some will stand beside you. Some will hunt you
	ENT28 = "rbxassetid://0", -- No one will show you the way. Only what you are wise enough to see.
	ENT29 = "rbxassetid://0", -- The stars fell.
	ENT30 = "rbxassetid://0", -- You woke up.
	ENT31 = "rbxassetid://0", -- Remember them.
}
C.VO = {} -- (unused in v2: there is no second voice)

C.Sounds = {
	Score = "rbxassetid://0",    -- Music/AFTERSKY_Entrance_Score.ogg: the score, timed to the Full cut (starts 1 s before the voice)
	MusicBed = "rbxassetid://0", -- optional quiet loop instead of the score (loops)
	Wind = "rbxassetid://0",     -- optional low wind (loops)
}

C.Settings = {
	Cut = "Full",                 -- "Full" (every line) or "Short" (the lines marked short)
	Narration = "NarratorOnly",   -- one narrator, the old wizard
	ScoreVolume = 0.5,
	ScoreLeadIn = 1.0,               -- seconds of score before the scene clock starts (matches the trailer)
	Skippable = true,
	HoldToSkip = 1.2,               -- seconds to hold Space / B / the screen
	ShowSkipHintAfter = 3,
	PreloadTimeout = 6,
	LeadIn = 0.25,                    -- silence at the start of each beat while the plate settles
	CrossFade = 1.4,
	GapBetweenLines = 0.12,
	Letterbox = true,
	ShowRegionCards = true,
	SubtitleWidth = 1300,
	SubtitleSize = 32,
	VoiceVolume = 1,
	MusicVolume = 0.25,
	WindVolume = 0.18,
	-- Placeholder voice: Roblox text-to-speech (AudioTextToSpeech) for lines with no recorded audio.
	-- Off by default; untested, and it can never break the scene (wrapped in pcall).
	TextToSpeechFallback = false,
	TTSVoiceId = "1",
	TTSSpeed = 0.92,
}

local rgb = Color3.fromRGB
C.Colors = {
	Ink = rgb(8, 9, 12), Bone = rgb(232, 226, 212), BoneDim = rgb(170, 164, 152),
	WhiteGold = rgb(255, 241, 193), Amber = rgb(255, 179, 71), Track = rgb(70, 68, 64),
}
C.Grades = {
	{ Key = "Historical", Label = "HISTORICAL", Color = rgb(255, 179, 71) },
	{ Key = "Fable", Label = "FABLE", Color = rgb(156, 199, 255) },
	{ Key = "GodTier", Label = "GOD TIER", Color = rgb(255, 241, 193) },
	{ Key = "Void", Label = "???", Color = rgb(0, 0, 0) },
}
C.PvpColors = {
	SAFE = rgb(126, 190, 140),
	HAVEN = rgb(126, 190, 140),
	PVP = rgb(255, 179, 71),
	DEADZONE = rgb(224, 92, 80),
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
	Subtitle = family("Merriweather", Enum.FontWeight.Light, Enum.FontStyle.Italic),
	Status = family("Montserrat", Enum.FontWeight.SemiBold),
	Small = family("Montserrat", Enum.FontWeight.Medium),
}

return C
