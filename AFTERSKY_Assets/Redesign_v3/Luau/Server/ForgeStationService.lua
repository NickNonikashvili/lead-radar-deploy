-- AFTERSKY v3 ForgeStationService (ModuleScript, ServerScriptService.Services.ForgeStationService)
-- Forging is a PLACE, not a menu (design doc 09). Anvils are Parts tagged "ForgeAnvil" (Ozzie's Forge in Kindle,
-- plus regional forges). The player walks up, presses E, and the camera moves to the anvil:
--   1. CHOOSE   put 2-3 items (+ an optional catalyst) on the anvil; the server says what it makes and the chance
--   2. HEAT     hold Space to pump the bellows and keep the temperature inside the green zone (simulated HERE)
--   3. HAMMER   strike when the gold ring meets the metal: 7 beats on a server-made schedule
--   4. QUENCH   one timed dip in the water barrel
--   5. RESULT   quality 0-5 stars: success chance and Masterwork bonus come from it
-- The client only sends button timestamps (workspace:GetServerTimeNow()); the server scores them, so the minigame
-- can't be cheated by editing the client.
local Players = game:GetService("Players")
local CollectionService = game:GetService("CollectionService")

local F = {}
F.UseRange = 12                     -- studs from the anvil
F.Heat = { RisePerSec = 34, FallPerSec = 22, ZoneLow = 62, ZoneHigh = 78, NeedSeconds = 6, Max = 100, CrackAt = 96, TimeLimit = 20 }
F.Hammer = { Beats = 7, Interval = 0.9, PerfectWindow = 0.08, GoodWindow = 0.18, LatencyAllowance = 0.12 }
F.Quench = { Window = 0.25, After = 1.6 }

local Recipes, Inventory, Economy = nil, nil, nil   -- injected (Recipes.Find(items) -> recipe; Inventory.Take/Give; Economy.Spend)
local sessions = {}                -- [player] = { Anvil, Step, Recipe, Items, Heat = {...}, Beats = {...}, Stars }

local function near(player, anvil)
	local hrp = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	return hrp and (hrp.Position - anvil.Position).Magnitude <= F.UseRange
end

function F.Open(player, anvil)
	if not CollectionService:HasTag(anvil, "ForgeAnvil") or not near(player, anvil) then
		return false
	end
	if anvil:GetAttribute("BusyUserId") and anvil:GetAttribute("BusyUserId") ~= player.UserId then
		return false, "busy"
	end
	anvil:SetAttribute("BusyUserId", player.UserId)
	sessions[player] = { Anvil = anvil, Step = "choose" }
	return true
end

function F.Close(player)
	local s = sessions[player]
	if s then
		s.Anvil:SetAttribute("BusyUserId", nil)
		sessions[player] = nil
	end
end

-- CHOOSE: items = list of inventory item uids (2-3) + optional catalyst uid
function F.Choose(player, items)
	local s = sessions[player]
	if not s or s.Step ~= "choose" or not near(player, s.Anvil) then
		return false
	end
	local recipe = Recipes.Find(player, items, s.Anvil:GetAttribute("ForgeKind") or "Kindle")
	if not recipe then
		return false, "nothing comes of these"
	end
	if not Economy.CanAfford(player, recipe.Cost) then
		return false, "cost"
	end
	s.Recipe, s.Items, s.Step = recipe, items, "heat"
	s.Heat = { Temp = 30, Last = workspace:GetServerTimeNow(), Pumping = false, InZone = 0, Start = workspace:GetServerTimeNow(), Cracked = false }
	return true, { Result = recipe.ResultName, Chance = recipe.BaseChance, Cost = recipe.Cost }
end

-- HEAT: the client reports bellows down/up; the server integrates the temperature between events
local function integrate(h, now)
	local t = h.Last
	while t < now do
		local step = math.min(0.05, now - t)
		if h.Pumping then
			h.Temp = math.min(F.Heat.Max, h.Temp + F.Heat.RisePerSec * step)
		else
			h.Temp = math.max(0, h.Temp - F.Heat.FallPerSec * step)
		end
		if h.Temp >= F.Heat.ZoneLow and h.Temp <= F.Heat.ZoneHigh then
			h.InZone = h.InZone + step
		end
		if h.Temp >= F.Heat.CrackAt then
			h.Cracked = true
		end
		t = t + step
	end
	h.Last = now
end

