-- AFTERSKY DayNightCycle (Script, ServerScriptService). GDD: one in-game day = 20 real minutes, 14 day + 6 night.
-- Day = ClockTime 6 -> 18 over 14 minutes, night = 18 -> 30 (6) over 6 minutes. Sets Lighting attribute "IsNight".
-- Set workspace attribute "FreezeClock" (number 0-24) to pin the time while building or taking screenshots.
local Lighting = game:GetService("Lighting")
local RunService = game:GetService("RunService")
local Config = require(game:GetService("ReplicatedStorage"):WaitForChild("AFTERSKY"):WaitForChild("WorldConfig"))

local cycle = Config.DaySeconds + Config.NightSeconds
local t = Config.DaySeconds + Config.NightSeconds * 0.4   -- start at night, like the opening scene

RunService.Heartbeat:Connect(function(dt)
	local frozen = workspace:GetAttribute("FreezeClock")
	if typeof(frozen) == "number" then
		Lighting.ClockTime = frozen
		Lighting:SetAttribute("IsNight", frozen < 6 or frozen >= 18)
		return
	end
	t = (t + dt) % cycle
	local clock
	if t < Config.DaySeconds then
		clock = 6 + 12 * (t / Config.DaySeconds)
	else
		clock = (18 + 12 * ((t - Config.DaySeconds) / Config.NightSeconds)) % 24
	end
	Lighting.ClockTime = clock
	Lighting:SetAttribute("IsNight", t >= Config.DaySeconds)
end)
