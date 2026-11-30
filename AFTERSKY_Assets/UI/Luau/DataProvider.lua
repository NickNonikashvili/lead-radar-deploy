--[[
	AFTERSKY UI · DataProvider (MOCK)
	Everything the UI reads and every action it requests goes through this module, so the UI runs
	standalone in Studio Play mode with sample data. To ship, replace the bodies marked HOOK with
	RemoteFunction / RemoteEvent calls to the server (see README "Hooking real data"). Keep the
	function names and data shapes and no UI code has to change.

	Read:     DataProvider.Get("Vitals")            -> table (treat as read-only)
	Listen:   DataProvider.Changed:Connect(function(key, value) end)
	Act:      DataProvider.AllocateStats({ Vitality = 10 }) -> ok, message

	Secrets stay on the server (GDD sections 13 and 19): the client only ever receives journal lines that
	have already been written, constellations it owns, and titles it has earned.
]]

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Util = require(script.Parent.Util)

local DataProvider = {}
DataProvider.IsMock = true
DataProvider.Changed = Util.signal()

-- ------------------------------------------------------------------ StatsConfig (GDD section 19)
-- Uses the game's ReplicatedStorage/Config/StatsConfig when it exists, otherwise this mirror.
local StatsConfig = nil
do
	local cfg = ReplicatedStorage:FindFirstChild("Config")
	local mod = cfg and cfg:FindFirstChild("StatsConfig")
	if mod and mod:IsA("ModuleScript") then
		local ok, res = pcall(require, mod)
		if ok then
			StatsConfig = res
		end
	end
end
if not StatsConfig then
	StatsConfig = {
		PointsPerLevel = 3, SkillPointsPerLevel = 1, BonusSkillEvery = 10, SoftCap = 2000, SoftCapExponent = 0.8,
		GradeMultiplier = { Historical = 1.0, Fable = 1.6, GodTier = 2.5, Unknown = 5.0 },
	}
	function StatsConfig.Effective(points)
		if points <= StatsConfig.SoftCap then
			return points
		end
		return StatsConfig.SoftCap + (points - StatsConfig.SoftCap) ^ StatsConfig.SoftCapExponent
	end
	function StatsConfig.XPToNext(level)
		return math.floor(120 * level ^ 1.6)
	end
	function StatsConfig.LevelDamage(level)
		return 10 + level
	end
	function StatsConfig.MaxHealth(level, vit)
		return 100 + 10 * level + 20 * vit
	end
end
DataProvider.StatsConfig = StatsConfig

-- ------------------------------------------------------------------ sample data (matches UI/Mockups)
local now = os.clock()
local data = {}

data.Player = {
	Name = "Wren", Title = "Collector of Lights", Class = "Swordmaster", Evolution = "Sword Saint",
	Level = 1284, XP = 24300000, XPNext = StatsConfig.XPToNext(1284),
	Zone = "Kindle", ZoneSub = "The Lantern \194\183 Night 01:47", ZoneRule = "Haven", -- "Haven" | "PvPOn" | "Deadzone" | "Off"
	Hostile = 0, Bounty = 0, Renown = 1842, InKindle = true, AtCampfire = true,
}
data.Vitals = { Health = 41600, MaxHealth = 41600, Stamina = 200, MaxStamina = 200, Posture = 0, Exposed = false, WeaponDrawn = false }
data.Currency = { Carried = 482600, Banked = 34200000 }
data.Buffs = {
	{ Id = "tonic", Icon = "xp", Label = "Starlit Tonic", Detail = "+25% XP", EndsAt = now + 1300, Color = "Lantern" },
	{ Id = "tea", Icon = "fortune", Label = "Fortune Tea", Detail = "+25% Star Dust and drops", EndsAt = now + 492, Color = "TitleGold" },
}
data.Target = nil -- { Name, Level, Tag, Health (0-1), Posture (0-1), Exposed }
data.Loot = {}

-- ------------------------------------------------------------------ stats (GDD section 6)
data.Stats = {
	Order = { "Vitality", "Strength", "Blade", "Marksman", "Stellar", "Agility", "Fortune" },
	Info = {
		Vitality = { Icon = "vitality", Per = "+20 max health \194\183 +1% damage reduction per 100 (cap 30%)" },
		Strength = { Icon = "strength", Per = "+0.2% fists, gauntlets, greatswords, greataxes, hammers, scythes \194\183 +0.2% knockback" },
		Blade = { Icon = "blade", Per = "+0.2% swords, katanas, daggers, spears \194\183 +0.1% crit damage" },
		Marksman = { Icon = "marksman", Per = "+0.2% bows, crossbows, guns, thrown \194\183 +0.1% projectile speed (cap 40%)" },
		Stellar = { Icon = "stellar", Per = "+0.2% constellation power damage \194\183 +0.02% power cooldown reduction (cap 25%)" },
		Agility = { Icon = "agility", Per = "+0.5 stamina \194\183 +0.02% move speed \194\183 +0.05% attack speed" },
		Fortune = { Icon = "fortune", Per = "+0.2% Star Dust \194\183 +0.1% materials \194\183 +0.01% rare luck (cap 50%)" },
	},
	Alloc = { Vitality = 700, Strength = 0, Blade = 2350, Marksman = 0, Stellar = 500, Agility = 200, Fortune = 90 },
	Points = 12,
	Presets = {
		{ Name = "Duelist", Alloc = { Vitality = 700, Strength = 0, Blade = 2350, Marksman = 0, Stellar = 500, Agility = 200, Fortune = 90 } },
		{ Name = "Storm Caller", Alloc = { Vitality = 400, Strength = 0, Blade = 900, Marksman = 0, Stellar = 2240, Agility = 200, Fortune = 100 } },
		{ Name = "Dust Farmer", Alloc = { Vitality = 300, Strength = 0, Blade = 1200, Marksman = 0, Stellar = 300, Agility = 200, Fortune = 1840 } },
	},
	ActivePreset = 1, PresetSlots = 3, ExtraSlotPrice = 250000, FreeResetUsed = true, ResetScrolls = 1,
	Bonus = { MaxHealth = 14660 }, -- class, item and title bonuses on top of the formula
}

-- ------------------------------------------------------------------ class tree (GDD section 7, Swordmaster)
local function n(kind, name, maxRank, rank, desc, icon)
	return { Kind = kind, Name = name, Max = maxRank, Rank = rank, Desc = desc, Icon = icon }
