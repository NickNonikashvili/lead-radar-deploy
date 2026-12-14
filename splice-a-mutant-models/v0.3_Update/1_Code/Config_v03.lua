--[[
	Grow a Mutant v0.3 - Config changes
	File to change: ReplicatedStorage/MutantShared/Config (ModuleScript)

	Each numbered block below REPLACES the block of the same name in Config.lua (or adds it, where
	it says NEW). Replace them in place, in the same order as the file. Do not change anything else.
	Plain Lua 5.1 + compound operators, like the rest of the codebase.

	Specs: design/specs/Rarity_Tiers_and_Bodies.md (tiers, bodies, body mutation, spin),
	design/logic/02_Mutants.md (specimen prices).
]]

-- 1. REPLACE the VERSION and GAME_NAME lines. Keep Config.DATASTORE exactly as it is
--    ("SpliceAMutant_v2"): renaming the DataStore would give every player an empty save.
Config.VERSION   = "0.3.0"
Config.GAME_NAME = "Grow a Mutant"

-- 2. REPLACE Config.Bodies and Config.BodyOrder: 32 bodies, at least one per tier.
--    A plain body sits at the bottom of its tier ("tier" = index into Config.Rarities).
--    "shape" is only the built-in fallback, used while a Kit_<Body> model is missing.
--    The six v0.2 bodies keep their names and powers, so old saves load unchanged.
Config.Bodies = {
	-- Common
	Blob =       { power = 1,       tier = 1,  shape = "blob",  color = Color3.fromRGB(58, 156, 102) },
	Beetle =     { power = 1.5,     tier = 1,  shape = "crab",  color = Color3.fromRGB(64, 79, 128) },
	Rat =        { power = 2,       tier = 1,  shape = "slug",  color = Color3.fromRGB(111, 107, 125) },
	Slug =       { power = 2.5,     tier = 1,  shape = "slug",  color = Color3.fromRGB(77, 64, 136) },
	-- Uncommon
	Scorpion =   { power = 4,       tier = 2,  shape = "crab",  color = Color3.fromRGB(178, 109, 64) },
	Crab =       { power = 6,       tier = 2,  shape = "crab",  color = Color3.fromRGB(176, 63, 63) },
	Axolotl =    { power = 8,       tier = 2,  shape = "frog",  color = Color3.fromRGB(206, 79, 128) },
	Spider =     { power = 10,      tier = 2,  shape = "crab",  color = Color3.fromRGB(60, 58, 75) },
	-- Rare
	Frog =       { power = 15,      tier = 3,  shape = "frog",  color = Color3.fromRGB(56, 111, 205) },
	Mantis =     { power = 22,      tier = 3,  shape = "frog",  color = Color3.fromRGB(86, 157, 61) },
	Shark =      { power = 30,      tier = 3,  shape = "worm",  color = Color3.fromRGB(79, 105, 135) },
	Bat =        { power = 40,      tier = 3,  shape = "bat",   color = Color3.fromRGB(63, 56, 82) },
	-- Epic
	Wolf =       { power = 60,      tier = 4,  shape = "frog",  color = Color3.fromRGB(68, 75, 89) },
	Worm =       { power = 100,     tier = 4,  shape = "worm",  color = Color3.fromRGB(214, 170, 110) },
	Yeti =       { power = 130,     tier = 4,  shape = "blob",  color = Color3.fromRGB(206, 227, 246) },
	-- Legendary
	Kraken =     { power = 180,     tier = 5,  shape = "slug",  color = Color3.fromRGB(85, 56, 109) },
	Griffin =    { power = 280,     tier = 5,  shape = "bat",   color = Color3.fromRGB(176, 134, 78) },
	Hydra =      { power = 420,     tier = 5,  shape = "worm",  color = Color3.fromRGB(62, 129, 103) },
	-- Mythic
	Kitsune =    { power = 600,     tier = 6,  shape = "frog",  color = Color3.fromRGB(235, 240, 250) },
	Unicorn =    { power = 850,     tier = 6,  shape = "frog",  color = Color3.fromRGB(63, 82, 176) },
	Dragon =     { power = 1200,    tier = 6,  shape = "bat",   color = Color3.fromRGB(60, 80, 175) },
	-- Secret
	Reaper =     { power = 1800,    tier = 7,  shape = "bat",   color = Color3.fromRGB(70, 74, 90) },
	Golem =      { power = 2600,    tier = 7,  shape = "blob",  color = Color3.fromRGB(60, 58, 70) },
	Demon =      { power = 3600,    tier = 7,  shape = "bat",   color = Color3.fromRGB(107, 49, 56) },
	-- Divine
	Angel =      { power = 5500,    tier = 8,  shape = "bat",   color = Color3.fromRGB(224, 227, 224) },
	Phoenix =    { power = 8000,    tier = 8,  shape = "bat",   color = Color3.fromRGB(208, 82, 57) },
	-- Celestial
	Moonmoth =   { power = 14000,   tier = 9,  shape = "bat",   color = Color3.fromRGB(120, 110, 190) },
	Starwhale =  { power = 20000,   tier = 9,  shape = "worm",  color = Color3.fromRGB(60, 75, 140) },
	-- Cosmic
	Leviathan =  { power = 35000,   tier = 10, shape = "worm",  color = Color3.fromRGB(70, 60, 110) },
	Sentinel =   { power = 50000,   tier = 10, shape = "blob",  color = Color3.fromRGB(80, 84, 104) },
	-- Eternal
	Ouroboros =  { power = 90000,   tier = 11, shape = "worm",  color = Color3.fromRGB(253, 199, 66) },
	-- Glitched
	Glitch =     { power = 250000,  tier = 12, shape = "blob",  color = Color3.fromRGB(20, 22, 28) },
}
Config.BodyOrder = {
	"Blob", "Beetle", "Rat", "Slug", "Scorpion", "Crab", "Axolotl", "Spider", "Frog", "Mantis",
	"Shark", "Bat", "Wolf", "Worm", "Yeti", "Kraken", "Griffin", "Hydra", "Kitsune", "Unicorn",
	"Dragon", "Reaper", "Golem", "Demon", "Angel", "Phoenix", "Moonmoth", "Starwhale", "Leviathan",
	"Sentinel", "Ouroboros", "Glitch"
}

