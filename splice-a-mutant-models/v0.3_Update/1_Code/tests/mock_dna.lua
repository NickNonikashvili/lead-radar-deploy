-- Minimal Roblox stand-ins for the pure-logic modules (Config, DNA)
local seed = 12345
local function lcg()
	seed = (seed * 1103515245 + 12345) % 2147483648
	return seed / 2147483648
end
math.randomseed(7)
Color3 = {
	fromRGB = function(r, g, b) return { r = r, g = g, b = b } end,
	fromHex = function(h) assert(#h == 6, "hex " .. tostring(h)); return { hex = h } end,
}
Vector3 = { new = function(x, y, z) return { x = x, y = y, z = z } end }
Random = {
	new = function(s)
		local self = {}
		function self:NextNumber(a, b)
			local u = math.random()
			if a then return a + (b - a) * u end
			return u
		end
		function self:NextInteger(a, b) return math.random(a, b) end
		return self
	end,
}
SOURCES = {}
local loaded = {}
function load(name, configName)
	local key = name .. ":" .. (configName or "")
	if loaded[key] then return loaded[key] end
	local fn = assert(loadstring(SOURCES[name], "=" .. name))
	local env = setmetatable({}, { __index = getfenv(1) })
	env.script = { Parent = { Config = "CONFIG" } }
	env.require = function(x) return load(configName) end
	setfenv(fn, env)
	local m = fn()
	loaded[key] = m
	return m
end
