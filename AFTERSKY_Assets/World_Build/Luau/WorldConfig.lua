-- AFTERSKY WorldConfig (ModuleScript) -> ReplicatedStorage.AFTERSKY.WorldConfig
-- Single source of truth for the in-game world layout, sky directions and lighting presets.
-- Coordinates: Roblox X = map x (east), Roblox Z = -map y (NORTH IS -Z), Roblox Y = elevation (studs).
-- Origin = the Lantern of Kindle. Values match Location_Designs/00_World_Map/MAP_LAYOUT.md.

local C = {}

local function W(x, y, z)
	return Vector3.new(x, z or 0, -y)
end
C.MapToWorld = W
function C.WorldToMap(v)
	return v.X, -v.Z, v.Y
end

C.SeaLevel = 0
C.MoonBearing = 112.5   -- degrees clockwise from north (ESE)
C.MoonElevation = 30
C.WoundCentre = W(0, 7500, -350)
C.WoundRimRadius = 1150
C.LanternPosition = W(0, 0, 120)

-- extent = {x0, x1, y0, y1} in MAP coords (x east, y north). Checked in this order (first match wins).
C.Regions = {
	{ key = "Firmament", name = "The Firmament Observatory", levels = "???", pvp = "Reserved place", extent = nil },
	{ key = "Descent", name = "The Endless Descent", levels = "1,500+", pvp = "Deadzone", extent = { -140, 140, 7360, 7640 }, maxY = -400 },
	{ key = "Skyfall", name = "The Skyfall Isles", levels = "900-2,000", pvp = "Deadzone", extent = { -1000, 1000, 6550, 8450 }, minY = 900 },
	{ key = "Underway", name = "The Underway", levels = "100-300", pvp = "On", extent = { -8000, 7000, -3300, 7000 }, maxY = -25, underground = true },
	{ key = "Kindle", name = "Kindle", levels = "Haven", pvp = "Off", extent = { -450, 450, -330, 330 } },
	{ key = "Wound", name = "The Wound", levels = "500-1,200", pvp = "Deadzone", extent = { -1150, 1150, 6350, 8650 }, radius = 1150 },
	{ key = "Graveyard", name = "The Graveyard of Trucks", levels = "1-15", pvp = "Off", extent = { -850, 850, -3250, -480 } },
	{ key = "OldBabel", name = "Old Babel", levels = "15-80", pvp = "On", extent = { -4950, -2200, 150, 2350 } },
	{ key = "Rootwild", name = "The Rootwild", levels = "40-150", pvp = "On", extent = { 2200, 6400, -1600, 3000 } },
	{ key = "Coast", name = "The Drowned Coast", levels = "60-200", pvp = "On", extent = { -7950, -5000, -2950, 700 } },
	{ key = "Glasslands", name = "The Glasslands", levels = "150-400", pvp = "On", extent = { 2300, 7700, 4000, 8400 } },
	{ key = "Frostbound", name = "The Frostbound Reach", levels = "250-600", pvp = "On", extent = { -7900, -2300, 4300, 9700 } },
	{ key = "AshSea", name = "The Ash Sea", levels = "-", pvp = "-", extent = { -13600, -7600, -6400, 12000 } },
}

C.Landmarks = {
	Lantern = W(0, 0, 120), Colosseum = W(260, 120), WakingCab = W(40, -2350), WorldTree = W(4200, 1200),
	Lighthouse = W(-7720, -2420), BroadcastTower = W(-5560, -1520), Observatory = W(-4740, 8600, 1650),
	SkyShip = W(-3950, 7050), PassOfHelmets = W(-3050, 5150, 520), DescentShaft = W(0, 7500, -350),
}

-- Underway stations: map position + depth below local ground
C.Stations = {
	{ name = "Kindle Central", pos = W(0, -180), depth = 90 }, { name = "Old Babel", pos = W(-2350, 760), depth = 60 },
	{ name = "Drowned Coast", pos = W(-6150, -650), depth = 40 }, { name = "Rootwild", pos = W(3350, 650), depth = 80 },
	{ name = "Glasslands", pos = W(3950, 5150), depth = 120 }, { name = "Frostbound Pass", pos = W(-2900, 4900), depth = 150 },
	{ name = "Wound Rim", pos = W(380, 6280), depth = 110 }, { name = "Dead Station", pos = W(-700, 3550), depth = 420 },
}

function C.RegionAt(pos, inFirmament)
	if inFirmament then
		return C.Regions[1]
	end
	local x, y, z = pos.X, -pos.Z, pos.Y
	for i = 2, #C.Regions do
		local r = C.Regions[i]
		local e = r.extent
		if e and x >= e[1] and x <= e[2] and y >= e[3] and y <= e[4] then
			local ok = true
			if r.minY and z < r.minY then ok = false end
			if r.maxY and z > r.maxY then ok = false end
			if r.radius then
				local dx, dy = x - 0, y - 7500
				if dx * dx + dy * dy > r.radius * r.radius then ok = false end
			end
			if ok then
				return r
			end
		end
	end
	return { key = "Wilds", name = "The Wilds", levels = "-", pvp = "On" }
end

local rgb = Color3.fromRGB

