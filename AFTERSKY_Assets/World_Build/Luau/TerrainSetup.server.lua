-- AFTERSKY TerrainSetup (run ONCE in Studio after importing the heightmap tiles: paste in the Command Bar,
-- or put in ServerScriptService, run Play Solo once, then delete). Requires ReplicatedStorage.AFTERSKY.WorldConfig.
--   1. desaturated terrain material colours   2. calm grey Ash Sea water settings
--   3. fills open air below sea level with Water (Ash Sea, Old Babel bay, flooded coast), skipping the Wound crater
local Config = require(game:GetService("ReplicatedStorage"):WaitForChild("AFTERSKY"):WaitForChild("WorldConfig"))
local Terrain = workspace.Terrain

for name, col in pairs(Config.TerrainColors) do
	local ok = pcall(function()
		Terrain:SetMaterialColor(Enum.Material[name], col)
	end)
	if not ok then
		warn("TerrainSetup: no material " .. name)
	end
end
for k, v in pairs(Config.Water) do
	Terrain[k] = v
end

-- Water fill in chunks (map crop x -9600..8400, y -3800..10400 -> Roblox Z = -y)
local CHUNK = 512
local woundX, woundZ, skipR = 0, -7500, 1400
local filled = 0
for x0 = -9600, 8400 - CHUNK, CHUNK do
	for z0 = -10400, 3800 - CHUNK, CHUNK do
		local cx, cz = x0 + CHUNK / 2, z0 + CHUNK / 2
		local dx, dz = cx - woundX, cz - woundZ
		if math.sqrt(dx * dx + dz * dz) > skipR + CHUNK then
			local region = Region3.new(Vector3.new(x0, -420, z0), Vector3.new(x0 + CHUNK, 0, z0 + CHUNK)):ExpandToGrid(4)
			Terrain:ReplaceMaterial(region, 4, Enum.Material.Air, Enum.Material.Water)
			filled = filled + 1
		end
	end
	task.wait()
end
print("AFTERSKY TerrainSetup: colours + water set, " .. filled .. " chunks filled below sea level")