end
data.Skills = {
	Class = "Swordmaster", Role = "Duelist \194\183 parries \194\183 combos",
	Passive = "Perfect Form. Parry window +0.04 s. Perfect parries restore 10 stamina.",
	Points = 13,
	Branches = {
		{ Name = "Iaido", Sub = "The draw", Nodes = {
			n("Passive", "Sheathed Focus", 10, 10, "While sheathed, your next draw attack charges up to +4% damage per rank over 2 s."),
			n("Skill", "Quickdraw", 5, 5, "An instant draw-slash along a 12-stud line. More damage per rank.", "sk_quickdraw"),
			n("Passive", "Clean Cut", 10, 10, "+2% armor penetration per rank."),
			n("Skill", "Moonlit Arc", 5, 5, "Fire a crescent-shaped slash wave. Longer range per rank.", "sk_moonarc"),
			n("Capstone", "Single Stroke", 1, 1, "A fully charged draw-slash on a target that isn't facing you, or is mid-attack, deals triple damage."),
		} },
		{ Name = "Flowing Water", Sub = "Counters", Nodes = {
			n("Passive", "Still Water", 10, 10, "After a perfect parry, +3% damage per rank for 3 s."),
			n("Skill", "Riposte", 5, 5, "A 0.6 s counter-stance. If struck, you counterattack automatically.", "sk_riposte"),
			n("Passive", "Reed in the Wind", 10, 10, "Sidesteps cost 3% less stamina per rank."),
			n("Skill", "Whirlpool Guard", 5, 5, "A spinning guard that deflects projectiles back. Longer per rank.", "pw_aegis"),
			n("Capstone", "Mirror Blade", 1, 1, "Perfect parries against constellation powers reflect 50% of their damage."),
		} },
		{ Name = "Thousand Cuts", Sub = "Combos", Nodes = {
			n("Passive", "Fluid Chain", 10, 10, "+1% attack speed per rank. At max rank, light combos chain 6 hits instead of 4."),
			n("Skill", "Flurry", 5, 5, "Eight rapid slashes. More damage per rank.", "sk_flurry"),
			n("Passive", "Blade Rhythm", 10, 10, "Each hit in a combo adds +1% damage, up to a stack limit that rises with rank."),
			n("Skill", "Cross Storm", 5, 5, "An X-shaped slash that leaves a cutting zone behind.", "sk_quickdraw"),
			n("Capstone", "Endless Steel", 1, 1, "Landing a 20-hit combo resets every class skill cooldown."),
		} },
	},
	Evolution = {
		Level = 250, Chosen = 1,
		Options = {
			{ Name = "Sword Saint", Desc = "Parry window +0.06 s more.", Skill = n("Skill", "Heaven's Edge", 5, 5, "One slash that cuts every projectile and summon in a 40-stud line.", "sk_heavensedge") },
			{ Name = "Blade Dancer", Desc = "Hits while moving deal +15%.", Skill = n("Skill", "Petal Storm", 5, 0, "Spin through enemies leaving afterimage blades.", "sk_flurry") },
		},
	},
	Starborn = { Name = "Severing Star", Level = 2500, Desc = "A slash that splits the air. Enemies along the line are pulled to the center, then cut." },
	Starpath = {
		{ Id = "Might", Name = "Star of Might", Per = "+0.1% all damage", PerValue = 0.001, Rank = 412, Cap = nil },
		{ Id = "Stone", Name = "Star of Stone", Per = "+0.1% damage reduction", PerValue = 0.001, Rank = 88, Cap = 0.15 },
		{ Id = "Life", Name = "Star of Life", Per = "+0.2% max health", PerValue = 0.002, Rank = 210, Cap = nil },
		{ Id = "Swiftness", Name = "Star of Swiftness", Per = "+0.02% move speed", PerValue = 0.0002, Rank = 60, Cap = 0.05 },
		{ Id = "Focus", Name = "Star of Focus", Per = "+0.02% cooldown reduction", PerValue = 0.0002, Rank = 120, Cap = 0.10 },
		{ Id = "Fortune", Name = "Star of Fortune", Per = "+0.1% Star Dust and materials", PerValue = 0.001, Rank = 150, Cap = nil },
		{ Id = "Mastery", Name = "Star of Mastery", Per = "+0.1% constellation Mastery gain", PerValue = 0.001, Rank = 90, Cap = nil },
	},
	-- class skill on each hotbar key 1-4
	Assigned = { "Quickdraw", "Riposte", "Moonlit Arc", "Heaven's Edge" },
}

-- ------------------------------------------------------------------ constellations (GDD section 12)
local function con(id, name, grade, mastery, epithet)
	return { Id = id, Name = name, Grade = grade, Mastery = mastery, Epithet = epithet }
end
data.Constellations = {
	TotalInGame = 57, ServerStars = 214, Count = 1204881,
	Owned = {
		con("ThunderSovereign", "The Thunder Sovereign", "GodTier", 47, "King of the High Mountain"),
		con("Kitsune", "The Kitsune", "Fable", 63, "Nine Tails"),
		con("Musashi", "Musashi", "Historical", 81, "The Sword Saint"),
		con("SnowQueen", "The Snow Queen", "Fable", 22, "The Mirror Shard"),
		con("Icarus", "Icarus", "Fable", 35, ""),
		con("Anansi", "Anansi", "Fable", 9, ""),
		con("Firebird", "The Firebird", "Fable", 14, ""),
		con("Tesla", "Tesla", "Historical", 100, "The Lightning Tamer"),
		con("Leonidas", "Leonidas", "Historical", 58, "The Last Stand"),
		con("Archimedes", "Archimedes", "Historical", 6, "The Engineer of Syracuse"),
		con("AdaLovelace", "Ada Lovelace", "Historical", 31, "The Enchantress of Numbers"),
		con("Boudica", "Boudica", "Historical", 44, "Queen of the Iceni"),
		con("JoanOfArc", "Joan of Arc", "Historical", 27, "The Maid of Orleans"),
	},
	Bonded = { "ThunderSovereign", "Kitsune", "Musashi" },
	Channeled = "ThunderSovereign",
	RealignReadyAt = 0, RealignCooldown = 12, RealignChannel = 1.5,
	-- powers of bonded constellations only (cooldowns in seconds)
	Powers = {
		ThunderSovereign = {
			Passive = { Name = "Sovereign", Desc = "Natural lightning never strikes you. During storms, redirect natural strikes onto enemies." },
			{ Key = "Z", Name = "Bolt", Desc = "Throw a lightning javelin. Near-instant, chains through water.", Cooldown = 8, Icon = "pw_bolt" },
			{ Key = "X", Name = "Aegis", Desc = "A storm-cloud shield that reflects projectiles.", Cooldown = 14, Icon = "pw_aegis" },
			{ Key = "C", Name = "Ride the Storm", Desc = "Become lightning: teleport to any point in sight within 60 studs.", Cooldown = 16, Icon = "pw_ridestorm" },
			{ Key = "V", Name = "Storm Eagle", Desc = "An eagle dives onto a marked target.", Cooldown = 20, Icon = "pw_eagle" },
			Ultimate = { Key = "F", Name = "Fall of the Titans", Desc = "8 s storm over a 40-stud area. Charges from Resonance.", Icon = "pw_titans" },
		},
		Kitsune = {
			Passive = { Name = "Nine Tails", Desc = "Landing hits grows tails, up to nine. At nine, your next ability is empowered." },
			{ Key = "Z", Name = "Foxfire", Desc = "Three homing blue flames.", Cooldown = 7, Icon = "pw_foxfire" },
			{ Key = "X", Name = "Borrowed Face", Desc = "Take the appearance of a player you hit in the last 10 s.", Cooldown = 24, Icon = "pw_face" },
			{ Key = "C", Name = "Torii Gates", Desc = "Place up to 3 gates. Walk through one, leave from another.", Cooldown = 18, Icon = "pw_torii" },
			{ Key = "V", Name = "Fox's Wedding", Desc = "Rain under sunlight; enemies inside see fake copies of you.", Cooldown = 26, Icon = "pw_wedding" },
		},
		Musashi = {
			Passive = { Name = "Two Heavens", Desc = "Parry with either blade. A perfect parry gives a free counter-slash." },
			{ Key = "Z", Name = "Void Step", Desc = "A silent step through an enemy's swing, leaving you behind them.", Cooldown = 9, Icon = "pw_voidstep" },
			{ Key = "X", Name = "Late Arrival", Desc = "For 5 s your next attack is delayed 0.4 s and cannot be parried.", Cooldown = 15, Icon = "pw_latearrival" },
			{ Key = "C", Name = "Oar Blade", Desc = "One slow overhead that breaks posture instantly on hit or block.", Cooldown = 22, Icon = "pw_oar" },
		},
	},
	Resonance = 0.82, -- ultimate charge
}

