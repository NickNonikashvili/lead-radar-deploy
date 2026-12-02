-- AFTERSKY EntranceConfig (ModuleScript, child of the EntranceScene ModuleScript in ReplicatedFirst)
-- Upload the plates in Story/EntranceScene/Images/ and paste their ids here. Any id left at 0 falls back
-- (a dark plate, or subtitles without a voice), so the scene runs before anything is uploaded.
local C = {}

C.Images = {
	sky = "rbxassetid://0", -- Entrance_01_sky.jpg  -- same image as LoadingConfig.Images.KeyArt
	hidden = "rbxassetid://0", -- Entrance_02_hidden.jpg
	count = "rbxassetid://0", -- Entrance_04_count.jpg
	forgotten = "rbxassetid://0", -- Entrance_05_forgotten.jpg
	growth = "rbxassetid://0", -- Entrance_06_growth.jpg
	world = "rbxassetid://0", -- Entrance_07_world.jpg
	graveyard = "rbxassetid://0", -- Entrance_08_graveyard.jpg
	kindle = "rbxassetid://0", -- Entrance_09_kindle.jpg
	oldbabel = "rbxassetid://0", -- Entrance_10_oldbabel.jpg
	rootwild = "rbxassetid://0", -- Entrance_11_rootwild.jpg
	coast = "rbxassetid://0", -- Entrance_12_coast.jpg
	underway = "rbxassetid://0", -- Entrance_13_underway.jpg
	glass = "rbxassetid://0", -- Entrance_14_glass.jpg
	frost = "rbxassetid://0", -- Entrance_15_frost.jpg
	wound = "rbxassetid://0", -- Entrance_16_wound.jpg
	isles = "rbxassetid://0", -- Entrance_17_isles.jpg
	descent = "rbxassetid://0", -- Entrance_18_descent.jpg
	rifts = "rbxassetid://0", -- Entrance_19_rifts.jpg
	strays = "rbxassetid://0", -- Entrance_20_strays.jpg
	rules = "rbxassetid://0", -- Entrance_21_rules.jpg
	cab = "rbxassetid://0", -- Entrance_22_cab.jpg
	Star = "rbxassetid://0", -- UI/LoadingScreen/Loading_Star.png (same id as LoadingConfig.Images.Star)
}

-- EASIEST: the whole narration as one sound per cut (Story/EntranceScene/VO/Narration_Full.ogg and
-- Narration_Short.ogg). Two uploads; subtitles follow the cue times. Used when Settings.Narration = "Split".
C.Tracks = {
	Full = "rbxassetid://0",  -- VO/Narration_Full.ogg
	Short = "rbxassetid://0", -- VO/Narration_Short.ogg
}

