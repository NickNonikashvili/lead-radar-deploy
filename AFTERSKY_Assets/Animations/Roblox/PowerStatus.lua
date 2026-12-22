--[[
	AFTERSKY v5 PowerStatus (ModuleScript, ReplicatedStorage.AFTERSKY_Animations.PowerStatus)

	Status marks for the constellation powers: every buff, debuff and stack a kit puts on itself or a target
	(Musashi's lit ring, Tesla's polarity, the Wolf's Huff count, Disarmed, Pinned, ...), and the payoff check
	("does the target carry the mark? then cash it in"). Definitions (icon, duration, sound, description) come
	from PowerStatusMap, generated from each kit's plan (Spec/Powers_Status.json).

	The server owns the marks. They are stored as attributes on the character model, so they replicate to every
	client with no extra networking:
	  AS_<Id>        stacks (number; absent = no mark)
	  AS_<Id>_Until  workspace:GetServerTimeNow() when it runs out (absent = until removed)
	  AS_<Id>_Kit    the kit that applied it (for the icon and the sound)

	Server:
	  local Status = require(ReplicatedStorage.AFTERSKY_Animations.PowerStatus)
	  Status.Start()                                            -- expiry loop
	  Status.Apply(victim, "Disarmed", { Kit = "Musashi" })     -- duration from the definition (1.5 s)
	  Status.Apply(victim, "Tesla_Charge", { Kit = "Tesla", Stacks = 1, Duration = 6 })   -- adds a stack
	  if Status.Consume(victim, "Tesla_Charge", 3) then ... end -- the payoff: removes 3 stacks if it has them
	  Status.Has(victim, "Pinned")                              -- -> true, stacks
	  Status.Remove(victim, "Pinned")

	Client (HUD):
	  Status.Watch(character, function(id, stacks, untilT, kitName, def) ... end)   -- icons, timers, rings
	  Status.List(character)                                    -- { { Id, Stacks, Until, Kit, Def }, ... }
	  Status.Watch plays the mark's sound through PowerSFX when a mark appears or gains a stack (Sounds = true).
]]

local RunService = game:GetService("RunService")

local Map = require(script.Parent:WaitForChild("PowerStatusMap"))

local PowerStatus = {}
PowerStatus.Map = Map
PowerStatus.Sounds = true
PowerStatus.DefaultMaxStacks = 5
PowerStatus.PREFIX = "AS_"

local IS_SERVER = RunService:IsServer()

local function serverNow()
	return workspace:GetServerTimeNow()
end

local function key(id)
	return PowerStatus.PREFIX .. string.gsub(tostring(id), "[^%w_]", "_")
end

-- The definition of a mark (the applying kit's own first, else the shared one).
function PowerStatus.Def(id, kitName)
	return Map.Get(id, kitName)
end

local tracked = setmetatable({}, { __mode = "k" }) -- [model] = { [id] = true } (server expiry loop)

--[[ Apply(model, id, opts?) -> stacks   (server) opts: Stacks (added, default 1), Duration (seconds; default the
	definition's; refreshes the timer), Kit (the kit applying it), MaxStacks. ]]
function PowerStatus.Apply(model, id, opts)
	assert(IS_SERVER, "PowerStatus.Apply runs on the server")
	if not model or not model.Parent then
		return 0
	end
	opts = opts or {}
	local def = Map.Get(id, opts.Kit) or {}
	local k = key(id)
	local maxStacks = opts.MaxStacks or def.MaxStacks or PowerStatus.DefaultMaxStacks
	local stacks = math.min((model:GetAttribute(k) or 0) + (opts.Stacks or 1), maxStacks)
	local duration = opts.Duration
	if duration == nil then
		duration = def.Duration
	end
	-- the kit and the timer first: Watch reads them when the count changes
	if opts.Kit then
		model:SetAttribute(k .. "_Kit", opts.Kit)
	end
	model:SetAttribute(k .. "_Until", duration and (serverNow() + duration) or nil)
	model:SetAttribute(k, stacks)
	tracked[model] = tracked[model] or {}
	tracked[model][id] = true
	return stacks
end

function PowerStatus.Remove(model, id)
	assert(IS_SERVER, "PowerStatus.Remove runs on the server")
	if not model then
		return
	end
	local k = key(id)
	model:SetAttribute(k, nil)
	model:SetAttribute(k .. "_Until", nil)
	model:SetAttribute(k .. "_Kit", nil)
	if tracked[model] then
		tracked[model][id] = nil
	end
end

-- Has(model, id) -> bool, stacks   (server or client)
function PowerStatus.Has(model, id)
	if not model then
		return false, 0
	end
	local k = key(id)
	local stacks = model:GetAttribute(k)
	if not stacks or stacks <= 0 then
		return false, 0
	end
	local untilT = model:GetAttribute(k .. "_Until")
	if untilT and serverNow() >= untilT then
		return false, 0
	end
	return true, stacks
end

--[[ Consume(model, id, n?) -> bool   (server) the payoff: if the model carries at least n stacks (default 1), remove
	them (the mark goes when it reaches 0) and return true. ]]
function PowerStatus.Consume(model, id, n)
	assert(IS_SERVER, "PowerStatus.Consume runs on the server")
	n = n or 1
	local has, stacks = PowerStatus.Has(model, id)
	if not has or stacks < n then
		return false
	end
	if stacks - n <= 0 then
		PowerStatus.Remove(model, id)
	else
		model:SetAttribute(key(id), stacks - n)
	end
	return true
end

-- List(model) -> { { Id, Stacks, Until, Kit, Def }, ... } of every live mark (server or client)
function PowerStatus.List(model)
	local out = {}
	if not model then
		return out
	end
	local now = serverNow()
	for name, value in pairs(model:GetAttributes()) do
		if string.sub(name, 1, #PowerStatus.PREFIX) == PowerStatus.PREFIX and type(value) == "number"
			and not string.match(name, "_Until$") then
			local id = string.sub(name, #PowerStatus.PREFIX + 1)
			local untilT = model:GetAttribute(name .. "_Until")
			if value > 0 and (not untilT or untilT > now) then
				local kitName = model:GetAttribute(name .. "_Kit")
				table.insert(out, { Id = id, Stacks = value, Until = untilT, Kit = kitName, Def = Map.Get(id, kitName) })
			end
		end
	end
	table.sort(out, function(a, b)
		return a.Id < b.Id
	end)
	return out
end

--[[ Watch(model, callback) -> disconnect()   (client or server) callback(id, stacks, untilT, kitName, def) whenever a
	mark appears, changes or goes (stacks 0). Fires once per live mark at the start. ]]
function PowerStatus.Watch(model, callback)
	local last = {}
	local sfx = nil
	if PowerStatus.Sounds and RunService:IsClient() then
		local m = script.Parent:FindFirstChild("PowerSFX")
		if m then
			local ok, res = pcall(require, m)
			if ok then
				sfx = res
			end
		end
	end
	local function report(name)
		local base = string.gsub(string.gsub(name, "_Until$", ""), "_Kit$", "")
		if string.sub(base, 1, #PowerStatus.PREFIX) ~= PowerStatus.PREFIX then
			return
		end
		local id = string.sub(base, #PowerStatus.PREFIX + 1)
		local stacks = model:GetAttribute(base) or 0
		if stacks <= 0 and (last[id] or 0) <= 0 then
			return -- the timer or kit of a mark that isn't there (being applied or removed)
		end
		local untilT = model:GetAttribute(base .. "_Until")
		local kitName = model:GetAttribute(base .. "_Kit")
		local def = Map.Get(id, kitName)
		if sfx and def and def.Sound and stacks > (last[id] or 0) then
			sfx.PlayAt(model, def.Sound)
		end
		last[id] = stacks
		task.spawn(callback, id, stacks, untilT, kitName, def)
	end
	for _, m in ipairs(PowerStatus.List(model)) do
		last[m.Id] = m.Stacks
		task.spawn(callback, m.Id, m.Stacks, m.Until, m.Kit, m.Def)
	end
	local conn = model.AttributeChanged:Connect(report)
	return function()
		conn:Disconnect()
	end
end

local started = false

-- Start()   (server) removes marks whose time ran out, 10 times a second.
function PowerStatus.Start()
	if not IS_SERVER or started then
		return
	end
	started = true
	local acc = 0
	RunService.Heartbeat:Connect(function(dt)
		acc = acc + dt
		if acc < 0.1 then
			return
		end
		acc = 0
		local now = serverNow()
		for model, ids in pairs(tracked) do
			if not model.Parent then
				tracked[model] = nil
			else
				for id in pairs(ids) do
					local untilT = model:GetAttribute(key(id) .. "_Until")
					if untilT and now >= untilT then
						PowerStatus.Remove(model, id)
					end
				end
			end
		end
	end)
end

return PowerStatus