-- ------------------------------------------------------------------ hotbar state (cooldowns are driven by the combat client)
data.Hotbar = { Flask = { Charges = 2, Max = 3 } }

-- ------------------------------------------------------------------ items (GDD section 9)
local uid = 0
local function item(id, name, rarity, slot, kind, o)
	uid = uid + 1
	local t = { Uid = "i" .. uid, Id = id, Name = name, Rarity = rarity, Slot = slot, Kind = kind, Level = 1280, Enhance = 0, Count = 1 }
	for k, v in pairs(o or {}) do
		t[k] = v
	end
	return t
end
data.Inventory = {
	Capacity = 75, MaxCapacity = 84,
	SlotOrder = { "MainHand", "OffHand", "Head", "Chest", "Cloak", "Hands", "Feet", "Ring1", "Ring2", "Amulet", "Relic1", "Relic2" },
	SlotInfo = {
		MainHand = { Label = "Main Hand", Icon = "slot_mainhand" }, OffHand = { Label = "Off Hand", Icon = "slot_offhand" },
		Head = { Label = "Head", Icon = "slot_head" }, Chest = { Label = "Chest", Icon = "slot_chest" }, Cloak = { Label = "Cloak", Icon = "slot_cloak" },
		Hands = { Label = "Hands", Icon = "slot_hands" }, Feet = { Label = "Feet", Icon = "slot_feet" },
		Ring1 = { Label = "Ring", Icon = "slot_ring" }, Ring2 = { Label = "Ring", Icon = "slot_ring" }, Amulet = { Label = "Amulet", Icon = "slot_amulet" },
		Relic1 = { Label = "Relic", Icon = "slot_relic" }, Relic2 = { Label = "Relic", Icon = "slot_relic" },
	},
	Equipped = {
		MainHand = item("fox_fire_katana", "Fox-Fire Katana", "Legendary", "MainHand", "Katana", { Enhance = 12, Attack = 16110, Effect = "Draw-slashes leave a trail of blue fire.", Substats = { { "Crit chance", "+9.1%" }, { "Attack %", "+11.4%" }, { "Attack speed", "+5.0%" }, { "Lifesteal", "+1.2%" } }, Sockets = { "Ruby Flawless", "" }, Source = "Mission: The Kitsune" }),
		OffHand = nil,
		Head = item("fox_mask", "Fox Mask", "Legendary", "Head", "Mask", { Enhance = 10, Effect = "After a sidestep, 1 s of invisibility (60 s cooldown)." }),
		Chest = item("coat_long_night", "Coat of the Long Night", "Legendary", "Chest", "Coat", { Enhance = 11, Effect = "+8% damage at night.", Set = "Night Shift" }),
		Cloak = item("snow_queens_train", "Snow Queen's Train", "Legendary", "Cloak", "Cloak", { Enhance = 9, Effect = "Your footsteps freeze water." }),
		Hands = item("signal_coil_bracers", "Signal-Coil Bracers", "Epic", "Hands", "Gloves", { Enhance = 8, Effect = "Every 10 s, your next hit shocks." }),
		Feet = item("seven_league_boots", "Seven-League Boots", "Legendary", "Feet", "Boots", { Enhance = 10, Effect = "+15% sprint speed. Landing rolls cost no stamina." }),
		Ring1 = item("golden_goose_ring", "Golden-Goose Ring", "Legendary", "Ring", "Ring", { Enhance = 7, Effect = "+12% Star Dust." }),
		Ring2 = item("thorn_ring", "Thorn Ring", "Rare", "Ring", "Ring", { Enhance = 12, Effect = "+4% crit damage." }),
		Amulet = item("stationmasters_watch", "Stationmaster's Watch", "Epic", "Amulet", "Amulet", { Enhance = 9, Effect = "\226\136\1465% cooldowns." }),
		Relic1 = item("night_shift_thermos", "Night-Shift Thermos", "Legendary", "Relic", "Relic", { Effect = "At night, regenerate 1% health per second out of combat. +5% XP at night.", Set = "Night Shift" }),
		Relic2 = item("broken_watch", "Broken Watch (3:12)", "Legendary", "Relic", "Relic", { Effect = "Once per fight, snap back to where you stood 2 s ago." }),
	},
	Bag = {
		item("severance", "Severance", "Mythic", "MainHand", "Katana", { Enhance = 14, Level = 1240, Attack = 18420, New = true, Effect = "Draw-slashes cut projectiles out of the air.", Substats = { { "Crit chance", "+12.4%", true }, { "Crit damage", "+38.1%" }, { "Attack speed", "+6.2%" }, { "Posture damage", "+9.8%" } }, Sockets = { "Ruby Perfect", "Topaz Flawless", "" }, Source = "Depth Lord: The Mirror Legion" }),
		item("starfall_edge", "Starfall Edge", "Mythic", "MainHand", "Sword", { Enhance = 6, Attack = 17200, Effect = "Heavy attacks drop a small star on the target 1 s later.", Substats = { { "Attack %", "+14.0%" }, { "Crit chance", "+6.0%" }, { "Max health", "+5.5%" }, { "Knockback", "+8.0%" } }, Sockets = { "", "", "" }, Source = "The Star-Eater" }),
		item("glassedge", "Glassedge", "Rare", "MainHand", "Sword", { New = true, Attack = 9800, Effect = "+15% damage to shields and blocking targets.", Substats = { { "Crit damage", "+12.0%" }, { "Move speed", "+2.0%" } }, Source = "Glass-backed Wolf" }),
		item("hoarfrost_sabre", "Hoarfrost Sabre", "Legendary", "MainHand", "Sword", { Enhance = 4, Attack = 14900, Effect = "Every 5th hit freezes the ground under the target." }),
		item("sky_ray_membrane", "Sky-Ray Membrane", "Mythic", "Cloak", "Cloak", { Enhance = 2, Effect = "Glide forever inside updrafts. +15% damage in the air." }),
		item("moth_wing_cape", "Moth-Wing Cape", "Rare", "Cloak", "Cloak", { Effect = "Glide 30% longer.", Set = "Sky-Diver" }),
		item("antler_crown", "Antler Crown", "Epic", "Head", "Crown", { Enhance = 5, Effect = "+5% damage against Forgotten, +5% health." }),
		item("lamplighters_cap", "Lamplighter's Cap", "Uncommon", "Head", "Cap", { Effect = "+5% XP at night.", Set = "Lamplighter" }),
		item("ring_of_gyges", "Ring of Gyges", "Legendary", "Ring", "Ring", { Locked = true, Effect = "Turn it to vanish for 3 s (90 s cooldown)." }),
		item("moth_locket", "Moth Locket", "Rare", "Amulet", "Amulet", { Effect = "+5% damage at night.", Set = "Night Shift" }),
		item("wishbone", "Wishbone", "Epic", "Relic", "Relic", { Effect = "Once per real hour, survive a lethal hit at 1 health." }),
		item("lead_lungs", "Lead Lungs", "Rare", "Relic", "Relic", { Effect = "+20% stamina, \226\136\1465% speed." }),
		item("crampons", "Crampons", "Rare", "Feet", "Boots", { Effect = "Never slip on ice. +10% speed on snow.", Set = "Frozen Legion" }),
		item("rust_machete", "Rust Machete", "Common", "MainHand", "Sword", { Level = 12, Attack = 140, Effect = "A starter blade. Cheap to enhance." }),
		item("traffic_cone", "Traffic Cone", "Common", "Head", "Hat", { Level = 9, Effect = "+3% knockback resistance. Looks ridiculous. Everyone wears it." }),
		item("hard_hat", "Hard Hat", "Common", "Head", "Hat", { Level = 6, Effect = "+5% damage reduction against falling debris." }),
		item("ruby_perfect", "Ruby \194\183 Perfect", "Epic", nil, "Starstone", { Count = 2, Effect = "Socket: +8% attack." }),
		item("topaz_flawless", "Topaz \194\183 Flawless", "Rare", nil, "Starstone", { Count = 3, Effect = "Socket: +4% crit chance." }),
		item("onyx_clean", "Onyx \194\183 Clean", "Uncommon", nil, "Starstone", { Count = 5, Effect = "Socket: +2% damage reduction." }),
		item("starshard", "Starshard", "Mythic", nil, "Material", { Count = 14, Effect = "Protects an enhancement or locks a substat." }),
		item("fallen_star_fragment", "Fallen Star Fragment", "Mythic", nil, "Material", { Count = 2, Effect = "Used in Celestial forging." }),
		item("stardust_ingot", "Stardust Ingot", "Legendary", nil, "Material", { Count = 5, Effect = "10,000 Star Dust pressed at the Forge." }),
		item("heart_of_the_crater", "Heart of the Crater", "Legendary", nil, "Trophy", { Count = 1, Effect = "Boss trophy. Used in high-end forging." }),
		item("starburnt_ash", "Starburnt Ash", "Common", nil, "Material", { Count = 46 }),
		item("unwritten_ink", "Unwritten Ink", "Common", nil, "Material", { Count = 31 }),
		item("myth_gear", "Myth Gear", "Common", nil, "Material", { Count = 12 }),
		item("rusted_bolt", "Rusted Bolt", "Common", nil, "Material", { Count = 240 }),
		item("crater_heartstone", "Crater Heartstone", "Rare", nil, "Material", { Count = 3 }),
		item("ember_flask_refill", "Ember Flask Refill", "Common", nil, "Consumable", { Count = 4, Effect = "Refills all 3 flask charges." }),
		item("starlit_tonic", "Starlit Tonic", "Uncommon", nil, "Consumable", { Count = 2, Effect = "+25% XP for 30 minutes." }),
		item("thunder_jar", "Thunder Jar", "Common", nil, "Consumable", { Count = 6, Effect = "Thrown 1 s stun." }),
		item("revival_feather", "Revival Feather", "Rare", nil, "Consumable", { Count = 1, Effect = "Revive in place once (monsters only)." }),
		item("wayfire_kit", "Wayfire Kit", "Common", nil, "Consumable", { Count = 3, Effect = "Build a campfire anywhere." }),
	},
	Sets = {
		["Night Shift"] = { Pieces = 4, Bonus2 = "+5% damage at night", Bonus4 = "At night, regenerate 1% health per second even in combat" },
		["Sky-Diver"] = { Pieces = 4, Bonus2 = "+10% glide time", Bonus4 = "Plunging attacks deal +30%" },
		["Lamplighter"] = { Pieces = 4, Bonus2 = "+5% healing", Bonus4 = "Allies near you deal +5% damage" },
		["Frozen Legion"] = { Pieces = 4, Bonus2 = "Immune to cold slows", Bonus4 = "Your hits chill enemies (\226\136\14610% speed)" },
	},
	GearScore = 14880,
}