-- Base presets. Region overrides below are merged on top (only the listed fields change).
C.Base = {
	Night = {
		Lighting = { Brightness = 1.4, Ambient = rgb(20, 21, 26), OutdoorAmbient = rgb(58, 62, 72),
			ExposureCompensation = 0.35, EnvironmentDiffuseScale = 0.6, EnvironmentSpecularScale = 0.85,
			ColorShift_Top = rgb(150, 165, 190), ColorShift_Bottom = rgb(0, 0, 0) },
		Atmosphere = { Density = 0.34, Offset = 0.08, Color = rgb(112, 120, 132), Decay = rgb(58, 62, 72), Glare = 0, Haze = 1.6 },
		ColorCorrection = { Brightness = 0, Contrast = 0.12, Saturation = -0.35, TintColor = rgb(232, 236, 246) },
		Bloom = { Intensity = 0.75, Size = 28, Threshold = 1.5 },
	},
	Day = {
		Lighting = { Brightness = 2.1, Ambient = rgb(70, 70, 72), OutdoorAmbient = rgb(128, 126, 122),
			ExposureCompensation = 0.1, EnvironmentDiffuseScale = 0.8, EnvironmentSpecularScale = 0.9,
			ColorShift_Top = rgb(230, 224, 214), ColorShift_Bottom = rgb(40, 38, 36) },
		Atmosphere = { Density = 0.42, Offset = 0.12, Color = rgb(178, 174, 166), Decay = rgb(120, 116, 108), Glare = 0.1, Haze = 2.4 },
		ColorCorrection = { Brightness = 0, Contrast = 0.08, Saturation = -0.42, TintColor = rgb(242, 239, 232) },
		Bloom = { Intensity = 0.45, Size = 24, Threshold = 2 },
	},
}

C.RegionOverrides = {
	Graveyard = { Night = { Atmosphere = { Density = 0.32, Haze = 1.4, Color = rgb(116, 121, 130) } } },
	Kindle = { Night = { ColorCorrection = { Saturation = -0.22, TintColor = rgb(255, 242, 226) }, Atmosphere = { Haze = 1.2 } } },
	OldBabel = { Night = { Atmosphere = { Density = 0.38, Haze = 2.0, Color = rgb(92, 108, 116) } } },
	Rootwild = {
		Night = { Atmosphere = { Density = 0.46, Haze = 2.6, Color = rgb(70, 84, 74), Decay = rgb(38, 48, 40) }, ColorCorrection = { Saturation = -0.28 } },
		Day = { Atmosphere = { Density = 0.5, Haze = 2.8, Color = rgb(120, 130, 112) } },
	},
	Coast = { Night = { Atmosphere = { Density = 0.4, Haze = 2.2, Color = rgb(106, 113, 118) } } },
	Glasslands = {
		Night = { Atmosphere = { Density = 0.3, Haze = 1.0, Glare = 0.6, Color = rgb(190, 186, 176) }, Lighting = { ExposureCompensation = 0.45 } },
		Day = { Atmosphere = { Density = 0.36, Haze = 1.4, Glare = 1.2, Color = rgb(214, 208, 192) }, Lighting = { ExposureCompensation = -0.1 } },
	},
	Frostbound = { Night = { Atmosphere = { Density = 0.32, Haze = 1.2, Color = rgb(170, 186, 210) }, ColorCorrection = { TintColor = rgb(228, 238, 255) } } },
	Wound = {
		Night = { Atmosphere = { Density = 0.5, Haze = 2.0, Glare = 1.2, Color = rgb(255, 236, 190), Decay = rgb(120, 100, 70) },
			Bloom = { Intensity = 1.0, Threshold = 1.3 }, Lighting = { ExposureCompensation = -0.2, OutdoorAmbient = rgb(90, 82, 68) } },
	},
	Skyfall = { Night = { Atmosphere = { Density = 0.24, Offset = 0, Haze = 0.8, Color = rgb(150, 160, 190) } } },
	Descent = { Night = { Atmosphere = { Density = 0.55, Haze = 3, Color = rgb(60, 55, 50) }, Lighting = { Ambient = rgb(32, 28, 24), OutdoorAmbient = rgb(20, 18, 16) } } },
	Underway = { Night = { Atmosphere = { Density = 0.6, Haze = 3, Color = rgb(30, 32, 34) }, Lighting = { Ambient = rgb(16, 16, 18), OutdoorAmbient = rgb(10, 10, 12), ExposureCompensation = 0.6 } } },
	Firmament = { Night = { Atmosphere = { Density = 0.2, Haze = 0.5, Color = rgb(40, 40, 50) }, Bloom = { Intensity = 1.2 } } },
	Rift = { Night = { Atmosphere = { Density = 0.6, Haze = 2.5, Color = rgb(10, 10, 14) }, ColorCorrection = { Saturation = -0.8, TintColor = rgb(220, 226, 255) } } },
}
-- Regions with no Day override reuse their Night override during the day (underground places look the same).
C.UndergroundKeys = { Underway = true, Descent = true, Firmament = true, Rift = true }

-- Desaturated terrain material colours (Terrain:SetMaterialColor)
C.TerrainColors = {
	Ground = rgb(92, 84, 74), Mud = rgb(58, 52, 45), Sand = rgb(138, 130, 115), Rock = rgb(93, 90, 86),
	Basalt = rgb(38, 35, 33), Slate = rgb(70, 66, 62), CrackedLava = rgb(255, 228, 160), Snow = rgb(205, 212, 218),
	Ice = rgb(170, 196, 210), Glacier = rgb(190, 198, 200), Salt = rgb(200, 194, 182), Grass = rgb(78, 88, 60),
	LeafyGrass = rgb(66, 80, 52), Asphalt = rgb(52, 53, 57), Pavement = rgb(110, 108, 104), Concrete = rgb(120, 118, 112),
	Limestone = rgb(170, 162, 148), Cobblestone = rgb(96, 92, 86),
}
C.Water = { WaterColor = rgb(44, 58, 61), WaterTransparency = 0.25, WaterReflectance = 0.55, WaterWaveSize = 0.05, WaterWaveSpeed = 4 }

-- Day/night: one in-game day = 20 real minutes, 14 day + 6 night (GDD)
C.DaySeconds = 14 * 60
C.NightSeconds = 6 * 60

return C
