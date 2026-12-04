-- AFTERSKY v3 StarSeerService (ModuleScript, ServerScriptService.Services.StarSeerService)
-- The Star Seer NPC in Kindle sells RUMORS for Star Dust (design doc 03). A rumor names a random constellation, a
-- vicinity circle on the map and the first of three clues; it is the ONLY way a constellation mission can start.
--
-- Roblox rule: Star Dust can be bought with Robux, so a rumor is a "paid random item". The odds table for the
-- player's level MUST be shown before every purchase (GetOdds feeds the UI). Never change odds without updating it.
local HttpService = game:GetService("HttpService")
local RS = game:GetService("ReplicatedStorage")
local Catalog = require(RS:WaitForChild("Shared"):WaitForChild("ConstellationCatalog"))

local S = {}

-- Price scales with level so rumors stay a real Star Dust sink
S.PriceByLevel = { { 0, 25000 }, { 150, 80000 }, { 700, 250000 }, { 1500, 600000 } }
S.MaxRumors = 3                       -- +1 with the "Seer's Favor" gamepass
S.FavorGamepassId = 0
S.FablePity = 12                      -- a Fable-or-better rumor is guaranteed within 12 (once Fable is unlocked)
S.GodPity = 80                        -- a God Tier rumor is guaranteed within 80 (once God Tier is unlocked)
S.VicinityRadius = { Historical = 420, Fable = 620, ["God Tier"] = 820 }   -- studs
S.VicinityJitter = 0.6                -- the true anchor is somewhere inside the circle, never at its centre

-- Odds by level bracket (percent). Grades below their unlock level are 0 and their share moves down a grade.
S.OddsTable = {
	{ MinLevel = 0, Historical = 100, Fable = 0, ["God Tier"] = 0 },
	{ MinLevel = 150, Historical = 80, Fable = 20, ["God Tier"] = 0 },
	{ MinLevel = 700, Historical = 70, Fable = 26, ["God Tier"] = 4 },
}

local Profiles, Economy, Anchors = nil, nil, nil   -- injected in Init
local rng = Random.new()

local function bracket(level)
	local b = S.OddsTable[1]
	for _, row in ipairs(S.OddsTable) do
		if level >= row.MinLevel then
			b = row
		end
	end
	return b
end

function S.GetPrice(level)
	local price = S.PriceByLevel[1][2]
	for _, row in ipairs(S.PriceByLevel) do
		if level >= row[1] then
			price = row[2]
		end
	end
	return price
end

-- What the UI shows before buying: odds, price, pity progress
function S.GetOdds(player)
	local p = Profiles.Get(player)
	local level = p.Level or 1
	local b = bracket(level)
	local seer = p.Seer or {}
	return {
		Price = S.GetPrice(level),
		Odds = { Historical = b.Historical, Fable = b.Fable, ["God Tier"] = b["God Tier"] },
		FablePity = { Since = seer.SinceFable or 0, Guarantee = S.FablePity },
		GodPity = { Since = seer.SinceGod or 0, Guarantee = S.GodPity },
		Held = #(p.Rumors or {}),
		Max = S.MaxRumors,
	}
end

local function pickGrade(p, b)
	local seer = p.Seer
	if b["God Tier"] > 0 and seer.SinceGod + 1 >= S.GodPity then
		return "God Tier"
	end
	if b.Fable > 0 and seer.SinceFable + 1 >= S.FablePity then
		return (b["God Tier"] > 0 and rng:NextNumber() * (b.Fable + b["God Tier"]) < b["God Tier"]) and "God Tier" or "Fable"
	end
	local roll = rng:NextNumber() * 100
	if roll < b["God Tier"] then
		return "God Tier"
	elseif roll < b["God Tier"] + b.Fable then
		return "Fable"
	end
	return "Historical"
end

local function pickConstellation(grade, rumors)
	local held = {}
	for _, r in ipairs(rumors) do
		held[r.Constellation] = true
	end
	local pool = {}
	for name, entry in pairs(Catalog) do
		if entry.Grade == grade and not entry.Unlisted and not held[name] then   -- the ??? is never rumored
			table.insert(pool, name)
		end
	end
	table.sort(pool)                          -- deterministic order, random pick
	return pool[rng:NextInteger(1, #pool)]
end

-- Buy a rumor. Returns ok, rumorOrReason
function S.Buy(player)
	local p = Profiles.Get(player)
	p.Rumors = p.Rumors or {}
	p.Seer = p.Seer or { SinceFable = 0, SinceGod = 0 }
	local level = p.Level or 1
	if #p.Rumors >= S.MaxRumors then
		return false, "rumor slots full"
	end
	local price = S.GetPrice(level)
	if not Economy.Spend(player, "StarDust", price) then
		return false, "not enough Star Dust"
	end
	local b = bracket(level)
	local grade = pickGrade(p, b)
	local name = pickConstellation(grade, p.Rumors)
	local entry = Catalog[name]
	local m = entry.Missions[rng:NextInteger(1, #entry.Missions)]
	-- the vicinity circle: centred near (not on) the mission's world anchor
	local anchor = Anchors.Get(m.AnchorId)
	local radius = S.VicinityRadius[grade]
	local a = rng:NextNumber() * math.pi * 2
	local off = rng:NextNumber() * radius * S.VicinityJitter
	local centre = anchor and (anchor.Position + Vector3.new(math.cos(a) * off, 0, math.sin(a) * off)) or Vector3.new()
	local rumor = {
		Uid = HttpService:GenerateGUID(false),
		Constellation = name, Grade = grade, Variant = m.Variant, AnchorId = m.AnchorId,
		Region = m.Region, MinLevel = m.MinLevel,
		Vicinity = { X = centre.X, Z = centre.Z, R = radius },
		Clues = 1, SecondsInVicinity = 0, Started = false,
		BoughtAt = os.time(),
	}
	table.insert(p.Rumors, rumor)
	-- pity counters
	if grade == "Historical" then
		p.Seer.SinceFable = p.Seer.SinceFable + 1
	else
		p.Seer.SinceFable = 0
	end
	p.Seer.SinceGod = (grade == "God Tier") and 0 or (p.Seer.SinceGod + 1)
	return true, rumor
end

function S.Abandon(player, uid)
	local p = Profiles.Get(player)
	for i, r in ipairs(p.Rumors or {}) do
		if r.Uid == uid and not r.Started then
			table.remove(p.Rumors, i)
			return true
		end
	end
	return false
end

-- Lantern Oil (consumable) reveals the next clue at once
function S.UseLanternOil(player, uid)
	local p = Profiles.Get(player)
	for _, r in ipairs(p.Rumors or {}) do
		if r.Uid == uid and r.Clues < 3 then
			r.Clues = r.Clues + 1
			return true
		end
	end
	return false
end

function S.Init(profiles, economy, anchors, remotes)
	Profiles, Economy, Anchors = profiles, economy, anchors
	if remotes then
		remotes.SeerGetOdds.OnServerInvoke = function(player)
			return S.GetOdds(player)
		end
		remotes.SeerBuy.OnServerInvoke = function(player)
			return S.Buy(player)
		end
		remotes.SeerAbandon.OnServerInvoke = function(player, uid)
			return S.Abandon(player, uid)
		end
	end
end

return S