-- ------------------------------------------------------------------ Star Shop (GDD section 11)
local function ware(id, name, price, o)
	local t = { Id = id, Name = name, Price = price }
	for k, v in pairs(o or {}) do
		t[k] = v
	end
	return t
end
data.Shop = {
	Tabs = { "Today", "Consumables", "Services", "Star Dust" },
	RestockAt = now + 22360,
	Rare = {
		ware("rare_weapon", "Hoarfrost Sabre", 750000, { Shelf = "Legendary weapon", Rarity = "Legendary", Desc = "Every 5th hit freezes the ground under the target.", PerDay = 1 }),
		ware("rare_armor", "Coat of the Long Night", 750000, { Shelf = "Legendary armor", Rarity = "Legendary", Desc = "+8% damage at night.", PerDay = 1 }),
		ware("rare_mythic", "Gravity Boots", 3500000, { Shelf = "Mythic", Rarity = "Mythic", Desc = "Double jump.", PerDay = 1 }),
		ware("rare_starstone", "Flawless Sapphire", 400000, { Shelf = "Starstone", Rarity = "Epic", Desc = "Socket: cooldown reduction.", PerDay = 1 }),
		ware("rare_starshards", "Starshard \195\1513", 600000, { Shelf = "Starshards", Rarity = "Rare", Desc = "Protects enhancements, locks a substat.", PerDay = 1 }),
		ware("rare_fragment", "Fallen Star Fragment", 5000000, { Shelf = "Fallen Star Fragment", Rarity = "Mythic", Desc = "Appears about once a week.", OutOfStock = true }),
	},
	Fallen = ware("fallen_galileo", "Galileo", 2500000, { Epithet = "The Stargazer", Grade = "Historical", ConstellationId = "Galileo", MinLevel = 50,
		Desc = "The same star in every server today. Buying it skips the mission; the mission's own items can still only be earned by doing it." }),
	Consumables = {
		ware("ember_flask_refill", "Ember Flask Refill", 200, { Desc = "Refills all 3 flask charges" }),
		ware("greater_ember_flask", "Greater Ember Flask", 1500, { Desc = "Heals 70% over 3 s (one use)" }),
		ware("starlit_tonic", "Starlit Tonic", 5000, { Desc = "+25% XP for 30 minutes" }),
		ware("fortune_tea", "Fortune Tea", 6000, { Desc = "+25% Star Dust and drops for 30 minutes" }),
		ware("comet_candy", "Comet Candy", 2000, { Desc = "+15% move speed for 10 minutes" }),
		ware("smelling_salts", "Smelling Salts", 800, { Desc = "Remove all debuffs" }),
		ware("antidote", "Antidote", 300, { Desc = "Cure poison and immunity for 30 s" }),
		ware("warmth_draught", "Warmth Draught", 400, { Desc = "Immune to cold for 10 minutes" }),
		ware("ash_bomb", "Ash Bomb", 600, { Desc = "Thrown smoke cloud" }),
		ware("glass_bomb", "Glass Bomb", 900, { Desc = "Thrown burst of slowing shards" }),
		ware("thunder_jar", "Thunder Jar", 1500, { Desc = "Thrown 1 s stun" }),
		ware("wayfire_kit", "Wayfire Kit", 1200, { Desc = "Build a campfire anywhere (respawn point)" }),
		ware("torches_x5", "Torches (\195\1515)", 100, { Desc = "Light" }),
		ware("matches_x10", "Matches (\195\15110)", 50, { Desc = "Light" }),
		ware("revival_feather", "Revival Feather", 25000, { Desc = "Revive in place once (monsters only, not PvP)" }),
		ware("descent_ward", "Descent Ward", 50000, { Desc = "Save your Endless Descent floor if you die once" }),
	},
	Services = {
		ware("stat_reset", "Stat Reset Scroll", 50000, { Desc = "First reset free" }),
		ware("skill_reset", "Skill Reset Scroll", 50000, { Desc = "Respec your class tree" }),
		ware("class_change", "Class Change", 1284 * 100, { Desc = "Level \195\151 100 (first change free)" }),
		ware("preset_slot", "Extra stat preset slot", 250000, { Desc = "A 4th, 5th... preset" }),
		ware("inventory_slots", "+25 inventory slots", 100000, { Desc = "Each" }),
		ware("bank_slots", "+50 bank slots", 150000, { Desc = "Each" }),
		ware("name_color", "Name color", 20000, { Desc = "Colour your name tag" }),
	},
	-- Developer Products (HOOK: put your product ids here; purchases are granted in ProcessReceipt on the server)
	Packs = {
		ware("pack_pinch", "Pinch of Star Dust", 79, { Dust = 25000, ProductId = 0, FirstBonus = true }),
		ware("pack_pouch", "Pouch of Star Dust", 199, { Dust = 80000, ProductId = 0, FirstBonus = true }),
		ware("pack_jar", "Jar of Star Dust", 399, { Dust = 180000, ProductId = 0, FirstBonus = false }),
		ware("pack_chest", "Chest of Star Dust", 799, { Dust = 400000, ProductId = 0, FirstBonus = true }),
		ware("pack_comet", "Comet", 1599, { Dust = 900000, ProductId = 0, FirstBonus = true }),
		ware("pack_nebula", "Nebula", 3999, { Dust = 2500000, ProductId = 0, FirstBonus = true }),
	},
	BoughtToday = {},
}

