-- AFTERSKY SettingsClient (ModuleScript, StarterPlayerScripts.AfterskyUI.SettingsClient)
-- Holds the player's settings, applies them at once, and saves them on the server two seconds after the last change.
-- Other scripts read player:GetAttribute("S_CameraShake") and so on, or watch the attribute.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local UIS = game:GetService("UserInputService")
local Lighting = game:GetService("Lighting")
local SoundService = game:GetService("SoundService")
local Shared = RS:WaitForChild("Shared")
local Schema = require(Shared:WaitForChild("SettingsSchema"))
local Bindings = require(Shared:WaitForChild("Bindings"))
local player = Players.LocalPlayer

local M = {}
M.Values = Schema.Defaults()
local changed = Instance.new("BindableEvent")
M.Changed = changed.Event
local saveRemote, dirty, token = nil, {}, 0

-- ------------------------------------------------------------------------------------------- applying
local GROUPS = { MusicVolume = "Music", EffectsVolume = "Effects", AmbienceVolume = "Ambience", VoiceVolume = "Voice", InterfaceVolume = "Interface" }
local focused = true

-- Sound groups: Master holds the other five. Every Sound in the game must use one of the five.
local function group(name)
	local master = SoundService:FindFirstChild("Master")
	if not master then
		master = Instance.new("SoundGroup")
		master.Name = "Master"
		master.Parent = SoundService
	end
	if name == "Master" then
		return master
	end
	local g = master:FindFirstChild(name)
	if not g then
		g = Instance.new("SoundGroup")
		g.Name = name
		g.Parent = master
	end
	return g
end

local function master()
	group("Master").Volume = (focused or not M.Values.MuteUnfocused) and M.Values.MasterVolume / 100 or 0
end

local function autoPreset()
	local touch = UIS.TouchEnabled and not UIS.KeyboardEnabled
	local ok, level = pcall(function()
		return UserSettings():GetService("UserGameSettings").SavedQualityLevel.Value
	end)
	if ok and level > 0 and level <= 3 then
		return "Low"
	end
	return touch and "Medium" or "High"
end

M.Apply = {
	MasterVolume = master,
	MuteUnfocused = master,
	CameraSensitivity = function(v)
		UIS.MouseDeltaSensitivity = v / 100
	end,
	FieldOfView = function(v)
		-- combat effects push the view for a moment; they must return to this number, not to 70
		player:SetAttribute("BaseFieldOfView", v)
		workspace.CurrentCamera.FieldOfView = v
	end,
	CameraDistance = function(v)
		-- both limits at once moves the camera there; then the player can zoom freely again
		player.CameraMinZoomDistance = 0.5
		player.CameraMaxZoomDistance = v
		player.CameraMinZoomDistance = v
		task.delay(0.1, function()
			player.CameraMinZoomDistance = 0.5
			player.CameraMaxZoomDistance = 40
		end)
	end,
	Shadows = function(v)
		Lighting.GlobalShadows = v
	end,
	PostEffects = function(v)
		for _, e in ipairs(Lighting:GetChildren()) do
			if e:IsA("BloomEffect") or e:IsA("SunRaysEffect") or e:IsA("DepthOfFieldEffect") then
				e.Enabled = v and e:GetAttribute("WantedOff") ~= true
			end
		end
	end,
	GraphicsPreset = function(v)
		if v == "Custom" then
			return
		end
		for id, value in pairs(Schema.Presets[v == "Auto" and autoPreset() or v]) do
			M.Set(id, value, true)
		end
	end,
}
for id, name in pairs(GROUPS) do
	M.Apply[id] = function(v)
		group(name).Volume = v / 100
	end
end

-- ------------------------------------------------------------------------------------------- values
local function save()
	token = token + 1
	local mine = token
	task.delay(2, function()
		if mine == token and saveRemote then
			local send = dirty
			dirty = {}
			saveRemote:FireServer(send)
		end
	end)
end

function M.Get(id)
	return M.Values[id]
end

-- fromPreset: a quality level is setting it, so the level itself stays selected
function M.Set(id, value, fromPreset)
	value = Schema.Clean(id, value)
	if value == nil then
		return
	end
	local same = M.Values[id] == value
	M.Values[id] = value
	player:SetAttribute("S_" .. id, value)
	if M.Apply[id] then
		local ok, err = pcall(M.Apply[id], value)
		if not ok then
			warn("[Settings] " .. id .. ": " .. tostring(err))
		end
	end
	if same then
		return
	end
	if Schema.ById[id].Preset and not fromPreset and M.Values.GraphicsPreset ~= "Custom" then
		M.Set("GraphicsPreset", "Custom")
	end
	dirty[id] = value
	changed:Fire(id, value)
	save()
end

function M.ResetTab(tab)
	for _, item in ipairs(Schema.Items) do
		if item.Tab == tab then
			M.Set(item.Id, item.Default)
		end
	end
	if tab == "Controls" then
		Bindings.Reset()
		M.SaveBindings()
	end
end

function M.SaveBindings()
	dirty.Bindings = Bindings.Export()
	save()
end

-- Call once at start. Waits briefly for the saved values, then applies everything.
function M.Start()
	local remotes = RS:WaitForChild("Remotes")
	saveRemote = remotes:WaitForChild("SettingsSave", 10)
	local get = remotes:WaitForChild("SettingsLoad", 10)
	local ok, saved = pcall(function()
		return get:InvokeServer()
	end)
	saved = ok and type(saved) == "table" and saved or {}
	Bindings.Import(saved.Bindings)
	-- the preset goes first so that a "Custom" player's own choices win
	local ids = { "GraphicsPreset" }
	for _, item in ipairs(Schema.Items) do
		if item.Id ~= "GraphicsPreset" then
			table.insert(ids, item.Id)
		end
	end
	for _, id in ipairs(ids) do
		local v = saved[id]
		if v == nil then
			v = M.Values[id]
		end
		local preset = M.Values.GraphicsPreset
		if not (Schema.ById[id].Preset and preset ~= "Custom") then
			M.Set(id, v, true)
		end
	end
	dirty = {}
	token = token + 1
	UIS.WindowFocused:Connect(function()
		focused = true
		master()
	end)
	UIS.WindowFocusReleased:Connect(function()
		focused = false
		master()
	end)
	Lighting.ChildAdded:Connect(function()
		M.Apply.PostEffects(M.Values.PostEffects)
	end)
end

return M