-- 3. REPLACE Config.Rarities: 12 tiers. Rarity is still derived from power alone.
--    color  = the readable accent: text, outlines, banners (safe on the dark UI cards)
--    edge   = second colour: card edge, gradient end, glow
--    card   = card background (nil = the normal dark card)
--    fx     = card effect name for the UI (design/specs/Rarity_Tiers_and_Bodies.md section 2)
--    shown  = what the player sees instead of the name (only the Glitched tier; the UI scrambles it)
Config.Rarities = {
	{ name = "Common",    minPower = 0,      color = Color3.fromHex("9EA3B8"), edge = Color3.fromHex("6E7488"), fx = "flat" },
	{ name = "Uncommon",  minPower = 3,      color = Color3.fromHex("5CC23A"), edge = Color3.fromHex("3A8F22"), fx = "flat" },
	{ name = "Rare",      minPower = 12,     color = Color3.fromHex("4FA8FF"), edge = Color3.fromHex("2C74D6"), fx = "glow" },
	{ name = "Epic",      minPower = 45,     color = Color3.fromHex("A27BFF"), edge = Color3.fromHex("6F45E0"), fx = "pulse" },
	{ name = "Legendary", minPower = 150,    color = Color3.fromHex("FFB020"), edge = Color3.fromHex("E07A00"), fx = "shine" },
	{ name = "Mythic",    minPower = 500,    color = Color3.fromHex("FF4F7B"), edge = Color3.fromHex("C21F4E"), fx = "shine_pulse" },
	{ name = "Secret",    minPower = 1500,   color = Color3.fromHex("3DFFB5"), edge = Color3.fromHex("3DFFB5"),
	  card = Color3.fromHex("0E0E14"), fx = "secret" },
	{ name = "Divine",    minPower = 4500,   color = Color3.fromHex("FFD54A"), edge = Color3.fromHex("FFF6D6"), fx = "rays" },
	{ name = "Celestial", minPower = 12000,  color = Color3.fromHex("8FE3FF"), edge = Color3.fromHex("B9A2FF"), fx = "stars" },
	{ name = "Cosmic",    minPower = 30000,  color = Color3.fromHex("FF4FD8"), edge = Color3.fromHex("FF4FD8"),
	  card = Color3.fromHex("1B1446"), fx = "nebula" },
	{ name = "Eternal",   minPower = 75000,  color = Color3.fromHex("FF2E4D"), edge = Color3.fromHex("FFB020"), fx = "molten" },
	{ name = "Glitched",  minPower = 200000, color = Color3.fromHex("00F0FF"), edge = Color3.fromHex("FF00D4"),
	  card = Color3.fromHex("050507"), fx = "glitch", shown = "?@$73.gndkx!" },
}