-- ------------------------------------------------------------------ titles (GDD section 8). Secret titles arrive only once earned.
local function title(id, name, cat, how, buff, o)
	local t = { Id = id, Name = name, Category = cat, How = how, Buff = buff }
	for k, v in pairs(o or {}) do
		t[k] = v
	end
	return t
end
data.Titles = {
	Slots = { "collector_of_lights", "thousandfold" }, -- 1 slot, 2nd at Lv 500, 3rd at Lv 5,000
	SlotLevels = { 1, 500, 5000 },
	SecretUnearned = 6, -- the server only sends a count; each shows as a blank line
	List = {
		title("newly_woken", "Newly Woken", "Level", "Reach Lv 10", "+5% XP (until Lv 100)", { Earned = true }),
		title("centurion", "Centurion", "Level", "Reach Lv 100", "+2% max health", { Earned = true }),
		title("veteran_of_ash", "Veteran of Ash", "Level", "Reach Lv 500", "+3% damage", { Earned = true }),
		title("thousandfold", "Thousandfold", "Level", "Reach Lv 1,000", "+4% damage and +4% health", { Earned = true }),
		title("starborn", "Starborn", "Level", "Reach Lv 2,500", "+5% power damage", { Progress = 1284, Goal = 2500 }),
		title("myriad", "Myriad", "Level", "Reach Lv 10,000", "+6% damage and +6% health", { Progress = 1284, Goal = 10000 }),
		title("beyond_counting", "Beyond Counting", "Level", "Reach Lv 100,000", "+10% to everything; your name tag shows a turning star field", { Progress = 1284, Goal = 100000 }),
		title("paper_shredder", "Paper Shredder", "Combat", "Defeat 10,000 Forgotten", "+4% damage against Forgotten", { Progress = 7412, Goal = 10000 }),
		title("ratcatcher", "Ratcatcher", "Combat", "Defeat 2,500 rats of any kind", "+5% Star Dust in the Graveyard and Underway", { Earned = true }),
		title("nightwatch", "Nightwatch", "Combat", "Defeat 5,000 monsters at night", "+4% damage at night", { Progress = 3120, Goal = 5000 }),
		title("starlit_hunter", "Starlit Hunter", "Combat", "Defeat 500 Starlit Elites", "+5% rare drop chance", { Earned = true }),
		title("engine_breaker", "Engine Breaker", "Combat", "Defeat every Myth Engine world boss", "+8% damage to constructs and summons", { Progress = 2, Goal = 3 }),
		title("untouched", "Untouched", "Combat", "Defeat any region boss without taking damage", "+0.02 s sidestep invulnerability"),
		title("tow_kings_bane", "Tow-King's Bane", "Combat", "Defeat the Tow-King with no armor equipped", "+3% move speed"),
		title("deepwalker", "Deepwalker", "Combat", "Reach Floor 100 of the Endless Descent", "+5% damage in the Descent", { Progress = 0, Goal = 100 }),
		title("abyss_born", "Abyss-Born", "Combat", "Reach Floor 1,000 of the Endless Descent", "+10% damage and damage reduction in the Descent", { Progress = 0, Goal = 1000 }),
		title("riftbreaker", "Riftbreaker", "Combat", "Close 100 Starfall Rifts", "+5% damage in Rifts, +5% Rift rewards", { Progress = 61, Goal = 100 }),
		title("first_blood", "First Blood", "PvP", "Win your first PvP fight", "+1% damage to players", { Earned = true }),
		title("duelist", "Duelist", "PvP", "Win 100 duels", "+0.01 s parry window", { Progress = 74, Goal = 100 }),
		title("bounty_hunter", "Bounty Hunter", "PvP", "Claim 50 bounties", "+10% bounty rewards, +2% damage to Hostile players", { Progress = 18, Goal = 50 }),
		title("peacekeeper", "Peacekeeper", "PvP", "Defeat 25 Hostile players who attacked someone far below their level", "+5% damage to Hostile players", { Progress = 9, Goal = 25 }),
		title("the_unbowed", "The Unbowed", "PvP", "Win 100 fights after dropping below 5% health", "+5% damage below 25% health", { Progress = 23, Goal = 100 }),
		title("kingslayer", "Kingslayer", "PvP", "Defeat a player twice your level", "+4% damage to higher-level players"),
		title("colosseum_champion", "Colosseum Champion", "PvP", "Finish a ranked season in the top 100", "+3% damage and a seasonal aura"),
		title("stargazer", "Stargazer", "Constellation", "Bond your first constellation", "+2% power damage", { Earned = true }),
		title("collector_of_lights", "Collector of Lights", "Constellation", "Own 10 constellations", "+3% power damage", { Earned = true }),
		title("keeper_of_the_sky", "Keeper of the Sky", "Constellation", "Own 40 constellations", "+6% power damage and +5% cooldown reduction", { Progress = 13, Goal = 40 }),
		title("historian", "Historian", "Constellation", "Own all 20 Historical constellations", "+6% power damage", { Progress = 7, Goal = 20 }),
		title("fabulist", "Fabulist", "Constellation", "Own all 24 Fable constellations", "+8% power damage and faster Realign", { Progress = 5, Goal = 24 }),
		title("godslayer", "Godslayer", "Constellation", "Own all 12 God Tier constellations", "+10% power damage", { Progress = 1, Goal = 12 }),
		title("master_of_one", "Master of One", "Constellation", "Reach Mastery 100 on any constellation", "+3% cooldown reduction", { Earned = true }),
		title("reader", "Reader", "Story & Economy", "Read all 12 Chronicle Pages", "+5% XP", { Progress = 2, Goal = 12 }),
		title("margin_walker", "Margin Walker", "Story & Economy", "Read all 12 Margin Notes", "+5% Star Dust", { Progress = 0, Goal = 12 }),
		title("cartographer", "Cartographer", "Story & Economy", "Set foot in every region", "+3% move speed out of combat", { Progress = 10, Goal = 11 }),
		title("skywalker", "Skywalker", "Story & Economy", "Stand on the highest point in the world", "+20% fall damage threshold"),
		title("conductor", "Conductor", "Story & Economy", "Walk every line of the Underway", "+5% move speed in tunnels"),
		title("lantern_bearer", "Lantern-Bearer", "Story & Economy", "Reach max rank with the Lamplighters", "+4% damage in daylight"),
		title("choir_voice", "Choir Voice", "Story & Economy", "Reach max rank with the Rust Choir", "+4% damage at night"),
		title("apprentice_smith", "Apprentice Smith", "Story & Economy", "Forge 100 items", "\226\136\1465% forging costs", { Earned = true }),
		title("master_smith", "Master Smith", "Story & Economy", "Forge a Celestial item", "+5% enhancement success"),
		title("dragons_hoard", "Dragon's Hoard", "Story & Economy", "Hold 100 million Star Dust at once", "+5% Star Dust", { Progress = 34682600, Goal = 100000000 }),
		title("patron", "Patron", "Story & Economy", "Buy 100 items from the Star Shop", "3% Star Shop discount", { Progress = 64, Goal = 100 }),
		title("night_shift", "Night Shift", "Secret", "Found something in an empty room", "+5% XP at night", { Earned = true }),
	},
}

