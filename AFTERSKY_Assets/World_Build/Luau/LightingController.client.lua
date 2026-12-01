-- AFTERSKY LightingController (LocalScript, StarterPlayerScripts)
-- Blends Lighting / Atmosphere / ColorCorrection / Bloom to the preset of the region the player stands in,
-- for day or night. Presets live in WorldConfig. Set player attribute "InFirmament" or "InRift" (true) from
-- game code when the player is teleported into those places.
local Players = game:GetService("Players")
local Lighting = game:GetService("Lighting")
local TweenService = game:GetService("TweenService")
local Config = require(game:GetService("ReplicatedStorage"):WaitForChild("AFTERSKY"):WaitForChild("WorldConfig"))
local player = Players.LocalPlayer

local function ensure(class, name)
	local o = Lighting:FindFirstChild(name)
	if not o then
		o = Instance.new(class)
		o.Name = name
		o.Parent = Lighting
	end
	return o
end
local targets = {
	Lighting = Lighting,
	Atmosphere = ensure("Atmosphere", "Atmosphere"),
	ColorCorrection = ensure("ColorCorrectionEffect", "AfterskyGrade"),
	Bloom = ensure("BloomEffect", "AfterskyBloom"),
}

local function merged(regionKey, isNight)
	local phase = isNight and "Night" or "Day"
	local out = {}
	for group, props in pairs(Config.Base[phase]) do
		out[group] = {}
		for k, v in pairs(props) do
			out[group][k] = v
		end
	end
	local ov = Config.RegionOverrides[regionKey]
	if ov then
		local src = ov[phase]
		if not src and (Config.UndergroundKeys[regionKey] or not isNight) then
			src = ov.Night
		end
		if src then
			for group, props in pairs(src) do
				out[group] = out[group] or {}
				for k, v in pairs(props) do
					out[group][k] = v
				end
			end
		end
	end
	if Config.UndergroundKeys[regionKey] then   -- underground ignores the sky's day/night
		for k, v in pairs(Config.Base.Night.Lighting) do
			if out.Lighting[k] == nil then
				out.Lighting[k] = v
			end
		end
	end
	return out
end

local current = ""
local info = TweenInfo.new(3, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut)
while true do
	local char = player.Character
	local root = char and char:FindFirstChild("HumanoidRootPart")
	if root then
		local key
		if player:GetAttribute("InRift") then
			key = "Rift"
		else
			key = Config.RegionAt(root.Position, player:GetAttribute("InFirmament")).key
		end
		local night = Lighting:GetAttribute("IsNight")
		if night == nil then
			night = Lighting.ClockTime < 6 or Lighting.ClockTime >= 18
		end
		local id = key .. (night and "N" or "D")
		if id ~= current then
			current = id
			player:SetAttribute("Region", key)
			for group, props in pairs(merged(key, night)) do
				local obj = targets[group]
				if obj then
					pcall(function()
						TweenService:Create(obj, info, props):Play()
					end)
				end
			end
		end
	end
	task.wait(0.5)
end
