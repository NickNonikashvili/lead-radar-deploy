-- AFTERSKY v3 MissionDirector (ModuleScript, ServerScriptService.Services.MissionDirector)
-- Runs constellation missions (design doc 03). A mission can only start for a player holding a rumor for it.
--   1. Entering the rumor's vicinity circle reveals clue 2.
--   2. 15 minutes spent inside the circle (in total) reveals clue 3 (or Lantern Oil, see StarSeerService).
--   3. The mission's trigger fires at its anchor (a Part tagged "MissionAnchor" with attribute Id = AnchorId).
--      The anchor's ProximityPrompt/Touched/zone only exists for players holding that rumor (secrets stay server-side).
--   4. The template handler runs the mission (usually in a private "pocket" copy so griefers can't interfere).
--   5. On success: ConstellationService.ReceiveStar (a PHYSICAL star) and the rumor is removed.
--      On failure: the rumor stays; the player can try again after the template's cooldown.
local Players = game:GetService("Players")
local CollectionService = game:GetService("CollectionService")
local Lighting = game:GetService("Lighting")
local RS = game:GetService("ReplicatedStorage")
local Catalog = require(RS:WaitForChild("Shared"):WaitForChild("ConstellationCatalog"))

local D = {}
D.ClueThreeSeconds = 15 * 60
D.RetryCooldown = { T1_TRIAL = 120, T2_GAUNTLET = 120, T3_HUNT = 60, T4_RITUAL = 60, T5_ESCORT = 120, T6_RUN = 30, T7_RIDDLE = 30, T8_RAID = 600 }
D.Templates = {}                       -- [templateId] = handler module (see RegisterTemplate)

local Profiles, Constellations, Remotes = nil, nil, nil
local running = {}                     -- [player] = { Rumor, Mission, Started }
local cooldownUntil = {}               -- [player][rumorUid] = os.clock()

-- Anchors: the builder places one Part per mission at its landmark (tag "MissionAnchor", attribute Id)
local anchors = {}
local function indexAnchor(part)
	local id = part:GetAttribute("Id")
	if id then
		anchors[id] = part
	end
end
function D.GetAnchor(id)
	return anchors[id]
end
D.Anchors = { Get = function(id) return anchors[id] end }

-- Template handlers implement: Start(ctx) -> nil, and call ctx.Succeed() or ctx.Fail(reason)
-- ctx = { Player, Rumor, Mission, Entry, Anchor, Pocket (Model or nil), Succeed(), Fail(reason) }
function D.RegisterTemplate(id, handler)
	D.Templates[id] = handler
end

local function timeOk(cond)
	local h = Lighting.ClockTime
	if cond == nil or cond == "" or cond == "any" then
		return true
	elseif cond == "night" then
		return h >= 19 or h < 5
	elseif cond == "dawn" then
		return h >= 5 and h < 7.5
	elseif cond == "dusk" then
		return h >= 17.5 and h < 19.5
	elseif cond == "day" then
		return h >= 7 and h < 17.5
	elseif cond == "storm" or cond == "thunderstorm" then
		return workspace:GetAttribute("Weather") == "Thunderstorm"
	end
	-- anything else ("sunshower", "starshower", "ash storm"...) is a weather name the WeatherService publishes
	return string.lower(tostring(workspace:GetAttribute("Weather") or "")) == string.lower(cond)
end

local function findRumor(player, uid)
	local p = Profiles.Get(player)
	for i, r in ipairs(p.Rumors or {}) do
		if r.Uid == uid then
			return r, i, p
		end
	end
	return nil
end

local function missionOf(rumor)
	local entry = Catalog[rumor.Constellation]
	for _, m in ipairs(entry.Missions) do
		if m.Variant == rumor.Variant then
			return m, entry
		end
	end
end

local function pushRumors(player)
	local p = Profiles.Get(player)
	if Remotes and Remotes:FindFirstChild("RumorsChanged") then
		local view = {}
		for _, r in ipairs(p.Rumors or {}) do
			local m = missionOf(r)
			local clues = {}
			for i = 1, r.Clues do
				clues[i] = m.Clues[i]
			end
			table.insert(view, { Uid = r.Uid, Constellation = r.Constellation, Grade = r.Grade, Region = r.Region,
				Vicinity = r.Vicinity, Clues = clues, ClueCount = r.Clues, NextClueIn = math.max(0, D.ClueThreeSeconds - r.SecondsInVicinity),
				Rumor = m.Rumor, Started = r.Started })
		end
		Remotes.RumorsChanged:FireClient(player, view)
	end
end

-- Called by the trigger at an anchor (ProximityPrompt.Triggered etc.) for the player who did it
function D.TryStart(player, anchorId)
	if running[player] then
		return false, "already in a mission"
	end
	local p = Profiles.Get(player)
	for _, r in ipairs(p.Rumors or {}) do
		if r.AnchorId == anchorId and not r.Started then
			local m, entry = missionOf(r)
			if (p.Level or 1) < m.MinLevel then
				return false, "level"         -- shown as "The star doesn't answer you yet."
			end
			if not timeOk(m.TimeCondition) then
				return false, "time"
			end
			local cd = cooldownUntil[player] and cooldownUntil[player][r.Uid]
			if cd and os.clock() < cd then
				return false, "cooldown"
			end
			local handler = D.Templates[m.Template]
			if not handler then
				warn("[MissionDirector] no handler for " .. m.Template)
				return false, "unavailable"
			end
			r.Started = true
			local ctx = { Player = player, Rumor = r, Mission = m, Entry = entry, Anchor = anchors[anchorId] }
			running[player] = ctx
			function ctx.Succeed()
				if running[player] ~= ctx then
					return
				end
				running[player] = nil
				local _, idx = findRumor(player, r.Uid)
				if idx then
					table.remove(p.Rumors, idx)
				end
				Constellations.ReceiveStar(player, r.Constellation, "mission")
				pushRumors(player)
			end
			function ctx.Fail(reason)
				if running[player] ~= ctx then
					return
				end
				running[player] = nil
				r.Started = false
				cooldownUntil[player] = cooldownUntil[player] or {}
				cooldownUntil[player][r.Uid] = os.clock() + (D.RetryCooldown[m.Template] or 60)
				pushRumors(player)
			end
			task.spawn(handler.Start, ctx)
			pushRumors(player)
			return true
		end
	end
	return false, "no rumor"                 -- the trigger simply does nothing for players without the rumor
end

-- Vicinity tracking: once a second, reveal clue 2 on entry and clue 3 after 15 minutes inside
local function tick(dt)
	for _, player in ipairs(Players:GetPlayers()) do
		local p = Profiles.Get(player)
		local char = player.Character
		local hrp = char and char:FindFirstChild("HumanoidRootPart")
		if p and hrp and p.Rumors then
			local changed = false
			for _, r in ipairs(p.Rumors) do
				local v = r.Vicinity
				local dx, dz = hrp.Position.X - v.X, hrp.Position.Z - v.Z
				if dx * dx + dz * dz <= v.R * v.R then
					if r.Clues < 2 then
						r.Clues = 2
						changed = true
					end
					r.SecondsInVicinity = r.SecondsInVicinity + dt
					if r.Clues < 3 and r.SecondsInVicinity >= D.ClueThreeSeconds then
						r.Clues = 3
						changed = true
					end
				end
			end
			if changed then
				pushRumors(player)
			end
		end
	end
end

-- Private pocket: clone ServerStorage.MissionPockets[template or anchorId] far below the map for one run
function D.MakePocket(ctx, templateName)
	local folder = game:GetService("ServerStorage"):FindFirstChild("MissionPockets")
	local src = folder and (folder:FindFirstChild(ctx.Mission.AnchorId) or folder:FindFirstChild(templateName))
	if not src then
		return nil
	end
	local pocket = src:Clone()
	local slot = (ctx.Player.UserId % 64)
	pocket:PivotTo(CFrame.new(slot * 600, -4000, 0))
	pocket.Parent = workspace
	return pocket
end

function D.Init(profiles, constellations, remotes)
	Profiles, Constellations, Remotes = profiles, constellations, remotes
	for _, part in ipairs(CollectionService:GetTagged("MissionAnchor")) do
		indexAnchor(part)
	end
	CollectionService:GetInstanceAddedSignal("MissionAnchor"):Connect(indexAnchor)
	task.spawn(function()
		while true do
			tick(1)
			task.wait(1)
		end
	end)
	Players.PlayerRemoving:Connect(function(player)
		local ctx = running[player]
		if ctx then
			ctx.Fail("left")
		end
		cooldownUntil[player] = nil
	end)
	if remotes then
		remotes.GetRumors.OnServerInvoke = function(player)
			pushRumors(player)
			return true
		end
	end
end

-- Example template: T1_TRIAL (a duel in a private pocket). Copy this shape for the other seven templates.
D.RegisterTemplate("T1_TRIAL", {
	Start = function(ctx)
		local pocket = D.MakePocket(ctx, "T1_TRIAL")
		local char = ctx.Player.Character
		if not pocket or not char then
			ctx.Fail("no pocket")
			return
		end
		local back = char:GetPivot()
		char:PivotTo(pocket:GetPivot() * CFrame.new(0, 5, 20))
		local boss = pocket:FindFirstChild("Guardian")            -- a monster rig set up by the builder per mission
		local hum = boss and boss:FindFirstChildOfClass("Humanoid")
		local playerHum = char:FindFirstChildOfClass("Humanoid")
		local done = false
		local function finish(ok)
			if done then
				return
			end
			done = true
			if ctx.Player.Character then
				ctx.Player.Character:PivotTo(back)
			end
			pocket:Destroy()
			if ok then
				ctx.Succeed()
			else
				ctx.Fail("defeated")
			end
		end
		if hum then
			hum.Died:Connect(function() finish(true) end)
		end
		if playerHum then
			playerHum.Died:Connect(function() finish(false) end)
		end
		task.delay((ctx.Mission.Minutes or 15) * 60, function() finish(false) end)
	end,
})

return D