-- ------------------------------------------------------------------ journal (GDD section 13): first-person lines, never a map
data.Journal = {
	Unread = 1,
	Lines = {
		{ Text = "I can hear bowling in the mountains.", Where = "Frostbound Reach", When = "Tonight", New = true },
		{ Text = "There is a ticket machine in the Underway that hums when I walk past it. Only at night.", Where = "The Underway", When = "3 nights ago" },
		{ Text = "The lighthouse turns, but there is no light. I counted the turns anyway.", Where = "The Drowned Coast", When = "9 nights ago" },
		{ Text = "A fox shrine on a roof in Old Babel. The plate was empty, so I left something on it.", Where = "Old Babel", When = "Remembered", Done = "Fable" },
		{ Text = "The ice on the lake sang when I stepped on it. I stepped on it again.", Where = "Frostbound Reach", When = "Remembered", Done = "Fable" },
		{ Text = "Someone beached a rowboat in the flooded clearing and left the oar.", Where = "The Rootwild", When = "Remembered", Done = "Historical" },
	},
	Pages = { [7] = { Title = "The Mirror Shard", From = "The Snow Queen" }, [11] = { Title = "The Cantor", From = "The Kitsune", Excerpt = "One of them found out. The one who sings." } },
	MarginNotes = {},
	Contracts = { { Name = "Clear 40 Thorn Wolves", Progress = 23, Goal = 40, Reward = 180000 }, { Name = "Close 3 Starfall Rifts", Progress = 2, Goal = 3, Reward = 420000 } },
	Remembered = 37,
}

-- ------------------------------------------------------------------ forge (GDD section 10)
data.Forge = {
	Services = { "Craft", "Fuse", "Temper", "Enhance", "Reforge", "Socket", "Salvage", "Celestial" },
	Celestial = {
		Base = "starfall_edge", Result = { Name = "The First Light", Rarity = "Celestial", Kind = "Sword", Effect = "Hits draw lines of light between enemies; 15% of damage to one spreads to all linked." },
		Ingredients = {
			{ Id = "starfall_edge", Name = "Starfall Edge", Rarity = "Mythic", Need = 1 },
			{ Id = "heart_of_the_crater", Name = "Heart of the Crater", Rarity = "Legendary", Need = 1, Note = "Any boss trophy" },
			{ Id = "fallen_star_fragment", Name = "Fallen Star Fragment", Rarity = "Mythic", Need = 3 },
			{ Id = "starshard", Name = "Starshard", Rarity = "Mythic", Need = 10 },
			{ Id = "stardust_ingot", Name = "Stardust Ingot", Rarity = "Legendary", Need = 5 },
		},
		Cost = 10000000,
	},
	-- Enhance +1..+20: +1 to +5 always succeed, success falls to 10% by +20, above +10 a failure drops one step unless a Starshard protects it
	EnhanceChance = function(target)
		if target <= 5 then
			return 1
		end
		return math.max(0.1, 1 - (target - 5) * 0.06)
	end,
	EnhanceCost = function(level, target)
		return math.floor((10 + level) * 40 * target ^ 1.4)
	end,
}

