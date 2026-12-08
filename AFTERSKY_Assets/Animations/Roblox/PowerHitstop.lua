--[[
	AFTERSKY v5 PowerHitstop (ModuleScript, ReplicatedStorage.AFTERSKY_Animations.PowerHitstop)

	Contact hitstop by weight. Every v5 power clip carries a Hitstop_<Tier> marker at the moment of contact
	(Light 0.04 s, Medium 0.07 s, Heavy 0.10 s, Ultimate 0.16 s) and a Payoff marker where a setup was cashed in
	(+0.04 s). The clip itself never freezes: the freeze only happens when the hit really lands, so a whiff stays
	fluid and a hit feels heavy. Attacker and victims freeze together (their DataAnimators go to speed 0).

	Server (decides hits on its own clock, see AnimationReplication):
	  local Hitstop = require(ReplicatedStorage.AFTERSKY_Animations.PowerHitstop)
	  for _, h in ipairs(Hitstop.Schedule("Musashi_X_S1", speed)) do   -- { t, tier, seconds, payoff }
	      task.delay(h.t, function()
	          local victims = hitbox(...)                                 -- your hit detection
	          if #victims > 0 then
	              Hitstop.Confirm(attackerCharacter, victims, h.tier, h.payoff)   -- every client freezes them
	          end
	      end)
	  end

	Client (a LocalScript):
	  Hitstop.Start()                       -- listens for Confirm and freezes the characters' DataAnimators
	  Hitstop.Start({ Preview = true })     -- test places without a server: every Hitstop_ marker freezes as if
	                                        --   it landed (never use Preview in a live game)
	  Hitstop.Freeze(character, 0.1)        -- by hand

	Settings: Enabled, Scale (multiplies every freeze), CameraShake (Heavy and Ultimate hits on the local player's
	character jiggle Humanoid.CameraOffset for the freeze; never moves the camera itself).
	Physics keeps running during the freeze; game code that wants knockback to wait should apply it after
	`seconds` (Schedule gives it).
]]

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local DataAnimator = require(script.Parent:WaitForChild("DataAnimator"))

local Hitstop = {}

Hitstop.Seconds = { Light = 0.04, Medium = 0.07, Heavy = 0.10, Ultimate = 0.16, Payoff = 0.04 }
Hitstop.Enabled = true
Hitstop.Scale = 1
Hitstop.CameraShake = true
Hitstop.MaxSeconds = 0.35 -- stacked freezes never exceed this
Hitstop.REMOTE_NAME = "AFTERSKY_Hitstop"

local IS_CLIENT = RunService:IsClient()
local IS_SERVER = RunService:IsServer()

-- ------------------------------------------------------------------------------------------------ timings
-- Seconds of freeze for a tier ("Light" | "Medium" | "Heavy" | "Ultimate"), plus the payoff bonus.
function Hitstop.SecondsFor(tier, payoff)
	local s = Hitstop.Seconds[tier] or Hitstop.Seconds.Medium
	if payoff then
		s += Hitstop.Seconds.Payoff
	end
	return s * Hitstop.Scale
end

--[[ Schedule(clipOrAnim, speed?) -> { { t, tier, seconds, payoff }, ... }
	Every contact in a clip, in clip order, on the clip's clock at that speed. A Payoff marker within 0.03 s of a
	Hitstop marker marks that contact as a payoff. Works on the server (no animator needed). ]]
function Hitstop.Schedule(clipOrAnim, speed)
	local anim = DataAnimator.Resolve(clipOrAnim)
	local markers = DataAnimator.GetMarkerTimes(anim, nil, speed or 1)
	local payoffs = {}
	for _, m in ipairs(markers) do
		if m.name == "Payoff" then
			table.insert(payoffs, m.t)
		end
	end
	local out = {}
	for _, m in ipairs(markers) do
		local tier = string.match(m.name, "^Hitstop_(%a+)$")
		if tier then
			local payoff = false
			for _, pt in ipairs(payoffs) do
				if math.abs(pt - m.t) <= 0.03 / (speed or 1) then
					payoff = true
					break
				end
			end
			table.insert(out, { t = m.t, tier = tier, seconds = Hitstop.SecondsFor(tier, payoff), payoff = payoff })
		end
	end
	table.sort(out, function(a, b)
		return a.t < b.t
	end)
	return out
