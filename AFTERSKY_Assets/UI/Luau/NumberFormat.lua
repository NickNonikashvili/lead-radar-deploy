--[[
	AFTERSKY UI · NumberFormat
	Big numbers are shortened in the HUD (GDD section 5): 12,500 -> 12.5K, 3,400,000 -> 3.4M, then B, T and beyond.
	Levels and stats are endless, so the suffix list keeps going and falls back to scientific notation.

	NumberFormat.short(12500)        --> "12.5K"
	NumberFormat.short(3400000)      --> "3.4M"
	NumberFormat.short(482690)       --> "482.6K" (rounds down: never shows more than you have)
	NumberFormat.short(999999999)    --> "999.9M" (never "1000M")
	NumberFormat.commas(1284)        --> "1,284"
	NumberFormat.big(n)              --> short or full, following the player's setting
	NumberFormat.percent(0.0712, 1)  --> "7.1%"
	NumberFormat.signedPercent(0.04) --> "+4%"
	NumberFormat.clock(1300)         --> "21:40"
]]

local NumberFormat = {}

NumberFormat.Mode = "Short" -- "Short" or "Full" (Settings > Big numbers)

NumberFormat.Suffixes = {
	"K", "M", "B", "T", "Qa", "Qi", "Sx", "Sp", "Oc", "No", "Dc",
	"Ud", "Dd", "Td", "Qad", "Qid", "Sxd", "Spd", "Ocd", "Nod", "Vg",
}

local function trim(s)
	-- "12.0" -> "12", "12.50" -> "12.5"
	if string.find(s, "%.") then
		s = string.gsub(s, "0+$", "")
		s = string.gsub(s, "%.$", "")
	end
	return s
end

function NumberFormat.commas(n)
	n = tonumber(n) or 0
	local negative = n < 0
	n = math.floor(math.abs(n) + 0.5)
	local s = string.format("%.0f", n)
	local out = s
	while true do
		local replaced, count = string.gsub(out, "^(%d+)(%d%d%d)", "%1,%2")
		out = replaced
		if count == 0 then
			break
		end
	end
	if negative then
		out = "-" .. out
	end
	return out
end

-- decimals: digits after the point (default 1; trailing zeros are trimmed, so 12,000 -> "12K")
function NumberFormat.short(n, decimals)
	n = tonumber(n) or 0
	local negative = n < 0
	local a = math.abs(n)
	if a < 1000 then
		local s
		if a == math.floor(a) then
			s = string.format("%d", a)
		else
			s = trim(string.format("%." .. tostring(decimals or 1) .. "f", a))
		end
		return (negative and "-" or "") .. s
	end
	local tier = math.floor(math.log10(a) / 3)
	if tier > #NumberFormat.Suffixes then
		local exp = math.floor(math.log10(a))
		return (negative and "-" or "") .. trim(string.format("%.2f", a / 10 ^ exp)) .. "e" .. exp
	end
	local value = a / 10 ^ (tier * 3)
	local d = decimals or 1
	-- round down so a value never rounds up past what the player really has (482.69K shows 482.6K)
	local m = 10 ^ d
	value = math.floor(value * m + 1e-9) / m
	if value >= 1000 and tier < #NumberFormat.Suffixes then
		tier = tier + 1
		value = value / 1000
	end
	local s = trim(string.format("%." .. d .. "f", value))
	return (negative and "-" or "") .. s .. NumberFormat.Suffixes[tier]
end

function NumberFormat.big(n)
	if NumberFormat.Mode == "Full" then
		return NumberFormat.commas(n)
	end
	if math.abs(tonumber(n) or 0) < 10000 then
		return NumberFormat.commas(n)
	end
	return NumberFormat.short(n)
end

function NumberFormat.percent(x, decimals)
	return trim(string.format("%." .. tostring(decimals or 1) .. "f", (tonumber(x) or 0) * 100)) .. "%"
end

function NumberFormat.signedPercent(x, decimals)
	local s = NumberFormat.percent(math.abs(x), decimals)
	if x < 0 then
		return "\226\136\146" .. s
	end
	return "+" .. s
end

function NumberFormat.clock(seconds)
	seconds = math.max(0, math.floor(tonumber(seconds) or 0))
	local h = math.floor(seconds / 3600)
	local m = math.floor((seconds % 3600) / 60)
	local s = seconds % 60
	if h > 0 then
		return string.format("%d:%02d:%02d", h, m, s)
	end
	return string.format("%d:%02d", m, s)
end

-- cooldown text: "19" above 1 s, "0.6" below
function NumberFormat.cooldown(seconds)
	if seconds >= 1 then
		return tostring(math.ceil(seconds))
	end
	return string.format("%.1f", math.max(0, seconds))
end

return NumberFormat
