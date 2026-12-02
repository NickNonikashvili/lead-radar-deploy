-- AFTERSKY v3 RegionLighting (LocalScript, StarterPlayerScripts)
-- The ash look only lives around Kindle and the Graveyard; every other region is vivid (design doc 02).
-- Detects which region the camera is in (2D zones in Roblox coordinates: X = map x, Z = -map y) and tweens
-- Lighting, Atmosphere, ColorCorrection, Bloom and SunRays to that region's preset from Shared.RegionPalettes.
-- Replaces World_Build/Luau/LightingController.client.lua (keep DayNightCycle; this script tints on top of it).
local Lighting = game:GetService("Lighting")
local TweenService = game:GetService("TweenService")
local RunService = game:GetService("RunService")
local RS = game:GetService("ReplicatedStorage")
local Palettes = require(RS:WaitForChild("Shared"):WaitForChild("RegionPalettes")).regions

-- Region zones: ellipses in map coordinates (x east, y north), from the world layout. Order = priority.
local ZONES = {
	{ Key = "The Underway", Below = -30 },                                  -- anything under Y = -30 is the metro
	{ Key = "AshZone", X = 0, Y = -1300, RX = 1500, RY = 2400 },            -- Kindle + the Graveyard of Trucks
	{ Key = "The Skyfall Isles", X = 0, Y = 7500, RX = 1300, RY = 1300, Above = 900 },
	{ Key = "The Wound", X = 0, Y = 7500, RX = 2900, RY = 2900 },
	{ Key = "Old Babel", X = -3550, Y = 1250, RX = 1900, RY = 1500 },
	{ Key = "The Drowned Coast", X = -6500, Y = -1100, RX = 1700, RY = 2100 },
	{ Key = "The Rootwild", X = 4300, Y = 700, RX = 2300, RY = 2400 },
	{ Key = "The Glasslands", X = 5000, Y = 6200, RX = 2800, RY = 2300 },
	{ Key = "The Frostbound Reach", X = -5100, Y = 7000, RX = 2900, RY = 2800 },
}
local FALLBACK = "The Rootwild"        -- open wilds between regions use a soft green preset
local BLEND = 4                        -- seconds to cross-fade between presets

local function c3(t)
	return Color3.fromRGB(t[1], t[2], t[3])
end
local function ensure(class, name)
	local o = Lighting:FindFirstChild(name) or Lighting:FindFirstChildOfClass(class)
	if not o then
		o = Instance.new(class)
		o.Name = name
		o.Parent = Lighting
	end
	return o
end
local atmo = ensure("Atmosphere", "Atmosphere")
local cc = ensure("ColorCorrectionEffect", "RegionColor")
local bloom = ensure("BloomEffect", "Bloom")
local rays = ensure("SunRaysEffect", "SunRays")

local function regionAt(pos)
	local mx, my = pos.X, -pos.Z
	for _, z in ipairs(ZONES) do
		if z.Below then
			if pos.Y < z.Below then
				return z.Key
			end
		else
			local dx, dy = (mx - z.X) / z.RX, (my - z.Y) / z.RY
			if dx * dx + dy * dy <= 1 and (not z.Above or pos.Y >= z.Above) then
				return z.Key
			end
		end
	end
	return FALLBACK
end

local tweens = {}
local function tween(obj, props)
	local tw = TweenService:Create(obj, TweenInfo.new(BLEND, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut), props)
	table.insert(tweens, tw)
	tw:Play()
end

local current = nil
local function apply(key)
	local p = Palettes[key]
	if not p or key == current then
		return
	end
	current = key
	for _, tw in ipairs(tweens) do
		tw:Cancel()
	end
	tweens = {}
	tween(Lighting, { Ambient = c3(p.ambient), OutdoorAmbient = c3(p.outdoor_ambient), Brightness = p.brightness, ColorShift_Top = c3(p.color_shift_top) })
	tween(atmo, { Density = p.atmosphere.density, Offset = p.atmosphere.offset, Color = c3(p.atmosphere.color),
		Decay = c3(p.atmosphere.decay), Glare = p.atmosphere.glare, Haze = p.atmosphere.haze })
	tween(cc, { Saturation = p.color_correction.saturation, Contrast = p.color_correction.contrast,
		Brightness = p.color_correction.brightness, TintColor = c3(p.color_correction.tint) })
	tween(bloom, { Intensity = p.bloom.intensity, Size = p.bloom.size, Threshold = p.bloom.threshold })
	tween(rays, { Intensity = p.sun_rays })
	workspace:SetAttribute("ClientRegion", key)   -- music, ambience and particle systems can follow this
end

local acc = 0
RunService.RenderStepped:Connect(function(dt)
	acc = acc + dt
	if acc < 0.5 then
		return
	end
	acc = 0
	local cam = workspace.CurrentCamera
	if cam then
		apply(regionAt(cam.CFrame.Position))
	end
end)