-- 4. NEW (put it right under Config.Rarities): who hears about a rare mutant.
Config.ANNOUNCE_TIER = 5               -- Legendary and up: a message on this server (as in v0.2)
Config.GLOBAL_TIER   = 8               -- Divine and up: a message on every server (MessagingService)
Config.GLOBAL_TOPIC  = "GlobalHatch"
Config.GLOBAL_EVERY  = 10              -- at most one cross-server message per 10 s from one server

-- 5. NEW (paste right after the Config.Splice table): body mutation.
--    After the stronger body is picked, one roll may turn it into a random body of the next tier.
--    chance = BODY_MUTATION[tier] x SAME_BODY_MULT (both parents share a body) x (1 + luck),
--    capped at MUTATION_CAP. Catalysts do not change it: the very top is never sold for Robux.
--    Separately, every splice has a 1-in-GLITCH_ODDS chance to give the Glitch body. Luck never helps.
--    BODY_MUTATION is indexed by the tier of the chosen body (1..11); Glitched (12) never mutates.
Config.Splice.BODY_MUTATION  = { 0.06, 0.06, 0.06, 0.06, 0.04, 0.04, 0.025, 0.025, 0.015, 0.015, 0.01 }
Config.Splice.SAME_BODY_MULT = 2
Config.Splice.MUTATION_CAP   = 0.25
Config.Splice.GLITCH_ODDS    = 250000
Config.Splice.GLITCH_BODY    = "Glitch"

-- 6. REPLACE Config.Specimens: 13 plain bodies. Every step pays back a little slower than the one before.
Config.Specimens = {
	{ body = "Blob",     price = 60,     level = 1 },
	{ body = "Beetle",   price = 100,    level = 1 },
	{ body = "Rat",      price = 150,    level = 1 },
	{ body = "Slug",     price = 250,    level = 1 },
	{ body = "Scorpion", price = 700,    level = 3 },
	{ body = "Crab",     price = 1500,   level = 5 },
	{ body = "Spider",   price = 4000,   level = 8 },
	{ body = "Frog",     price = 8000,   level = 12 },
	{ body = "Mantis",   price = 16000,  level = 14 },
	{ body = "Shark",    price = 25000,  level = 17 },
	{ body = "Bat",      price = 40000,  level = 20 },
	{ body = "Wolf",     price = 90000,  level = 25 },
	{ body = "Worm",     price = 200000, level = 30 },
}

-- 7. REPLACE the Tiers list inside Config.Spin (keep every other Spin field as it is).
--    8 rows. Row i MUST be rarity i (Combat and Shop find a template by its rarity index).
--    The wheel never gives Celestial or higher. Weights add up to exactly 100.
--    These templates were checked with a port of DNA.fromTier: 100% of results land in the rolled tier.
--    PITY_TIER stays 4 (Epic): luck boosts tiers 4-8 and pity guarantees Epic or better.
Config.Spin.Tiers = {
	{ name = "Common",    weight = 45,   bodies = { "Blob", "Beetle", "Rat", "Slug" },          traits = { 0, 1 }, element = 0,   aura = { 1, 1 } },
	{ name = "Uncommon",  weight = 27,   bodies = { "Slug", "Scorpion", "Crab", "Spider" },     traits = { 0, 2 }, element = 0.2, aura = { 1, 1 } },
	{ name = "Rare",      weight = 16,   bodies = { "Crab", "Spider", "Frog", "Mantis" },       traits = { 1, 2 }, element = 0.4, aura = { 1, 2 } },
	{ name = "Epic",      weight = 8,    bodies = { "Frog", "Mantis", "Shark", "Bat", "Wolf" }, traits = { 1, 3 }, element = 0.6, aura = { 1, 2 } },
	{ name = "Legendary", weight = 3.2,  bodies = { "Wolf", "Worm", "Yeti" },                   traits = { 1, 3 }, element = 0.8, aura = { 2, 2 } },
	{ name = "Mythic",    weight = 0.7,  bodies = { "Yeti", "Kraken", "Griffin" },              traits = { 1, 3 }, element = 1,   aura = { 2, 3 } },
	{ name = "Secret",    weight = 0.09, bodies = { "Kitsune", "Unicorn", "Dragon" },           traits = { 1, 2 }, element = 1,   aura = { 2, 2 } },
	{ name = "Divine",    weight = 0.01, bodies = { "Angel", "Phoenix" },                       traits = { 0, 1 }, element = 0.5, aura = { 1, 1 } },
}

-- 8. Config.Dealer stays as it is (Uncommon to Mythic). It builds its stock from the Spin templates above.