-- ------------------------------------------------------------------ settings
data.Settings = {
	ControlHints = true, -- user requirement: default ON (see README: conflicts with the GDD "no tutorial pop-ups" pillar)
	HintGlyphs = "Auto", -- Auto | KeyboardMouse | Gamepad | Touch
	HintDetail = "Full", -- Full | Minimal
	JournalToasts = true,
	MenuBar = "Always", -- Always | FadeInCombat
	BigNumbers = "Short", -- Short | Full
	DamageNumbers = true,
	HudScale = 1.0,
}

-- ------------------------------------------------------------------ API: reads
function DataProvider.Get(key)
	return data[key]
end

local function changed(key)
	DataProvider.Changed:Fire(key, data[key])
end
DataProvider.Notify = changed

-- find an item by uid in bag or equipment
function DataProvider.FindItem(uidStr)
	for _, it in ipairs(data.Inventory.Bag) do
		if it.Uid == uidStr then
			return it, "Bag"
		end
	end
	for slot, it in pairs(data.Inventory.Equipped) do
		if it and it.Uid == uidStr then
			return it, slot
		end
	end
	return nil
end

function DataProvider.CountOf(id)
	local total = 0
	for _, it in ipairs(data.Inventory.Bag) do
		if it.Id == id then
			total = total + (it.Count or 1)
		end
	end
	return total
end

-- ------------------------------------------------------------------ API: actions (HOOK: replace bodies with server calls)
-- Stats: pending = { Vitality = 10, ... }. Server validates points and applies.
function DataProvider.AllocateStats(pending)
	local total = 0
	for name, v in pairs(pending) do
		if (data.Stats.Alloc[name] or 0) + v < 0 then
			return false, "Not enough points in " .. name
		end
		total = total + v
	end
	if total > data.Stats.Points then
		return false, "Not enough points"
	end
	for name, v in pairs(pending) do
		data.Stats.Alloc[name] = data.Stats.Alloc[name] + v
	end
	data.Stats.Points = data.Stats.Points - total
	data.Vitals.MaxHealth = StatsConfig.MaxHealth(data.Player.Level, data.Stats.Alloc.Vitality) + data.Stats.Bonus.MaxHealth
	changed("Stats")
	changed("Vitals")
	return true
end

-- Suggest a spend for the class (not applied until AllocateStats)
function DataProvider.RecommendStats()
	local pts = data.Stats.Points
	local plan = { Blade = math.floor(pts * 0.5), Vitality = math.floor(pts * 0.3) }
	plan.Agility = pts - plan.Blade - plan.Vitality
	if data.Stats.Alloc.Agility + plan.Agility > 200 then
		plan.Stellar = plan.Agility
		plan.Agility = 0
	end
	return plan
end

function DataProvider.LoadPreset(index)
	local p = data.Stats.Presets[index]
	if not p then
		return false, "Empty preset"
	end
	if not (data.Player.AtCampfire or data.Player.InKindle) then
		return false, "Swap presets at a campfire or in Kindle"
	end
	data.Stats.ActivePreset = index
	changed("Stats")
	return true
end

function DataProvider.SavePreset(index, name)
	local alloc = {}
	for k, v in pairs(data.Stats.Alloc) do
		alloc[k] = v
	end
	data.Stats.Presets[index] = { Name = name or ("Preset " .. index), Alloc = alloc }
	data.Stats.ActivePreset = index
	changed("Stats")
	return true
end

function DataProvider.ResetStats()
	if data.Stats.FreeResetUsed and data.Stats.ResetScrolls <= 0 then
		return false, "Needs a Stat Reset Scroll from the Star Shop"
	end
	local refund = 0
	for k, v in pairs(data.Stats.Alloc) do
		refund = refund + v
		data.Stats.Alloc[k] = 0
	end
	if data.Stats.FreeResetUsed then
		data.Stats.ResetScrolls = data.Stats.ResetScrolls - 1
	end
	data.Stats.FreeResetUsed = true
	data.Stats.Points = data.Stats.Points + refund
	changed("Stats")
	return true
end

-- Skill tree
function DataProvider.LearnNode(branchIndex, nodeIndex)
	local b = data.Skills.Branches[branchIndex]
	local node = b and b.Nodes[nodeIndex]
	if not node then
		return false, "No such node"
	end
	if node.Rank >= node.Max then
		return false, "Already at max rank"
	end
	if nodeIndex > 1 and b.Nodes[nodeIndex - 1].Rank < 1 then
		return false, "Branches are taken in order, top to bottom"
	end
	if data.Skills.Points < 1 then
		return false, "No skill points"
	end
	node.Rank = node.Rank + 1
	data.Skills.Points = data.Skills.Points - 1
	changed("Skills")
	return true
end

function DataProvider.StarpathCost(rank)
	return 1 + math.floor(rank / 100)
end

function DataProvider.LearnStarpath(id, ranks)
	ranks = ranks or 1
	for _, s in ipairs(data.Skills.Starpath) do
		if s.Id == id then
			local spent = 0
			for _ = 1, ranks do
				local cost = DataProvider.StarpathCost(s.Rank)
				if s.Cap and (s.Rank + 1) * s.PerValue > s.Cap + 1e-9 then
					break
				end
				if data.Skills.Points < cost then
					break
				end
				data.Skills.Points = data.Skills.Points - cost
				s.Rank = s.Rank + 1
				spent = spent + 1
			end
			changed("Skills")
			if spent == 0 then
				return false, "Not enough skill points"
			end
			return true, spent
		end
	end
	return false, "No such star"
end

function DataProvider.AssignSkill(skillName, slot)
	data.Skills.Assigned[slot] = skillName
	changed("Skills")
	return true
end

-- Star Shop
function DataProvider.Buy(wareId)
	local w = nil
	for _, list in ipairs({ data.Shop.Rare, data.Shop.Consumables, data.Shop.Services }) do
		for _, x in ipairs(list) do
			if x.Id == wareId then
				w = x
			end
		end
	end
	if data.Shop.Fallen.Id == wareId then
		w = data.Shop.Fallen
	end
	if not w then
		return false, "Not for sale"
	end
	if not data.Player.InKindle then
		return false, "Buy from the Collector in Kindle"
	end
	if w.OutOfStock then
		return false, "Not in stock today"
	end
	if w.PerDay and data.Shop.BoughtToday[wareId] then
		return false, "One per day"
	end
	if w.MinLevel and data.Player.Level < w.MinLevel then
		return false, "Requires Lv " .. w.MinLevel
	end
	local total = data.Currency.Carried + data.Currency.Banked
	if total < w.Price then
		return false, "Not enough Star Dust"
	end
	-- spend carried first, then banked
	local fromCarried = math.min(data.Currency.Carried, w.Price)
	data.Currency.Carried = data.Currency.Carried - fromCarried
	data.Currency.Banked = data.Currency.Banked - (w.Price - fromCarried)
	data.Shop.BoughtToday[wareId] = true
	if w.ConstellationId then
		table.insert(data.Constellations.Owned, con(w.ConstellationId, w.Name, w.Grade, 0, w.Epithet))
		changed("Constellations")
	end
	changed("Currency")
	changed("Shop")
	return true
