--[[
	AFTERSKY AnimationReplication (ModuleScript)

	Motor6D.Transform is local to each machine, so DataAnimator must run on every client. The server is the
	source of truth for WHAT each character is playing and broadcasts it; every client plays it locally.

	Server (a Script):
	  local Rep = require(ReplicatedStorage.AFTERSKY_Animations.AnimationReplication)
	  Rep.Server.Start({ Validate = function(player, name, opts) return true end })
	  Rep.Server.Play(character, "Sword_Heavy", { speed = 1.1 })      -- everyone plays it
	  Rep.Server.Stop(character, "Sword_Stance_Idle", 0.1)

	Client (a LocalScript, e.g. StarterPlayerScripts):
	  local Rep = require(ReplicatedStorage.AFTERSKY_Animations.AnimationReplication)
	  Rep.Client.Start()
	  local track = Rep.Client.PlayLocal("Sword_Light_1")   -- predicted locally at once, server relays to others
	  local anim = Rep.Client.GetAnimator(someCharacter)     -- the DataAnimator for any character

	Flow for the local player's own attacks (GDD 14.9: "Clients predict animations so input feels instant"):
	  client PlayLocal -> plays immediately -> FireServer("request") -> server Validate -> FireAllClients except
	  the requester. The server separately decides hits from marker times (DataAnimator.GetMarkerTimes) on its
	  own clock with lag compensation; client markers drive VFX/SFX only.
	Late joiners receive a snapshot of every looping / still-running animation.
	Remote clients start a received animation at the elapsed time (GetServerTimeNow) so they stay in sync.
]]

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local DataAnimator = require(script.Parent:WaitForChild("DataAnimator"))

local REMOTE_NAME = "AFTERSKY_AnimEvent"

local Rep = { Server = {}, Client = {} }

local function now()
	return workspace:GetServerTimeNow()
end

local function sanitize(opts)
	-- only plain values cross the network
	local out = {}
	if type(opts) == "table" then
		for _, k in ipairs({ "fadeTime", "weight", "speed", "priority", "mask", "looped", "fadeOut", "stance" }) do
			local v = opts[k]
			local tv = type(v)
			if tv == "number" or tv == "string" or tv == "boolean" then
				out[k] = v
			end
		end
	end
	return out
end

-- ================================================================================================ server
local active = {} -- [character] = { [name] = {opts=, start=, length=, loop=} }

local function remember(character, name, opts, start)
	local ok, anim = pcall(DataAnimator.Resolve, name)
	if not ok or not anim then
		return
	end
	active[character] = active[character] or {}
	active[character][name] = { opts = opts, start = start, length = anim.length or 0, loop = anim.loop == true }
end

local function remote()
	local r = ReplicatedStorage:FindFirstChild(REMOTE_NAME)
	if not r then
		r = Instance.new("RemoteEvent")
		r.Name = REMOTE_NAME
		r.Parent = ReplicatedStorage
	end
	return r
end

function Rep.Server.Start(options)
	assert(RunService:IsServer(), "AnimationReplication.Server.Start must run on the server")
	options = options or {}
	Rep.Server.Validate = options.Validate or function()
		return true
	end
	local r = remote()
	r.OnServerEvent:Connect(function(player, action, name, opts)
		local character = player.Character
		if not character or type(name) ~= "string" then
			return
		end
		if action == "request" then
			opts = sanitize(opts)
			if Rep.Server.Validate(player, name, opts) then
				Rep.Server.Play(character, name, opts, player)
			end
		elseif action == "stop" then
			Rep.Server.Stop(character, name, type(opts) == "number" and opts or nil, player)
		end
	end)
	Players.PlayerAdded:Connect(function(player)
		-- snapshot for late joiners
		task.defer(function()
			local t = now()
			for character, list in pairs(active) do
				if character.Parent then
					for name, info in pairs(list) do
						if info.loop or t - info.start < info.length then
							r:FireClient(player, "play", character, name, info.opts, info.start)
						end
					end
				else
					active[character] = nil
				end
			end
		end)
	end)
end

-- Broadcast a play. exceptPlayer (optional) already predicted it locally.
function Rep.Server.Play(character, name, opts, exceptPlayer)
	opts = sanitize(opts)
	local start = now()
	remember(character, name, opts, start)
	local r = remote()
	for _, player in ipairs(Players:GetPlayers()) do
		if player ~= exceptPlayer then
			r:FireClient(player, "play", character, name, opts, start)
		end
	end
end

function Rep.Server.Stop(character, name, fadeTime, exceptPlayer)
	if active[character] then
		active[character][name] = nil
	end
	local r = remote()
	for _, player in ipairs(Players:GetPlayers()) do
		if player ~= exceptPlayer then
			r:FireClient(player, "stop", character, name, fadeTime)
		end
	end
end

function Rep.Server.StopAll(character, fadeTime)
	active[character] = nil
	remote():FireAllClients("stopall", character, nil, fadeTime)
end

-- ================================================================================================ client
local animators = {} -- [character] = DataAnimator

function Rep.Client.GetAnimator(character)
	local a = animators[character]
	if a == nil and character and character.Parent then
		a = DataAnimator.new(character, Rep.Client.AnimatorOptions)
		animators[character] = a
		character.AncestryChanged:Connect(function(_, parent)
			if parent == nil and animators[character] then
				animators[character]:Destroy()
				animators[character] = nil
			end
		end)
	end
	return a
end

function Rep.Client.Start(options)
	assert(RunService:IsClient(), "AnimationReplication.Client.Start must run on a client")
	options = options or {}
	Rep.Client.AnimatorOptions = options.AnimatorOptions
	local r = ReplicatedStorage:WaitForChild(REMOTE_NAME)
	r.OnClientEvent:Connect(function(action, character, name, opts, start)
		if not character or not character.Parent then
			return
		end
		local animator = Rep.Client.GetAnimator(character)
		if not animator then
			return
		end
		if action == "play" then
			local ok, anim = pcall(DataAnimator.Resolve, name)
			if not ok then
				warn("[AnimationReplication] unknown animation " .. tostring(name))
				return
			end
			opts = opts or {}
			local elapsed = math.max(0, now() - (start or now())) * (opts.speed or 1)
			if not anim.loop and elapsed >= (anim.length or 0) then
				return -- already over
			end
			local o = {}
			for k, v in pairs(opts) do
				o[k] = v
			end
			o.timePosition = anim.loop and (elapsed % math.max(anim.length or 1, 1e-3)) or elapsed
			animator:Play(anim, o)
		elseif action == "stop" then
			animator:Stop(name, type(opts) == "number" and opts or nil)
		elseif action == "stopall" then
			animator:StopAll(type(opts) == "number" and opts or nil)
		end
	end)
end

-- Predict locally and ask the server to relay to everyone else.
function Rep.Client.PlayLocal(name, opts)
	local character = Players.LocalPlayer.Character
	local animator = character and Rep.Client.GetAnimator(character)
	if not animator then
		return nil
	end
	local track = animator:Play(name, opts)
	ReplicatedStorage:WaitForChild(REMOTE_NAME):FireServer("request", name, sanitize(opts))
	return track
end

function Rep.Client.StopLocal(name, fadeTime)
	local character = Players.LocalPlayer.Character
	local animator = character and animators[character]
	if animator then
		animator:Stop(name, fadeTime)
	end
	ReplicatedStorage:WaitForChild(REMOTE_NAME):FireServer("stop", name, fadeTime)
end

return Rep