end

-- The tier of the contact nearest time t (seconds on the clip's clock at speed 1), or nil if none within 0.15 s.
function Hitstop.TierAt(clipOrAnim, t)
	local best, bestD = nil, 0.15
	for _, h in ipairs(Hitstop.Schedule(clipOrAnim, 1)) do
		local d = math.abs(h.t - t)
		if d <= bestD then
			best, bestD = h, d
		end
	end
	return best and best.tier or nil, best
end

-- ------------------------------------------------------------------------------------------------ freezing
local frozen = setmetatable({}, { __mode = "k" }) -- [animator] = { untilT, prev }
local stepConn = nil

local replicationModule = nil
local function replication()
	if replicationModule == nil then
		replicationModule = false
		local m = script.Parent:FindFirstChild("AnimationReplication")
		if m then
			local ok, res = pcall(require, m)
			if ok then
				replicationModule = res
			end
		end
	end
	return replicationModule or nil
end

local function animatorOf(characterOrAnimator)
	if type(characterOrAnimator) == "table" then
		return characterOrAnimator
	end
	local Rep = replication()
	if Rep and Rep.Client and Rep.Client.GetAnimator and characterOrAnimator then
		return Rep.Client.GetAnimator(characterOrAnimator)
	end
	return nil
end

local shake = nil -- { humanoid, untilT, base, power }

local function step()
	local now = os.clock()
	local any = false
	for animator, f in pairs(frozen) do
		if now >= f.untilT then
			frozen[animator] = nil
			pcall(function()
				animator:SetSpeedMultiplier(f.prev)
			end)
		else
			any = true
		end
	end
	if shake then
		local h = shake.humanoid
		if now >= shake.untilT or not h.Parent then
			pcall(function()
				h.CameraOffset = shake.base
			end)
			shake = nil
		else
			local p = shake.power
			h.CameraOffset = shake.base + Vector3.new((math.random() - 0.5) * p, (math.random() - 0.5) * p, 0)
			any = true
		end
	end
	if not any and stepConn then
		stepConn:Disconnect()
		stepConn = nil
	end
end

local function ensureStep()
	if not stepConn then
		stepConn = RunService.Heartbeat:Connect(step)
	end
end

local function freezeAnimator(animator, seconds, additive)
	if not animator or type(animator.SetSpeedMultiplier) ~= "function" then
		return
	end
	local now = os.clock()
	local f = frozen[animator]
	if f then
		local base = additive and f.untilT or now
		f.untilT = math.min(math.max(f.untilT, base + seconds), now + Hitstop.MaxSeconds)
	else
		frozen[animator] = { untilT = now + math.min(seconds, Hitstop.MaxSeconds), prev = animator.SpeedMultiplier or 1 }
		animator:SetSpeedMultiplier(0)
	end
	ensureStep()
end

local function maybeShake(character, seconds, tier)
	if not Hitstop.CameraShake or not IS_CLIENT then
		return
	end
	if tier ~= "Heavy" and tier ~= "Ultimate" then
		return
	end
	local lp = Players.LocalPlayer
	if not lp or lp.Character ~= character then
		return
	end
	local h = character:FindFirstChildOfClass("Humanoid")
	if not h then
		return
	end
	local power = tier == "Ultimate" and 0.35 or 0.18
	if shake and shake.humanoid == h then
		shake.untilT = math.max(shake.untilT, os.clock() + seconds)
		shake.power = math.max(shake.power, power)
	else
		shake = { humanoid = h, untilT = os.clock() + seconds, base = h.CameraOffset, power = power }
	end
	ensureStep()
end

-- Freeze one character (or DataAnimator) for `seconds`. Overlapping freezes take the later end.
function Hitstop.Freeze(characterOrAnimator, seconds, tier)
	if not Hitstop.Enabled or not IS_CLIENT then
		return
	end
	local animator = animatorOf(characterOrAnimator)
	freezeAnimator(animator, seconds or Hitstop.Seconds.Medium, false)
	if typeof(characterOrAnimator) == "Instance" then
		maybeShake(characterOrAnimator, seconds or 0.07, tier)
	elseif animator and animator.Character then
		maybeShake(animator.Character, seconds or 0.07, tier)
	end
end

-- Add `seconds` to a running freeze (or start one): the Payoff bonus.
function Hitstop.Extend(characterOrAnimator, seconds)
	if not Hitstop.Enabled or not IS_CLIENT then
		return
	end
	freezeAnimator(animatorOf(characterOrAnimator), seconds or Hitstop.Seconds.Payoff, true)
end

-- Freeze the attacker and every victim for the tier's time (client side; the server calls Confirm instead).
function Hitstop.Apply(attacker, victims, tier, payoff)
	local seconds = Hitstop.SecondsFor(tier, payoff)
	if attacker then
		Hitstop.Freeze(attacker, seconds, tier)
	end
	for _, v in ipairs(victims or {}) do
		Hitstop.Freeze(v, seconds, tier)
	end
	return seconds
end

-- ------------------------------------------------------------------------------------------------ network
local function remote(create)
	local r = ReplicatedStorage:FindFirstChild(Hitstop.REMOTE_NAME)
	if not r and create then
		r = Instance.new("RemoteEvent")
		r.Name = Hitstop.REMOTE_NAME
		r.Parent = ReplicatedStorage
	end
	return r
end

--[[ Confirm(attackerCharacter, victims, tier, payoff?) -> seconds   (server) a hit landed: every client freezes the
	attacker and the victims. Victims: a list of character models. ]]
function Hitstop.Confirm(attacker, victims, tier, payoff)
	local seconds = Hitstop.SecondsFor(tier, payoff)
	if IS_SERVER then
		local r = remote(true)
		r:FireAllClients(attacker, victims or {}, tier, payoff == true)
	else
		Hitstop.Apply(attacker, victims, tier, payoff)
	end
	return seconds
end

local started = false

--[[ Start(options?)   (client) options.Preview = true: also freeze on every Hitstop_ / Payoff marker of the
	local player's character as if it landed (test places only). ]]
function Hitstop.Start(options)
	if not IS_CLIENT or started then
		return
	end
	started = true
	options = options or {}
	task.spawn(function()
		local r = ReplicatedStorage:WaitForChild(Hitstop.REMOTE_NAME, 30)
		if r then
			r.OnClientEvent:Connect(function(attacker, victims, tier, payoff)
				if typeof(attacker) == "Instance" or attacker == nil then
					Hitstop.Apply(attacker, type(victims) == "table" and victims or {}, tostring(tier), payoff == true)
				end
			end)
		elseif not options.Preview then
			warn("[PowerHitstop] no " .. Hitstop.REMOTE_NAME .. " remote: call Hitstop.Confirm on the server once")
		end
	end)
	if options.Preview then
		local function hook(character)
			task.defer(function()
				local animator = animatorOf(character)
				if not animator or type(animator.MarkerReached) ~= "table" then
					return
				end
				animator.MarkerReached:Connect(function(_track, name)
					local tier = string.match(name, "^Hitstop_(%a+)$")
					if tier then
						Hitstop.Freeze(animator, Hitstop.SecondsFor(tier, false), tier)
					elseif name == "Payoff" then
						task.defer(Hitstop.Extend, animator, Hitstop.Seconds.Payoff * Hitstop.Scale)
					end
				end)
			end)
		end
		local lp = Players.LocalPlayer
		if lp then
			if lp.Character then
				hook(lp.Character)
			end
			lp.CharacterAdded:Connect(hook)
		end
	end
end

return Hitstop
