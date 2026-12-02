-- AFTERSKY v3 RaceService (ModuleScript, ServerScriptService.Services.RaceService)
-- Races (design doc 04): rolled once after the opening, rerolled with a Rebirth Ember. Odds come from
-- Shared.Races (generated from data/races.json) and MUST be shown before every reroll (paid random item).
-- Applies the race's avatar parts (ReplicatedStorage.RaceParts.<Race>) and publishes attributes the combat code reads.
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Races = require(RS:WaitForChild("Shared"):WaitForChild("Races"))

local R = {}
R.RarePity = 25                     -- a Rare-or-better race within 25 rerolls
R.EvolveLevels = { V2 = 100, V3 = 800, V4 = 1600 }   -- V3 and V4 also need their Race Trial

local Profiles, Economy = nil, nil
local rng = Random.new()
local byId = {}
for _, r in ipairs(Races.races) do
	byId[r.id] = r
end

function R.GetOdds()
	local t = {}
	for _, r in ipairs(Races.races) do
		table.insert(t, { Id = r.id, Rarity = r.rarity, Percent = r.odds_pct })
	end
	return t
end

local function roll(exclude, forceRare)
	local pool, total = {}, 0
	for _, r in ipairs(Races.races) do
		local ok = r.id ~= exclude and (not forceRare or r.rarity == "Rare" or r.rarity == "Legendary")
		if ok then
			table.insert(pool, r)
			total = total + r.odds_pct
		end
	end
	local x = rng:NextNumber() * total
	for _, r in ipairs(pool) do
		x = x - r.odds_pct
		if x <= 0 then
			return r.id
		end
	end
	return pool[#pool].id
end

local function apply(player)
	local p = Profiles.Get(player)
	local race = byId[p.Race]
	if not race then
		return
	end
	player:SetAttribute("Race", race.id)
	player:SetAttribute("RaceStage", p.RaceStage or 1)
	local char = player.Character
	local partsFolder = RS:FindFirstChild("RaceParts") and RS.RaceParts:FindFirstChild(race.id)
	if char and partsFolder then
		for _, old in ipairs(char:GetChildren()) do
			if old:GetAttribute("RacePart") then
				old:Destroy()
			end
		end
		for _, acc in ipairs(partsFolder:GetChildren()) do
			if acc:IsA("Accessory") then
				local c = acc:Clone()
				c:SetAttribute("RacePart", true)
				local hum = char:FindFirstChildOfClass("Humanoid")
				if hum then
					hum:AddAccessory(c)
				end
			end
		end
	end
end

-- First roll (after the opening). Free.
function R.EnsureRace(player)
	local p = Profiles.Get(player)
	if not p.Race then
		p.Race = roll(nil, false)
		p.RaceStage = 1
		p.RaceRerollsSinceRare = 0
	end
	apply(player)
	return p.Race
end

-- Reroll with a Rebirth Ember (bought with Star Dust or Robux elsewhere). Returns ok, newRace
function R.Reroll(player)
	local p = Profiles.Get(player)
	if not Economy.TakeItem(player, "Rebirth Ember", 1) then
		return false, "no ember"
	end
	local since = (p.RaceRerollsSinceRare or 0) + 1
	local new = roll(p.Race, since >= R.RarePity)
	local rarity = byId[new].rarity
	p.RaceRerollsSinceRare = (rarity == "Rare" or rarity == "Legendary") and 0 or since
	p.Race = new                       -- evolutions earned (RaceStage) carry over
	apply(player)
	return true, new
end

function R.CanUseSkill(player)
	return (Profiles.Get(player).Level or 1) >= R.EvolveLevels.V2
end

function R.Init(profiles, economy, remotes)
	Profiles, Economy = profiles, economy
	Players.PlayerAdded:Connect(function(player)
		player.CharacterAdded:Connect(function()
			task.defer(apply, player)
		end)
	end)
	if remotes then
		remotes.RaceOdds.OnServerInvoke = function()
			return R.GetOdds()
		end
		remotes.RaceReroll.OnServerInvoke = function(player)
			return R.Reroll(player)
		end
	end
end

return R