function F.Bellows(player, down)
	local s = sessions[player]
	if not s or s.Step ~= "heat" then
		return
	end
	local now = workspace:GetServerTimeNow()
	integrate(s.Heat, now)
	s.Heat.Pumping = down and true or false
	if s.Heat.InZone >= F.Heat.NeedSeconds or now - s.Heat.Start > F.Heat.TimeLimit then
		s.HeatScore = math.clamp(s.Heat.InZone / F.Heat.NeedSeconds, 0, 1) * (s.Heat.Cracked and 0.6 or 1)
		s.Step = "hammer"
		local first = now + 1.5
		s.Beats = {}
		for i = 1, F.Hammer.Beats do
			s.Beats[i] = { At = first + (i - 1) * F.Hammer.Interval, Hit = nil }
		end
		return { Step = "hammer", HeatScore = s.HeatScore, Beats = s.Beats }
	end
	return { Step = "heat", Temp = s.Heat.Temp, InZone = s.Heat.InZone }
end

-- HAMMER: clientTime = workspace:GetServerTimeNow() on the client when the player struck
function F.Strike(player, clientTime)
	local s = sessions[player]
	if not s or s.Step ~= "hammer" then
		return
	end
	local now = workspace:GetServerTimeNow()
	if math.abs(now - clientTime) > 1 then
		clientTime = now                     -- reject impossible timestamps
	end
	for _, b in ipairs(s.Beats) do
		if not b.Hit then
			local err = math.abs(clientTime - b.At) - F.Hammer.LatencyAllowance * 0.5
			if err <= F.Hammer.PerfectWindow then
				b.Hit = "perfect"
			elseif err <= F.Hammer.GoodWindow then
				b.Hit = "good"
			else
				b.Hit = "miss"
			end
			local last = s.Beats[#s.Beats]
			if last.Hit then
				s.Step = "quench"
				s.QuenchAt = now + F.Quench.After
				return { Step = "quench", QuenchAt = s.QuenchAt, Grade = b.Hit }
			end
			return { Step = "hammer", Grade = b.Hit }
		end
	end
end

-- QUENCH + RESULT
function F.Quench(player, clientTime)
	local s = sessions[player]
	if not s or s.Step ~= "quench" then
		return
	end
	local perfects, goods, misses = 0, 0, 0
	for _, b in ipairs(s.Beats) do
		if b.Hit == "perfect" then
			perfects = perfects + 1
		elseif b.Hit == "good" then
			goods = goods + 1
		else
			misses = misses + 1
		end
	end
	local quenchOk = math.abs(clientTime - s.QuenchAt) <= F.Quench.Window
	-- stars: heat up to 1.5, hammer up to 3, quench 0.5
	local stars = s.HeatScore * 1.5 + (perfects * 3 + goods * 1.5) / (F.Hammer.Beats * 3) * 3 + (quenchOk and 0.5 or 0)
	stars = math.clamp(math.floor(stars + 0.5), 0, 5)
	local chance = math.clamp(s.Recipe.BaseChance + (stars - 2.5) * 0.08 - misses * 0.04, 0.05, 0.98)
	local success = Random.new():NextNumber() < chance
	if not Economy.Spend(player, s.Recipe.Cost) then
		F.Close(player)
		return { Step = "result", Success = false, Reason = "cost" }
	end
	Inventory.Take(player, s.Items)
	local result = { Step = "result", Stars = stars, Chance = chance, Success = success }
	if success then
		result.Item = Inventory.Give(player, s.Recipe.Result, { Masterwork = stars >= 5, Quality = stars })
	else
		-- a failed forge never destroys Mythic or better inputs: they come back (only common materials are lost)
		Inventory.ReturnProtected(player, s.Items)
	end
	s.Step = "choose"
	return result
end

function F.Init(recipes, inventory, economy, remotes)
	Recipes, Inventory, Economy = recipes, inventory, economy
	local function hook(anvil)
		local prompt = anvil:FindFirstChildOfClass("ProximityPrompt") or Instance.new("ProximityPrompt")
		prompt.ActionText = "Use Anvil"
		prompt.ObjectText = anvil:GetAttribute("DisplayName") or "Forge"
		prompt.KeyboardKeyCode = Enum.KeyCode.E
		prompt.MaxActivationDistance = F.UseRange
		prompt.Parent = anvil
		prompt.Triggered:Connect(function(player)
			if F.Open(player, anvil) and remotes then
				remotes.ForgeOpened:FireClient(player, anvil)
			end
		end)
	end
	for _, a in ipairs(CollectionService:GetTagged("ForgeAnvil")) do
		hook(a)
	end
	CollectionService:GetInstanceAddedSignal("ForgeAnvil"):Connect(hook)
	Players.PlayerRemoving:Connect(F.Close)
	if remotes then
		remotes.Forge.OnServerInvoke = function(player, action, a, b)
			if action == "choose" then
				return F.Choose(player, a)
			elseif action == "bellows" then
				return F.Bellows(player, a)
			elseif action == "strike" then
				return F.Strike(player, a)
			elseif action == "quench" then
				return F.Quench(player, a)
			elseif action == "close" then
				return F.Close(player)
			end
		end
	end
end

return F
