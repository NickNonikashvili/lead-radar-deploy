-- AFTERSKY SettingsService (ModuleScript, ServerScriptService.Services.SettingsService)
-- Keeps each player's settings and key bindings in their profile (profile.Settings). Everything is checked against
-- SettingsSchema, so a changed client can never store anything else.
local RS = game:GetService("ReplicatedStorage")
local Schema = require(RS:WaitForChild("Shared"):WaitForChild("SettingsSchema"))
local S = {}
local Profiles
local lastSave = {}

local function cleanBindings(b)
	local out = { Key = {}, Pad = {} }
	if type(b) ~= "table" then
		return out
	end
	local n = 0
	for _, device in ipairs({ "Key", "Pad" }) do
		if type(b[device]) == "table" then
			for action, key in pairs(b[device]) do
				n = n + 1
				if n > 60 then
					return out
				end
				if type(action) == "string" and type(key) == "string" and #action <= 20 and #key <= 20 and not action:find("%W") and not key:find("%W") then
					out[device][action] = key
				end
			end
		end
	end
	return out
end

function S.Load(player)
	local p = Profiles.Get(player)
	return p and p.Settings or {}
end

-- the client asks right after joining, often before the save is ready
local function loadWhenReady(player)
	local start = os.clock()
	while not Profiles.Get(player) and player.Parent and os.clock() - start < 30 do
		task.wait(0.25)
	end
	return S.Load(player)
end

function S.Save(player, changes)
	if type(changes) ~= "table" then
		return false
	end
	if os.clock() - (lastSave[player] or -10) < 1 then
		return false                                       -- the client sends at most one save every two seconds
	end
	local p = Profiles.Get(player)
	if not p then
		return false
	end
	lastSave[player] = os.clock()
	p.Settings = p.Settings or {}
	local n = 0
	for id, value in pairs(changes) do
		n = n + 1
		if n > 100 then
			break
		end
		if id == "Bindings" then
			p.Settings.Bindings = cleanBindings(value)
		elseif type(id) == "string" then
			local v = Schema.Clean(id, value)
			if v ~= nil then
				p.Settings[id] = v
			end
		end
	end
	return true
end

-- the privacy settings are enforced here, not in the menu
function S.Allows(target, asker, id)
	local rule = S.Load(target)[id] or Schema.ById[id].Default
	if rule == "Everyone" then
		return true
	elseif rule == "Friends" then
		local ok, friends = pcall(function()
			return target:IsFriendsWith(asker.UserId)
		end)
		return ok and friends
	end
	return false
end

function S.Init(profiles, remotes)
	Profiles = profiles
	remotes.SettingsLoad.OnServerInvoke = loadWhenReady
	remotes.SettingsSave.OnServerEvent:Connect(S.Save)
	game:GetService("Players").PlayerRemoving:Connect(function(player)
		lastSave[player] = nil
	end)
end

return S
