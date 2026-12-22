--[[
	AFTERSKY v5 PowerSFX (ModuleScript, ReplicatedStorage.AFTERSKY_Animations.PowerSFX)

	Plays the sound cue sheet (Spec/Powers_SFX.json, generated into PowerSFXMap) on the markers of the
	DataAnimator tracks every client already runs, like PowerVFX does for effects. Each clip lists its cues
	{ T, Sound, At }: when the track crosses marker At, Sound plays at the character.

	  local PowerSFX = require(ReplicatedStorage.AFTERSKY_Animations.PowerSFX)
	  PowerSFX.Assets["shared/impact_heavy"] = "rbxassetid://1234567890"   -- fill in as audio arrives
	  PowerSFX.Assets["musashi/bell"] = "rbxassetid://..."
	  PowerSFX.Start()                                         -- in a LocalScript

	  PowerSFX.PlayAt(character, "musashi/clack")             -- by hand (state sounds: a dial step, a stack)
	  PowerSFX.PlayUI("shared/recast_tick")                    -- 2D, local player only (recast window, UI)

	Contact sounds (cues on Hitstop_<Tier> and Payoff markers) play only when a hit lands: PowerSFX listens to
	PowerHitstop.OnLanded and plays the clip's impact on the first victim and its payoff sting on the attacker.
	A whiff keeps its swing and stays free of impact sounds.

	No audio ships yet: ids without an asset are skipped silently (PowerSFX.Debug = true prints them once).
	Sound ids: "shared/<name>" from the shared library, "<kit>/<name>" from each kit's palette
	(Spec/Ability_Upgrades.md lists every kit's palette).

	Groups (Map.Sounds[id].Group) set how far a sound carries:
	  telegraph  the warning before a big hit: loud, heard by enemies up to 60 studs away
	  swing      whooshes and movement, 40 studs
	  impact     hits, 50 studs
	  payoff     the kit's payoff sting, 60 studs
	  state      status changes, 35 studs
	  loop       beams and zones: loops until the clip's track stops (at most MaxLoop seconds)
	  voice      reserved (text cues only for now)

	Settings: Enabled, Volume, GroupVolume, GroupDistance, PitchJitter (random +-, so repeats don't sound copied),
	MaxDistance (skip cues farther than this from the camera), SoundGroup (a SoundGroup to route into), MaxLoop.
]]

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local SoundService = game:GetService("SoundService")
local Debris = game:GetService("Debris")

local Map = require(script.Parent:WaitForChild("PowerSFXMap"))
local DataAnimator = require(script.Parent:WaitForChild("DataAnimator"))

local PowerSFX = {}
PowerSFX.Map = Map
PowerSFX.Assets = {} -- [soundId] = "rbxassetid://..." (overrides Map.Sounds[id].Asset)
PowerSFX.Enabled = true
PowerSFX.Debug = false
PowerSFX.Volume = 0.8
PowerSFX.PitchJitter = 0.04
PowerSFX.MaxDistance = 250
PowerSFX.MaxLoop = 6
PowerSFX.SoundGroup = nil
PowerSFX.GroupVolume = {
	telegraph = 1.0, swing = 0.6, impact = 0.9, payoff = 1.0, state = 0.7, loop = 0.7, voice = 1.0,
}
PowerSFX.GroupDistance = {
	telegraph = 60, swing = 40, impact = 50, payoff = 60, state = 35, loop = 50, voice = 45,
}
-- UI sounds: only the local player hears them, flat (2D), and only for their own character.
PowerSFX.LocalOnly = { ["shared/recast_tick"] = true, ["shared/stage_cancel"] = true }

local IS_CLIENT = RunService:IsClient()

local warned = {}
local function debugOnce(key, msg)
	if PowerSFX.Debug and not warned[key] then
		warned[key] = true
		print("[PowerSFX] " .. msg)
	end
end

local function assetFor(id)
	local a = PowerSFX.Assets[id]
	if a and a ~= "" then
		return a
	end
	local info = Map.Sounds[id]
	if info and info.Asset and info.Asset ~= "" then
		return info.Asset
	end
	return nil
end

local function groupOf(id)
	local info = Map.Sounds[id]
	return info and info.Group or "swing"
end

local function rootOf(character)
	if not character then
		return nil
	end
	return character:FindFirstChild("HumanoidRootPart") or character.PrimaryPart
end

local function tooFar(part)
	local cam = workspace.CurrentCamera
	return cam and part and (cam.CFrame.Position - part.Position).Magnitude > PowerSFX.MaxDistance
end

local function newSound(id, parent)
	local asset = assetFor(id)
	if not asset then
		debugOnce(id, "no asset for " .. id .. " (skipped)")
		return nil
	end
	local group = groupOf(id)
	local s = Instance.new("Sound")
	s.Name = "SFX_" .. id
	s.SoundId = asset
	s.Volume = PowerSFX.Volume * (PowerSFX.GroupVolume[group] or 0.8)
	s.PlaybackSpeed = 1 + (math.random() * 2 - 1) * PowerSFX.PitchJitter
	s.RollOffMode = Enum.RollOffMode.InverseTapered
	s.RollOffMinDistance = 8
	s.RollOffMaxDistance = PowerSFX.GroupDistance[group] or 45
	if PowerSFX.SoundGroup then
		s.SoundGroup = PowerSFX.SoundGroup
	end
	s.Parent = parent
	return s, group
end

--[[ PlayAt(character | BasePart, soundId, opts?) -> Sound?   3D at the character's root (or the part).
	opts.Loop = true loops until opts.Track stops (or MaxLoop seconds). ]]
function PowerSFX.PlayAt(target, id, opts)
	if not IS_CLIENT or not PowerSFX.Enabled or type(id) ~= "string" then
		return nil
	end
	opts = opts or {}
	local part = target
	if typeof(target) == "Instance" and target:IsA("Model") then
		part = rootOf(target)
	end
	if typeof(part) ~= "Instance" or not part:IsA("BasePart") or tooFar(part) then
		return nil
	end
	if PowerSFX.LocalOnly[id] then
		local lp = Players.LocalPlayer
		if not lp or not lp.Character or not part:IsDescendantOf(lp.Character) then
			return nil
		end
		return PowerSFX.PlayUI(id)
	end
	local s, group = newSound(id, part)
	if not s then
		return nil
	end
	if group == "loop" or opts.Loop then
		s.Looped = true
		s:Play()
		local track = opts.Track
		local t0 = os.clock()
		local conn
		conn = RunService.Heartbeat:Connect(function()
			local stop = os.clock() - t0 > PowerSFX.MaxLoop or not s.Parent
			if track and (track.IsPlaying == false or track.Stopping == true) then
				stop = true
			end
			if stop then
				conn:Disconnect()
				s:Stop()
				s:Destroy()
			end
		end)
	else
		s:Play()
		Debris:AddItem(s, 8)
	end
	return s
end

-- PlayUI(soundId) -> Sound?   flat 2D, for this client only.
function PowerSFX.PlayUI(id)
	if not IS_CLIENT or not PowerSFX.Enabled then
		return nil
	end
	local asset = assetFor(id)
	if not asset then
		debugOnce(id, "no asset for " .. id .. " (skipped)")
		return nil
	end
	local s = Instance.new("Sound")
	s.Name = "SFX_" .. id
	s.SoundId = asset
	s.Volume = PowerSFX.Volume * 0.6
	if PowerSFX.SoundGroup then
		s.SoundGroup = PowerSFX.SoundGroup
	end
	s.Parent = SoundService
	s:Play()
	Debris:AddItem(s, 4)
	return s
end

-- ------------------------------------------------------------------------------------------------ auto mode
local byClip = {} -- [clipName] = { [marker] = { sound ids } } (built on first use)

local function cuesFor(clipName)
	local c = byClip[clipName]
	if c == nil then
		c = false
		local list = Map.ForClip(clipName)
		if list then
			c = {}
			for _, cue in ipairs(list) do
				local at = cue.At
				c[at] = c[at] or {}
				local seen = false
				for _, s in ipairs(c[at]) do
					if s == cue.Sound then
						seen = true
						break
					end
				end
				if not seen then
					table.insert(c[at], cue.Sound)
				end
			end
		end
		byClip[clipName] = c
	end
	return c or nil
end

local attached = setmetatable({}, { __mode = "k" })

local function onMarker(animator, track, markerName)
	if not PowerSFX.Enabled or type(track) ~= "table" then
		return
	end
	local anim = track.Animation
	local clipName = (type(anim) == "table" and anim.name) or track.Name
	if type(clipName) ~= "string" then
		return
	end
	if markerName == "Payoff" or string.sub(markerName, 1, 8) == "Hitstop_" then
		return -- contact: PowerSFX.Contact plays these when the hit lands
	end
	local cues = cuesFor(clipName)
	local list = cues and cues[markerName]
	local character = animator.Character
	if not list or not character or not character.Parent then
		return
	end
	for _, id in ipairs(list) do
		PowerSFX.PlayAt(character, id, { Track = track })
	end
end

--[[ Contact(attacker, victims, tier, payoff, clipName)   a hit landed (called through PowerHitstop.OnLanded): the
	clip's sounds on Hitstop_<tier> at the first victim (else the attacker), its Payoff sounds at the attacker. ]]
function PowerSFX.Contact(attacker, victims, tier, payoff, clipName)
	local cues = clipName and cuesFor(clipName) or {}
	local at = (victims and victims[1]) or attacker
	if tier and at then
		for _, id in ipairs(cues["Hitstop_" .. tier] or { "shared/impact_" .. string.lower(tier) }) do
			PowerSFX.PlayAt(at, id)
		end
	end
	if payoff and attacker then
		for _, id in ipairs(cues.Payoff or { "shared/payoff" }) do
			PowerSFX.PlayAt(attacker, id)
		end
	end
end

function PowerSFX.Attach(animator)
	if not IS_CLIENT or type(animator) ~= "table" or type(animator.MarkerReached) ~= "table" then
		return false
	end
	if attached[animator] then
		return true
	end
	attached[animator] = animator.MarkerReached:Connect(function(track, name)
		local ok, err = pcall(onMarker, animator, track, name)
		if not ok then
			debugOnce("marker", "marker handler failed: " .. tostring(err))
		end
	end)
	return true
end

function PowerSFX.Detach(animator)
	local conn = attached[animator]
	if conn then
		attached[animator] = nil
		pcall(function()
			conn:Disconnect()
		end)
	end
end

local started = false

-- Start(): attach to every player's character animator (via AnimationReplication) now and on respawn, and to
-- animators made later with DataAnimator.new (NPCs).
function PowerSFX.Start()
	if not IS_CLIENT or started then
		return
	end
	started = true
	local hs = script.Parent:FindFirstChild("PowerHitstop")
	if hs then
		local ok, Hitstop = pcall(require, hs)
		if ok then
			Hitstop.OnLanded(PowerSFX.Contact)
		end
	end
	local Rep = nil
	local m = script.Parent:FindFirstChild("AnimationReplication")
	if m then
		local ok, res = pcall(require, m)
		if ok then
			Rep = res
		end
	end
	local newAnimator = DataAnimator.new
	DataAnimator.new = function(character, animatorOptions)
		local a = newAnimator(character, animatorOptions)
		if a then
			PowerSFX.Attach(a)
		end
		return a
	end
	local function onCharacter(character)
		task.defer(function()
			if Rep and Rep.Client and Rep.Client.GetAnimator and character.Parent then
				local a = Rep.Client.GetAnimator(character)
				if a then
					PowerSFX.Attach(a)
				end
			end
		end)
	end
	local function onPlayer(player)
		if player.Character then
			onCharacter(player.Character)
		end
		player.CharacterAdded:Connect(onCharacter)
	end
	for _, player in ipairs(Players:GetPlayers()) do
		onPlayer(player)
	end
	Players.PlayerAdded:Connect(onPlayer)
end

return PowerSFX
