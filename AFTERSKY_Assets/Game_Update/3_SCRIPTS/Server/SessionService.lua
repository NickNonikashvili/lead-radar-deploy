-- AFTERSKY SessionService (ModuleScript, ServerScriptService.Services.SessionService)
-- Protects a player who is still on the loading or title screen, and runs death, respawn and "I'm stuck".
-- While player attribute InMenu is true: anchored, cannot be hurt, and monsters must ignore them (check the attribute in
-- the target search). The client can ask to wake or to respawn; the server decides.
local Players = game:GetService("Players")
local S = {}
S.RespawnWait = 3            -- seconds before Rise works
S.RespawnAuto = 20           -- rises by itself after this
S.Protection = 10            -- seconds of spawn protection; ends early when the player attacks
S.UnstuckTime = 5
S.UnstuckCooldown = 60

-- INJECT these from the game's own services
S.GetProfile = function(player)
	return nil
end
S.GetSpawn = function(player)                 -- CFrame of the last lit campfire
	return nil
end
S.OnDeath = function(player)                  -- drops the dust; returns the facts for the death screen
	return {}
end

local Remotes
local state = {}                              -- [player] = { DiedAt, Token, LastStuck }

local function root(player)
	local c = player.Character
	return c and c:FindFirstChild("HumanoidRootPart"), c
end

local function shield(character, on)
	local f = character:FindFirstChild("AfterskyShield")
	if on and not f then
		f = Instance.new("ForceField")
		f.Name = "AfterskyShield"
		f.Visible = false
		f.Parent = character
	elseif not on and f then
		f:Destroy()
	end
end

function S.EndProtection(player)              -- call this when the player attacks
	if player.Character and not player:GetAttribute("InMenu") then
		shield(player.Character, false)
		player:SetAttribute("Protected", false)
	end
end

local function protect(player)
	local character = player.Character
	if not character then
		return
	end
	shield(character, true)
	player:SetAttribute("Protected", true)
	local mark = {}                          -- only the newest timer may end it
	if state[player] then
		state[player].Shield = mark
	end
	task.delay(S.Protection, function()
		if player.Character == character and state[player] and state[player].Shield == mark then
			S.EndProtection(player)
		end
	end)
end

local function setMenu(player, on)
	player:SetAttribute("InMenu", on)
	local r, character = root(player)
	if r then
		r.Anchored = on
		if on then
			shield(character, true)
		else
			protect(player)
		end
	end
end

local function toSpawn(player)
	local cf = S.GetSpawn(player)
	if cf and player.Character then
		player.Character:PivotTo(cf)
	end
end

function S.Respawn(player)
	local st = state[player]
	if not st or not st.DiedAt or os.clock() - st.DiedAt < S.RespawnWait - 0.1 then
		return false
	end
	st.DiedAt = nil
	player:LoadCharacter()
	Remotes.Revived:FireClient(player)
	return true
end

local function onCharacter(player, character)
	local humanoid = character:WaitForChild("Humanoid")
	character:WaitForChild("HumanoidRootPart")
	toSpawn(player)
	if player:GetAttribute("InMenu") then
		setMenu(player, true)
	else
		protect(player)
	end
	humanoid.Died:Connect(function()
		local st = state[player]
		if not st or st.DiedAt then
			return
		end
		st.DiedAt = os.clock()
		local mark = st.DiedAt
		local ok, report = pcall(S.OnDeath, player)
		if not ok then
			warn("[SessionService] OnDeath: " .. tostring(report))
		end
		report = ok and type(report) == "table" and report or {}
		report.Wait = S.RespawnWait
		Remotes.Died:FireClient(player, report)
		task.delay(S.RespawnAuto, function()
			if state[player] and state[player].DiedAt == mark then
				S.Respawn(player)
			end
		end)
	end)
end

local function onPlayer(player)
	state[player] = {}
	player:SetAttribute("InMenu", true)
	player.CharacterAdded:Connect(function(c)
		onCharacter(player, c)
	end)
	if player.Character then
		onCharacter(player, player.Character)
	else
		player:LoadCharacter()
	end
	-- the loading screen waits for this attribute to know whether to play the opening
	local start = os.clock()
	local p = S.GetProfile(player)
	while not p and state[player] and os.clock() - start < 30 do
		task.wait(0.25)
		p = S.GetProfile(player)
	end
	if p then
		player:SetAttribute("FirstJoin", p.EntranceSeen ~= true)
	end
end

function S.TitleData(player)
	local p = S.GetProfile(player) or {}
	return { Level = p.Level, Race = p.RaceName, Star = p.StarName, StarGrade = p.StarGrade, Campfire = p.CampfireName, PlayTime = p.PlayTime }
end

function S.Init(remotes)
	Remotes = remotes
	Players.CharacterAutoLoads = false          -- the death screen decides when, never Roblox's own timer
	remotes.PlayerWoke.OnServerEvent:Connect(function(player)
		if player:GetAttribute("InMenu") then
			setMenu(player, false)
			local p = S.GetProfile(player)
			if p then
				p.EntranceSeen = true
			end
			player:SetAttribute("FirstJoin", false)
		end
	end)
	remotes.Respawn.OnServerEvent:Connect(S.Respawn)
	remotes.TitleData.OnServerInvoke = S.TitleData
	remotes.ReturnToTitle.OnServerInvoke = function(player)
		if player:GetAttribute("InCombat") or (state[player] and state[player].DiedAt) then
			return false                             -- leaving a fight is never a way out
		end
		toSpawn(player)
		setMenu(player, true)
		return true
	end
	remotes.Unstuck.OnServerEvent:Connect(function(player)
		local st = state[player]
		local r, character = root(player)
		if not st or not r or st.DiedAt or player:GetAttribute("InCombat") or os.clock() - (st.LastStuck or -1000) < S.UnstuckCooldown then
			remotes.Notice:FireClient(player, { Text = "You can't do that right now.", Kind = "Warn" })
			return
		end
		st.LastStuck = os.clock()
		remotes.Notice:FireClient(player, { Text = "Going back to your campfire...", Time = S.UnstuckTime })
		local health = character.Humanoid.Health
		task.wait(S.UnstuckTime)
		if player.Character == character and character.Humanoid.Health >= health and character.Humanoid.Health > 0 and not player:GetAttribute("InCombat") then
			toSpawn(player)
			protect(player)
		end
	end)
	Players.PlayerAdded:Connect(onPlayer)
	Players.PlayerRemoving:Connect(function(player)
		state[player] = nil
	end)
	for _, p in ipairs(Players:GetPlayers()) do
		if not state[p] then
			task.spawn(onPlayer, p)
		end
	end
end

return S