end

-- Robux packs: HOOK -> MarketplaceService:PromptProductPurchase(player, pack.ProductId); grant in ProcessReceipt (server)
function DataProvider.BuyPack(packId)
	for _, p in ipairs(data.Shop.Packs) do
		if p.Id == packId then
			if p.ProductId and p.ProductId ~= 0 then
				local MarketplaceService = game:GetService("MarketplaceService")
				MarketplaceService:PromptProductPurchase(game:GetService("Players").LocalPlayer, p.ProductId)
				return true
			end
			return false, "Mock: set ProductId for " .. p.Name
		end
	end
	return false, "No such pack"
end

-- Inventory
function DataProvider.Equip(uidStr)
	local it, where = DataProvider.FindItem(uidStr)
	if not it or where ~= "Bag" or not it.Slot then
		return false, "Can't equip that"
	end
	local target = it.Slot
	if target == "Ring" then
		target = data.Inventory.Equipped.Ring1 and "Ring2" or "Ring1"
	elseif target == "Relic" then
		target = data.Inventory.Equipped.Relic1 and "Relic2" or "Relic1"
	end
	local old = data.Inventory.Equipped[target]
	for i, x in ipairs(data.Inventory.Bag) do
		if x == it then
			table.remove(data.Inventory.Bag, i)
			break
		end
	end
	it.New = nil
	data.Inventory.Equipped[target] = it
	if old then
		table.insert(data.Inventory.Bag, 1, old)
	end
	changed("Inventory")
	return true
end

function DataProvider.ToggleLock(uidStr)
	local it = DataProvider.FindItem(uidStr)
	if it then
		it.Locked = not it.Locked
		changed("Inventory")
		return true
	end
	return false
end

function DataProvider.Salvage(uidStr)
	local it, where = DataProvider.FindItem(uidStr)
	if not it or where ~= "Bag" then
		return false, "Only bag items can be salvaged"
	end
	if it.Locked then
		return false, "Locked items can't be salvaged"
	end
	for i, x in ipairs(data.Inventory.Bag) do
		if x == it then
			table.remove(data.Inventory.Bag, i)
			break
		end
	end
	data.Currency.Carried = data.Currency.Carried + 1500
	changed("Inventory")
	changed("Currency")
	return true
end

-- Constellations
function DataProvider.Realign(id)
	local c = data.Constellations
	if os.clock() < c.RealignReadyAt then
		return false, string.format("Realign ready in %d s", math.ceil(c.RealignReadyAt - os.clock()))
	end
	local bonded = false
	for _, b in ipairs(c.Bonded) do
		if b == id then
			bonded = true
		end
	end
	if not bonded then
		return false, "Bond it first (at a campfire or in Kindle)"
	end
	c.Channeled = id
	c.RealignReadyAt = os.clock() + c.RealignCooldown
	changed("Constellations")
	return true
end

function DataProvider.SetBonded(slot, id)
	if not (data.Player.AtCampfire or data.Player.InKindle) then
		return false, "Change bonds at a campfire or in Kindle"
	end
	data.Constellations.Bonded[slot] = id
	changed("Constellations")
	return true
end

-- Titles
function DataProvider.EquipTitle(id, slot)
	local t = data.Titles
	local unlocked = 0
	for _, lv in ipairs(t.SlotLevels) do
		if data.Player.Level >= lv then
			unlocked = unlocked + 1
		end
	end
	if slot > unlocked then
		return false, "Slot unlocks at Lv " .. t.SlotLevels[slot]
	end
	if not data.Player.AtCampfire then
		return false, "Titles are swapped at a campfire"
	end
	for i, s in ipairs(t.Slots) do
		if s == id then
			t.Slots[i] = nil
		end
	end
	t.Slots[slot] = id
	for _, x in ipairs(t.List) do
		if x.Id == t.Slots[1] then
			data.Player.Title = x.Name
		end
	end
	changed("Titles")
	changed("Player")
	return true
end

-- Journal
function DataProvider.MarkJournalRead()
	data.Journal.Unread = 0
	for _, l in ipairs(data.Journal.Lines) do
		l.New = nil
	end
	changed("Journal")
end

-- Forge: service = "Celestial" | "Enhance" | ...
function DataProvider.Forge(service, args)
	if service == "Celestial" then
		local cel = data.Forge.Celestial
		for _, ing in ipairs(cel.Ingredients) do
			if DataProvider.CountOf(ing.Id) < ing.Need then
				return false, "Missing " .. (ing.Need - DataProvider.CountOf(ing.Id)) .. " " .. ing.Name
			end
		end
		if data.Currency.Carried + data.Currency.Banked < cel.Cost then
			return false, "Not enough Star Dust"
		end
		return true
	elseif service == "Enhance" then
		local it = args and DataProvider.FindItem(args.Uid)
		if not it then
			return false, "Pick an item"
		end
		if it.Enhance >= 20 then
			return false, "Already +20"
		end
		local chance = data.Forge.EnhanceChance(it.Enhance + 1)
		if math.random() <= chance then
			it.Enhance = it.Enhance + 1
			changed("Inventory")
			return true, "Success: +" .. it.Enhance
		end
		if it.Enhance > 10 and not (args and args.Protect) then
			it.Enhance = it.Enhance - 1
		end
		changed("Inventory")
		return false, "The metal didn't take. Nothing was destroyed."
	end
	return false, service .. " is handled at Ozzie's anvil (hook it to your Forge service)"
end

-- Settings
function DataProvider.SetSetting(key, value)
	data.Settings[key] = value
	changed("Settings")
	return true
end

-- Vitals / combat feed (the combat client pushes these in a real game)
function DataProvider.SetVitals(patch)
	for k, v in pairs(patch) do
		data.Vitals[k] = v
	end
	changed("Vitals")
end

function DataProvider.SetTarget(target)
	data.Target = target
	changed("Target")
end

function DataProvider.SetZone(zone, sub, rule)
	data.Player.Zone = zone
	data.Player.ZoneSub = sub
	data.Player.ZoneRule = rule
	changed("Player")
end

function DataProvider.PushLoot(entry)
	table.insert(data.Loot, 1, entry)
	while #data.Loot > 5 do
		table.remove(data.Loot)
	end
	changed("Loot")
end

return DataProvider
