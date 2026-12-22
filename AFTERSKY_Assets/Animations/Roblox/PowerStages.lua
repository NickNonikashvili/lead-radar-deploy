--[[
	AFTERSKY v5 PowerStages (ModuleScript, ReplicatedStorage.AFTERSKY_Animations.PowerStages)

	Multi-stage moves for the constellation powers (Redesign_v3/ABILITY_UPGRADE_PLAN.md). A move is a chain:
	stage 1 on the first press, then a recast window where pressing the key again plays the next stage, and a
	tail at the end that movement or M1 may cancel. Everything comes from PowerAnimationMap:

	  Map.Get(kit, key).Stages[i] = { Clip, Name, Length, Lock,                 -- every stage
	                                  Window, RecastOpen, RecastClose,          -- a stage with a recast after it
	                                  RefundIfStopped,                          -- cooldown refund if the chain stops here
	                                  OnHit,                                    -- this recast needs the stage before
	                                                                            --   it to have hit (ConfirmHit)
	                                  Reoffer,                                  -- this recast stays available that
	                                                                            --   many seconds, while walking or
	                                                                            --   using other moves (parked chain)
	                                  TailAt }                                  -- last stage: the lock ends, tail starts
	  Map.Get(kit, key).Variants[state] = { Clip, Length, Lock, TailAt }        -- one clip per kit state (Selector)

	Rules (decisions taken for every kit):
	  * Stage 1 locks the player for Lock seconds (Z/X up to 1.3 s, C/V up to 1.5 s; F and Awakenings longer).
	  * The cooldown starts when the chain ends: after the last stage, or when a recast window closes unused.
	    A chain that stops after a stage with RefundIfStopped (0.2) gets that part of the cooldown back.
	  * A recast with Reoffer outlives its window: moving or casting something else parks the chain, the prompt
	    stays up, and pressing the key again plays the next stage. Its cooldown starts when that time runs out.
	  * After the lock (TailAt / RecastOpen), moving or M1 cancels the rest of the clip (Cancel).
	  * Holding a key still plays Charge / Release from the map (not handled here).

	Client (a LocalScript; the local player's own powers):
	  local Stages = require(ReplicatedStorage.AFTERSKY_Animations.PowerStages)
	  local caster = Stages.new({
	      Kit = "Musashi",
	      Play = function(clipName) return Rep.Client.PlayLocal(clipName) end,   -- must return the DataAnimator track
	      Cooldown = function(key) return 9 end,                                 -- seconds, from the kit data
	      OnCooldown = function(key, seconds) end,                               -- start the HUD cooldown ring
	      OnWindow = function(key, nextStage, open, seconds) end,                -- show / hide the recast prompt
	      State = function(key) return currentRing end,                          -- variant selector (optional)
	      OnStage = function(key, stageIndex, clipName) end,                     -- tell the server (optional)
	  })
	  caster:Press("X")            -- -> true | false, reason ("cooldown" | "locked" | "needs_hit" | "busy")
	  caster:ConfirmHit("X")       -- the server says the current stage hit (unlocks OnHit recasts)
	  caster:Cancel()              -- on movement / M1 input: cancels a tail (no effect during a lock)
	  caster:IsLocked()            -- true while a stage holds the player
	  caster:Destroy()

	Server: PowerStages.Validate(kitName, key, stageIndex, msSinceStageStart, hitConfirmed) checks a recast
	request against the window (with Slack seconds of latency allowance).
]]

local RunService = game:GetService("RunService")

local Map = require(script.Parent:WaitForChild("PowerAnimationMap"))

local PowerStages = {}
PowerStages.__index = PowerStages

PowerStages.Slack = 0.15 -- seconds of latency allowance on recast windows (server Validate)
PowerStages.CancelFade = 0.12 -- fade when a tail is cancelled
PowerStages.StageFade = 0.06 -- fade into the next stage

local function now()
	return os.clock()
end

-- The stage list of a move, picking the variant clip for the kit state when the move has a Selector.
function PowerStages.StagesFor(kitName, key, state)
	local m = Map.Get(kitName, key)
	if not m then
		return nil
	end
	if m.Variants and state ~= nil and m.Variants[state] then
		local v = m.Variants[state]
		return { { Clip = v.Clip, Name = m.Name, Length = v.Length, Lock = v.Lock, TailAt = v.TailAt } }, m
	end
	if m.Stages and #m.Stages > 0 then
		return m.Stages, m
	end
	return { { Clip = m.Tap, Name = m.Name, Length = m.Length, Lock = m.TailAt or m.Length, TailAt = m.TailAt } }, m
end

--[[ Validate(kitName, key, stageIndex, secondsSinceStageStart, hitConfirmed) -> ok, reason   (server)
	Is a recast into stage `stageIndex` (2+) legal this long after the previous stage started? ]]
function PowerStages.Validate(kitName, key, stageIndex, sinceStart, hitConfirmed)
	local stages = PowerStages.StagesFor(kitName, key)
	if not stages then
		return false, "unknown move"
	end
	stageIndex = tonumber(stageIndex) or 1
	if stageIndex == 1 then
		return true
	end
	local prev, st = stages[stageIndex - 1], stages[stageIndex]
	if not prev or not st then
		return false, "no such stage"
	end
	if st.OnHit and not hitConfirmed then
		return false, "needs_hit"
	end
	local open, close = prev.RecastOpen or prev.Lock or 0, prev.RecastClose or ((prev.RecastOpen or 0) + (prev.Window or 0))
	if st.Reoffer then
		close = math.max(close, open + st.Reoffer)
	end
	sinceStart = tonumber(sinceStart) or 0
	if sinceStart < open - PowerStages.Slack or sinceStart > close + PowerStages.Slack then
		return false, "window"
	end
	return true
end

--[[ ChainEnd(stages, index) -> seconds, stoppedEarly   (server) how long after stage `index` starts the chain ends and
	its cooldown begins if the key isn't pressed again: the last stage's lock, or the close of the recast window (or
	of its Reoffer time) plus Slack. ]]
function PowerStages.ChainEnd(stages, index)
	local st, nextStage = stages[index], stages[index + 1]
	if not nextStage then
		return st.TailAt or st.Lock or st.Length or 0, false
	end
	local open = st.RecastOpen or st.Lock or 0
	local close = st.RecastClose or (open + (st.Window or 0))
	return math.max(close, open + (nextStage.Reoffer or 0)) + PowerStages.Slack, true
end

-- ------------------------------------------------------------------------------------------------ caster
function PowerStages.new(options)
	assert(type(options) == "table" and options.Kit and type(options.Play) == "function",
		"PowerStages.new needs { Kit, Play }")
	local self = setmetatable({}, PowerStages)
	self.Kit = options.Kit
	self.Options = options
	self.Chain = nil -- the running chain (one at a time)
	self.Parked = {} -- [key] = a chain waiting on a Reoffer recast while the caster does other things
	self.CooldownUntil = {}
	return self
end

function PowerStages:_cooldown(key, fraction)
	local o = self.Options
	local cd = 0
	if type(o.Cooldown) == "function" then
		cd = tonumber(o.Cooldown(key)) or 0
	elseif type(o.Cooldown) == "table" then
		cd = tonumber(o.Cooldown[key]) or 0
	end
	cd = cd * fraction
	self.CooldownUntil[key] = now() + cd
	if o.OnCooldown then
		task.spawn(o.OnCooldown, key, cd)
	end
end

local function disconnect(chain)
	for _, c in ipairs(chain.conns or {}) do
		pcall(function()
			c:Disconnect()
		end)
	end
	chain.conns = {}
end

function PowerStages:_window(chain, open)
	if chain.windowOpen == open then
		return
	end
	chain.windowOpen = open
	self:_prompt(chain)
end

-- Show or hide the recast prompt. A recast that needs a hit only shows once the stage before it has hit.
function PowerStages:_prompt(chain)
	local nextStage = chain.stages[chain.index + 1]
	local show = chain.windowOpen and nextStage ~= nil and (not nextStage.OnHit or chain.hit)
	if (chain.prompted or false) == show or not nextStage then
		return
	end
	chain.prompted = show
	if self.Options.OnWindow then
		local left = show and math.max((chain.windowCloses or now()) - now(), 0) or 0
		task.spawn(self.Options.OnWindow, chain.key, chain.index + 1, show, left)
	end
end

-- The chain ended (last stage done, or a window closed unused): start the cooldown.
function PowerStages:_finish(chain, stoppedEarly)
	if chain.done then
		return
	end
	chain.done = true
	self:_window(chain, false)
	local st = chain.stages[chain.index]
	local fraction = 1
	if stoppedEarly and st and st.RefundIfStopped then
		fraction = 1 - st.RefundIfStopped
	end
	if not chain.cooled then
		chain.cooled = true
		self:_cooldown(chain.key, fraction)
	end
	if self.Chain == chain then
		self.Chain = nil
	end
	if self.Parked[chain.key] == chain then
		self.Parked[chain.key] = nil
	end
	disconnect(chain)
end

-- The recast stays available (Reoffer) while the caster does something else -> true when the chain was parked.
function PowerStages:_park(chain)
	local nextStage = chain.stages[chain.index + 1]
	if chain.done or not chain.windowOpen or not nextStage or not nextStage.Reoffer then
		return false
	end
	local left = (chain.windowCloses or 0) - now()
	if left <= 0 then
		return false
	end
	disconnect(chain)
	chain.token = {} -- the stage's own timers no longer apply
	self.Parked[chain.key] = chain
	if self.Chain == chain then
		self.Chain = nil
	end
	local token = chain.token
	task.delay(left, function()
		if chain.token == token and self.Parked[chain.key] == chain then
			self:_finish(chain, true)
		end
	end)
	return true
end

-- The running chain gives way to something else: parked when its recast has a Reoffer, ended (cooldown) otherwise.
function PowerStages:_leave(chain)
	local track = chain.track
	if not self:_park(chain) then
		self:_finish(chain, chain.index < #chain.stages) -- before Stop: stopping the track fires its Stopped signal
	end
	if track and type(track.Stop) == "function" then
		track:Stop(PowerStages.CancelFade)
	end
end

-- Timers on the stage: marker signals when the track has them, a clock fallback otherwise.
function PowerStages:_watch(chain)
	disconnect(chain)
	local st = chain.stages[chain.index]
	local nextStage = chain.stages[chain.index + 1]
	local track = chain.track
	local last = chain.index == #chain.stages
	local lockEnd = st.Lock or st.TailAt or st.RecastOpen or 0
	chain.lockUntil = now() + lockEnd
	chain.tailFrom = nil
	local token = {}
	chain.token = token
	local function at(markerName, seconds, fn)
		local fired = false
		local function go()
			if not fired and chain.token == token and not chain.done then
				fired = true
				fn()
			end
		end
		local hasSignals = track and type(track.GetMarkerReachedSignal) == "function"
		if hasSignals then
			table.insert(chain.conns, track:GetMarkerReachedSignal(markerName):Connect(go))
		end
		if seconds then
			-- clock fallback: right on time without marker signals, late enough with them that hitstop
			-- freezes (which delay the markers) never close a window early
			task.delay(seconds + (hasSignals and 0.4 or 0.02), go)
		end
	end
	if not last and st.RecastOpen then
		at("RecastOpen", st.RecastOpen, function()
			chain.tailFrom = now()
			chain.windowCloses = now() + math.max(st.Window or 0, nextStage and nextStage.Reoffer or 0)
			self:_window(chain, true)
		end)
		at("RecastClose", st.RecastClose or (st.RecastOpen + (st.Window or 0)), function()
			if not self:_park(chain) then
				self:_finish(chain, true) -- the window closed unused
			end
		end)
	else
		at("TailStart", st.TailAt or lockEnd, function()
			chain.tailFrom = now()
			if not chain.cooled then -- the last stage's lock is over: the cooldown starts, the tail is free
				chain.cooled = true
				self:_cooldown(chain.key, 1)
			end
		end)
		local length = st.Length or lockEnd
		local function ended()
			if chain.token == token then
				self:_finish(chain, false)
			end
		end
		if track and type(track.Ended) == "table" and track.Ended.Connect then
			table.insert(chain.conns, track.Ended:Connect(ended))
		end
		if track and type(track.Stopped) == "table" and track.Stopped.Connect then
			table.insert(chain.conns, track.Stopped:Connect(ended))
		end
		task.delay(length + 0.1, ended)
	end
end

function PowerStages:_play(chain, index)
	local st = chain.stages[index]
	chain.index = index
	chain.hit = false
	chain.startedAt = now()
	if chain.track and type(chain.track.Stop) == "function" and index > 1 then
		chain.track:Stop(PowerStages.StageFade)
	end
	chain.track = self.Options.Play(st.Clip, { stage = index, key = chain.key })
	if self.Options.OnStage then
		task.spawn(self.Options.OnStage, chain.key, index, st.Clip)
	end
	self:_watch(chain)
end

--[[ Press(key) -> ok, reason   The key went down (a quick press; holds use Charge/Release from the map).
	Plays stage 1, or the next stage while its recast window is open. ]]
function PowerStages:Press(key)
	local chain = self.Chain
	local parked = self.Parked[key]
	if parked and not parked.done then
		if self:IsLocked() then
			return false, "locked"
		end
		if parked.stages[parked.index + 1].OnHit and not parked.hit then
			return false, "needs_hit"
		end
		if chain and not chain.done then
			self:_leave(chain)
		end
		self.Parked[key] = nil
		self.Chain = parked
		self:_window(parked, false)
		self:_play(parked, parked.index + 1)
		return true
	end
	if chain and not chain.done then
		if chain.key == key then
			local nextStage = chain.stages[chain.index + 1]
			if not nextStage then
				return false, "busy"
			end
			if not chain.windowOpen then
				return false, "busy"
			end
			if nextStage.OnHit and not chain.hit then
				return false, "needs_hit"
			end
			self:_window(chain, false)
			self:_play(chain, chain.index + 1)
			return true
		end
		if self:IsLocked() then
			return false, "locked"
		end
		-- another move after the lock: the open chain ends here (its cooldown starts, with the refund), or is
		-- parked if its recast has a Reoffer
		if (self.CooldownUntil[key] or 0) > now() then
			return false, "cooldown" -- the new key isn't ready: leave the running chain alone
		end
		self:_leave(chain)
	end
	if (self.CooldownUntil[key] or 0) > now() then
		return false, "cooldown"
	end
	local state = nil
	if type(self.Options.State) == "function" then
		state = self.Options.State(key)
	end
	local stages = PowerStages.StagesFor(self.Kit, key, state)
	if not stages then
		return false, "unknown move"
	end
	chain = { key = key, stages = stages, index = 0, done = false, windowOpen = false, conns = {} }
	self.Chain = chain
	self:_play(chain, 1)
	return true
end

-- The server confirmed that the current stage hit: OnHit recasts may follow.
function PowerStages:ConfirmHit(key)
	local chain = self.Chain
	if key and self.Parked[key] then
		chain = self.Parked[key] -- a slow hit (a trap, a falling star) landed after the caster moved on
	end
	if chain and not chain.done and (key == nil or chain.key == key) then
		chain.hit = true
		self:_prompt(chain)
	end
end

function PowerStages:IsLocked()
	local chain = self.Chain
	return chain ~= nil and not chain.done and now() < (chain.lockUntil or 0)
end

-- Seconds of cooldown left on a key (0 = ready).
function PowerStages:CooldownLeft(key)
	return math.max((self.CooldownUntil[key] or 0) - now(), 0)
end

--[[ Cancel() -> cancelled   Movement or M1 input. During a tail (after the lock) the clip stops and an open recast
	window closes (the chain ends with its refund; with a Reoffer it is parked and the recast stays available).
	During a lock nothing happens. ]]
function PowerStages:Cancel()
	local chain = self.Chain
	if not chain or chain.done or self:IsLocked() or not chain.tailFrom then
		return false
	end
	self:_leave(chain)
	return true
end

function PowerStages:Destroy()
	local chains = { self.Chain }
	for _, c in pairs(self.Parked) do
		table.insert(chains, c)
	end
	for _, c in pairs(chains) do
		c.done = true
		disconnect(c)
	end
	self.Chain = nil
	self.Parked = {}
end

if RunService:IsStudio() then
	PowerStages._now = now -- for tests
end

return PowerStages