-- OR one sound per line. The old wizard narrator reads every line (VO/Narrator/VO_ENTxx.ogg) ...
C.NarratorVO = {
	ENT01 = "rbxassetid://0", -- Hey. ...Hey.
	ENT02 = "rbxassetid://0", -- You're okay. You're not there anymore.
	ENT03 = "rbxassetid://0", -- Don't open your eyes yet. Let me show you where you are.
	ENT04 = "rbxassetid://0", -- This is the sky now. Black, all the way up.
	ENT05 = "rbxassetid://0", -- It used to be full. Every light up there was a story someone refused t
	ENT06 = "rbxassetid://0", -- Legends. Bedtime stories. Gods.
	ENT07 = "rbxassetid://0", -- And one by one... they fell.
	ENT08 = "rbxassetid://0", -- A fallen star isn't gone. It's hiding somewhere in the ruins, waiting 
	ENT09 = "rbxassetid://0", -- Find one. Earn it. And it'll bond with you. Its legend becomes your po
	ENT10 = "rbxassetid://0", -- ...and its light goes back up into the sky, where it belongs.
	ENT11 = "rbxassetid://0", -- You'll know them by their light.
	ENT12 = "rbxassetid://0", -- Amber, for the people history couldn't let go of.
	ENT13 = "rbxassetid://0", -- Silver-blue, for the stories told at bedtime.
	ENT14 = "rbxassetid://0", -- White-gold, too bright to look at, for the gods.
	ENT15 = "rbxassetid://0", -- And one with no light at all. Only one of you can carry it at a time.
	ENT16 = "rbxassetid://0", -- Nobody knows whose story that one is.
	ENT17 = "rbxassetid://0", -- When a star comes home, everyone nearby hears it. A soft chime. One ne
	ENT18 = "rbxassetid://0", -- In town, the Lantern counts every star anyone has ever remembered. It'
	ENT19 = "rbxassetid://0", -- The things out here are made of what the world forgot. Paper. Ink. Ash
	ENT20 = "rbxassetid://0", -- When they break, they leave star dust behind. Keep it.
	ENT21 = "rbxassetid://0", -- Spend it in town. Take what they drop to the forge.
	ENT22 = "rbxassetid://0", -- You'll get stronger here, and there's no top. No last level. Climb as 
	ENT23 = "rbxassetid://0", -- When you're ready, the Hall of Classes will ask who you want to be. Yo
	ENT24 = "rbxassetid://0", -- This is what's left of the world.
	ENT25 = "rbxassetid://0", -- You're here. The Graveyard of Trucks.
	ENT26 = "rbxassetid://0", -- Yes. Trucks. ...I know.
	ENT27 = "rbxassetid://0", -- Everyone wakes up here. No one can hurt you here.
	ENT28 = "rbxassetid://0", -- Over the ridge, Kindle. The only town, built around a light that never
	ENT29 = "rbxassetid://0", -- The Lamplighters will write your name in their Ledger, so you're never
	ENT30 = "rbxassetid://0", -- There's a forge, a shop, an arena made of ash... and somehow, always n
	ENT31 = "rbxassetid://0", -- West, Old Babel. A city sunk into the bay, its towers leaning on each 
	ENT32 = "rbxassetid://0", -- Past the ridge, other Strays can hurt you. Some will want what you wan
	ENT33 = "rbxassetid://0", -- East, the Rootwild. A forest that swallowed a city, with a highway up 
	ENT34 = "rbxassetid://0", -- Far west, the Drowned Coast. A lighthouse that still turns every night
	ENT35 = "rbxassetid://0", -- Under all of it, the Underway. The old trains, in the dark. Learn the 
	ENT36 = "rbxassetid://0", -- North-east, the Glasslands. So many stars fell there, the desert turne
	ENT37 = "rbxassetid://0", -- North-west, the Frostbound Reach. A broken sky-ship on the ice, and an
	ENT38 = "rbxassetid://0", -- Everyone climbs up there eventually.
	ENT39 = "rbxassetid://0", -- And north. Always north. The Wound, where the first star fell. It's st
	ENT40 = "rbxassetid://0", -- Things gather there thick as ash. The rewards are richer. There are no
	ENT41 = "rbxassetid://0", -- Above it, the Skyfall Isles. Ground held up by what's left of the star
	ENT42 = "rbxassetid://0", -- Below it, the Endless Descent. I've never seen the bottom. I don't thi
	ENT43 = "rbxassetid://0", -- And sometimes the air itself tears open. Whatever's inside will be exa
	ENT44 = "rbxassetid://0", -- You're not alone. Others woke up in cabs like yours. Some will help yo
	ENT45 = "rbxassetid://0", -- Some forgot who they were, and kept fighting anyway. Don't let that be
	ENT46 = "rbxassetid://0", -- At night, if you hear singing, and the stars start to dim... walk the 
	ENT47 = "rbxassetid://0", -- Nobody here will hold your hand. No arrows. No X on the map.
	ENT48 = "rbxassetid://0", -- If you find something, it'll be because you looked. So look at everyth
	ENT49 = "rbxassetid://0", -- Especially the things that look like nothing.
	ENT50 = "rbxassetid://0", -- That one's yours. Out of all of them.
	ENT51 = "rbxassetid://0", -- ...Okay.
	ENT52 = "rbxassetid://0", -- Open your eyes.
}
-- ... and Wren (the Voice) has the first and last three lines (VO/Voice/VO_ENTxx.ogg).
C.VO = {
	ENT01 = "rbxassetid://0", -- Hey. ...Hey.
	ENT02 = "rbxassetid://0", -- You're okay. You're not there anymore.
	ENT03 = "rbxassetid://0", -- Don't open your eyes yet. Let me show you where you are.
	ENT50 = "rbxassetid://0", -- That one's yours. Out of all of them.
	ENT51 = "rbxassetid://0", -- ...Okay.
	ENT52 = "rbxassetid://0", -- Open your eyes.
}

C.Sounds = {
	MusicBed = "rbxassetid://0", -- very quiet, slow piano or strings bed under the whole speech (loops)
	Wind = "rbxassetid://0",     -- low wind over the valley (loops)
}

C.Settings = {
	Cut = "Full",                 -- "Full" (every line) or "Short" (the lines marked short)
	-- "Split": Wren's six lines in Wren's voice, the rest the narrator (keeps the GDD's reveal that the
	-- tutorial voice was W.). "NarratorOnly": the old wizard reads everything (per-line sounds only).
	Narration = "Split",
	Skippable = true,
	HoldToSkip = 1.2,               -- seconds to hold Space / B / the screen
	ShowSkipHintAfter = 3,
	PreloadTimeout = 6,
	LeadIn = 0.6,                    -- silence at the start of each beat while the plate settles
	CrossFade = 1.4,
	GapBetweenLines = 0.2,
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
