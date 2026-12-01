-- AFTERSKY SkyDome (LocalScript, StarterPlayerScripts)
-- The sky rules from the design: NO stars, the moon broken into three pieces hanging in the ESE (~30 deg up),
-- and the Wound's white-gold glow on the horizon in the direction of the Wound from wherever you stand.
-- Needs the three moon fragment models in ReplicatedStorage.AssetLibrary (imported from
-- Environment/Sky/Sky_Broken_Moon_Fragment_A/B/C). Everything here is client-only and never collides.
local Lighting = game:GetService("Lighting")
local RunService = game:GetService("RunService")
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Config = require(RS:WaitForChild("AFTERSKY"):WaitForChild("WorldConfig"))
local camera = workspace.CurrentCamera

local sky = Lighting:FindFirstChildOfClass("Sky") or Instance.new("Sky")
sky.Parent = Lighting
sky.StarCount = 0
sky.CelestialBodiesShown = false

local dome = Instance.new("Folder")
dome.Name = "AfterskySkyDome"
dome.Parent = camera

local function inert(model)
	for _, d in ipairs(model:GetDescendants()) do
		if d:IsA("BasePart") then
			d.Anchored = true
			d.CanCollide = false
			d.CanQuery = false
			d.CanTouch = false
			d.CastShadow = false
		end
	end
end

-- Moon fragments --------------------------------------------------------------------------------------
local MOON_DIST, MOON_SCALE, SPREAD = 1800, 9, 260
local b, e = math.rad(Config.MoonBearing), math.rad(Config.MoonElevation)
local moonDir = Vector3.new(math.sin(b) * math.cos(e), math.sin(e), -math.cos(b) * math.cos(e)).Unit
local right = moonDir:Cross(Vector3.yAxis).Unit
local up = right:Cross(moonDir).Unit
local frags = {}
local lib = RS:FindFirstChild("AssetLibrary")
local offsets = { { -0.9, 0.25, 10 }, { 0.15, -0.35, 140 }, { 1.0, 0.45, 260 } }
for i, n in ipairs({ "Sky_Broken_Moon_Fragment_A", "Sky_Broken_Moon_Fragment_B", "Sky_Broken_Moon_Fragment_C" }) do
	local src = lib and lib:FindFirstChild(n, true)
	if src then
		local m = src:Clone()
		inert(m)
		if m:IsA("Model") then
			pcall(function() m:ScaleTo(MOON_SCALE) end)
		end
		-- Roblox has no emissive texture map: make the moon read as lit pale bone at night.
		for _, d in ipairs(m:GetDescendants()) do
			if d:IsA("BasePart") then
				d.Material = Enum.Material.Neon
				d.Color = Color3.fromRGB(214, 210, 198)
				local sa = d:FindFirstChildOfClass("SurfaceAppearance")
				if sa then sa:Destroy() end
			end
		end
		m.Parent = dome
		frags[i] = m
	else
		warn("SkyDome: missing " .. n .. " in ReplicatedStorage.AssetLibrary")
	end
end

-- Wound glow (no image upload needed: CanvasGroup + UIGradients) ---------------------------------------
local anchor = Instance.new("Part")
anchor.Name = "WoundGlowAnchor"
anchor.Size = Vector3.new(1, 1, 1)
anchor.Transparency = 1
inert(anchor)
anchor.Anchored, anchor.CanCollide, anchor.CanQuery, anchor.CanTouch = true, false, false, false
anchor.Parent = dome
local bb = Instance.new("BillboardGui")
bb.Size = UDim2.new(2600, 0, 700, 0)
bb.LightInfluence = 0
bb.MaxDistance = 1e6
bb.Parent = anchor
local cg = Instance.new("CanvasGroup")
cg.Size = UDim2.fromScale(1, 1)
cg.BackgroundTransparency = 1
cg.Parent = bb
local hg = Instance.new("UIGradient")
hg.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.5, 0), NumberSequenceKeypoint.new(1, 1) })
hg.Parent = cg
local fill = Instance.new("Frame")
fill.Size = UDim2.fromScale(1, 1)
fill.BorderSizePixel = 0
fill.BackgroundColor3 = Color3.fromRGB(255, 241, 193)
fill.Parent = cg
local vg = Instance.new("UIGradient")
vg.Rotation = 90
vg.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.75, 0.35), NumberSequenceKeypoint.new(1, 1) })
vg.Parent = fill

local player = Players.LocalPlayer
RunService.RenderStepped:Connect(function()
	local cam = camera.CFrame.Position
	local night = Lighting:GetAttribute("IsNight")
	if night == nil then
		night = Lighting.ClockTime < 6 or Lighting.ClockTime >= 18
	end
	local region = player:GetAttribute("Region")
	local hidden = Config.UndergroundKeys[region or ""] == true
	for i, m in pairs(frags) do
		local o = offsets[i]
		local p = cam + moonDir * MOON_DIST + right * (o[1] * SPREAD) + up * (o[2] * SPREAD)
		m:PivotTo(CFrame.new(p) * CFrame.Angles(math.rad(o[3] * 0.3), math.rad(o[3]), math.rad(o[3] * 0.5)))
		for _, d in ipairs(m:GetDescendants()) do
			if d:IsA("BasePart") then
				d.LocalTransparencyModifier = hidden and 1 or (night and 0 or 0.65)
			end
		end
	end
	-- glow sits on the horizon toward the Wound; stronger when nearer, off inside it / underground
	local w = Config.WoundCentre
	local flat = Vector3.new(w.X - cam.X, 0, w.Z - cam.Z)
	local d = flat.Magnitude
	if d < 1 or hidden or region == "Wound" or region == "Skyfall" then
		bb.Enabled = false
	else
		bb.Enabled = true
		anchor.Position = cam + flat.Unit * 3000 + Vector3.new(0, 120, 0)
		local k = math.clamp(1 - (d - 1500) / 12000, 0.25, 1)
		fill.BackgroundTransparency = 1 - (night and 0.85 or 0.35) * k
	end
end)
