-- AFTERSKY CodesService (ModuleScript, ServerScriptService.Services.CodesService)
-- Gift codes: once per player, with an end date, checked only on the server. Codes never give God Tier or Outer God anything.
local C = {}
-- Give(player) must hand out the gift through your own economy or inventory service.
-- C.Codes.WAKEUP = { Ends = os.time({ year = 2027, month = 3, day = 1 }), Text = "500 Star Dust", Give = function(player) end }
C.Codes = {}
local Profiles
local tries = {}

function C.Redeem(player, text)
	if type(text) ~= "string" or #text > 40 then
		return false, "That code doesn't exist."
	end
	local t = tries[player] or { Count = 0, Reset = 0 }
	tries[player] = t
	if os.clock() > t.Reset then
		t.Count, t.Reset = 0, os.clock() + 60
	end
	t.Count = t.Count + 1
	if t.Count > 6 then
		return false, "Too many tries. Wait a minute."
	end
	local code = string.upper((text:gsub("%s", "")))
	local entry = C.Codes[code]
	if not entry then
		return false, "That code doesn't exist."
	end
	if entry.Ends and os.time() > entry.Ends then
		return false, "That code has ended."
	end
	local p = Profiles.Get(player)
	if not p then
		return false, "Your save is still loading. Try again in a moment."
	end
	p.Codes = p.Codes or {}
	if p.Codes[code] then
		return false, "You already used that code."
	end
	p.Codes[code] = os.time()                   -- marked first, so a slow gift can never be given twice
	local ok, err = pcall(entry.Give, player)
	if not ok then
		p.Codes[code] = nil
		warn("[CodesService] " .. code .. ": " .. tostring(err))
		return false, "Something went wrong. Your code still works, try again."
	end
	return true, "You received " .. entry.Text
end

function C.Init(profiles, remotes)
	Profiles = profiles
	remotes.RedeemCode.OnServerInvoke = C.Redeem
	game:GetService("Players").PlayerRemoving:Connect(function(player)
		tries[player] = nil
	end)
end

return C
