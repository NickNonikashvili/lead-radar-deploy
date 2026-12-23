--[[
	AFTERSKY v5 PowerVFX (ModuleScript, ReplicatedStorage.AFTERSKY_Animations.PowerVFX)

	Client-side particles and effects for the constellation powers. Plays the generated recipes in PowerVFXMap
	(Spec/Powers_VFX.md: one recipe per ability, a list of layers, each an effect type `fx` fired on an animation
	marker `at`) on the markers of the DataAnimator tracks that every client already runs for every character.
	Animations replicate, so the effects show for everyone without any extra networking.

	  local PowerVFX = require(ReplicatedStorage.AFTERSKY_Animations.PowerVFX)
	  PowerVFX.Start()                                         -- in a LocalScript (e.g. StarterPlayerScripts)

	Auto mode: Start(options) attaches to the DataAnimator of every player's character (now and on CharacterAdded)
	and to every animator later made by DataAnimator.new or fetched through AnimationReplication.Client.GetAnimator
	(e.g. NPCs the server animates). options.HookAnimators = false skips those two hooks; AttachCharacter(model)
	adds a character by hand. On a marker, Map.ForClip(track.Animation.name) gives the recipe and every layer whose
	`at` is that marker is spawned after its `delay`. A *_Charge clip starts its Hold layers once, on the first
	VFX_ChargeLoop, and keeps them until the track stops. options.GetTarget(character, kitName, key, phase) may
	return a Vector3 to aim shots; otherwise the root's look vector is used.

	Manual mode (no markers needed; times come from the clip's markers, opts.MarkerTimes, or defaults):
	  PowerVFX.Play(character, "Joan of Arc", "Z", { Target = mouse.Hit.Position })
	  PowerVFX.Play(character, "Musashi", "M1", { Hit = 3 })
	  local hold = PowerVFX.Play(character, "Tesla", "X", { Phase = "Charge" })   -- hold.Stop() on key-up
	  PowerVFX.PlayLayer(character, { fx = "slash", radius = 8, arc = 180, tilt = 20 }, recipe)
	  PowerVFX.StopAura(character)                             -- ends an Awakening aura (persist = true)
	  PowerVFX.Clear(character)                                -- or PowerVFX.Clear() for everything

	Game-code helpers (generated data; PowerVFX itself never moves characters or applies hits):
	  PowerVFX.GetStrike("Musashi", "Z")       -- { at, times, shape = cone|line|circle|point, reach/radius/angle/
	                                            --   width/centre, knock = back|up|down|pull|none, power }
	  PowerVFX.GetStrike("Musashi", "M1", 5)   -- one hit of the M1 string
	  PowerVFX.GetStrike("Musashi", "Z", nil, "Release")   -- the hold version's hit timing
	  PowerVFX.GetMotion("Musashi", "X")       -- { type = dash|teleport|leap|hop|rise, from, to, dist, height, ... }
	  PowerVFX.GetMotion("Musashi", "X", "Release")   -- v5: how the hold version moves the caster
	  PowerVFX.GetStageStrike("Musashi", "X", 2)   -- v5: the hits of stage 2 (the recast) of a multi-stage move
	  PowerVFX.GetStageMotion("Musashi", "V", 2)   -- v5: how stage 2 moves the caster
	  PowerVFX.SetPaletteOverride(character, { main = Color3.fromRGB(60, 140, 255) })   -- v5: a kit state's colour
	                                            --   (Musashi's lit ring); nil clears it

	v5 clips: stage clips (<Kit>_<Key>_S<i>) fire the move's own Layers on their markers; variant clips
	(<Kit>_<Key>_<Variant>) and extra clips (M1 holds, passives, forms) have their own recipes. A landed
	payoff (PowerHitstop.Confirm with payoff = true) flashes a white outline on the caster (Highlights setting). Hitstop and sound are separate modules:
	PowerHitstop.lua and PowerSFX.lua.
	  PowerVFX.HitSpark(hitPos, PowerVFX.Map.Get("Musashi", "Z"))   -- small impact burst where a target was hit

	Effect types (PowerVFX.FX): charge, projectile, beam, cone, slash (`fly` = the crescent travels forward), ring,
	pillar, zone, shield, aura, burst, trail, tether, summon, meteor, lightning, cracks, debris, spikes, cyclone, and
	from recipes v2: hero = one big set-piece per ability (shape serpent / bird / beast / giant (species avatar = a
	giant copy of the caster mirroring their pose) / hand / eye / blade / meteor / rain / wave / tornado / storm /
	army / wings / cage / chains / tree / wall / tower / emblem / orb, plus species, size, dist, strike; unknown
	shapes draw a sigil), lift (debris and motes rising during a gather), rays (god-ray shafts from the sky) and
	field (lingering aftermath styled by the recipe's Element). Screen layers: flash, darken, shake.

	Settings: Quality (0..1, part and particle counts), Scale (size multiplier for radius / size / width /
	height; reach such as dist, range and length is kept so effects line up with hitboxes), MaxDistance (skip
	effects farther from the camera), Textures (motif -> texture), ElementTextures (element -> texture),
	MaxPartsPerLayer, MaxPartsPerHero (hero set-pieces), ScreenEffects (flash / darken / shake on this screen),
	Highlights (aura and avatar outlines), Enabled.
	Only built-in content is used: Neon / ForceField parts, WedgeParts, rbxasset://textures/particles/*, Trails,
	Beams, PointLights, ColorCorrectionEffects and a ScreenGui. Every part lives in workspace.PowerVFX.
]]

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local Debris = game:GetService("Debris")

local Map = require(script.Parent:WaitForChild("PowerVFXMap"))
local DataAnimator = require(script.Parent:WaitForChild("DataAnimator"))

local IS_CLIENT = RunService:IsClient()

local PowerVFX = {}
PowerVFX.Map = Map

-- ------------------------------------------------------------------------------------------------- settings
PowerVFX.Enabled = true
PowerVFX.Quality = 1 -- 0..1: multiplies particle and part counts
PowerVFX.Scale = 1 -- multiplies sizes (radius, size, width, height)
PowerVFX.MaxDistance = 400 -- effects whose character is farther than this from the camera are skipped
PowerVFX.MaxPartsPerLayer = 40
PowerVFX.MaxPartsPerHero = 64 -- part budget of one hero set-piece (fx = "hero")
PowerVFX.ScreenEffects = true
PowerVFX.Highlights = true
PowerVFX.ShakeScale = 1 -- 0..1: camera shake strength (the player's setting)
PowerVFX.FlashScale = 1 -- 0..1: strength of full-screen flashes (the "Reduce flashes" setting)
PowerVFX.OthersQuality = 1 -- 0..1: extra multiplier on Quality for other characters' effects

local P = "rbxasset://textures/particles/"
local TEX = {
	sparkles = P .. "sparkles_main.dds",
	fire = P .. "fire_main.dds",
	sparks = P .. "fire_sparks_main.dds",
	smoke = P .. "smoke_main.dds",
	core = P .. "explosion01_core_main.dds",
	shockwave = P .. "explosion01_shockwave_main.dds",
	puff = P .. "explosion01_smoke_main.dds",
	implosion = P .. "explosion01_implosion_main.dds",
	glow = P .. "forcefield_glow_main.dds",
	vortex = P .. "forcefield_vortex_main.dds",
}
PowerVFX.BuiltinTextures = TEX

-- Swap any of these for your own texture ids.
PowerVFX.Textures = {
	leaf = TEX.sparkles, petal = TEX.sparkles, feather = TEX.sparks, coin = TEX.sparkles, note = TEX.glow,
	snow = TEX.sparkles, shard = TEX.sparks, ember = TEX.sparks, spark = TEX.sparks, star = TEX.sparkles,
	glyph = TEX.glow, bolt = TEX.sparks, drop = TEX.glow, bubble = TEX.glow, ink = TEX.smoke,
	card = TEX.sparkles, rock = TEX.puff, dust = TEX.puff, smoke = TEX.smoke,
}
PowerVFX.ElementTextures = {
	fire = TEX.fire, lightning = TEX.sparks, ice = TEX.sparkles, water = TEX.glow, wind = TEX.vortex,
	earth = TEX.puff, shadow = TEX.smoke, light = TEX.sparkles, nature = TEX.sparkles, wealth = TEX.sparkles,
	sound = TEX.shockwave, venom = TEX.smoke, mist = TEX.smoke, arcane = TEX.vortex,
}

-- How each motif's particles look and move. shape: the chunk used for part sprays (chunk = false: particles
-- only); glow: LightEmission; grav: up-acceleration in studs/s^2; spin: degrees/s; solid: dull, non-glowing.
local MOTIF = {
	leaf = { shape = "flat", glow = 0.6, grav = -6, drag = 2, spin = 180, size = 0.8, life = 1.2 },
	petal = { shape = "flat", glow = 0.7, grav = -4, drag = 2.5, spin = 160, size = 0.7, life = 1.3 },
	feather = { shape = "blade", glow = 0.6, grav = -3, drag = 3, spin = 90, size = 0.9, life = 1.4 },
	coin = { shape = "coin", glow = 0.9, grav = -40, drag = 0.5, spin = 400, size = 0.6, life = 1 },
	note = { shape = "ball", glow = 1, grav = 4, drag = 2, spin = 40, size = 0.7, life = 1.2 },
	snow = { shape = "diamond", glow = 0.8, grav = -3, drag = 1.5, spin = 90, size = 0.5, life = 1.4 },
	shard = { shape = "blade", glow = 1, grav = -30, drag = 1, spin = 300, size = 0.7, life = 0.9 },
	ember = { shape = "ball", glow = 1, grav = 10, drag = 1.5, spin = 0, size = 0.45, life = 1.1 },
	spark = { shape = "streak", glow = 1, grav = -8, drag = 3, spin = 0, size = 0.4, life = 0.6 },
	star = { shape = "diamond", glow = 1, grav = 0, drag = 3, spin = 120, size = 0.8, life = 1 },
	glyph = { shape = "flat", glow = 1, grav = 3, drag = 3, spin = 60, size = 0.8, life = 1.2 },
	bolt = { shape = "streak", glow = 1, grav = 0, drag = 4, spin = 0, size = 0.5, life = 0.45 },
	drop = { shape = "ball", glow = 0.6, grav = -35, drag = 0.5, spin = 0, size = 0.5, life = 0.9 },
	bubble = { shape = "ball", glow = 0.5, grav = 5, drag = 2, spin = 0, size = 0.7, life = 1.3 },
	ink = { shape = "ball", glow = 0, grav = -2, drag = 3, spin = 30, size = 1.3, life = 1.1, dark = true },
	card = { shape = "flat", glow = 0.6, grav = -10, drag = 2, spin = 360, size = 0.8, life = 1.1 },
	rock = { shape = "block", glow = 0, grav = -50, drag = 0.3, spin = 200, size = 0.8, life = 1, solid = true },
	dust = { shape = "ball", glow = 0, grav = 1, drag = 4, spin = 20, size = 1.8, life = 1.3, solid = true,
		chunk = false },
	smoke = { shape = "ball", glow = 0.1, grav = 2, drag = 3, spin = 30, size = 1.8, life = 1.4, solid = true,
		chunk = false },
}

-- Element behaviour for flames, auras, swirls and charge particles.
local ELEMENT = {
	fire = { rise = 14, drag = 1, life = 0.55, glow = 1, spin = 90, size = 1.2 },
	lightning = { rise = 2, drag = 6, life = 0.25, glow = 1, spin = 0, size = 0.8 },
	ice = { rise = 1.5, drag = 2, life = 0.9, glow = 0.9, spin = 40, size = 0.7 },
	water = { rise = 3, drag = 2, life = 0.8, glow = 0.7, spin = 60, size = 0.9 },
	wind = { rise = 6, drag = 1.5, life = 0.6, glow = 0.6, spin = 240, size = 1.1 },
	earth = { rise = 2, drag = 2, life = 0.8, glow = 0.3, spin = 30, size = 1.1 },
	shadow = { rise = 5, drag = 1.5, life = 0.8, glow = 0.4, spin = 40, size = 1.3 },
	light = { rise = 6, drag = 1.5, life = 0.7, glow = 1, spin = 60, size = 0.9 },
	nature = { rise = 3, drag = 2, life = 0.9, glow = 0.8, spin = 120, size = 0.8 },
	wealth = { rise = 4, drag = 2, life = 0.8, glow = 1, spin = 90, size = 0.8 },
	sound = { rise = 3, drag = 2, life = 0.6, glow = 1, spin = 0, size = 1.4 },
	venom = { rise = 3, drag = 2, life = 0.9, glow = 0.6, spin = 40, size = 1.2 },
	mist = { rise = 1.5, drag = 3, life = 1.2, glow = 0.3, spin = 30, size = 1.6 },
	arcane = { rise = 4, drag = 2, life = 0.8, glow = 1, spin = 180, size = 1 },
}

local C = Color3.fromRGB
local DEFAULT_PALETTE = {
	main = C(120, 200, 255), second = C(255, 200, 80), accent = C(255, 168, 40),
	rim = C(240, 240, 255), core = C(250, 252, 255), dark = C(14, 12, 20),
}
local DEFAULT_RECIPE = { Name = "Test", Element = "light", Motif = "spark", Motif2 = "star", Inverted = false,
	Seed = 1, Palette = DEFAULT_PALETTE, Layers = {} }
PowerVFX.DefaultRecipe = DEFAULT_RECIPE

-- Marker times used by Play when a clip cannot be resolved.
local DEFAULT_TIMES = {
	VFX_Windup = 0, VFX_Guard = 0, VFX_Vanish = 0, VFX_Mount = 0, SFX_Jump = 0.1, Teleport = 0.15,
	VFX_Appear = 0.25, VFX_Grab = 0.3, HitStart = 0.3, Release = 0.3, VFX_Impact = 0.35, VFX_Erupt = 0.4,
	VFX_Aura = 0.4, HitEnd = 0.55, VFX_Transform = 0.6, VFX_Dismount = 1, VFX_Gather = 1.3, VFX_Awaken = 1.25,
	VFX_Ultimate = 1.5,
}

-- -------------------------------------------------------------------------------------------------- helpers
local WHITE = Color3.new(1, 1, 1)
local BLACK = Color3.new(0, 0, 0)
local UP = Vector3.new(0, 1, 0)
local ZERO = Vector3.new(0, 0, 0)
local TAU = math.pi * 2
local CYL_UP = CFrame.Angles(0, 0, math.pi / 2) -- a Cylinder's axis (X) pointing up
local CYL_FWD = CFrame.Angles(0, math.pi / 2, 0) -- a Cylinder's axis (X) pointing along the look vector

local function clamp(x, a, b)
	if x < a then
		return a
	end
	if x > b then
		return b
	end
	return x
end

local function lerp(a, b, t)
	return a + (b - a) * t
end

local function easeOut(x)
	x = clamp(x, 0, 1)
	return 1 - (1 - x) * (1 - x) * (1 - x)
end

local function easeIn(x)
	x = clamp(x, 0, 1)
	return x * x
end

local function backOut(x)
	x = clamp(x, 0, 1)
	local y = x - 1
	return 1 + 2.70158 * y * y * y + 1.70158 * y * y
end

local function V(x, y, z)
	return Vector3.new(math.max(x, 0.05), math.max(y, 0.05), math.max(z, 0.05))
end

local function V1(d)
	return V(d, d, d)
end

local function flat(v)
	local f = Vector3.new(v.X, 0, v.Z)
	if f.Magnitude < 1e-3 then
		return nil
	end
	return f.Unit
end

-- NumberSequence from { {time, value}, ... } (times 0..1).
local function seq(points)
	local kps = {}
	for i, p in ipairs(points) do
		kps[i] = NumberSequenceKeypoint.new(p[1], math.max(p[2], 0))
	end
	return NumberSequence.new(kps)
end

local function cseq(a, b)
	return ColorSequence.new(a, b or a)
end

local function nrange(a, b)
	b = b or a
	return NumberRange.new(math.min(a, b), math.max(a, b))
end

local function scaled(v)
	return (tonumber(v) or 0) * (tonumber(PowerVFX.Scale) or 1)
end

local layerQuality = 1 -- set while an effect of one character is being built or stepped
local function quality()
	return clamp((tonumber(PowerVFX.Quality) or 1) * layerQuality, 0, 1)
end

local function qualityFor(character)
	local me = Players.LocalPlayer
	if me and character and character == me.Character then
		return 1
	end
	return clamp(tonumber(PowerVFX.OthersQuality) or 1, 0, 1)
end

local function qcount(n, minimum)
	return math.max(minimum or 0, math.floor((n or 0) * quality() + 0.5))
end

local function motifTexture(motif)
	return (PowerVFX.Textures and PowerVFX.Textures[motif]) or TEX.sparkles
end

local function elementTexture(element)
	return (PowerVFX.ElementTextures and PowerVFX.ElementTextures[element]) or TEX.sparkles
end

local warned = {}
local function warnOnce(key, msg)
	if not warned[key] then
		warned[key] = true
		warn("[PowerVFX] " .. msg)
	end
end

-- ----------------------------------------------------------------------- effect folder, handles, frame jobs
local rootFolder = nil
local function effectsRoot()
	if rootFolder and rootFolder.Parent then
		return rootFolder
	end
	local existing = workspace:FindFirstChild("PowerVFX")
	if existing and existing:IsA("Folder") then
		rootFolder = existing
	else
		rootFolder = Instance.new("Folder")
		rootFolder.Name = "PowerVFX"
		rootFolder.Archivable = false
		rootFolder.Parent = workspace
	end
	return rootFolder
end

local owned = {} -- [character or false] = { [handle] = true }
local auras = {} -- [character] = { [handle] = true }   persist auras
local knownCharacters = setmetatable({}, { __mode = "k" })

-- One spawned layer: a Folder of instances plus its scheduled threads and release callbacks.
local function newHandle(character, name)
	local folder = Instance.new("Folder")
	folder.Name = name or "Effect"
	folder.Parent = effectsRoot()
	local h = { Character = character, Folder = folder, Dead = false, Releasing = false, OnRelease = {}, Threads = {},
		Quality = qualityFor(character) }
	local key = character or false
	owned[key] = owned[key] or {}
	owned[key][h] = true
	return h
end

local function killHandle(h)
	if h.Dead then
		return
	end
	h.Dead = true
	local key = h.Character or false
	if owned[key] then
		owned[key][h] = nil
		if next(owned[key]) == nil then
			owned[key] = nil
		end
	end
	if h.Character and auras[h.Character] then
		auras[h.Character][h] = nil
	end
	for _, th in ipairs(h.Threads) do
		if th ~= coroutine.running() then
			pcall(task.cancel, th)
		end
	end
	h.Threads = {}
	h.Folder:Destroy()
end

-- Graceful end for looping / lasting layers: fade, then destroy.
local function releaseHandle(h, fade)
	if h.Dead or h.Releasing then
		return
	end
	h.Releasing = true
	fade = tonumber(fade) or 0.25
	for _, fn in ipairs(h.OnRelease) do
		local ok, err = pcall(fn, fade)
		if not ok then
			warnOnce("release", "release failed: " .. tostring(err))
		end
	end
	task.delay(fade + 0.05, killHandle, h)
end

local jobs = {}
local jobConn = nil

local function runJobs(dt)
	for i = #jobs, 1, -1 do
		local job = jobs[i]
		local keep = false
		if job and not job.handle.Dead then
			job.t = job.t + dt
			layerQuality = job.handle.Quality or 1
			local ok, res = pcall(job.fn, job.t, dt)
			layerQuality = 1
			if ok then
				keep = res ~= false
			else
				warnOnce("step:" .. tostring(job.tag), tostring(job.tag) .. " step failed: " .. tostring(res))
			end
		end
		if not keep then
			table.remove(jobs, i)
		end
	end
	if #jobs == 0 and jobConn then
		jobConn:Disconnect()
		jobConn = nil
	end
end

-- fn(elapsed, dt) runs every Heartbeat until it returns false or its handle dies.
local function addJob(handle, fn, tag)
	table.insert(jobs, { handle = handle, fn = fn, t = 0, tag = tag })
	if not jobConn then
		jobConn = RunService.Heartbeat:Connect(runJobs)
	end
end

-- -------------------------------------------------------------------------------------------------- anchors
local function rootPart(character)
	if not character then
		return nil
	end
	local r = character:FindFirstChild("HumanoidRootPart")
	if r and r:IsA("BasePart") then
		return r
	end
	return character.PrimaryPart or character:FindFirstChild("Torso") or character:FindFirstChild("UpperTorso")
		or character:FindFirstChildWhichIsA("BasePart")
end

local function humanoidOf(character)
	return character and character:FindFirstChildOfClass("Humanoid")
end

local rayParams = RaycastParams.new()
local rayStamp = -1
local function groundParams()
	local now = os.clock()
	if now - rayStamp > 0.5 then
		rayStamp = now
		local list = { effectsRoot() }
		for _, p in ipairs(Players:GetPlayers()) do
			if p.Character then
				table.insert(list, p.Character)
			end
		end
		for character in pairs(knownCharacters) do
			if character.Parent then
				table.insert(list, character)
			end
		end
		if workspace.CurrentCamera then
			table.insert(list, workspace.CurrentCamera)
		end
		rayParams.FilterType = Enum.RaycastFilterType.Exclude
		rayParams.FilterDescendantsInstances = list
	end
	return rayParams
end

local function groundBelow(origin, depth)
	local res = workspace:Raycast(origin, Vector3.new(0, -depth, 0), groundParams())
	if res then
		return res.Position, res
	end
	return nil, nil
end

local function groundAt(pos, depth)
	local hit = groundBelow(pos + UP * 4, (depth or 20) + 4)
	return hit or pos
end

-- Ground under the root (raycast excluding characters); falls back to HipHeight below the root.
local function feetPos(character)
	local root = rootPart(character)
	if not root then
		return nil
	end
	local hum = humanoidOf(character)
	local hip = 2
	if hum and hum.RigType == Enum.HumanoidRigType.R15 then
		hip = hum.HipHeight
	end
	local drop = hip + root.Size.Y * 0.5
	local hit = groundBelow(root.Position, drop + 40)
	return hit or (root.Position - UP * drop)
end

local function frontPos(character, dist, forward)
	local feet = feetPos(character)
	if not feet then
		return nil
	end
	local p = feet + forward * dist
	return (groundBelow(p + UP * 10, 40)) or p
end

local function facingOf(character, opts)
	local root = rootPart(character)
	if root and opts and typeof(opts.Target) == "Vector3" then
		local d = flat(opts.Target - root.Position)
		if d then
			return d
		end
	end
	return (root and flat(root.CFrame.LookVector)) or Vector3.new(0, 0, -1)
end

local function frameAt(pos, forward)
	return CFrame.lookAt(pos, pos + forward)
end

local function handPart(character, side)
	local p = character:FindFirstChild(side .. "Hand")
	if p and p:IsA("BasePart") then
		return p, false
	end
	p = character:FindFirstChild(side .. " Arm")
	if p and p:IsA("BasePart") then
		return p, true
	end
	return nil, false
end

local function handPos(part, isR6)
	if isR6 then
		return (part.CFrame * CFrame.new(0, -part.Size.Y * 0.5 + 0.15, 0)).Position
	end
	return part.Position
end

-- Far end of a Tool Handle along its longest axis (the end away from the hand).
local function handleTip(handle, hand, handR6)
	local s, cf = handle.Size, handle.CFrame
	local axis, half
	if s.X >= s.Y and s.X >= s.Z then
		axis, half = cf.RightVector, s.X * 0.5
	elseif s.Y >= s.Z then
		axis, half = cf.UpVector, s.Y * 0.5
	else
		axis, half = cf.LookVector, s.Z * 0.5
	end
	local a, b = cf.Position + axis * half, cf.Position - axis * half
	if hand then
		local hp = handPos(hand, handR6)
		if (b - hp).Magnitude > (a - hp).Magnitude then
			return b
		end
	end
	return a
end

-- Weapon tip: Attachment "Tip" in an equipped Tool, else the Tool Handle's far end, else any "Tip" on the body.
local function tipSource(character)
	local hand, r6 = handPart(character, "Right")
	local tool = character:FindFirstChildOfClass("Tool")
	if tool then
		local tip = tool:FindFirstChild("Tip", true)
		if tip and tip:IsA("Attachment") then
			return function()
				return tip.WorldPosition
			end
		end
		local handle = tool:FindFirstChild("Handle")
		if handle and handle:IsA("BasePart") then
			return function()
				return handleTip(handle, hand, r6)
			end
		end
	end
	local tip = character:FindFirstChild("Tip", true)
	if tip and tip:IsA("Attachment") then
		return function()
			return tip.WorldPosition
		end
	end
	return nil
end

-- Returns a function giving the anchor's CFrame (position + flat facing). Body anchors follow the body;
-- ground anchors (feet, front) are fixed where the layer spawned.
local function anchorGetter(character, name, layer, forward)
	local root = rootPart(character)
	if name == "hand_r" or name == "hand_l" then
		local side = "Right"
		if name == "hand_l" then
			side = "Left"
		end
		local part, r6 = handPart(character, side)
		if part then
			return function()
				return frameAt(handPos(part, r6), forward)
			end
		end
	elseif name == "hands" then
		local a, ar6 = handPart(character, "Right")
		local b, br6 = handPart(character, "Left")
		if a and b then
			return function()
				return frameAt((handPos(a, ar6) + handPos(b, br6)) * 0.5, forward)
			end
		elseif a or b then
			local p, r6 = a or b, ar6 or br6
			return function()
				return frameAt(handPos(p, r6), forward)
			end
		end
	elseif name == "tip" then
		local src = tipSource(character)
		if src then
			return function()
				return frameAt(src(), forward)
			end
		end
		return anchorGetter(character, "hand_r", layer, forward)
	elseif name == "head" then
		local head = character:FindFirstChild("Head")
		if head and head:IsA("BasePart") then
			return function()
				return frameAt(head.Position, forward)
			end
		end
	elseif name == "feet" then
		local p = feetPos(character)
		if p then
			local cf = frameAt(p, forward)
			return function()
				return cf
			end
		end
	elseif name == "front" then
		local p = frontPos(character, tonumber(layer.dist) or 6, forward)
		if p then
			local cf = frameAt(p, forward)
			return function()
				return cf
			end
		end
	end
	if root then
		return function()
			return frameAt(root.Position, flat(root.CFrame.LookVector) or forward)
		end
	end
	local cf = CFrame.new()
	return function()
		return cf
	end
end

-- ---------------------------------------------------------------------------------------------------- style
-- Colours for one layer. Inverted recipes (the ??? kit, black-first descriptions) draw dark, non-glowing
-- bodies with a thin bright rim in the palette's rim colour.
local function makeStyle(recipe, colorKey)
	local pal = recipe.Palette or DEFAULT_PALETTE
	local main = pal.main or DEFAULT_PALETTE.main
	local color = pal[colorKey or "main"] or main
	if colorKey == "core" then
		color = main:Lerp(pal.core or WHITE, 0.4)
	end
	local st = { color = color, inverted = recipe.Inverted == true }
	if st.inverted then
		st.body = pal.dark or DEFAULT_PALETTE.dark
		st.core = st.body:Lerp(BLACK, 0.5)
		st.rim = pal.rim or main
		st.light = st.rim
		st.material = Enum.Material.SmoothPlastic
		st.glow = 0
	else
		st.body = color
		st.core = (pal.core or WHITE):Lerp(WHITE, 0.55)
		st.rim = color:Lerp(WHITE, 0.35)
		st.light = color
		st.material = Enum.Material.Neon
		st.glow = 1
	end
	return st
end

-- -------------------------------------------------------------------------------------------- layer context
local Ctx = {}
Ctx.__index = Ctx

-- Reserve up to n parts (scaled by Quality) from this layer's part budget.
function Ctx:take(n, minimum)
	local want = qcount(n, minimum)
	if want > self.budget then
		want = math.max(self.budget, 0)
	end
	self.budget = self.budget - want
	return want
end

function Ctx:part(shape, size, cf, color, material, transparency)
	local p
	if shape == "Wedge" then
		p = Instance.new("WedgePart")
	else
		p = Instance.new("Part")
		if shape == "Ball" then
			p.Shape = Enum.PartType.Ball
		elseif shape == "Cylinder" then
			p.Shape = Enum.PartType.Cylinder
		end
	end
	p.Name = shape or "Block"
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
	p.Massless = true
	p.Locked = true
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Material = material or Enum.Material.Neon
	p.Color = color or WHITE
	p.Transparency = transparency or 0
	p.Size = size
	p.CFrame = cf
	p.Parent = self.folder
	return p
end

-- Invisible part that carries emitters, attachments and lights.
function Ctx:host(cf, size)
	return self:part("Block", size or V1(0.2), cf, WHITE, Enum.Material.SmoothPlastic, 1)
end

function Ctx:emitter(parent, o)
	local e = Instance.new("ParticleEmitter")
	e.Texture = o.texture or TEX.sparkles
	e.Color = o.colorSeq or cseq(o.color or self.st.color, o.color2)
	e.LightEmission = o.glow or 1
	e.LightInfluence = 0
	e.Size = o.size or seq({ { 0, 1 }, { 1, 0 } })
	e.Transparency = o.transparency or seq({ { 0, 0 }, { 0.7, 0.25 }, { 1, 1 } })
	e.Lifetime = o.lifetime or nrange(0.4, 0.7)
	e.Speed = o.speed or nrange(4, 8)
	e.SpreadAngle = o.spread or Vector2.new(180, 180)
	e.Acceleration = o.accel or ZERO
	e.Drag = o.drag or 0
	e.Rotation = nrange(0, 360)
	e.RotSpeed = o.rotSpeed or nrange(0)
	e.EmissionDirection = o.direction or Enum.NormalId.Top
	e.ZOffset = o.zoffset or 0
	e.LockedToPart = o.locked == true
	if o.shape then
		e.Shape = o.shape
		e.ShapeStyle = o.shapeStyle or Enum.ParticleEmitterShapeStyle.Volume
		e.ShapeInOut = o.shapeInOut or Enum.ParticleEmitterShapeInOut.Outward
	end
	if o.orientation then
		e.Orientation = o.orientation
	end
	local rate = (o.rate or 0) * quality()
	e.Rate = rate
	e.Enabled = rate > 0
	e.Parent = parent
	return e
end

function Ctx:emit(e, n)
	local c = qcount(n, 0)
	if c > 0 then
		e:Emit(c)
	end
end

-- Particles in the layer's motif (or o.motif): texture, motion and glow from MOTIF.
function Ctx:motifEmitter(parent, scale, speedLo, speedHi, o)
	o = o or {}
	local motif = o.motif or self.motif
	local m = MOTIF[motif] or MOTIF.spark
	local st = self.st
	local c0, c1 = st.core, o.color or st.color
	local glow = m.glow
	if st.inverted then
		c0, c1, glow = st.body, st.body, 0
	elseif m.solid then
		c0 = c1:Lerp(C(200, 200, 200), 0.3)
		c1 = c0
	elseif m.dark then
		c0 = c1:Lerp(BLACK, 0.5)
		c1 = c0
	end
	local sz = (m.size or 1) * scale
	local life = m.life * (o.life or 1)
	local transparency = seq({ { 0, 0 }, { 0.75, 0.2 }, { 1, 1 } })
	if m.solid then
		transparency = seq({ { 0, 0.35 }, { 1, 1 } })
	end
	return self:emitter(parent, {
		texture = motifTexture(motif),
		colorSeq = ColorSequence.new({ ColorSequenceKeypoint.new(0, c0), ColorSequenceKeypoint.new(0.25, c1),
			ColorSequenceKeypoint.new(1, c1) }),
		glow = glow,
		size = seq({ { 0, sz }, { 0.6, sz * 0.8 }, { 1, 0 } }),
		transparency = transparency,
		lifetime = nrange(0.45 * life, 0.8 * life),
		speed = nrange(speedLo, speedHi),
		accel = Vector3.new(0, m.grav, 0),
		drag = m.drag,
		rotSpeed = nrange(-m.spin, m.spin),
		spread = o.spread,
		rate = o.rate,
		direction = o.direction,
		shape = o.shape,
		shapeStyle = o.shapeStyle,
	})
end

-- Flames / motes in the recipe's element (texture from ElementTextures, motion from ELEMENT).
function Ctx:elementEmitter(parent, scale, rate, o)
	o = o or {}
	local el = ELEMENT[self.element] or ELEMENT.light
	local st = self.st
	local c0, c1, glow = st.core, st.color, el.glow
	if st.inverted then
		c0, c1, glow = st.body, st.body, 0
	end
	return self:emitter(parent, {
		texture = elementTexture(self.element),
		colorSeq = ColorSequence.new({ ColorSequenceKeypoint.new(0, c0), ColorSequenceKeypoint.new(0.35, c1),
			ColorSequenceKeypoint.new(1, c1) }),
		glow = glow,
		size = seq({ { 0, el.size * scale * 0.6 }, { 0.3, el.size * scale }, { 1, 0 } }),
		transparency = seq({ { 0, 0.4 }, { 0.3, 0.15 }, { 1, 1 } }),
		lifetime = o.lifetime or nrange(el.life * 0.7, el.life * 1.2),
		speed = o.speed or nrange(0.5, 2),
		accel = o.accel or Vector3.new(0, el.rise, 0),
		drag = el.drag,
		rotSpeed = nrange(-el.spin, el.spin),
		spread = o.spread or Vector2.new(20, 20),
		rate = rate,
		direction = o.direction,
		shape = o.shape,
		shapeStyle = o.shapeStyle,
		shapeInOut = o.shapeInOut,
	})
end

function Ctx:light(parent, color, rangeStuds, brightness)
	local l = Instance.new("PointLight")
	l.Color = color
	l.Range = clamp(rangeStuds, 4, 60)
	l.Brightness = brightness or 2
	l.Shadows = false
	l.Parent = parent
	return l
end

function Ctx:tween(inst, t, props, style, dir)
	local info = TweenInfo.new(math.max(t, 0.01), style or Enum.EasingStyle.Quad, dir or Enum.EasingDirection.Out)
	local tw = TweenService:Create(inst, info, props)
	tw:Play()
	return tw
end

function Ctx:job(fn)
	addJob(self.handle, fn, self.layer.fx)
end

function Ctx:later(t, fn)
	local h = self.handle
	local th = task.delay(math.max(t, 0), function()
		if not h.Dead then
			layerQuality = h.Quality or 1
			local ok, err = pcall(fn)
			layerQuality = 1
			if not ok then
				warnOnce("later", "delayed step failed: " .. tostring(err))
			end
		end
	end)
	table.insert(h.Threads, th)
	return th
end

function Ctx:onRelease(fn)
	table.insert(self.handle.OnRelease, fn)
end

-- -------------------------------------------------------------------------------------------- shared pieces
-- White-hot core inside a coloured shell (inverted: dark core inside a bright ForceField rim).
local function glowOrb(ctx, cf, d, shellT)
	local st = ctx.st
	if st.inverted then
		local core = ctx:part("Ball", V1(d * 0.85), cf, st.body, Enum.Material.SmoothPlastic, 0)
		local shell = ctx:part("Ball", V1(d), cf, st.rim, Enum.Material.ForceField, 0)
		return core, shell, 0.85
	end
	local core = ctx:part("Ball", V1(d * 0.55), cf, st.core, Enum.Material.Neon, 0)
	local shell = ctx:part("Ball", V1(d), cf, st.color, Enum.Material.Neon, shellT or 0.45)
	return core, shell, 0.55
end

local function flashSphere(ctx, cf, d0, d1, dur)
	local core, shell, ratio = glowOrb(ctx, cf, d0, 0.3)
	ctx:tween(core, dur * 0.55, { Size = V1(d1 * ratio * 0.8), Transparency = 1 })
	ctx:tween(shell, dur, { Size = V1(d1), Transparency = 1 })
end

local CHUNK = {
	flat = function(s)
		return "Block", V(s, s * 0.12, s * 0.7)
	end,
	blade = function(s)
		return "Wedge", V(s * 0.15, s * 0.35, s * 1.2)
	end,
	coin = function(s)
		return "Cylinder", V(s * 0.15, s, s)
	end,
	ball = function(s)
		return "Ball", V1(s * 0.7)
	end,
	diamond = function(s)
		return "Block", V(s * 0.6, s * 0.6, s * 0.15)
	end,
	streak = function(s)
		return "Block", V(s * 0.16, s * 0.16, s * 1.6)
	end,
	block = function(s)
		return "Block", V(s, s * 0.8, s * 0.9)
	end,
}

-- Chunky motif pieces flung out from pos and simulated (drag + gravity), shrinking as they fade.
-- o: motif, color, up (upward bias)
local function chunkSpray(ctx, pos, count, size, speed, life, o)
	o = o or {}
	local m = MOTIF[o.motif or ctx.motif] or MOTIF.spark
	if m.chunk == false then
		return
	end
	local n = ctx:take(count)
	if n <= 0 then
		return
	end
	local st, rng = ctx.st, ctx.rng
	local color = o.color or st.color
	local mat = Enum.Material.Neon
	if st.inverted then
		color, mat = st.body, Enum.Material.SmoothPlastic
	elseif m.solid then
		color, mat = color:Lerp(C(90, 85, 80), 0.5), Enum.Material.Slate
	end
	local make = CHUNK[m.shape] or CHUNK.ball
	local pieces = {}
	for i = 1, n do
		local dir = rng:NextUnitVector()
		if o.up then
			dir = dir + UP * o.up
			if dir.Magnitude < 1e-3 then
				dir = UP
			end
			dir = dir.Unit
		end
		local shape, sz = make(size * rng:NextNumber(0.6, 1.25))
		local c = color
		if i % 3 == 0 then
			c = st.inverted and st.rim or st.core
		end
		local p = ctx:part(shape, sz, CFrame.new(pos), c, (i % 3 == 0) and Enum.Material.Neon or mat, 0)
		pieces[i] = {
			part = p, size = sz, pos = pos, vel = dir * speed * rng:NextNumber(0.55, 1.15),
			rot = CFrame.Angles(rng:NextNumber(0, TAU), rng:NextNumber(0, TAU), 0),
			sx = rng:NextNumber(-1, 1) * math.rad(m.spin + 90), sy = rng:NextNumber(-1, 1) * math.rad(m.spin + 90),
		}
	end
	local streak = m.shape == "streak"
	local grav = m.grav * 1.5
	ctx:job(function(t, dt)
		local a = t / life
		local keep = math.max(1 - m.drag * dt, 0)
		local shrink = math.max(1 - a * a, 0.05)
		for _, pc in ipairs(pieces) do
			pc.vel = pc.vel * keep + UP * (grav * dt)
			pc.pos = pc.pos + pc.vel * dt
			if streak and pc.vel.Magnitude > 0.1 then
				pc.part.CFrame = CFrame.lookAt(pc.pos, pc.pos + pc.vel)
			else
				pc.rot = pc.rot * CFrame.Angles(pc.sx * dt, pc.sy * dt, 0)
				pc.part.CFrame = CFrame.new(pc.pos) * pc.rot
			end
			pc.part.Size = pc.size * shrink
			pc.part.Transparency = clamp(a * a, 0, 1)
		end
		return a < 1
	end)
end

-- Thin white-hot spikes radiating from pos (the "impact star").
local function starStreaks(ctx, pos, count, len, width, dur)
	local n = ctx:take(count)
	local st, rng = ctx.st, ctx.rng
	local color = st.inverted and st.rim or st.core
	for _ = 1, n do
		local base = CFrame.lookAt(pos, pos + rng:NextUnitVector())
		local p = ctx:part("Block", V(width, width, len * 0.25), base * CFrame.new(0, 0, -len * 0.125), color,
			Enum.Material.Neon, 0)
		ctx:tween(p, dur, { Size = V(width * 0.15, width * 0.15, len), CFrame = base * CFrame.new(0, 0, -len * 0.75),
			Transparency = 1 })
	end
end

-- n flat segments forming a circle in the plane of a CFrame (its UpVector is the normal).
-- update(center, radius, width, transparency, turn) places them.
local function segmentRing(ctx, cf, n, color, material, thickness)
	local parts = {}
	for i = 1, n do
		parts[i] = ctx:part("Block", V(0.1, thickness, 0.1), cf, color, material, 1)
	end
	local function update(center, radius, width, transparency, turn)
		local size = V(TAU * radius / n * 1.12, thickness, width)
		for i, p in ipairs(parts) do
			p.CFrame = center * CFrame.Angles(0, (i / n) * TAU + (turn or 0), 0) * CFrame.new(0, 0, -radius)
			p.Size = size
			p.Transparency = transparency
		end
	end
	return parts, update
end

-- One flat expanding shockwave particle lying in the plane of cf (VelocityPerpendicular).
local function flatWave(ctx, cf, radius, dur, texture)
	if quality() <= 0 then
		return
	end
	local st = ctx.st
	local d = math.min(radius * 2.2, 100)
	local e = ctx:emitter(ctx:host(cf), {
		texture = texture or TEX.shockwave,
		color = st.inverted and st.rim or st.color,
		glow = 1,
		size = seq({ { 0, d * 0.1 }, { 1, d } }),
		transparency = seq({ { 0, 0.15 }, { 0.6, 0.5 }, { 1, 1 } }),
		lifetime = nrange(dur),
		speed = nrange(0.01),
		spread = Vector2.new(0, 0),
		orientation = Enum.ParticleOrientation.VelocityPerpendicular,
		direction = Enum.NormalId.Top,
		rotSpeed = nrange(-30, 30),
	})
	e:Emit(1)
end

-- Hit burst used where shots land: flash, motif spray, flat shockwave (lite: no part chunks).
local function impactBurst(ctx, pos, size, lite)
	local cf = CFrame.new(pos)
	flashSphere(ctx, cf, size, size * 3, 0.35)
	local host = ctx:host(cf)
	ctx:emit(ctx:motifEmitter(host, size * 0.6, size * 6, size * 14), 14)
	flatWave(ctx, CFrame.new(pos + UP * 0.1), size * 2.5, 0.4)
	if not lite then
		chunkSpray(ctx, pos, 8, size * 0.35, size * 12, 0.6, { up = 0.6 })
		starStreaks(ctx, pos, 5, size * 3, size * 0.22, 0.25)
	end
	local l = ctx:light(host, ctx.st.light, size * 6, 4)
	ctx:tween(l, 0.4, { Brightness = 0 })
end

-- Place two WedgeParts so they draw the triangle a b c (EgoMoose's two-wedge method).
local function setTriangle(w1, w2, a, b, c, thickness)
	local ab, ac, bc = b - a, c - a, c - b
	local abd, acd, bcd = ab:Dot(ab), ac:Dot(ac), bc:Dot(bc)
	if abd > acd and abd > bcd then
		c, a = a, c
	elseif acd > bcd and acd > abd then
		a, b = b, a
	end
	ab, ac, bc = b - a, c - a, c - b
	local cross = ac:Cross(ab)
	if cross.Magnitude < 1e-4 or bc.Magnitude < 1e-4 then
		w1.Transparency, w2.Transparency = 1, 1
		return false
	end
	local right = cross.Unit
	local up = bc:Cross(right).Unit
	local back = bc.Unit
	local height = math.abs(ab:Dot(up))
	w1.Size = V(thickness, height, math.abs(ab:Dot(back)))
	w1.CFrame = CFrame.fromMatrix((a + b) / 2, right, up, back)
	w2.Size = V(thickness, height, math.abs(ac:Dot(back)))
	w2.CFrame = CFrame.fromMatrix((a + c) / 2, -right, up, -back)
	return true
end

-- Colour and material of the ground a ray hit (for debris chunks).
local function groundLook(res)
	local color, material = C(112, 104, 96), Enum.Material.Slate
	if res and res.Instance then
		if res.Instance:IsA("Terrain") then
			local ok, c = pcall(function()
				return res.Instance:GetMaterialColor(res.Material)
			end)
			if ok and c then
				color = c
			end
			material = res.Material
		elseif res.Instance:IsA("BasePart") then
			color, material = res.Instance.Color, res.Instance.Material
		end
	end
	if material == Enum.Material.Water or material == Enum.Material.Air or material == Enum.Material.Neon
		or material == Enum.Material.ForceField or material == Enum.Material.Glass then
		material = Enum.Material.Slate
	end
	return color, material
end

-- A fading glowing copy of the character's body parts (largest first, at most maxParts).
local function afterimage(ctx, character, maxParts, fade)
	local list = {}
	for _, c in ipairs(character:GetChildren()) do
		if c:IsA("BasePart") and c.Name ~= "HumanoidRootPart" and c.Transparency < 0.9 then
			table.insert(list, c)
		end
	end
	table.sort(list, function(a, b)
		return a.Size.Magnitude > b.Size.Magnitude
	end)
	local st = ctx.st
	local color = st.inverted and st.body or st.color
	local mat = st.inverted and Enum.Material.SmoothPlastic or Enum.Material.Neon
	for i = 1, math.min(#list, maxParts) do
		local src = list[i]
		local ok, copy = pcall(function()
			return src:Clone()
		end)
		if ok and copy then
			copy:ClearAllChildren()
			if copy:IsA("MeshPart") then
				pcall(function()
					copy.TextureID = ""
				end)
			end
		else
			copy = Instance.new("Part")
			copy.Size = src.Size
		end
		copy.Name = "Afterimage"
		copy.Anchored = true
		copy.CanCollide = false
		copy.CanQuery = false
		copy.CanTouch = false
		copy.CastShadow = false
		copy.Massless = true
		copy.Material = mat
		copy.Color = color
		copy.Reflectance = 0
		copy.Transparency = 0.4
		copy.CFrame = src.CFrame
		copy.Parent = ctx.folder
		ctx:tween(copy, fade, { Transparency = 1 })
	end
end

-- A grasping hand of blocks; place(cf, curl) poses it (curl 0 open .. 1.5 closed).
local function buildHand(ctx, s, color, mat)
	local palm = ctx:part("Block", V(s * 1.1, s * 0.35, s), CFrame.new(), color, mat, 0.1)
	local fingers = {}
	for i = 1, 4 do
		fingers[i] = ctx:part("Block", V(s * 0.22, s * 0.22, s * 0.8), CFrame.new(), color, mat, 0.1)
	end
	local thumb = ctx:part("Block", V(s * 0.24, s * 0.24, s * 0.6), CFrame.new(), color, mat, 0.1)
	local function place(cf, curl)
		palm.CFrame = cf
		for i, f in ipairs(fingers) do
			f.CFrame = cf * CFrame.new((i - 2.5) * s * 0.27, 0, -s * 0.5) * CFrame.Angles(-curl, 0, 0)
				* CFrame.new(0, 0, -s * 0.4)
		end
		thumb.CFrame = cf * CFrame.new(s * 0.55, 0, -s * 0.1) * CFrame.Angles(0, math.rad(50), 0)
			* CFrame.Angles(-curl * 0.8, 0, 0) * CFrame.new(0, 0, -s * 0.3)
	end
	local all = { palm, thumb }
	for _, f in ipairs(fingers) do
		table.insert(all, f)
	end
	return place, all
end

local highlights = setmetatable({}, { __mode = "k" })
local function makeHighlight(ctx)
	local character = ctx.character
	local current = highlights[character]
	if current and current.Parent then
		return nil
	end
	local st = ctx.st
	local hl = Instance.new("Highlight")
	hl.Adornee = character
	hl.DepthMode = Enum.HighlightDepthMode.Occluded
	hl.FillColor = st.inverted and st.body or st.color
	hl.OutlineColor = st.inverted and st.rim or st.core
	hl.FillTransparency = st.inverted and 0.55 or 0.8
	hl.OutlineTransparency = 0.15
	hl.Parent = ctx.folder
	highlights[character] = hl
	return hl
end

-- ------------------------------------------------------------------------------------------ effect builders
-- Each builder gets the layer context and returns how long its folder must live (nil for endless layers,
-- which register an OnRelease fade instead).
local FX = {}
PowerVFX.FX = FX

-- Particles pulled in to a growing glow at the anchor. Endless (Hold) charges pulse with period `dur`.
FX.charge = function(ctx)
	local L, st, rng = ctx.layer, ctx.st, ctx.rng
	local size = scaled(L.size or 2)
	local dur = math.max(tonumber(L.dur) or 0.5, 0.1)
	local get = ctx.getAnchor
	local cf = get()
	local core, shell, ratio = glowOrb(ctx, cf, size * 0.3, 0.4)
	ctx.budget = ctx.budget - 3
	local host = ctx:host(cf, V1(size * 3))
	local pull = ctx:elementEmitter(host, size * 0.35, 45 * math.max(size / 2, 0.6), {
		shape = Enum.ParticleEmitterShape.Sphere, shapeStyle = Enum.ParticleEmitterShapeStyle.Surface,
		shapeInOut = Enum.ParticleEmitterShapeInOut.Inward, speed = nrange(size * 3, size * 3.6),
		lifetime = nrange(0.4, 0.45), accel = ZERO, spread = Vector2.new(0, 0),
	})
	local streaks = {}
	for i = 1, ctx:take(8) do
		streaks[i] = { part = ctx:part("Block", V1(0.1), cf, st.inverted and st.rim or st.core, Enum.Material.Neon, 1),
			dir = rng:NextUnitVector(), phase = rng:NextNumber(0, 1) }
	end
	local light = ctx:light(host, st.light, size * 4, 0.5)
	local endless = ctx.endless
	local releasing = false
	ctx:job(function(t)
		local done = releasing or (not endless and t >= dur)
		local c = get()
		local p = c.Position
		local grow, pulse = easeOut(t / dur), 1 + 0.1 * math.sin(t * 26)
		if endless then
			grow, pulse = 1, 1 + 0.14 * math.sin(t * TAU / dur)
		end
		local d = lerp(size * 0.3, size, grow) * pulse
		core.CFrame, shell.CFrame, host.CFrame = c, c, c
		core.Size, shell.Size = V1(d * ratio), V1(d)
		light.Brightness = 1 + 3 * grow
		for _, s in ipairs(streaks) do
			local f = (t / 0.35 + s.phase) % 1
			local q = p + s.dir * (size * 1.7 * (1 - f) + d * 0.4)
			s.part.CFrame = CFrame.lookAt(q, p)
			s.part.Size = V(size * 0.06, size * 0.06, size * 0.55 * (1 - f) + 0.1)
			s.part.Transparency = (done and 1) or (1 - math.sin(f * math.pi) * 0.85)
		end
		return not done
	end)
	local function fadeOut(fade)
		releasing = true
		pull.Enabled = false
		ctx:tween(core, fade, { Size = V1(0.05), Transparency = 1 })
		ctx:tween(shell, fade, { Size = V1(size * 1.4), Transparency = 1 })
		ctx:tween(light, fade, { Brightness = 0 })
	end
	if endless then
		ctx:onRelease(fadeOut)
		return nil
	end
	ctx:later(dur, function()
		fadeOut(0.12)
	end)
	return dur + 0.7
end

-- A glowing orb flying `range` studs at `speed` (arcing with `lob`), trailing its motif; bursts where it lands.
FX.projectile = function(ctx)
	local L, st = ctx.layer, ctx.st
	local size = scaled(L.size or 2)
	local range = tonumber(L.range) or 40
	local speed = math.max(tonumber(L.speed) or 80, 5)
	local start = ctx.getAnchor().Position
	local target = ctx.opts.Target
	local hasTarget = typeof(target) == "Vector3"
	local finish
	if L.lob then
		-- lands `range` ahead (toward the target), where the recipe's front ring (dist = range) appears
		finish = frontPos(ctx.character, range, ctx.forward) or (start + ctx.forward * range)
	else
		local d = range
		if hasTarget then
			d = math.min(range, (target - start).Magnitude)
		end
		finish = start + ctx.aim * d
	end
	local flight = math.max((finish - start).Magnitude / speed, 0.08)
	local apex = 0
	if L.lob then
		apex = clamp((finish - start).Magnitude * 0.28, 3, 22)
	end
	local core, shell = glowOrb(ctx, CFrame.new(start), size, 0.35)
	ctx.budget = ctx.budget - 2
	if L.trail ~= false then
		local a0 = Instance.new("Attachment")
		a0.Position = Vector3.new(0, size * 0.45, 0)
		a0.Parent = shell
		local a1 = Instance.new("Attachment")
		a1.Position = Vector3.new(0, -size * 0.45, 0)
		a1.Parent = shell
		local tr = Instance.new("Trail")
		tr.Attachment0, tr.Attachment1 = a0, a1
		tr.Color = ColorSequence.new(st.inverted and st.body or st.core, st.inverted and st.rim or st.color)
		tr.Transparency = seq({ { 0, 0.1 }, { 1, 1 } })
		tr.WidthScale = seq({ { 0, 1 }, { 1, 0.1 } })
		tr.LightEmission = st.glow
		tr.LightInfluence = 0
		tr.Lifetime = clamp(0.12 + size * 0.05, 0.15, 0.4)
		tr.FaceCamera = true
		tr.MinLength = 0.05
		tr.Parent = shell
	end
	local bits = ctx:motifEmitter(shell, size * 0.45, 0.5, 2.5, { rate = 30 + size * 8 })
	local light = ctx:light(core, st.light, size * 6, 3)
	local last = start
	ctx:job(function(t)
		local a = clamp(t / flight, 0, 1)
		local p = start:Lerp(finish, a) + UP * (apex * 4 * a * (1 - a))
		local delta = p - last
		local hitPos = nil
		if delta.Magnitude > 0.01 then
			local res = workspace:Raycast(last, delta, groundParams())
			if res then
				hitPos = res.Position
			end
			shell.CFrame = CFrame.lookAt(p, p + delta)
		else
			shell.CFrame = CFrame.new(p)
		end
		core.CFrame = CFrame.new(p)
		last = p
		if hitPos or a >= 1 then
			core.Transparency, shell.Transparency = 1, 1
			bits.Enabled, light.Enabled = false, false
			if L.impact ~= false then
				impactBurst(ctx, hitPos or p, size * 1.2, false)
			end
			return false
		end
		return true
	end)
	return flight + 1.6
end

-- A straight beam `length` x `width` from the hands / weapon with a white-hot core and an impact burst.
FX.beam = function(ctx)
	local L, st = ctx.layer, ctx.st
	local len = tonumber(L.length) or 30
	local W = scaled(L.width or 1.5)
	local dur = math.max(tonumber(L.dur) or 0.5, 0.15)
	local get = ctx.getAnchor
	local dir = ctx.aim
	local o0 = get().Position
	local res = workspace:Raycast(o0, dir * len, groundParams())
	if res then
		len = math.max((res.Position - o0).Magnitude, 1)
	end
	local cf0 = CFrame.new(o0)
	local outer = ctx:part("Cylinder", V(0.1, W, W), cf0, st.body, st.material, st.inverted and 0 or 0.25)
	local core = ctx:part("Cylinder", V(0.1, W * 0.45, W * 0.45), cf0, st.core,
		st.inverted and Enum.Material.SmoothPlastic or Enum.Material.Neon, 0)
	local rim = nil
	if st.inverted then
		rim = ctx:part("Cylinder", V(0.1, W * 1.25, W * 1.25), cf0, st.rim, Enum.Material.ForceField, 0)
	end
	local mouth = ctx:part("Ball", V1(W * 1.9), cf0, st.inverted and st.rim or st.color,
		st.inverted and Enum.Material.ForceField or Enum.Material.Neon, 0.3)
	ctx.budget = ctx.budget - 6
	local rings = {}
	for i = 1, ctx:take(3) do
		rings[i] = ctx:part("Cylinder", V(0.2, W * 2.2, W * 2.2), cf0, st.rim, Enum.Material.Neon, 1)
	end
	local host = ctx:host(cf0, V(W, W, len))
	local sparks = ctx:motifEmitter(host, W * 0.45, 2, 7, { rate = clamp(len * 1.5, 10, 80),
		shape = Enum.ParticleEmitterShape.Box })
	local endHost = ctx:host(CFrame.new(o0 + dir * len))
	local endSparks = ctx:motifEmitter(endHost, W * 0.6, W * 4 + 4, W * 9 + 8, { rate = 40 })
	endSparks.Enabled = false
	local light = ctx:light(mouth, st.light, W * 8, 4)
	local hitDone = false
	ctx:job(function(t)
		local o = get().Position
		local g = easeOut(t / 0.09)
		local l = len * g
		local thin = 1
		if t > dur * 0.7 then
			thin = clamp(1 - (t - dur * 0.7) / (dur * 0.3), 0, 1)
		end
		local w = W * thin * (1 + 0.07 * math.sin(t * 55))
		local mid = o + dir * (l * 0.5)
		local axis = CFrame.lookAt(mid, mid + dir) * CYL_FWD
		outer.CFrame, outer.Size = axis, V(l, w, w)
		core.CFrame, core.Size = axis, V(l + 0.1, w * 0.45, w * 0.45)
		if rim then
			rim.CFrame, rim.Size = axis, V(l, w * 1.25, w * 1.25)
		end
		mouth.CFrame, mouth.Size = CFrame.new(o), V1(w * 1.9)
		host.CFrame, host.Size = CFrame.lookAt(mid, mid + dir), V(W, W, l)
		local endP = o + dir * l
		endHost.CFrame = CFrame.new(endP)
		for i, rg in ipairs(rings) do
			local f = (t * 2.2 + i / #rings) % 1
			local rp = o + dir * (l * f)
			local rw = W * lerp(1.4, 2.6, f) * thin
			rg.CFrame, rg.Size, rg.Transparency = CFrame.lookAt(rp, rp + dir) * CYL_FWD, V(0.2, rw, rw), lerp(0.2, 1, f)
		end
		if g >= 1 and not hitDone then
			hitDone = true
			if L.impact ~= false then
				impactBurst(ctx, endP, W * 1.4, true)
				endSparks.Enabled = quality() > 0
			end
		end
		if t >= dur then
			sparks.Enabled, endSparks.Enabled, light.Enabled = false, false, false
			outer.Transparency, core.Transparency, mouth.Transparency = 1, 1, 1
			if rim then
				rim.Transparency = 1
			end
			for _, rg in ipairs(rings) do
				rg.Transparency = 1
			end
			return false
		end
		return true
	end)
	return dur + 1.2
end

-- A fan-shaped blast: a translucent wedge fan on the ground plus a spray of motif particles and streaks.
FX.cone = function(ctx)
	local L, st, rng = ctx.layer, ctx.st, ctx.rng
	local len = tonumber(L.length) or 12
	local ang = math.rad(clamp(tonumber(L.angle) or 50, 5, 170))
	local dur = math.max(tonumber(L.dur) or 0.45, 0.1)
	local apex = ctx.getAnchor().Position
	local dir = ctx.forward
	local feet = feetPos(ctx.character) or (apex - UP * 3)
	local gApex = Vector3.new(apex.X, feet.Y + 0.15, apex.Z)
	local k = math.max(3, math.floor(ctx:take(12, 6) / 2))
	local fan = {}
	for i = 1, k do
		fan[i] = {
			ctx:part("Wedge", V1(0.1), CFrame.new(gApex), st.body, st.material, 1),
			ctx:part("Wedge", V1(0.1), CFrame.new(gApex), st.body, st.material, 1),
		}
	end
	local function rimPoint(a, l)
		return gApex + (CFrame.Angles(0, a, 0) * dir) * l
	end
	local host = ctx:host(CFrame.lookAt(apex, apex + ctx.aim))
	ctx:emit(ctx:motifEmitter(host, 0.9, len / 0.5, len / 0.38, { spread = Vector2.new(math.deg(ang) * 0.5, 8),
		direction = Enum.NormalId.Front }), 40)
	ctx:emit(ctx:elementEmitter(host, 2.2, 0, { speed = nrange(len / 0.6, len / 0.45),
		spread = Vector2.new(math.deg(ang) * 0.4, 6), direction = Enum.NormalId.Front,
		lifetime = nrange(0.45, 0.55), accel = ZERO }), 18)
	for _ = 1, ctx:take(6) do
		local d = CFrame.Angles(0, rng:NextNumber(-ang / 2, ang / 2), 0) * ctx.aim
		local b = CFrame.lookAt(apex, apex + d)
		local p = ctx:part("Block", V(0.25, 0.25, 1), b, st.inverted and st.rim or st.core, Enum.Material.Neon, 0)
		ctx:tween(p, dur * 0.7, { CFrame = b * CFrame.new(0, 0, -len * 0.85), Size = V(0.08, 0.08, len * 0.3),
			Transparency = 1 })
	end
	flashSphere(ctx, CFrame.new(apex), 1.2, 4, 0.25)
	local t0 = st.inverted and 0.1 or 0.45
	ctx:job(function(t)
		local l = len * easeOut(t / (dur * 0.35))
		local tr = lerp(t0, 1, clamp((t - dur * 0.35) / (dur * 0.65), 0, 1))
		for i, w in ipairs(fan) do
			local a0 = -ang / 2 + ang * (i - 1) / k
			local a1 = -ang / 2 + ang * i / k
			if setTriangle(w[1], w[2], gApex, rimPoint(a0, l), rimPoint(a1, l), 0.12) then
				w[1].Transparency, w[2].Transparency = tr, tr
			end
		end
		return t < dur
	end)
	return dur + 1
end

-- A crescent arc round the body: `radius`, `arc` degrees, `tilt` (0 flat, 90 vertical), `spin` direction;
-- `fly` (studs) sends the crescent travelling forward that far over its life (M1 finishers).
FX.slash = function(ctx)
	local L, st = ctx.layer, ctx.st
	local R = scaled(L.radius or 7)
	local arcDeg = clamp(tonumber(L.arc) or 150, 20, 360)
	local arc = math.rad(arcDeg)
	local spin = 1
	if (tonumber(L.spin) or 1) < 0 then
		spin = -1
	end
	local W = scaled(L.width or 1)
	local dur = math.max(tonumber(L.dur) or 0.25, 0.08)
	local base = ctx.getAnchor()
	local plane = base * CFrame.Angles(0, 0, math.rad(tonumber(L.tilt) or 0))
	local n = math.max(6, math.floor(ctx:take(clamp(math.floor(arcDeg / 10), 8, 18) * 2, 12) / 2))
	local segs = {}
	for i = 1, n do
		local u = (i - 0.5) / n
		segs[i] = {
			u = u,
			theta = spin * (-arc / 2 + arc * u),
			w = W * (0.18 + 0.82 * math.sin(math.pi * (u ^ 0.8))),
			body = ctx:part("Block", V1(0.1), plane, st.body, st.material, 1),
			edge = ctx:part("Block", V1(0.1), plane, st.inverted and st.rim or st.core, Enum.Material.Neon, 1),
		}
	end
	local shedHost, shedder = nil, nil
	if L.particles then
		shedHost = ctx:host(plane)
		shedder = ctx:motifEmitter(shedHost, W * 0.6 + 0.3, 2, 6)
	end
	local lightHost = ctx:host(base)
	local light = ctx:light(lightHost, st.light, R * 1.5, 3)
	ctx:tween(light, dur * 1.3, { Brightness = 0 })
	local sweep, fadeT = dur * 0.45, dur * 0.8
	local fly = math.max(tonumber(L.fly) or 0, 0)
	local fwd = ctx.forward
	local thick = 0.12 + W * 0.06
	local segLen = R * (arc / n) * 1.18
	local bodyT = st.inverted and 0 or 0.12
	ctx:job(function(t)
		local grow = 1 + 0.14 * easeOut(t / (sweep + fadeT))
		local r = R * grow
		local alive = false
		local plane = plane
		if fly > 0 then
			local shift = fwd * (fly * easeOut(t / (sweep + fadeT)))
			plane = CFrame.new(shift) * plane
			lightHost.CFrame = CFrame.new(shift) * base
		end
		for _, s in ipairs(segs) do
			local revealAt = s.u * sweep
			if t < revealAt then
				alive = true
			else
				local age = clamp((t - revealAt) / fadeT, 0, 1)
				if age < 1 then
					alive = true
				end
				local w = s.w * (1 - 0.65 * age)
				local radial = Vector3.new(math.sin(s.theta), 0, -math.cos(s.theta))
				local seg = plane * CFrame.fromMatrix(radial * r, radial, UP) -- X radial, Y normal, Z tangent
				s.body.CFrame, s.body.Size = seg, V(w, thick, segLen * grow)
				s.body.Transparency = lerp(bodyT, 1, age * age)
				if st.inverted then
					s.edge.CFrame = seg * CFrame.new(w * 0.5, 0, 0)
					s.edge.Size = V(w * 0.16, thick * 1.15, segLen * grow)
				else
					s.edge.CFrame = seg * CFrame.new(w * 0.22, 0, 0)
					s.edge.Size = V(w * 0.38, thick * 1.15, segLen * grow)
				end
				s.edge.Transparency = age
				if shedder and not s.shed then
					s.shed = true
					shedHost.CFrame = seg
					ctx:emit(shedder, 2)
				end
			end
		end
		return alive
	end)
	return dur + 1
end

-- Expanding shockwave rings on the ground (or in the air with `air`), `count` in a row.
FX.ring = function(ctx)
	local L, st, rng = ctx.layer, ctx.st, ctx.rng
	local R = scaled(L.radius or 10)
	local dur = math.max(tonumber(L.dur) or 0.5, 0.1)
	local count = clamp(math.floor(tonumber(L.count) or 1), 1, 4)
	local width = scaled(L.width or clamp(R * 0.08, 0.6, 3))
	local base = ctx.getAnchor()
	local center = base
	if not L.air then
		center = base + UP * 0.15
	end
	local perRing = 1
	if st.inverted then
		perRing = 2
	end
	local per = clamp(math.floor(ctx.budget / (count * perRing)), 6, 24)
	per = math.max(6, qcount(per, 6))
	ctx.budget = ctx.budget - per * count * perRing
	local gap = dur * 0.22
	local thickness = math.max(0.2, width * 0.3)
	for i = 1, count do
		local rcf = center
		if L.air then
			rcf = center * CFrame.Angles(math.rad(rng:NextNumber(-14, 14)), rng:NextNumber(0, TAU),
				math.rad(rng:NextNumber(-14, 14)))
		end
		local _, upd = segmentRing(ctx, rcf, per, st.body, st.material, thickness)
		local updRim = nil
		local rimCF = rcf * CFrame.new(0, thickness * 0.55, 0)
		if st.inverted then
			local _, u2 = segmentRing(ctx, rimCF, per, st.rim, Enum.Material.Neon, thickness * 0.4)
			updRim = u2
		end
		local t0 = (i - 1) * gap
		local waved = false
		ctx:job(function(t)
			local a = (t - t0) / dur
			if a < 0 then
				return true
			end
			if not waved then
				waved = true
				flatWave(ctx, rcf, R, dur * 1.1)
			end
			if a >= 1 then
				upd(rcf, R, width, 1)
				if updRim then
					updRim(rimCF, R, width, 1)
				end
				return false
			end
			local r = lerp(R * 0.1, R, easeOut(a))
			local w = width * (1 - 0.7 * a)
			local tr = clamp(0.05 + a * a, 0, 1)
			upd(rcf, r, w, tr, a * 0.6)
			if updRim then
				updRim(rimCF, r + w * 0.45, w * 0.25, tr, a * 0.6)
			end
			return true
		end)
	end
	return dur + (count - 1) * gap + 0.4
end

-- A column of light rising from the ground, or crashing down from the sky with `sky`.
FX.pillar = function(ctx)
	local L, st = ctx.layer, ctx.st
	local r = scaled(L.radius or 3)
	local H = scaled(L.height or 20)
	local dur = math.max(tonumber(L.dur) or 0.6, 0.1)
	local sky = L.sky == true
	local pos = ctx.getAnchor().Position
	local cf0 = CFrame.new(pos) * CYL_UP
	local outer = ctx:part("Cylinder", V(0.1, r * 2, r * 2), cf0, st.body, st.material, st.inverted and 0 or 0.3)
	local core = ctx:part("Cylinder", V(0.1, r, r), cf0, st.core,
		st.inverted and Enum.Material.SmoothPlastic or Enum.Material.Neon, 0)
	local rim = nil
	if st.inverted then
		rim = ctx:part("Cylinder", V(0.1, r * 2.2, r * 2.2), cf0, st.rim, Enum.Material.ForceField, 0)
	end
	local disc = ctx:part("Cylinder", V(0.2, r * 4, r * 4), CFrame.new(pos + UP * 0.08) * CYL_UP,
		st.inverted and st.rim or st.color, Enum.Material.Neon, 1)
	ctx.budget = ctx.budget - 4
	local host = ctx:host(CFrame.new(pos + UP * (H * 0.5)), V(r * 1.6, H, r * 1.6))
	local motes = ctx:elementEmitter(host, math.max(r * 0.5, 0.6), 12 + r * 4,
		{ shape = Enum.ParticleEmitterShape.Box, speed = nrange(4, 10) })
	local light = ctx:light(disc, st.light, r * 6, 4)
	local landed = not sky
	local outerT = st.inverted and 0 or 0.3
	ctx:job(function(t)
		local a = t / dur
		local h, cy
		if sky then
			local f = easeIn(t / (dur * 0.14))
			h = H * f
			cy = pos.Y + H - h * 0.5
			if f >= 1 and not landed then
				landed = true
				flatWave(ctx, CFrame.new(pos + UP * 0.1), r * 4, 0.5)
				chunkSpray(ctx, pos + UP * 0.5, 10, r * 0.3, r * 6 + 10, 0.7, { up = 1.2 })
			end
		else
			h = H * easeOut(t / (dur * 0.18))
			cy = pos.Y + h * 0.5
		end
		local thin = clamp(1 - (a - 0.55) / 0.45, 0, 1)
		local wob = 1 + 0.06 * math.sin(t * 45)
		local ccf = CFrame.new(pos.X, cy, pos.Z) * CYL_UP
		outer.CFrame, outer.Size = ccf, V(h, r * 2 * thin * wob, r * 2 * thin * wob)
		core.CFrame, core.Size = ccf, V(h + 0.2, r * thin, r * thin)
		if rim then
			rim.CFrame, rim.Size = ccf, V(h, r * 2.2 * thin, r * 2.2 * thin)
		end
		local dr = lerp(r * 4, r * 2.4, clamp(a, 0, 1))
		disc.Size = V(0.2, dr, dr)
		disc.Transparency = (landed and lerp(0.35, 1, clamp(a, 0, 1))) or 1
		outer.Transparency = lerp(outerT, 1, clamp((a - 0.5) / 0.5, 0, 1))
		if a >= 1 then
			motes.Enabled, light.Enabled = false, false
			outer.Transparency, core.Transparency, disc.Transparency = 1, 1, 1
			if rim then
				rim.Transparency = 1
			end
			return false
		end
		return true
	end)
	return dur + 1
end

-- A glowing circle on the ground with a bright rim; `runes` adds orbiting glyphs, `dome` a half-sphere.
FX.zone = function(ctx)
	local L, st, rng = ctx.layer, ctx.st, ctx.rng
	local R = scaled(L.radius or 10)
	local dur = math.max(tonumber(L.dur) or 2, 0.3)
	local base = ctx.getAnchor()
	local center = base + UP * 0.12
	local pos = center.Position
	local disc = ctx:part("Cylinder", V(0.12, 0.1, 0.1), CFrame.new(pos) * CYL_UP, st.body, st.material, 1)
	local discT = st.inverted and 0.12 or 0.68
	ctx.budget = ctx.budget - 2
	local dome, domeFill = nil, nil
	if L.dome then
		dome = ctx:part("Ball", V1(0.1), CFrame.new(base.Position), st.inverted and st.rim or st.color,
			Enum.Material.ForceField, 1)
		domeFill = ctx:part("Ball", V1(0.1), CFrame.new(base.Position), st.body, st.material, 1)
		ctx.budget = ctx.budget - 2
	end
	local runes = {}
	if L.runes then
		local n = ctx:take(8, 3)
		for i = 1, n do
			runes[i] = { part = ctx:part("Block", V1(0.1), center, st.inverted and st.rim or st.core, Enum.Material.Neon, 1),
				a0 = (i / n) * TAU, bob = rng:NextNumber(0, TAU) }
		end
	end
	local _, updRim = segmentRing(ctx, center, math.max(10, ctx:take(22, 10)), st.rim, Enum.Material.Neon, 0.3)
	local host = ctx:host(CFrame.new(pos + UP * 0.3), V(R * 1.6, 0.2, R * 1.6))
	local motes = ctx:motifEmitter(host, 0.7, 1.5, 4, { rate = clamp(R * 1.4, 8, 45),
		shape = Enum.ParticleEmitterShape.Box, spread = Vector2.new(10, 10) })
	local light = ctx:light(host, st.light, R, 2)
	local runeSize = clamp(R * 0.12, 0.8, 3)
	local rimW = math.max(0.35, R * 0.035)
	ctx:job(function(t)
		local fade = clamp((t - (dur - 0.45)) / 0.45, 0, 1)
		local r = math.max(R * backOut(t / 0.3), 0.1)
		disc.Size = V(0.12, r * 2, r * 2)
		disc.Transparency = lerp(discT, 1, fade)
		updRim(center, r, rimW, fade, t * 0.2)
		for _, rn in ipairs(runes) do
			local a = rn.a0 + t * 0.9
			local off = Vector3.new(math.cos(a) * r * 0.72, 0.6 + 0.25 * math.sin(t * 3 + rn.bob), math.sin(a) * r * 0.72)
			rn.part.CFrame = CFrame.new(pos + off) * CFrame.Angles(0, -a + math.pi / 4, 0)
			rn.part.Size = V(runeSize, 0.15, runeSize)
			rn.part.Transparency = lerp(0.05, 1, fade)
		end
		if dome then
			dome.Size, domeFill.Size = V1(r * 2), V1(r * 2 * 0.985)
			dome.Transparency = lerp(st.inverted and 0 or 0.1, 1, fade)
			domeFill.Transparency = lerp(st.inverted and 0.3 or 0.88, 1, fade)
		end
		if t >= dur then
			motes.Enabled, light.Enabled = false, false
			return false
		end
		return true
	end)
	ctx:later(math.max(dur - 0.45, 0), function()
		motes.Enabled = false
	end)
	return dur + 1
end

-- A translucent bubble round the body for the guard window; shatters at the end.
FX.shield = function(ctx)
	local L, st = ctx.layer, ctx.st
	local r = scaled(L.radius or 4.5)
	local dur = math.max(tonumber(L.dur) or 0.6, 0.1)
	local get = ctx.getAnchor
	local cf = get()
	local bubble = ctx:part("Ball", V1(r), cf, st.inverted and st.rim or st.color, Enum.Material.ForceField, 0)
	local fill = ctx:part("Ball", V1(r), cf, st.inverted and st.body or st.core, st.material, st.inverted and 0.45 or 0.9)
	ctx.budget = ctx.budget - 3
	local host = ctx:host(cf, V1(r * 2))
	local glints = ctx:emitter(host, { texture = TEX.sparkles, color = st.inverted and st.rim or st.core, glow = 1,
		size = seq({ { 0, 0.5 }, { 1, 0 } }), lifetime = nrange(0.3, 0.5), speed = nrange(0.2, 0.6), rate = 18,
		shape = Enum.ParticleEmitterShape.Sphere, shapeStyle = Enum.ParticleEmitterShapeStyle.Surface })
	local light = ctx:light(host, st.light, r * 3, 1.5)
	local broken = false
	ctx:job(function(t)
		if broken then
			return false
		end
		local c = get()
		local d = 2 * r * lerp(0.6, 1, backOut(t / 0.14)) * (1 + 0.03 * math.sin(t * 18))
		bubble.CFrame, fill.CFrame, host.CFrame = c, c, c
		bubble.Size, fill.Size = V1(d), V1(d * 0.97)
		return true
	end)
	ctx:later(dur, function()
		broken = true
		glints.Enabled = false
		ctx:tween(bubble, 0.18, { Size = V1(r * 2.5), Transparency = 1 })
		ctx:tween(fill, 0.18, { Size = V1(r * 2.4), Transparency = 1 })
		ctx:tween(light, 0.25, { Brightness = 0 })
		chunkSpray(ctx, get().Position, 10, r * 0.22, r * 5, 0.5, { motif = "shard" })
	end)
	return dur + 0.8
end

-- Flames / motes clinging to the body for `dur` (endless for Hold loops and `persist` auras).
FX.aura = function(ctx)
	local L, st = ctx.layer, ctx.st
	local k = scaled(L.size or 1)
	local dur = math.max(tonumber(L.dur) or 2, 0.2)
	local get = ctx.getAnchor
	local host = ctx:host(get(), V(2.4 * k, 4.6 * k, 1.6 * k))
	local box = Enum.ParticleEmitterShape.Box
	local flames = ctx:elementEmitter(host, 1.1 * k, 32 * k, { shape = box, speed = nrange(0.5, 2.5) })
	local motes = ctx:motifEmitter(host, 0.7 * k, 1, 4, { rate = 10 * k, shape = box })
	local sparks = nil
	if st.inverted then
		sparks = ctx:emitter(host, { texture = TEX.sparkles, color = st.rim, glow = 1,
			size = seq({ { 0, 0.4 * k }, { 1, 0 } }), lifetime = nrange(0.4, 0.8), speed = nrange(1, 3),
			rate = 14 * k, shape = box, accel = Vector3.new(0, 3, 0) })
	end
	local light = ctx:light(host, st.light, 10 * k, 1.5)
	local hl = nil
	if PowerVFX.Highlights then
		hl = makeHighlight(ctx)
	end
	local releasing = false
	ctx:job(function()
		host.CFrame = get()
		return not releasing
	end)
	local function fadeOut(fade)
		releasing = true
		flames.Enabled, motes.Enabled = false, false
		if sparks then
			sparks.Enabled = false
		end
		ctx:tween(light, fade, { Brightness = 0 })
		if hl then
			ctx:tween(hl, fade, { FillTransparency = 1, OutlineTransparency = 1 })
		end
	end
	if ctx.endless then
		ctx:onRelease(fadeOut)
		return nil
	end
	ctx:later(dur, function()
		fadeOut(0.4)
	end)
	return dur + 1.4
end

-- A flash sphere plus an outward spray of `count` motif particles (and chunks, streaks, light).
FX.burst = function(ctx)
	local L, st = ctx.layer, ctx.st
	local size = scaled(L.size or 1.5)
	local count = tonumber(L.count) or 10
	local dur = math.max(tonumber(L.dur) or 0.4, 0.1)
	local lift = 0
	if L.anchor == "front" then
		lift = math.max(2.5, size * 0.5) -- hit height, not buried in the ground
	elseif L.anchor == "feet" then
		lift = size * 0.4
	end
	local pos = ctx.getAnchor().Position + UP * lift
	local cf = CFrame.new(pos)
	flashSphere(ctx, cf, size, size * 2.8, dur)
	ctx.budget = ctx.budget - 3
	starStreaks(ctx, pos, math.min(4 + math.floor(count / 6), 8), size * 2.6, size * 0.22, dur * 0.8)
	chunkSpray(ctx, pos, math.min(count, 26), size * 0.4, size * 10 + 6, dur * 1.6, { up = 0.35 })
	local host = ctx:host(cf)
	ctx:emit(ctx:motifEmitter(host, size * 0.55, size * 5 + 4, size * 12 + 8), count * 1.5)
	local l = ctx:light(host, st.light, size * 7, 5)
	ctx:tween(l, dur * 1.2, { Brightness = 0 })
	return dur * 1.6 + 1.2
end

-- A dash ribbon behind the body plus `afterimages` fading silhouettes.
FX.trail = function(ctx)
	local L, st = ctx.layer, ctx.st
	local W = scaled(L.width or 2)
	local dur = math.max(tonumber(L.dur) or 0.4, 0.1)
	local images = clamp(math.floor(tonumber(L.afterimages) or 0), 0, 6)
	local get = ctx.getAnchor
	local host = ctx:host(get())
	ctx.budget = ctx.budget - 1
	local life = clamp(dur * 0.8, 0.15, 0.5)
	local function ribbon(width, c0, c1, lifetime, glow)
		local a0 = Instance.new("Attachment")
		a0.Position = Vector3.new(0, width * 0.5, 0)
		a0.Parent = host
		local a1 = Instance.new("Attachment")
		a1.Position = Vector3.new(0, -width * 0.5, 0)
		a1.Parent = host
		local tr = Instance.new("Trail")
		tr.Attachment0, tr.Attachment1 = a0, a1
		tr.Color = ColorSequence.new(c0, c1)
		tr.Transparency = seq({ { 0, 0.05 }, { 1, 1 } })
		tr.WidthScale = seq({ { 0, 1 }, { 1, 0.25 } })
		tr.Lifetime = lifetime
		tr.LightEmission = glow
		tr.LightInfluence = 0
		tr.FaceCamera = true
		tr.MinLength = 0.05
		tr.Parent = host
		return tr
	end
	ribbon(W, st.body, st.body, life, st.glow)
	ribbon(W * 0.35, st.inverted and st.rim or st.core, st.inverted and st.rim or st.color, life * 0.7, 1)
	local bits = ctx:motifEmitter(host, 0.6, 0.5, 2, { rate = 30 })
	ctx:job(function(t)
		host.CFrame = get()
		return t < dur
	end)
	ctx:later(dur, function()
		bits.Enabled = false
	end)
	if images > 0 then
		local per = clamp(math.floor(ctx.budget / images), 4, 15)
		for i = 1, images do
			ctx:later((i - 1) * dur / images, function()
				afterimage(ctx, ctx.character, per, 0.35)
			end)
		end
	end
	return dur + 1
end

-- A line from the hand to a point `dist` ahead (`hand` adds a grasping hand at the end); pulls back at the end.
FX.tether = function(ctx)
	local L, st = ctx.layer, ctx.st
	local dist = tonumber(L.dist) or 10
	local W = scaled(L.width or 0.4)
	local dur = math.max(tonumber(L.dur) or 0.6, 0.15)
	local get = ctx.getAnchor
	local o0 = get().Position
	local finish = o0 + ctx.aim * dist
	local target = ctx.opts.Target
	if typeof(target) == "Vector3" and (target - o0).Magnitude < dist then
		finish = target
	end
	local cf0 = CFrame.new(o0)
	local line = ctx:part("Cylinder", V(0.1, W, W), cf0, st.body, st.material, st.inverted and 0 or 0.15)
	local core = ctx:part("Cylinder", V(0.1, W * 0.45, W * 0.45), cf0, st.inverted and st.rim or st.core,
		Enum.Material.Neon, 0)
	ctx.budget = ctx.budget - 3
	local beads = {}
	local nb = ctx:take(clamp(math.floor(dist / 3), 3, 10))
	for i = 1, nb do
		beads[i] = ctx:part("Ball", V1(W * 2.2), cf0, st.body, st.material, 0.1)
	end
	local place, handParts = nil, nil
	if L.hand then
		place, handParts = buildHand(ctx, clamp(W * 5, 1.6, 3.6), st.body, st.material)
		ctx.budget = ctx.budget - 6
	end
	local tipHost = ctx:host(cf0)
	local tipBits = ctx:motifEmitter(tipHost, 0.6, 1, 4, { rate = 25 })
	local light = ctx:light(tipHost, st.light, 10, 2)
	local grabbed = false
	local lineT = st.inverted and 0 or 0.15
	ctx:job(function(t)
		local o = get().Position
		local ext = easeOut(t / 0.13)
		local tip = o:Lerp(finish, ext * (1 - easeIn((t - dur * 0.7) / (dur * 0.3))))
		local v = tip - o
		local d = v.Magnitude
		local fade = clamp((t - dur * 0.85) / (dur * 0.15), 0, 1)
		if d > 0.05 then
			local axis = CFrame.lookAt(o + v * 0.5, tip) * CYL_FWD
			line.CFrame, line.Size = axis, V(d, W, W)
			core.CFrame, core.Size = axis, V(d + 0.05, W * 0.45, W * 0.45)
			local side = v:Cross(UP)
			if side.Magnitude < 1e-3 then
				side = Vector3.new(1, 0, 0)
			end
			side = side.Unit
			for i, b in ipairs(beads) do
				b.CFrame = CFrame.new(o + v * (i / (nb + 1)) + side * math.sin(t * 20 + i) * W * 0.6 * (1 - ext * 0.5))
			end
			if place then
				local curl = 0
				if ext >= 1 then
					curl = clamp((t - 0.13) / 0.12, 0, 1) * 1.5
				end
				place(CFrame.lookAt(tip, tip + v.Unit), curl)
			end
		end
		tipHost.CFrame = CFrame.new(tip)
		if ext >= 1 and not grabbed then
			grabbed = true
			ctx:emit(tipBits, 12)
		end
		line.Transparency, core.Transparency = lerp(lineT, 1, fade), fade
		for _, b in ipairs(beads) do
			b.Transparency = lerp(0.1, 1, fade)
		end
		if handParts then
			for _, hp in ipairs(handParts) do
				hp.Transparency = lerp(0.1, 1, fade)
			end
		end
		if t >= dur then
			tipBits.Enabled, light.Enabled = false, false
			return false
		end
		return true
	end)
	return dur + 0.8
end

-- Ghostly figure: { offset at size 1, part size, shape }
local FIGURE = {
	{ Vector3.new(0, 3, 0), Vector3.new(2, 2, 1), "Block" },
	{ Vector3.new(0, 4.65, 0), Vector3.new(1.3, 1.3, 1.3), "Ball" },
	{ Vector3.new(-1.5, 3.1, 0), Vector3.new(0.9, 2, 0.9), "Block" },
	{ Vector3.new(1.5, 3.1, 0), Vector3.new(0.9, 2, 0.9), "Block" },
	{ Vector3.new(-0.5, 1, 0), Vector3.new(0.9, 2, 0.9), "Block" },
	{ Vector3.new(0.5, 1, 0), Vector3.new(0.9, 2, 0.9), "Block" },
}

-- A portal on the ground and `count` ghostly figures rising out of it.
FX.summon = function(ctx)
	local L, st, rng = ctx.layer, ctx.st, ctx.rng
	local count = clamp(math.floor(tonumber(L.count) or 3), 1, 6)
	local k = scaled(L.size or 1)
	local dur = math.max(tonumber(L.dur) or 1.5, 0.3)
	local base = ctx.getAnchor()
	local pos = base.Position
	local n = clamp(math.floor((ctx.budget - 15) / #FIGURE), 1, count)
	n = qcount(n, 1)
	local portalR = (1.6 + 1.3 * n) * k
	local disc = ctx:part("Cylinder", V(0.15, 0.1, 0.1), CFrame.new(pos + UP * 0.1) * CYL_UP,
		(st.inverted and st.body) or st.color:Lerp(BLACK, 0.6), Enum.Material.SmoothPlastic, 1)
	local rimCF = CFrame.new(pos + UP * 0.12)
	local _, updRim = segmentRing(ctx, rimCF, 12, st.rim, Enum.Material.Neon, 0.3)
	local figures = {}
	local figMat = st.inverted and Enum.Material.SmoothPlastic or Enum.Material.Neon
	for i = 1, n do
		local fcf = base * CFrame.new((i - (n + 1) / 2) * 2.8 * k, 0, rng:NextNumber(-0.6, 0.6) * k)
		local parts = {}
		for j, spec in ipairs(FIGURE) do
			parts[j] = ctx:part(spec[3], spec[2] * k, fcf, st.body, figMat, 1)
		end
		figures[i] = { cf = fcf, parts = parts, delay = 0.08 + (i - 1) * 0.1, bob = rng:NextNumber(0, TAU) }
	end
	local host = ctx:host(CFrame.new(pos + UP * 0.3), V(portalR * 1.6, 0.2, portalR * 1.6))
	local wisps = ctx:elementEmitter(host, 1.2 * k, 20, { shape = Enum.ParticleEmitterShape.Box, speed = nrange(2, 5) })
	local light = ctx:light(host, st.light, portalR * 3, 2)
	flatWave(ctx, CFrame.new(pos + UP * 0.1), portalR * 1.5, 0.5)
	local figT = st.inverted and 0.2 or 0.45
	ctx:job(function(t)
		local fade = clamp((t - (dur - 0.4)) / 0.4, 0, 1)
		local r = portalR * backOut(t / 0.25) * (1 - fade * 0.6)
		disc.Size = V(0.15, r * 2, r * 2)
		disc.Transparency = lerp(0.15, 1, fade)
		updRim(rimCF, r, 0.45 * k, fade, t * 2)
		for _, f in ipairs(figures) do
			local rise = 0
			local tr = 1
			if t >= f.delay then
				rise = backOut((t - f.delay) / 0.45)
				tr = lerp(figT, 1, fade)
			end
			local y = lerp(-5.5 * k, 0, rise) + fade * 2.5 * k + math.sin(t * 3 + f.bob) * 0.15 * k * rise
			local fcf = f.cf * CFrame.new(0, y, 0)
			for j, p in ipairs(f.parts) do
				p.CFrame = fcf * CFrame.new(FIGURE[j][1] * k)
				p.Transparency = tr
			end
		end
		if t >= dur then
			wisps.Enabled, light.Enabled = false, false
			return false
		end
		return true
	end)
	return dur + 1
end

local function launchMeteor(ctx, from, spot, d, fall)
	local st = ctx.st
	local core, shell = glowOrb(ctx, CFrame.new(from), d, 0.3)
	local a0 = Instance.new("Attachment")
	a0.Position = Vector3.new(0, d * 0.45, 0)
	a0.Parent = shell
	local a1 = Instance.new("Attachment")
	a1.Position = Vector3.new(0, -d * 0.45, 0)
	a1.Parent = shell
	local tr = Instance.new("Trail")
	tr.Attachment0, tr.Attachment1 = a0, a1
	tr.Color = ColorSequence.new(st.inverted and st.rim or st.core, st.inverted and st.body or st.color)
	tr.Transparency = seq({ { 0, 0.05 }, { 1, 1 } })
	tr.WidthScale = seq({ { 0, 1 }, { 1, 0 } })
	tr.LightEmission = 1
	tr.LightInfluence = 0
	tr.Lifetime = 0.3
	tr.FaceCamera = true
	tr.Parent = shell
	local fire = ctx:elementEmitter(shell, d * 0.8, 50, { speed = nrange(0.5, 2) })
	ctx:job(function(t)
		local a = clamp(t / fall, 0, 1)
		local p = from:Lerp(spot, a * a)
		core.CFrame, shell.CFrame = CFrame.new(p), CFrame.new(p)
		if a >= 1 then
			core.Transparency, shell.Transparency = 1, 1
			fire.Enabled = false
			impactBurst(ctx, spot + UP * 0.5, d, true)
			return false
		end
		return true
	end)
end

-- `count` fireballs (or the element's shapes) falling from the sky onto an area of `radius`.
FX.meteor = function(ctx)
	local L, rng = ctx.layer, ctx.rng
	local count = clamp(math.floor(tonumber(L.count) or 5), 1, 12)
	local R = scaled(L.radius or 10)
	local d = scaled(L.size or 1.6) * 1.6
	local dur = math.max(tonumber(L.dur) or 1, 0.3)
	local center = ctx.getAnchor().Position
	local n = qcount(clamp(math.floor(ctx.budget / 5), 1, count), 1)
	local back = -ctx.forward
	local fall = 0.38
	for i = 1, n do
		local at = (i - 1) / math.max(n - 1, 1) * dur * 0.55 + rng:NextNumber(0, 0.06)
		local ang = rng:NextNumber(0, TAU)
		local rad = R * math.sqrt(rng:NextNumber(0, 1))
		local spot = groundAt(center + Vector3.new(math.cos(ang) * rad, 0, math.sin(ang) * rad), 20)
		local from = spot + back * 22 + Vector3.new(rng:NextNumber(-6, 6), 75, rng:NextNumber(-6, 6))
		ctx:later(at, function()
			launchMeteor(ctx, from, spot, d, fall)
		end)
	end
	return dur + fall + 1.5
end

-- Jagged bolts from the sky (`sky`) or from the hand to the target point; they flicker and re-form.
FX.lightning = function(ctx)
	local L, st, rng = ctx.layer, ctx.st, ctx.rng
	local count = clamp(math.floor(tonumber(L.count) or 2), 1, 4)
	local dur = math.max(tonumber(L.dur) or 0.35, 0.1)
	local sky = L.sky == true
	local endBase = ctx.getAnchor().Position
	local handGet = anchorGetter(ctx.character, "hand_r", L, ctx.forward)
	local segs = clamp(math.floor((ctx.budget - 2 * count) / count), 4, 10)
	ctx.budget = ctx.budget - segs * count
	local coreColor = st.inverted and st.body or st.core
	local coreMat = st.inverted and Enum.Material.SmoothPlastic or Enum.Material.Neon
	local bolts = {}
	for b = 1, count do
		local target = endBase + Vector3.new(rng:NextNumber(-2.5, 2.5), 0, rng:NextNumber(-2.5, 2.5))
		local origin
		if sky then
			origin = target + Vector3.new(rng:NextNumber(-12, 12), rng:NextNumber(60, 80), rng:NextNumber(-12, 12))
		else
			origin = handGet().Position
		end
		local host = ctx:host(CFrame.new(origin))
		local atts, beams, parts = {}, {}, {}
		for j = 0, segs do
			local a = Instance.new("Attachment")
			a.Parent = host
			atts[j] = a
		end
		for j = 1, segs do
			local beam = Instance.new("Beam")
			beam.Attachment0, beam.Attachment1 = atts[j - 1], atts[j]
			beam.Color = cseq(st.inverted and st.rim or st.color)
			beam.LightEmission = 1
			beam.LightInfluence = 0
			beam.Width0, beam.Width1 = 1.4, 1.4
			beam.FaceCamera = true
			beam.Segments = 1
			beam.Transparency = NumberSequence.new(0.35)
			beam.Parent = host
			beams[j] = beam
			parts[j] = ctx:part("Block", V1(0.28), CFrame.new(origin), coreColor, coreMat, 0)
		end
		bolts[b] = { origin = origin, target = target, host = host, atts = atts, beams = beams, parts = parts }
	end
	local function shape(bolt)
		local o, e = bolt.origin, bolt.target
		local span = e - o
		local len = span.Magnitude
		local side = span:Cross(UP)
		if side.Magnitude < 1e-3 then
			side = Vector3.new(1, 0, 0)
		end
		side = side.Unit
		local up2 = side:Cross(span.Unit).Unit
		local pts = {}
		for j = 0, segs do
			local f = j / segs
			local amp = len * 0.07 * math.sin(math.pi * f)
			pts[j] = o:Lerp(e, f) + side * rng:NextNumber(-amp, amp) + up2 * rng:NextNumber(-amp, amp)
			bolt.atts[j].Position = bolt.host.CFrame:PointToObjectSpace(pts[j])
		end
		for j = 1, segs do
			local a, b2 = pts[j - 1], pts[j]
			bolt.parts[j].CFrame = CFrame.lookAt((a + b2) * 0.5, b2)
			bolt.parts[j].Size = V(0.28, 0.28, (b2 - a).Magnitude + 0.15)
		end
	end
	for _, bolt in ipairs(bolts) do
		shape(bolt)
		impactBurst(ctx, bolt.target + UP * 0.3, 1.6, true)
	end
	local nextFlick = 0.05
	ctx:job(function(t)
		if t >= nextFlick then
			nextFlick = t + 0.05
			for _, bolt in ipairs(bolts) do
				shape(bolt)
			end
		end
		local fade = clamp((t - dur * 0.5) / (dur * 0.5), 0, 1)
		local flicker = 0
		if math.floor(t * 40) % 2 == 1 then
			flicker = 0.35
		end
		local tr = clamp(fade + flicker * (1 - fade), 0, 1)
		if t >= dur then
			tr = 1
		end
		for _, bolt in ipairs(bolts) do
			for _, p in ipairs(bolt.parts) do
				p.Transparency = tr
			end
			for _, beam in ipairs(bolt.beams) do
				beam.Transparency = NumberSequence.new(clamp(0.35 + 0.65 * tr, 0, 1))
			end
		end
		return t < dur
	end)
	return dur + 0.8
end

-- Glowing cracks spreading across the ground from the impact point, then fading.
FX.cracks = function(ctx)
	local L, st, rng = ctx.layer, ctx.st, ctx.rng
	local R = scaled(L.radius or 10)
	local dur = math.max(tonumber(L.dur) or 1.2, 0.3)
	local c = ctx.getAnchor().Position
	local per = 4
	local branches = math.max(3, math.floor(ctx:take(clamp(math.floor(R / 2.5) + 4, 5, 9) * per, 12) / per))
	local w0 = clamp(R * 0.07, 0.35, 1.6)
	local mat = st.inverted and Enum.Material.SmoothPlastic or Enum.Material.Neon
	local spread = 0.18
	for b = 1, branches do
		local ang = (b / branches) * TAU + rng:NextNumber(-0.3, 0.3)
		local p = c
		local reach = R * rng:NextNumber(0.7, 1.05)
		for s = 1, per do
			ang = ang + rng:NextNumber(-0.55, 0.55)
			local step = reach / per * rng:NextNumber(0.75, 1.2)
			local q = groundAt(p + Vector3.new(math.cos(ang), 0, math.sin(ang)) * step, 6)
				+ UP * 0.06
			local len = (q - p).Magnitude
			local w = w0 * lerp(1, 0.3, (s - 1) / per)
			local from = CFrame.lookAt(p, q)
			local to = CFrame.lookAt((p + q) * 0.5, q)
			local part = ctx:part("Block", V(w, 0.12, 0.05), from, st.body, mat, 1)
			local at = (s - 1) / per * spread + b * 0.004
			ctx:later(at, function()
				part.Transparency = (st.inverted and 0) or 0.05
				ctx:tween(part, spread / per + 0.02, { Size = V(w, 0.12, len), CFrame = to }, Enum.EasingStyle.Linear)
			end)
			ctx:later(dur * 0.6 + at, function()
				ctx:tween(part, dur * 0.4, { Transparency = 1 })
			end)
			p = q
		end
	end
	local host = ctx:host(CFrame.new(c + UP * 0.5))
	local l = ctx:light(host, st.light, R * 1.5, 3)
	ctx:tween(l, dur, { Brightness = 0 })
	ctx:emit(ctx:motifEmitter(host, 1.2, 3, 8, { motif = "dust" }), 10)
	return dur + 0.5
end

-- Chunks of the ground (its own colour and material) thrown up, bouncing once and sinking away.
FX.debris = function(ctx)
	local L, st, rng = ctx.layer, ctx.st, ctx.rng
	local count = tonumber(L.count) or 8
	local k = scaled(L.size or 1)
	local dur = math.max(tonumber(L.dur) or 0.9, 0.3)
	local c = ctx.getAnchor().Position
	local _, res = groundBelow(c + UP * 3, 10)
	local gColor, gMat = groundLook(res)
	local groundY = c.Y
	local pieces = {}
	for i = 1, ctx:take(count, 1) do
		local glowBit = i % 4 == 0
		local s = k * rng:NextNumber(0.6, 1.3)
		local size = V(s, s * rng:NextNumber(0.6, 1), s * rng:NextNumber(0.7, 1.1))
		local dir = Vector3.new(rng:NextNumber(-1, 1), 0, rng:NextNumber(-1, 1))
		if dir.Magnitude < 0.05 then
			dir = Vector3.new(1, 0, 0)
		end
		dir = dir.Unit
		local p0 = c + dir * rng:NextNumber(0.5, 2.5) * k + UP * (size.Y * 0.5)
		local part
		if glowBit then
			part = ctx:part("Block", size, CFrame.new(p0), st.inverted and st.rim or st.color, Enum.Material.Neon, 0)
		else
			part = ctx:part("Block", size, CFrame.new(p0), gColor, Enum.Material.Slate, 0)
			pcall(function()
				part.Material = gMat
			end)
		end
		pieces[i] = { part = part, pos = p0, vel = dir * rng:NextNumber(5, 14) + UP * rng:NextNumber(26, 42),
			rot = CFrame.Angles(rng:NextNumber(0, TAU), rng:NextNumber(0, TAU), 0),
			sx = rng:NextNumber(-8, 8), sz = rng:NextNumber(-8, 8), half = size.Y * 0.5, rest = false }
	end
	local g = workspace.Gravity * 0.8
	local life = dur * 1.6
	ctx:job(function(t, dt)
		local fade = clamp((t - dur) / (life - dur), 0, 1)
		for _, pc in ipairs(pieces) do
			if not pc.rest then
				pc.vel = pc.vel - UP * (g * dt)
				pc.pos = pc.pos + pc.vel * dt
				pc.rot = pc.rot * CFrame.Angles(pc.sx * dt, 0, pc.sz * dt)
				if pc.pos.Y <= groundY + pc.half and pc.vel.Y < 0 then
					pc.pos = Vector3.new(pc.pos.X, groundY + pc.half, pc.pos.Z)
					if pc.vel.Y < -12 then
						pc.vel = Vector3.new(pc.vel.X * 0.4, -pc.vel.Y * 0.3, pc.vel.Z * 0.4)
					else
						pc.rest = true
					end
				end
			end
			pc.part.CFrame = CFrame.new(pc.pos - UP * (fade * pc.half * 2)) * pc.rot
			pc.part.Transparency = fade
		end
		return t < life
	end)
	local dust = ctx:emitter(ctx:host(CFrame.new(c + UP * 0.5)), { texture = motifTexture("dust"),
		color = gColor:Lerp(WHITE, 0.25), glow = 0, size = seq({ { 0, 1.5 * k }, { 1, 4 * k } }),
		transparency = seq({ { 0, 0.35 }, { 1, 1 } }), lifetime = nrange(0.6, 1.1), speed = nrange(4, 10),
		spread = Vector2.new(70, 70), drag = 3, accel = Vector3.new(0, 2, 0) })
	ctx:emit(dust, count * 1.5)
	return life + 0.3
end

-- Spikes / crystals bursting up in a `line` ahead or a `ring` around, then sinking back.
FX.spikes = function(ctx)
	local L, st, rng = ctx.layer, ctx.st, ctx.rng
	local length = tonumber(L.length) or 20
	local count = clamp(math.floor(tonumber(L.count) or 6), 1, 16)
	local H = scaled(L.height or 4)
	local dur = math.max(tonumber(L.dur) or 1, 0.3)
	local base = ctx.getAnchor()
	local fwd = ctx.forward
	local right = fwd:Cross(UP).Unit
	local ring = L.pattern == "ring"
	local perSpike = 2
	if st.inverted then
		perSpike = 4
	end
	local n = math.max(1, math.floor(ctx:take(count * perSpike, perSpike) / perSpike))
	local travel = 0.32
	local host = ctx:host(base)
	local puff = ctx:motifEmitter(host, 0.9, 4, 10, { motif = "dust" })
	for i = 1, n do
		local u = 1
		if n > 1 then
			u = (i - 1) / (n - 1)
		end
		local pos
		local h = H * rng:NextNumber(0.8, 1.15)
		if ring then
			local a = (i / n) * TAU + rng:NextNumber(-0.15, 0.15)
			pos = base.Position + (CFrame.Angles(0, a, 0) * fwd) * clamp(length * 0.4, 4, 20)
		else
			pos = base.Position + fwd * lerp(2.5, length, u) + right * rng:NextNumber(-1.2, 1.2)
			h = h * lerp(0.8, 1.2, u)
		end
		pos = groundAt(pos, 12)
		local cf = CFrame.new(pos) * CFrame.Angles(0, rng:NextNumber(0, TAU), 0)
			* CFrame.Angles(rng:NextNumber(-0.25, 0.25), 0, rng:NextNumber(-0.25, 0.25))
		local wedges = {}
		local function addPair(scale, color, mat, tr)
			local sz = V(h * 0.24 * scale, h * scale, h * 0.3 * scale)
			-- hidden until it rises, so it never shows under a thin floor
			local w1 = ctx:part("Wedge", sz, cf, color, mat, 1)
			table.insert(wedges, { w1, ctx:part("Wedge", sz, cf, color, mat, 1), scale, tr })
		end
		addPair(1, st.body, st.material, 0)
		if st.inverted then
			addPair(1.08, st.rim, Enum.Material.ForceField, 0)
		end
		local function placeAt(yOff)
			for _, w in ipairs(wedges) do
				local hs = h * w[3]
				local c0 = cf * CFrame.new(0, yOff, 0)
				w[1].CFrame = c0 * CFrame.new(0, hs * 0.5, -hs * 0.15)
				w[2].CFrame = c0 * CFrame.new(0, hs * 0.5, hs * 0.15) * CFrame.Angles(0, math.pi, 0)
			end
		end
		placeAt(-h - 0.3)
		local at = u * travel
		if ring then
			at = rng:NextNumber(0, 0.06)
		end
		ctx:later(at, function()
			host.CFrame = CFrame.new(pos)
			ctx:emit(puff, 5)
			for _, w in ipairs(wedges) do
				w[1].Transparency, w[2].Transparency = w[4], w[4]
			end
			ctx:job(function(t)
				placeAt(lerp(-h - 0.3, 0, backOut(t / 0.14)))
				return t < 0.14
			end)
		end)
		ctx:later(dur * 0.75 + at * 0.5, function()
			ctx:job(function(t)
				local e = easeIn(t / (dur * 0.25))
				placeAt(lerp(0, -h - 0.3, e))
				for _, w in ipairs(wedges) do
					local tr = lerp(w[4], 1, e)
					w[1].Transparency, w[2].Transparency = tr, tr
				end
				return t < dur * 0.25
			end)
		end)
	end
	return dur + travel + 0.6
end

-- A spinning funnel of streaks round the body, widening with height.
FX.cyclone = function(ctx)
	local L, st, rng = ctx.layer, ctx.st, ctx.rng
	local R = scaled(L.radius or 8)
	local H = scaled(L.height or 8)
	local dur = math.max(tonumber(L.dur) or 0.8, 0.2)
	local get = ctx.getAnchor
	local start = get().Position
	local feet = feetPos(ctx.character) or (start - UP * 3)
	local drop = start.Y - feet.Y
	local streaks = {}
	local n = ctx:take(16, 6)
	for i = 1, n do
		local isCore = i % 3 == 0
		local color, mat = st.body, st.material
		if isCore then
			color, mat = (st.inverted and st.rim) or st.core, Enum.Material.Neon
		end
		streaks[i] = { part = ctx:part("Block", V1(0.1), CFrame.new(start), color, mat, 1),
			h = (i - 1) / n, a = rng:NextNumber(0, TAU), w = rng:NextNumber(0.2, 0.45), len = rng:NextNumber(0.8, 1.2) }
	end
	local host = ctx:host(CFrame.new(feet + UP * (H * 0.5)), V(R * 1.4, H, R * 1.4))
	local box = Enum.ParticleEmitterShape.Box
	local swirl = ctx:elementEmitter(host, 1.2, 25, { shape = box, speed = nrange(1, 4) })
	local bits = ctx:motifEmitter(host, 0.6, 2, 6, { rate = 14, shape = box })
	flatWave(ctx, CFrame.new(feet + UP * 0.1), R * 1.3, 0.5)
	ctx:job(function(t)
		local c = get().Position - UP * drop
		local vis = clamp(t / 0.12, 0, 1) * (1 - clamp((t - (dur - 0.25)) / 0.25, 0, 1))
		host.CFrame = CFrame.new(c + UP * (H * 0.5))
		for _, s in ipairs(streaks) do
			local hf = (s.h + t * 0.6) % 1
			local r = R * (0.3 + 0.7 * hf)
			local a = s.a + t * (10 - 4 * hf)
			local p = c + Vector3.new(math.cos(a) * r, hf * H, math.sin(a) * r)
			s.part.CFrame = CFrame.lookAt(p, p + Vector3.new(-math.sin(a), 0.18, math.cos(a)))
			s.part.Size = V(0.12, s.w * (0.6 + hf), r * 0.9 * s.len)
			s.part.Transparency = lerp(1, 0.15 + 0.4 * hf, vis)
		end
		if t >= dur then
			swirl.Enabled, bits.Enabled = false, false
			for _, s in ipairs(streaks) do
				s.part.Transparency = 1
			end
			return false
		end
		return true
	end)
	return dur + 1
end

-- --------------------------------------------------------------- screen effects (this client's screen only)
local SCREEN = {}
local screenItems = {}

local function screenGui()
	local player = Players.LocalPlayer
	local pg = player and player:FindFirstChildOfClass("PlayerGui")
	if not pg then
		return nil
	end
	local gui = pg:FindFirstChild("PowerVFX_Screen")
	if not gui then
		gui = Instance.new("ScreenGui")
		gui.Name = "PowerVFX_Screen"
		gui.IgnoreGuiInset = true
		gui.ResetOnSpawn = false
		gui.DisplayOrder = 60
		gui.Parent = pg
	end
	return gui
end

-- 1 within `full` studs of the camera, fading to 0 at `reach`.
local function screenFactor(pos, full, reach)
	local cam = workspace.CurrentCamera
	if not PowerVFX.ScreenEffects or not pos or not cam then
		return 0
	end
	local d = (cam.CFrame.Position - pos).Magnitude
	if d <= full then
		return 1
	end
	if d >= reach then
		return 0
	end
	return 1 - (d - full) / (reach - full)
end

-- Every flash / darken is its own instance, so overlapping ones never fight over shared Lighting state.
local function tempScreenItem(inst, life)
	screenItems[inst] = true
	Debris:AddItem(inst, life + 1)
	task.delay(life, function()
		screenItems[inst] = nil
		inst:Destroy()
	end)
end

local function tweenProps(inst, t, props)
	local info = TweenInfo.new(math.max(t, 0.01), Enum.EasingStyle.Quad, Enum.EasingDirection.Out)
	TweenService:Create(inst, info, props):Play()
end

-- Brief full-screen flash in the layer colour (inverted recipes flash dark and desaturated).
SCREEN.flash = function(layer, recipe, pos)
	local f = screenFactor(pos, 45, 180)
	if f <= 0.02 then
		return
	end
	local st = makeStyle(recipe, layer.color or "core")
	local i = clamp((tonumber(layer.intensity) or 0.5) * f * (tonumber(PowerVFX.FlashScale) or 1), 0, 1)
	if i <= 0.01 then
		return
	end
	local dur = math.max(tonumber(layer.dur) or 0.25, 0.05)
	local gui = screenGui()
	if gui then
		local frame = Instance.new("Frame")
		frame.Name = "Flash"
		frame.Size = UDim2.fromScale(1, 1)
		frame.BorderSizePixel = 0
		frame.BackgroundColor3 = st.inverted and st.body or st.core:Lerp(st.color, 0.3)
		frame.BackgroundTransparency = 1 - i * 0.8
		frame.Parent = gui
		tweenProps(frame, dur, { BackgroundTransparency = 1 })
		tempScreenItem(frame, dur + 0.05)
	end
	local cam = workspace.CurrentCamera
	if cam then
		local cc = Instance.new("ColorCorrectionEffect")
		cc.Name = "PowerVFX_Flash"
		cc.Brightness = (st.inverted and -0.3 or 0.3) * i
		cc.Contrast = 0.25 * i
		cc.Saturation = (st.inverted and -0.8 or 0.15) * i
		cc.Parent = cam
		tweenProps(cc, dur * 1.4, { Brightness = 0, Contrast = 0, Saturation = 0 })
		tempScreenItem(cc, dur * 1.4 + 0.05)
	end
end

-- v4: the hold version of a move (its _Release clip) has its own, bigger layers on its own markers.
local function layersFor(recipe, phase)
	if phase == "Release" and type(recipe.ReleaseLayers) == "table" then
		return recipe.ReleaseLayers
	end
	return recipe.Layers or {}
end

local function zoneReach(recipe)
	local best = nil
	for _, l in ipairs(recipe.Layers or {}) do
		if l.fx == "zone" and tonumber(l.radius) then
			best = math.max(best or 0, scaled(l.radius))
		end
	end
	return best
end

-- The screen / sky darkens: within the recipe's zone radius when it has one, else ~150 studs.
SCREEN.darken = function(layer, recipe, pos)
	local zone = zoneReach(recipe)
	local full = 150
	if zone then
		full = math.max(zone, 20)
	end
	local f = screenFactor(pos, full, full + 30)
	local cam = workspace.CurrentCamera
	if f <= 0.02 or not cam then
		return
	end
	local i = clamp((tonumber(layer.intensity) or 0.5) * f, 0, 1)
	local dur = math.max(tonumber(layer.dur) or 1.5, 0.4)
	local fadeIn, fadeOut = 0.25, 0.45
	local cc = Instance.new("ColorCorrectionEffect")
	cc.Name = "PowerVFX_Darken"
	cc.Parent = cam
	local strength = 1
	if recipe.Inverted then
		strength = 1.3
	end
	tweenProps(cc, fadeIn, { Brightness = -0.32 * i * strength, Contrast = 0.18 * i, Saturation = -0.45 * i * strength,
		TintColor = WHITE:Lerp(C(150, 150, 210), 0.6 * i) })
	task.delay(math.max(dur - fadeOut, fadeIn), function()
		if cc.Parent then
			tweenProps(cc, fadeOut, { Brightness = 0, Contrast = 0, Saturation = 0, TintColor = WHITE })
		end
	end)
	tempScreenItem(cc, math.max(dur, fadeIn + fadeOut) + 0.05)
end

-- Camera shake: every active shake is summed into one offset, applied after the camera scripts and undone
-- before them next frame, so overlapping shakes never drift the camera and it is restored when they end.
local shakes = {}
local shakeBound = false
local shakeApplied = nil
local shakeCounter = 0

local function shakeUndo()
	local cam = workspace.CurrentCamera
	if shakeApplied and cam then
		cam.CFrame = cam.CFrame * shakeApplied:Inverse()
	end
	shakeApplied = nil
end

local function stopShake()
	shakes = {}
	if shakeBound then
		shakeBound = false
		RunService:UnbindFromRenderStep("PowerVFX_ShakeUndo")
		RunService:UnbindFromRenderStep("PowerVFX_Shake")
	end
	shakeUndo()
end

local function shakeApply(dt)
	local cam = workspace.CurrentCamera
	local rx, ry, rz, px, py = 0, 0, 0, 0, 0
	for i = #shakes, 1, -1 do
		local s = shakes[i]
		s.t = s.t + (dt or 0)
		local a = s.t / s.dur
		if a >= 1 then
			table.remove(shakes, i)
		else
			local k = s.amp * (1 - a) * (1 - a)
			local n = s.t * 22
			rx = rx + math.noise(n, s.seed, 0.5) * k * 0.08
			ry = ry + math.noise(s.seed, n, 0.5) * k * 0.08
			rz = rz + math.noise(0.5, s.seed, n) * k * 0.05
			px = px + math.noise(n, 0.5, s.seed) * k * 0.9
			py = py + math.noise(s.seed, 0.5, n) * k * 0.9
		end
	end
	if #shakes == 0 or not cam then
		stopShake()
		return
	end
	local offset = CFrame.new(px, py, 0) * CFrame.Angles(rx, ry, rz)
	cam.CFrame = cam.CFrame * offset
	shakeApplied = offset
end

local function addShake(amp, dur)
	amp = amp * clamp(tonumber(PowerVFX.ShakeScale) or 1, 0, 1)
	if amp <= 0.005 then
		return
	end
	shakeCounter = shakeCounter + 1
	table.insert(shakes, { t = 0, dur = dur, amp = amp, seed = (shakeCounter * 7.31) % 97 + 0.37 })
	if not shakeBound then
		shakeBound = true
		RunService:BindToRenderStep("PowerVFX_ShakeUndo", Enum.RenderPriority.First.Value, shakeUndo)
		RunService:BindToRenderStep("PowerVFX_Shake", Enum.RenderPriority.Camera.Value + 1, shakeApply)
	end
end

SCREEN.shake = function(layer, _, pos)
	local f = screenFactor(pos, 30, 160)
	if f > 0.02 then
		addShake(clamp((tonumber(layer.intensity) or 0.4) * f, 0, 1.5), math.max(tonumber(layer.dur) or 0.3, 0.05))
	end
end

-- ------------------------------------------------------------------------------- hero set-pieces (recipes v2)
-- fx = "hero": one big set-piece per ability, drawn from its description (a dragon, a giant falling blade, a tidal
-- wave, an eye in the sky...). Fields: shape, species, size (main dimension, studs), dist (studs ahead of the
-- caster's feet where it strikes; 0 = on the caster), strike (seconds after the layer starts when it hits), dur,
-- color, color2. Built from Neon / ForceField parts, WedgePart pairs, emitters and per-frame placement: it arrives
-- at `strike`, hits (burst + flat shockwave + camera shake) and fades out by `dur`. Parts come from
-- PowerVFX.MaxPartsPerHero (counts scale with Quality; sizes never do). Kept after the shake code so strikes can
-- shake the camera. Unknown shapes draw a sigil.
local HERO = {}
PowerVFX.HeroShapes = HERO

local function heroShake(pos, amp, dur)
	local f = screenFactor(pos, 40, 260)
	if f > 0.02 then
		addShake(clamp(amp * f, 0, 1.5), dur)
	end
end

local function easeInOut(x)
	x = clamp(x, 0, 1)
	return x * x * (3 - 2 * x)
end

local function bezier(p0, p1, p2, p3, u)
	local v = 1 - u
	return p0 * (v * v * v) + p1 * (3 * v * v * u) + p2 * (3 * v * u * u) + p3 * (u * u * u)
end

-- Piecewise-linear lookup: xs ascending, ys the values at them.
local function interp(x, xs, ys)
	if x <= xs[1] then
		return ys[1]
	end
	for i = 2, #xs do
		if x <= xs[i] then
			return lerp(ys[i - 1], ys[i], (x - xs[i - 1]) / math.max(xs[i] - xs[i - 1], 1e-6))
		end
	end
	return ys[#ys]
end

-- Ground under pos, searching well above and below (for set-pieces that travel over hills).
local function groundUnder(pos)
	return (groundBelow(pos + UP * 40, 120)) or pos
end

-- CFrame at p whose -Z points along dir (safe when dir is vertical or zero).
local function lookAlong(p, dir, up)
	if dir.Magnitude < 1e-4 then
		return CFrame.new(p)
	end
	dir = dir.Unit
	up = up or UP
	if math.abs(dir:Dot(up)) > 0.97 then
		up = Vector3.new(1, 0, 0)
		if math.abs(dir.X) > 0.9 then
			up = Vector3.new(0, 0, 1)
		end
	end
	return CFrame.lookAt(p, p + dir, up)
end

-- CFrame at pos whose -Z faces the camera (a billboard), else facing `fallback`.
local function facingCamera(pos, fallback)
	local cam = workspace.CurrentCamera
	if cam then
		local d = cam.CFrame.Position - pos
		if d.Magnitude > 0.5 and math.abs(d.Unit.Y) < 0.97 then
			return CFrame.lookAt(pos, cam.CFrame.Position)
		end
	end
	return lookAlong(pos, fallback)
end

local function rimSize(size)
	local pad = clamp(math.min(size.X, size.Y, size.Z) * 0.12, 0.12, 1.2)
	return size + Vector3.new(pad, pad, pad)
end

-- One set-piece being built: pieces fade together with the layer's visibility envelope.
local Hero = {}
Hero.__index = Hero

local function newHero(ctx)
	local L = ctx.layer
	local h = setmetatable({}, Hero)
	h.ctx, h.L, h.st, h.rng = ctx, L, ctx.st, ctx.rng
	h.st2 = makeStyle(ctx.recipe, L.color2 or "second")
	h.inv = ctx.st.inverted
	h.species = tostring(L.species or "")
	h.S = math.max(scaled(L.size or 30), 1)
	h.dist = math.max(tonumber(L.dist) or 0, 0)
	h.dur = math.max(tonumber(L.dur) or 2.5, 0.6)
	h.strike = clamp(tonumber(L.strike) or 0.5, 0.05, math.max(h.dur - 0.25, 0.05))
	h.fwd = ctx.forward
	h.right = ctx.forward:Cross(UP).Unit
	h.C0 = feetPos(ctx.character) or ctx.getAnchor().Position
	h.T = h.C0
	if h.dist > 0 then
		h.T = frontPos(ctx.character, h.dist, h.fwd) or (h.C0 + h.fwd * h.dist)
	end
	h.pieces, h.emitters, h.lights = {}, {}, {}
	h.vis = 0
	h.reserve = math.min(14, ctx.budget) -- kept back for the strike's burst
	ctx.budget = ctx.budget - h.reserve
	return h
end

-- A part of the set-piece. o.kind: "body" (default), "second" (color2), "accent" (white-hot core / inverted rim),
-- "ghost" (very translucent); o.t base transparency, o.color, o.mat; o.rim: inverted recipes add a ForceField
-- shell in the rim colour (the hairline rim).
function Hero:add(shape, size, o)
	o = o or {}
	local st, ctx = self.st, self.ctx
	local kind = o.kind or "body"
	local color, mat, t = st.body, st.material, 0.3
	if self.inv then
		mat, t = Enum.Material.SmoothPlastic, 0.04
		if kind == "accent" then
			color, mat, t = st.rim, Enum.Material.Neon, 0
		end
	elseif kind == "second" then
		color = self.st2.color
	elseif kind == "accent" then
		color, t = st.core, 0
	elseif kind == "ghost" then
		t = 0.62
	end
	if o.color then
		color = o.color
	end
	if o.mat then
		mat = o.mat
	end
	if o.t then
		t = o.t
		if self.inv and kind ~= "accent" and not o.color then
			t = math.min(t, 0.25) -- inverted bodies stay starless black
		end
	end
	local p = ctx:part(shape, size, CFrame.new(self.C0), color, mat, 1)
	ctx.budget = ctx.budget - 1
	local pc = { part = p, t = t, size = size, alpha = 1, hidden = false }
	if self.inv and o.rim and ctx.budget > 0 then
		ctx.budget = ctx.budget - 1
		pc.rim = ctx:part(shape, rimSize(size), p.CFrame, st.rim, Enum.Material.ForceField, 1)
	end
	table.insert(self.pieces, pc)
	return pc
end

-- How many of n parts (scaled by Quality, at least `minimum`) fit in what is left of the budget. Unlike
-- ctx:take it reserves nothing: add() spends one per part as it is made.
function Hero:count(n, minimum)
	local want = qcount(n, minimum)
	if want > self.ctx.budget then
		want = math.max(self.ctx.budget, math.min(minimum or 0, want), 0)
	end
	return want
end

function Hero:put(pc, cf, size)
	if not pc then
		return
	end
	pc.part.CFrame = cf
	if size then
		pc.size = size
		pc.part.Size = size
	end
	if pc.rim then
		pc.rim.CFrame = cf
		if size then
			pc.rim.Size = rimSize(size)
		end
	end
end

-- Two WedgeParts back to back: a flat isosceles triangle. putSpike(s, cf) puts its base centre at cf with the
-- apex at cf * (0, len, 0) (the triangle lies in cf's YZ plane).
function Hero:spike(len, width, thick, o)
	local sz = V(thick, len, width * 0.5)
	return { a = self:add("Wedge", sz, o), b = self:add("Wedge", sz, o), len = len, width = width, thick = thick }
end

function Hero:putSpike(s, cf, len, width)
	len = len or s.len
	width = width or s.width
	local sz = V(s.thick, len, width * 0.5)
	self:put(s.a, cf * CFrame.new(0, len * 0.5, -width * 0.25), sz)
	self:put(s.b, cf * CFrame.new(0, len * 0.5, width * 0.25) * CFrame.Angles(0, math.pi, 0), sz)
end

function Hero:hideSpike(s, hidden)
	s.a.hidden, s.b.hidden = hidden, hidden
end

-- A flat triangle a b c from two wedges (o as in add).
function Hero:tri(o)
	return { self:add("Wedge", V1(0.2), o), self:add("Wedge", V1(0.2), o) }
end

function Hero:putTri(tr, a, b, c, thick)
	setTriangle(tr[1].part, tr[2].part, a, b, c, thick)
end

function Hero:emitter(e)
	table.insert(self.emitters, e)
	return e
end

function Hero:light(parent, rangeStuds, brightness, color)
	local l = self.ctx:light(parent, color or self.st.light, rangeStuds, brightness)
	table.insert(self.lights, { l, brightness })
	return l
end

-- Invisible host that carries emitters / lights for this set-piece.
function Hero:host(cf, size)
	self.ctx.budget = self.ctx.budget - 1
	return self.ctx:host(cf, size)
end

function Hero:apply(vis)
	for _, pc in ipairs(self.pieces) do
		local k = vis * pc.alpha
		if pc.hidden then
			k = 0
		end
		pc.part.Transparency = lerp(pc.t, 1, 1 - k)
		if pc.rim then
			pc.rim.Transparency = 1 - k
		end
	end
	for _, lt in ipairs(self.lights) do
		lt[1].Brightness = lt[2] * vis
	end
end

function Hero:finish()
	for _, pc in ipairs(self.pieces) do
		pc.part.Transparency = 1
		if pc.rim then
			pc.rim.Transparency = 1
		end
	end
	for _, e in ipairs(self.emitters) do
		e.Enabled = false
	end
	for _, lt in ipairs(self.lights) do
		lt[1].Enabled = false
	end
end

-- The hit: flash + motif spray + chunks + star streaks, a wide flat shockwave and a camera shake.
function Hero:impact(pos, scale)
	local ctx = self.ctx
	ctx.budget = ctx.budget + self.reserve
	self.reserve = 0
	scale = clamp(scale, 1, 14)
	impactBurst(ctx, pos + UP * math.min(scale * 0.3, 3), scale, false)
	flatWave(ctx, CFrame.new(pos + UP * 0.2), scale * 7, 0.8)
	heroShake(pos, clamp(0.3 + scale * 0.07, 0.3, 1.2), clamp(0.3 + scale * 0.04, 0.3, 0.8))
end

-- serpent (serpent / dragon / vine): a chain of diamond-section segments on a bezier from behind the caster, up
-- and over, diving into the ground at the strike point. Dragons add horns and a fiery breath trail.
HERO.serpent = function(h)
	local ctx, L = h.ctx, h.S
	local sp = h.species
	local dragon = sp == "dragon"
	local vine = sp == "vine"
	local th = clamp(L * 0.075, 2.5, 15)
	if vine then
		th = th * 0.7
	end
	local C0, fwd, right = h.C0, h.fwd, h.right
	local T, side = h.T, right
	if h.dist <= 0 then
		T = groundUnder(C0 + fwd * clamp(L * 0.1, 6, 24))
		side = (right - fwd * 0.3).Unit
	end
	local P0 = C0 - fwd * (L * 0.22) + side * (L * 0.25) - UP * (th * 3)
	local P1 = C0 - fwd * (L * 0.15) + side * (L * 0.1) + UP * (L * 0.55)
	local P2 = T - fwd * (L * 0.05) - side * (L * 0.1) + UP * (L * 0.5)
	local plen = (P1 - P0).Magnitude + (P2 - P1).Magnitude + (T - P2).Magnitude
	local dv = ((T - P2).Unit - UP * 0.6).Unit
	local function path(v)
		if v < 0 then
			return P0 + UP * (v * plen)
		elseif v > 1 then
			return T + dv * ((v - 1) * plen)
		end
		return bezier(P0, P1, P2, T, v)
	end
	local n = h:count(14, 6)
	local frac = math.min(0.95, L / plen)
	local segLen = plen * frac / math.max(n - 1, 1) * 1.35
	local PX = { 0, 0.06, 0.25, 0.6, 1 }
	local PY = { 1.1, 0.9, 1.15, 0.8, 0.12 }
	local segs = {}
	for i = 1, n do
		local u = (i - 1) / math.max(n - 1, 1)
		local kind = "body"
		if i % 4 == 0 then
			kind = "second"
		end
		segs[i] = { pc = h:add("Block", V1(1), { kind = kind, rim = true }), u = u, w = interp(u, PX, PY) * th * 2 }
	end
	local head, jaw, horns, eyes = nil, nil, {}, {}
	if vine then
		head = h:spike(th * 2.6, th * 1.6, th * 0.8, { kind = "second", rim = true })
	else
		head = h:add("Block", V(th * 2.2, th * 1.3, th * 3), { rim = true })
		jaw = h:add("Wedge", V(th * 1.8, th * 0.7, th * 2.6), { rim = true })
		for k = 1, 2 do
			eyes[k] = h:add("Ball", V1(th * 0.45), { kind = "accent" })
		end
		if dragon then
			for k = 1, 2 do
				horns[k] = h:add("Wedge", V(th * 0.35, th * 2.4, th * 0.9), { kind = "second" })
			end
		end
	end
	local headHost = h:host(CFrame.new(P0))
	if dragon then
		h:emitter(ctx:elementEmitter(headHost, th * 0.5, 30, { speed = nrange(th * 0.5, th * 1.5) }))
	end
	local motif = nil
	if vine then
		motif = "leaf"
	end
	h:emitter(ctx:motifEmitter(headHost, clamp(th * 0.25, 0.6, 3), 1, th, { rate = 18, motif = motif }))
	h:light(headHost, th * 6, 3)
	local groundY = math.min(C0.Y, T.Y) - 0.5
	h.hit, h.hitScale = T, clamp(L * 0.05, 2, 12)
	local pts = {}
	return function(t)
		local q = t / h.strike
		local vh = easeInOut(math.min(q, 1)) + math.max(q - 1, 0) * 0.35
		for i, s in ipairs(segs) do
			local v = vh - s.u * frac
			pts[i] = { p = path(v), v = v }
		end
		for i, s in ipairs(segs) do
			local a, b = pts[math.max(i - 1, 1)].p, pts[math.min(i + 1, n)].p
			local tan = a - b
			if tan.Magnitude < 1e-3 then
				tan = fwd
			end
			tan = tan.Unit
			local sideDir = tan:Cross(UP)
			if sideDir.Magnitude < 1e-3 then
				sideDir = right
			end
			local p = pts[i].p + sideDir.Unit * (math.sin(pts[i].v * 16 - t * 9) * th * 1.1)
			pts[i].p, pts[i].tan = p, tan
			h:put(s.pc, lookAlong(p, tan) * CFrame.Angles(0, 0, math.pi / 4), V(s.w, s.w, segLen))
			s.pc.hidden = p.Y < groundY
		end
		local hp, tan = pts[1].p, pts[1].tan
		local hcf = lookAlong(hp + tan * (th * 1.2), tan)
		headHost.CFrame = hcf
		local under = hp.Y < groundY
		if vine then
			h:putSpike(head, lookAlong(hp, tan) * CFrame.Angles(-math.pi / 2, 0, 0))
			h:hideSpike(head, under)
			return
		end
		local mouth = 0.08
		if q > 0.7 and q < 1.25 then
			mouth = 0.4
		end
		h:put(head, hcf)
		h:put(jaw, hcf * CFrame.new(0, -th * 0.5, th * 1.2) * CFrame.Angles(-mouth, 0, 0) * CFrame.new(0, -th * 0.35, -th * 1.3))
		head.hidden, jaw.hidden = under, under
		for k, e in ipairs(eyes) do
			local sg = k * 2 - 3
			h:put(e, hcf * CFrame.new(sg * th * 0.8, th * 0.35, -th * 0.6))
			e.hidden = under
		end
		for k, hn in ipairs(horns) do
			local sg = k * 2 - 3
			h:put(hn, hcf * CFrame.new(sg * th * 0.65, th * 0.9, th * 0.9) * CFrame.Angles(math.rad(55), 0, sg * math.rad(18)))
			hn.hidden = under
		end
	end
end

-- bird (phoenix / eagle / owl / raven / swan): body, head, beak, fan tail and two flapping wings (two triangles
-- each), swooping onto the strike point, or circling above the caster when dist = 0. Phoenixes trail fire.
HERO.bird = function(h)
	local ctx, st, S = h.ctx, h.st, h.S
	local sp = h.species
	local fwd, right, C0 = h.fwd, h.right, h.C0
	local span, chord = S * 0.5, S * 0.16
	local headD = S * 0.1
	if sp == "owl" then
		span, chord, headD = S * 0.43, S * 0.21, S * 0.14
	elseif sp == "swan" then
		span, chord = S * 0.52, S * 0.14
	elseif sp == "dove" then
		span, chord, headD = S * 0.46, S * 0.17, S * 0.09
	end
	local body = h:add("Block", V(S * 0.09, S * 0.08, S * 0.3), { rim = true })
	local head = h:add("Ball", V1(headD), { rim = true })
	local neck = nil
	if sp == "swan" then
		neck = h:add("Block", V(S * 0.035, S * 0.16, S * 0.035), { rim = true })
	end
	local beak = h:add("Wedge", V(S * 0.03, S * 0.035, S * 0.07), { kind = "second" })
	local eyes = { h:add("Ball", V1(S * 0.022), { kind = "accent" }), h:add("Ball", V1(S * 0.022), { kind = "accent" }) }
	local tail = h:spike(S * 0.2, S * 0.16, math.max(S * 0.012, 0.2), { kind = "second" })
	local wings = {}
	for k = 1, 2 do
		wings[k] = { inner = h:tri({ rim = false }), outer = h:tri({ kind = "second", t = 0.4 }),
			edge = h:add("Block", V(0.3, 0.3, 1), { kind = "accent" }) }
	end
	local host = h:host(CFrame.new(C0))
	local phoenix = sp == "phoenix"
	if phoenix then
		h:emitter(ctx:emitter(host, { texture = TEX.fire, colorSeq = ColorSequence.new({
			ColorSequenceKeypoint.new(0, st.core), ColorSequenceKeypoint.new(0.3, st.color),
			ColorSequenceKeypoint.new(1, h.st2.color) }), glow = st.glow, size = seq({ { 0, S * 0.08 }, { 1, 0 } }),
			lifetime = nrange(0.5, 0.9), speed = nrange(0.5, 2), rate = 60, accel = Vector3.new(0, 6, 0) }))
		local a0, a1 = Instance.new("Attachment"), Instance.new("Attachment")
		a0.Position, a1.Position = Vector3.new(0, S * 0.04, 0), Vector3.new(0, -S * 0.04, 0)
		a0.Parent, a1.Parent = body.part, body.part
		local tr = Instance.new("Trail")
		tr.Attachment0, tr.Attachment1 = a0, a1
		tr.Color = ColorSequence.new(st.inverted and st.rim or st.core, st.inverted and st.body or h.st2.color)
		tr.Transparency = seq({ { 0, 0.15 }, { 1, 1 } })
		tr.WidthScale = seq({ { 0, 1 }, { 1, 0 } })
		tr.LightEmission, tr.LightInfluence = st.glow, 0
		tr.Lifetime, tr.FaceCamera = 0.6, true
		tr.Parent = body.part
	end
	local feather = "feather"
	if phoenix then
		feather = "ember"
	end
	h:emitter(ctx:motifEmitter(host, clamp(S * 0.03, 0.6, 3), 1, 6, { rate = 16, motif = feather }))
	h:light(host, S, 3)
	local dist, strike = h.dist, h.strike
	local T = h.T
	local S0 = C0 - fwd * (S * 0.4) + UP * (S * 0.9) + right * (S * 0.5)
	local M = C0 + fwd * (dist * 0.35) + UP * (S * 0.75) - right * (S * 0.2)
	local Tg = T + UP * (S * 0.05 + 2.5)
	local P2 = Tg + UP * (S * 0.4)
	h.hit, h.hitScale = T, clamp(S * 0.06, 2, 10)
	local thick = math.max(S * 0.012, 0.2)
	local TAIL_ROT = CFrame.fromMatrix(ZERO, UP, Vector3.new(0, 0, 1), Vector3.new(1, 0, 0)) -- flat fan pointing back
	return function(t)
		local q = t / strike
		local pos, f, flap, bank
		if dist > 0 then
			if q <= 1 then
				local u = easeInOut(q)
				pos = bezier(S0, M, P2, Tg, u)
				f = bezier(S0, M, P2, Tg, math.min(u + 0.02, 1)) - bezier(S0, M, P2, Tg, math.max(u - 0.02, 0))
			else
				local b = t - strike
				pos = Tg + fwd * (S * 0.8 * b) + UP * (S * 1.2 * b * b)
				f = fwd + UP * (2.4 * b)
			end
			flap = 0.55 * math.sin(t * 10)
			if q > 0.55 and q < 1 then
				flap = 0.9
			end
			bank = 0.15 * math.sin(t * 3)
		else
			local a = t * 2
			local rr = S * 0.55
			pos = C0 + Vector3.new(math.cos(a) * rr, S * 0.25 + 8, math.sin(a) * rr)
			f = Vector3.new(-math.sin(a), 0, math.cos(a))
			flap = 0.6 * math.sin(t * 7)
			if math.abs(q - 1) < 0.15 then
				flap = -0.8
			end
			bank = 0.35
		end
		local bcf = lookAlong(pos, f) * CFrame.Angles(0, 0, bank)
		h:put(body, bcf)
		host.CFrame = bcf
		local hcf = bcf * CFrame.new(0, S * 0.03, -S * 0.19)
		if neck then
			h:put(neck, bcf * CFrame.new(0, S * 0.08, -S * 0.15) * CFrame.Angles(math.rad(-20), 0, 0))
			hcf = bcf * CFrame.new(0, S * 0.17, -S * 0.21)
		end
		h:put(head, hcf)
		h:put(beak, hcf * CFrame.new(0, -headD * 0.1, -headD * 0.75))
		for k, e in ipairs(eyes) do
			h:put(e, hcf * CFrame.new((k * 2 - 3) * headD * 0.32, headD * 0.15, -headD * 0.35))
		end
		h:putSpike(tail, bcf * CFrame.new(0, 0, S * 0.12) * TAIL_ROT)
		local r, u, back = bcf.RightVector, bcf.UpVector, -bcf.LookVector
		for k, w in ipairs(wings) do
			local sg = k * 2 - 3
			local sh = bcf.Position + r * (sg * S * 0.04) + u * (S * 0.02) - back * (S * 0.03)
			local out = r * (sg * math.cos(flap)) + u * math.sin(flap)
			local A = sh - back * (chord * 0.4)
			local B = sh + back * (chord * 0.6)
			local Ct = sh + out * span + back * (chord * 0.3)
			local D = sh + out * (span * 0.55) + back * (chord * 0.95)
			h:putTri(w.inner, A, Ct, D, thick)
			h:putTri(w.outer, A, D, B, thick)
			local mid = (A + Ct) * 0.5
			h:put(w.edge, lookAlong(mid, Ct - A), V(thick * 1.6, thick * 1.6, (Ct - A).Magnitude))
		end
	end
end

-- beast (wolf / fox / lion / horse / boar / elephant / bear / ox / monkey / frog / tortoise): a spirit quadruped
-- (body, neck, head, snout, ears, four swinging legs, tail, species extras) charging along the ground from behind
-- the caster to `dist`, pouncing as it strikes.
HERO.beast = function(h)
	local ctx, S = h.ctx, h.S
	local sp = h.species
	local fwd, right, C0 = h.fwd, h.right, h.C0
	local bl, bh, legL, hx, hy = 0.55, 0.22, 0.6, 0.72, 1.02
	if sp == "elephant" or sp == "bear" or sp == "ox" then
		bl, bh = 0.6, 0.3
	elseif sp == "frog" then
		bl, bh, legL = 0.4, 0.25, 0.35
	elseif sp == "tortoise" then
		bl, bh, legL = 0.5, 0.2, 0.32
	elseif sp == "horse" then
		hx, hy, legL = 0.78, 1.25, 0.72
	end
	if sp == "elephant" or sp == "bear" or sp == "boar" or sp == "frog" or sp == "tortoise" then
		hx, hy = 0.62, 0.86
	end
	local bodyY = legL + 0.1
	local headY = bodyY + (hy - 0.72)
	local function L3(x, y, z)
		return CFrame.new(x * S, y * S, z * S)
	end
	local body = h:add("Block", V(0.42 * S, bh * 2 * S, bl * 2 * S), { rim = true })
	local neckA = Vector3.new(0, bodyY + bh * 0.4, -bl * 0.75) * S
	local neckB = Vector3.new(0, headY - 0.05, -(hx - 0.05)) * S
	local neckCF = lookAlong((neckA + neckB) * 0.5, neckB - neckA)
	local neck = h:add("Block", V(0.2 * S, 0.2 * S, (neckB - neckA).Magnitude + 0.1 * S), { rim = true })
	local headSize, headTilt = V(0.26 * S, 0.26 * S, 0.34 * S), 0
	if sp == "horse" then
		headSize, headTilt = V(0.2 * S, 0.22 * S, 0.46 * S), -0.6
	elseif sp == "elephant" or sp == "bear" then
		headSize = V(0.34 * S, 0.32 * S, 0.32 * S)
	end
	local head = h:add("Block", headSize, { rim = true })
	local snout = nil
	if sp == "wolf" or sp == "fox" or sp == "lion" or sp == "boar" or sp == "ox" or sp == "monkey" or sp == "bear"
		or sp == "" then
		snout = h:add("Block", V(0.15 * S, 0.13 * S, 0.22 * S))
	end
	local eyes = { h:add("Ball", V1(0.06 * S), { kind = "accent" }), h:add("Ball", V1(0.06 * S), { kind = "accent" }) }
	local extras = {} -- { piece, local CFrame relative to the head (h) or body (b) }
	local function extra(where, pc, cf)
		table.insert(extras, { pc, cf, where })
	end
	if sp == "wolf" or sp == "fox" or sp == "lion" or sp == "horse" or sp == "monkey" or sp == "" then
		for k = 1, 2 do
			local sg = k * 2 - 3
			extra("h", h:add("Wedge", V(0.04 * S, 0.16 * S, 0.09 * S)), L3(sg * 0.08, 0.19, 0.04))
		end
	elseif sp == "bear" then
		for k = 1, 2 do
			extra("h", h:add("Ball", V1(0.11 * S)), L3((k * 2 - 3) * 0.13, 0.16, 0.05))
		end
	end
	if sp == "lion" then
		extra("h", h:add("Ball", V1(0.56 * S), { kind = "second", t = 0.45 }), L3(0, 0, 0.1))
	elseif sp == "horse" then
		extra("b", h:add("Block", V(0.05 * S, 0.1 * S, (neckB - neckA).Magnitude), { kind = "second" }), "mane")
	elseif sp == "elephant" then
		extra("h", h:add("Block", V(0.1 * S, 0.34 * S, 0.1 * S)), L3(0, -0.2, -0.2) * CFrame.Angles(0.25, 0, 0))
		extra("h", h:add("Block", V(0.08 * S, 0.26 * S, 0.08 * S)), L3(0, -0.46, -0.26) * CFrame.Angles(-0.35, 0, 0))
		for k = 1, 2 do
			local sg = k * 2 - 3
			extra("h", h:add("Block", V(0.04 * S, 0.34 * S, 0.3 * S), { kind = "second" }), L3(sg * 0.2, 0, 0.08)
				* CFrame.Angles(0, sg * 0.4, 0))
			extra("h", h:add("Wedge", V(0.05 * S, 0.24 * S, 0.06 * S), { kind = "accent" }), L3(sg * 0.1, -0.18, -0.16)
				* CFrame.Angles(math.rad(-110), 0, 0))
		end
	elseif sp == "boar" then
		for k = 1, 2 do
			extra("h", h:add("Wedge", V(0.04 * S, 0.14 * S, 0.05 * S), { kind = "accent" }), L3((k * 2 - 3) * 0.08,
				-0.06, -0.26) * CFrame.Angles(math.rad(-30), 0, 0))
		end
	elseif sp == "ox" then
		for k = 1, 2 do
			local sg = k * 2 - 3
			extra("h", h:add("Block", V(0.32 * S, 0.06 * S, 0.06 * S), { kind = "second" }), L3(sg * 0.24, 0.16, 0)
				* CFrame.Angles(0, 0, sg * 0.5))
		end
	elseif sp == "tortoise" then
		extra("b", h:add("Ball", V1(bl * 2.1 * S), { kind = "second", t = 0.35, rim = true }), L3(0, bh * 0.6, 0))
	end
	local legs = {}
	local hipX, hipZ = 0.13, bl * 0.62
	for k = 1, 4 do
		local sx, sz2 = 1, -1
		if k % 2 == 0 then
			sx = -1
		end
		if k > 2 then
			sz2 = 1
		end
		local len = legL
		if sp == "frog" and k > 2 then
			len = legL * 1.6
		end
		legs[k] = { pc = h:add("Block", V(0.11 * S, len * S, 0.12 * S)), x = sx * hipX, z = sz2 * hipZ, len = len,
			off = ({ 0, 1.4, 3.1, 4.6 })[k] }
	end
	local tailSize, tailKind = V(0.06 * S, 0.06 * S, 0.42 * S), "body"
	if sp == "fox" then
		tailSize, tailKind = V(0.2 * S, 0.2 * S, 0.6 * S), "second"
	elseif sp == "monkey" then
		tailSize = V(0.05 * S, 0.05 * S, 0.7 * S)
	end
	local tail = nil
	if sp ~= "frog" and sp ~= "tortoise" then
		tail = h:add("Block", tailSize, { kind = tailKind })
	end
	local host = h:host(CFrame.new(C0), V(0.4 * S, 0.4 * S, bl * 2 * S))
	h:emitter(ctx:elementEmitter(host, clamp(S * 0.12, 0.8, 4), 22, { shape = Enum.ParticleEmitterShape.Box,
		speed = nrange(0.5, 2) }))
	local feetHost = h:host(CFrame.new(C0))
	h:emitter(ctx:motifEmitter(feetHost, clamp(S * 0.12, 1, 4), 2, 6, { rate = 24, motif = "dust" }))
	h:light(host, S * 3, 3)
	local x0 = -1.2 * S
	local dist, strike = math.max(h.dist, 4), h.strike
	h.hit, h.hitScale = h.T, clamp(S * 0.18, 1.5, 6)
	return function(t)
		local q = t / strike
		local x
		if q <= 1 then
			x = x0 + (dist - x0) * easeOut(q ^ 0.9)
		else
			x = dist + 0.5 * S * easeOut((q - 1) * 2)
		end
		local pounce, tilt = 0, 0
		if q > 0.75 and q < 1.05 then
			local w = (q - 0.75) / 0.3
			pounce = 4 * w * (1 - w) * S * 0.45
			tilt = 0.35 * (0.5 - w)
		end
		local bob = math.abs(math.sin(t * 11)) * S * 0.06
		if sp == "frog" then
			bob = math.abs(math.sin(t * 6)) * S * 0.5
		end
		local g = groundUnder(C0 + fwd * x + right * (S * 0.15))
		local base = lookAlong(g + UP * (bob + pounce), fwd) * CFrame.Angles(tilt, 0, 0)
		feetHost.CFrame = CFrame.new(g + UP * 0.5)
		local bcf = base * L3(0, bodyY, 0)
		h:put(body, bcf)
		host.CFrame = bcf
		h:put(neck, base * neckCF)
		local hcf = base * L3(0, headY, -hx - 0.1) * CFrame.Angles(headTilt, 0, 0)
		h:put(head, hcf)
		if snout then
			h:put(snout, hcf * L3(0, -0.05, -0.24))
		end
		for k, e in ipairs(eyes) do
			h:put(e, hcf * L3((k * 2 - 3) * 0.09, 0.06, -0.15))
		end
		for _, ex in ipairs(extras) do
			if ex[2] == "mane" then
				h:put(ex[1], base * neckCF * L3(0, 0.12, 0))
			elseif ex[3] == "h" then
				h:put(ex[1], hcf * ex[2])
			else
				h:put(ex[1], bcf * ex[2])
			end
		end
		for _, lg in ipairs(legs) do
			local sw = math.sin(t * 11 + lg.off) * 0.55
			if pounce > 0 then
				sw = 0.7 * -lg.z / math.abs(lg.z)
			end
			h:put(lg.pc, base * L3(lg.x, legL, lg.z) * CFrame.Angles(sw, 0, 0) * L3(0, -lg.len * 0.5, 0))
		end
		if tail then
			local wag = math.sin(t * 9) * 0.3
			local up = 0.6
			if sp == "monkey" then
				up = 1.1
			end
			h:put(tail, bcf * L3(0, bh * 0.5, bl) * CFrame.Angles(up, wag, 0) * CFrame.new(0, 0, tailSize.Z * 0.5))
		end
	end
end

-- giant / avatar: a giant translucent copy of the caster standing behind them, rising out of the ground, mirroring
-- the caster's pose every frame (their body parts, accessories and any welded weapon, scaled up).
local function heroAvatar(h)
	local ctx, st, sz = h.ctx, h.st, h.S
	local character = ctx.character
	local root = rootPart(character)
	if not root then
		return nil
	end
	local srcs = {}
	for _, d in ipairs(character:GetDescendants()) do
		if d:IsA("BasePart") and d ~= root and d.Transparency < 0.9 then
			table.insert(srcs, d)
		end
	end
	table.sort(srcs, function(a, b)
		local da, db = a.Parent == character, b.Parent == character
		if da ~= db then
			return da
		end
		return a.Size.Magnitude > b.Size.Magnitude
	end)
	local height = 5
	local okH, ext = pcall(function()
		return character:GetExtentsSize()
	end)
	if okH and ext then
		height = math.max(ext.Y, 2)
	end
	local k = sz / height
	local model = Instance.new("Model")
	model.Name = "Avatar"
	model.Parent = ctx.folder
	local color, mat, t = st.color, Enum.Material.Neon, 0.55
	if h.inv then
		color, mat, t = st.body, Enum.Material.SmoothPlastic, 0.12
	end
	local copies = {}
	local n = math.min(#srcs, math.max(ctx.budget, 4))
	for i = 1, n do
		local src = srcs[i]
		local ok, copy = pcall(function()
			return src:Clone()
		end)
		if ok and copy then
			copy:ClearAllChildren()
			if copy:IsA("MeshPart") then
				pcall(function()
					copy.TextureID = ""
				end)
			end
		else
			copy = Instance.new("Part")
		end
		copy.Name = "AvatarPart"
		copy.Anchored, copy.CanCollide, copy.CanQuery, copy.CanTouch = true, false, false, false
		copy.CastShadow, copy.Massless, copy.Reflectance = false, true, 0
		copy.Material, copy.Color, copy.Transparency = mat, color, 1
		copy.Size = src.Size * k
		copy.Parent = model
		ctx.budget = ctx.budget - 1
		table.insert(h.pieces, { part = copy, t = t, alpha = 1, hidden = false })
		copies[i] = { part = copy, src = src }
	end
	local hl = Instance.new("Highlight")
	hl.Adornee = model
	hl.DepthMode = Enum.HighlightDepthMode.Occluded
	hl.FillTransparency = 1
	hl.OutlineColor = st.inverted and st.rim or st.core
	hl.OutlineTransparency = 1
	hl.Parent = model
	local feetY = h.C0.Y
	local rootH = root.Position.Y - feetY
	local host = h:host(CFrame.new(h.C0), V(sz * 0.3, sz * 0.5, sz * 0.2))
	h:emitter(ctx:elementEmitter(host, clamp(sz * 0.05, 1, 5), 30, { shape = Enum.ParticleEmitterShape.Box,
		speed = nrange(1, 4) }))
	h:light(host, sz, 3)
	h.fadeOut = 0.6
	h.hit, h.hitScale = h.C0, clamp(sz * 0.06, 2, 8)
	return function(t)
		if not root.Parent then
			return
		end
		local rcf = root.CFrame
		local look = flat(rcf.LookVector) or h.fwd
		local rise = -sz * (1 - easeOut(t / 0.6))
		local o = Vector3.new(rcf.Position.X, feetY, rcf.Position.Z) - look * (0.22 * sz)
		local acf = CFrame.new(o + UP * (rootH * k + rise)) * rcf.Rotation
		for _, c in ipairs(copies) do
			if c.src.Parent then
				local rel = rcf:ToObjectSpace(c.src.CFrame)
				c.part.CFrame = acf * CFrame.new(rel.Position * k) * rel.Rotation
			end
		end
		host.CFrame = acf
		hl.OutlineTransparency = lerp(0.25, 1, 1 - h.vis)
	end
end

-- giant (colossus): a huge translucent block humanoid rising behind the strike point, arms up, then slamming
-- down onto it at `strike`. Stone (earth recipes) is solid Slate; others are ForceField spirits.
HERO.giant = function(h)
	if h.species == "avatar" then
		local pose = heroAvatar(h)
		if pose then
			return pose
		end
	end
	local ctx, st, sz = h.ctx, h.st, h.S
	local sc = sz / 5.4
	local stone = ctx.element == "earth" and not h.inv
	local o = { rim = true, mat = Enum.Material.ForceField, t = 0.05 }
	if stone then
		o = { mat = Enum.Material.Slate, color = st.color:Lerp(C(120, 115, 110), 0.6), t = 0 }
	elseif h.inv then
		o = { rim = true }
	end
	local function part(size)
		return h:add("Block", size * sc, o)
	end
	local torso = part(Vector3.new(2, 2, 1))
	local head = part(Vector3.new(1.2, 1.2, 1.2))
	local arms = { part(Vector3.new(0.9, 2.3, 0.9)), part(Vector3.new(0.9, 2.3, 0.9)) }
	local legs = { part(Vector3.new(0.9, 2, 0.9)), part(Vector3.new(0.9, 2, 0.9)) }
	local fists = { h:add("Ball", V1(1.2 * sc), { kind = "accent", t = 0.2 }), h:add("Ball", V1(1.2 * sc), { kind = "accent", t = 0.2 }) }
	local eyes = { h:add("Block", V(0.25, 0.12, 0.1) * sc, { kind = "accent" }), h:add("Block", V(0.25, 0.12, 0.1) * sc,
		{ kind = "accent" }) }
	local G = h.C0 - h.fwd * (sz * 0.12) + h.right * (sz * 0.18)
	if h.dist > 0 then
		G = groundUnder(h.T - h.fwd * (sz * 0.45))
	end
	local host = h:host(CFrame.new(G), V(2, 2, 1) * sc)
	h:emitter(ctx:elementEmitter(host, clamp(sc * 0.8, 1, 6), 26, { shape = Enum.ParticleEmitterShape.Box,
		speed = nrange(1, 3) }))
	h:light(host, sz, 3)
	h.hitScale = clamp(sz * 0.08, 2, 10)
	local fwd = h.fwd
	return function(t)
		local q = t / h.strike
		local rise = easeOut(t / math.min(0.6, h.strike * 0.9 + 0.1))
		local base = lookAlong(G + UP * (-sz * 0.9 * (1 - rise)), fwd)
		local up = easeInOut(q / 0.8)
		local down = 0
		if q > 0.8 then
			down = easeOut((q - 0.8) / 0.2)
		end
		local ang = math.rad(175 * up - 120 * down)
		local lean = math.rad(30 * down - 6 * up)
		local tcf = base * CFrame.new(0, 2 * sc, 0) * CFrame.Angles(-lean, 0, 0) * CFrame.new(0, sc, 0)
		h:put(torso, tcf)
		host.CFrame = tcf
		local hcf = tcf * CFrame.new(0, 1.65 * sc, 0)
		h:put(head, hcf)
		for i, e in ipairs(eyes) do
			h:put(e, hcf * CFrame.new((i * 2 - 3) * 0.28 * sc, 0.1 * sc, -0.6 * sc))
		end
		for i, a in ipairs(arms) do
			local sg = i * 2 - 3
			local sh = tcf * CFrame.new(sg * 1.45 * sc, 0.85 * sc, 0) * CFrame.Angles(ang, 0, -sg * 0.12)
			h:put(a, sh * CFrame.new(0, -1.15 * sc, 0))
			local fcf = sh * CFrame.new(0, -2.4 * sc, 0)
			h:put(fists[i], fcf)
			if i == 1 then
				h.hit = groundUnder(fcf.Position)
			end
		end
		for i, lg in ipairs(legs) do
			local sg = i * 2 - 3
			h:put(lg, base * CFrame.new(sg * 0.5 * sc, 2 * sc, 0) * CFrame.Angles(sg * math.rad(12) * down, 0, 0)
				* CFrame.new(0, -sc, 0))
		end
	end
end

-- hand (hand / claw / fist): a giant hand descending from the sky onto the strike point, fingers curling as it
-- lands, with a ground shadow that grows as it falls.
HERO.hand = function(h)
	local ctx, sz = h.ctx, h.S
	local sp = h.species
	local T = h.T
	if h.dist <= 0 then
		T = groundUnder(h.C0 + h.fwd * (sz * 0.6))
	end
	local pw, pl, pt = sz * 0.5, sz * 0.5, sz * 0.14
	local fl = sz * 0.42
	if sp == "fist" then
		fl = sz * 0.26
	end
	local fw = pw * 0.2
	local shadow = h:add("Cylinder", V(0.2, 1, 1), { color = BLACK, mat = Enum.Material.SmoothPlastic, t = 0.45 })
	local palm = h:add("Block", V(pw, pt, pl), { rim = true })
	local fingers = {}
	for i = 1, 4 do
		local kind = "body"
		if sp == "claw" then
			kind = "second"
		end
		fingers[i] = { h:add("Block", V(fw, fw, fl * 0.55), { rim = true }), h:add("Block", V(fw * 0.9, fw * 0.9, fl * 0.5),
			{ kind = kind }) }
		if sp == "claw" then
			fingers[i][3] = h:add("Wedge", V(fw * 0.6, fw * 0.8, fl * 0.4), { kind = "accent" })
		end
	end
	local thumb = { h:add("Block", V(fw * 1.1, fw * 1.1, fl * 0.45)), h:add("Block", V(fw, fw, fl * 0.4)) }
	local host = h:host(CFrame.new(T), V(pw, pt, pl))
	h:emitter(ctx:elementEmitter(host, clamp(sz * 0.06, 1, 5), 24, { shape = Enum.ParticleEmitterShape.Box,
		speed = nrange(1, 4) }))
	h:light(host, sz, 3)
	h.hit, h.hitScale = T, clamp(sz * 0.12, 2, 8)
	local fwd = h.fwd
	local curl0, curl1 = 0.15, 0.3
	if sp == "fist" then
		curl0, curl1 = 1.4, 1.5
	elseif sp == "claw" then
		curl0, curl1 = 0.25, 0.9
	end
	return function(t)
		local q = t / h.strike
		local e = easeInOut(math.min(q, 1))
		local hgt = sz * 0.18 + sz * 2.4 * (1 - e) + math.max(0, q - 1.6) * sz * 1.5
		local pitch = -0.3 * (1 - e)
		local P = lookAlong(T - fwd * (pl * 0.3) + UP * (hgt + pt * 0.5), fwd) * CFrame.Angles(pitch, 0, 0)
		local curl = curl0 + (curl1 - curl0) * clamp((q - 0.85) / 0.2, 0, 1)
		h:put(palm, P)
		host.CFrame = P
		for i, f in ipairs(fingers) do
			local x = (i - 2.5) / 1.5 * pw * 0.4
			local j1 = P * CFrame.new(x, 0, -pl * 0.5) * CFrame.Angles(-curl * 0.6, 0, 0)
			h:put(f[1], j1 * CFrame.new(0, 0, -fl * 0.275))
			local j2 = j1 * CFrame.new(0, 0, -fl * 0.55) * CFrame.Angles(-curl * 0.8, 0, 0)
			h:put(f[2], j2 * CFrame.new(0, 0, -fl * 0.25))
			if f[3] then
				h:put(f[3], j2 * CFrame.new(0, 0, -fl * 0.6))
			end
		end
		local tj = P * CFrame.new(pw * 0.55, 0, -pl * 0.1) * CFrame.Angles(0, math.rad(-50), 0) * CFrame.Angles(-curl * 0.6, 0, 0)
		h:put(thumb[1], tj * CFrame.new(0, 0, -fl * 0.22))
		h:put(thumb[2], tj * CFrame.new(0, 0, -fl * 0.45) * CFrame.Angles(-curl * 0.6, 0, 0) * CFrame.new(0, 0, -fl * 0.2))
		local r = sz * 0.45 * (0.4 + 0.6 * e)
		h:put(shadow, CFrame.new(T + UP * 0.12) * CYL_UP, V(0.2, r * 2, r * 2))
		shadow.alpha = clamp(1 - math.max(q - 1.2, 0), 0, 1)
	end
end

-- eye: a giant almond eye in the sky facing the camera, opening as the gather builds; at `strike` a gaze column
-- falls onto the ground below. Inverted: starless black eye, white hairline rim, faint stars in the iris.
HERO.eye = function(h)
	local ctx, st, sz = h.ctx, h.st, h.S
	local G0 = h.T
	if h.dist <= 0 then
		G0 = groundUnder(h.C0 + h.fwd * (sz * 0.3))
	end
	local Cc = G0 + UP * (sz * 0.3 + 10)
	local k = h:count(9, 5)
	local strips = {}
	for i = 1, k do
		local o = { t = 0.55 }
		if h.inv then
			o = { t = 0.02 }
		end
		strips[i] = h:add("Block", V1(1), o)
	end
	local nr = math.max(4, math.floor(h:count(16, 8) / 2))
	local rims = {}
	for i = 1, nr * 2 do
		rims[i] = h:add("Block", V1(0.3), { kind = "accent" })
	end
	local iris, pupil
	if h.inv then
		iris = h:add("Cylinder", V1(1), { color = st.rim, mat = Enum.Material.ForceField, t = 0 })
	else
		iris = h:add("Cylinder", V1(1), { kind = "second", t = 0.05 })
		pupil = h:add("Block", V1(1), { color = BLACK, mat = Enum.Material.SmoothPlastic, t = 0 })
	end
	local column = h:add("Cylinder", V1(1), { t = 0.5, rim = true })
	if h.inv then
		column.t = 0.3
	end
	column.alpha = 0
	local host = h:host(CFrame.new(Cc), V(sz * 0.3, sz * 0.3, 0.3))
	local stars = nil
	if h.inv then
		stars = h:emitter(ctx:emitter(host, { texture = TEX.sparkles, color = WHITE, glow = 1,
			size = seq({ { 0, 0 }, { 0.5, clamp(sz * 0.012, 0.3, 1.2) }, { 1, 0 } }), lifetime = nrange(0.8, 1.6),
			speed = nrange(0), rate = 24, locked = true, shape = Enum.ParticleEmitterShape.Box }))
	end
	h:light(host, sz, 3)
	local hair = clamp(sz * 0.012, 0.25, 1.2)
	h.hit, h.hitScale = G0, clamp(sz * 0.06, 2, 8)
	local dur, strike = h.dur, h.strike
	return function(t)
		local open = easeOut(math.min(t / strike, 1)) * (1 - easeIn((t - (dur - 0.6)) / 0.6))
		local F = facingCamera(Cc, -h.fwd)
		local function top(x)
			return (1 - x * x) * sz * 0.2 * open + 0.03
		end
		local function bot(x)
			return (1 - x * x) * sz * 0.16 * open + 0.03
		end
		for i, s in ipairs(strips) do
			local x = -1 + (i - 0.5) * 2 / k
			local a, b = top(x), bot(x)
			h:put(s, F * CFrame.new(x * sz * 0.5, (a - b) * 0.5, 0), V(sz / k * 1.02, a + b, 0.4))
		end
		for i = 1, nr do
			local x0, x1 = -1 + (i - 1) * 2 / nr, -1 + i * 2 / nr
			for side = 0, 1 do
				local fn, sg = top, 1
				if side == 1 then
					fn, sg = bot, -1
				end
				local pa = (F * CFrame.new(x0 * sz * 0.5, sg * fn(x0), -0.25)).Position
				local pb = (F * CFrame.new(x1 * sz * 0.5, sg * fn(x1), -0.25)).Position
				h:put(rims[i + side * nr], lookAlong((pa + pb) * 0.5, pb - pa), V(hair, hair, (pb - pa).Magnitude + hair))
			end
		end
		local d = math.max(math.min(sz * 0.32 * math.min(1, open * 1.3), (top(0) + bot(0)) * 0.95), 0.05)
		h:put(iris, F * CFrame.new(0, 0, -0.35) * CYL_FWD, V(0.3, d, d))
		if pupil then
			h:put(pupil, F * CFrame.new(0, 0, -0.6), V(d * 0.22, d * 0.8, 0.2))
		end
		host.CFrame = F * CFrame.new(0, 0, -0.5)
		host.Size = V(d * 0.8, d * 0.8, 0.2)
		if stars then
			stars.Enabled = open > 0.2 and quality() > 0
		end
		local span = Cc - G0
		h:put(column, CFrame.new((Cc + G0) * 0.5) * CYL_UP, V(span.Magnitude, sz * 0.12, sz * 0.12))
		if t >= strike then
			column.alpha = clamp((t - strike) / 0.08, 0, 1)
		end
	end
end

-- blade (sword / spear / axe / hammer): a giant weapon falling point-down out of a sky portal and impaling the
-- ground at `strike`, with a shadow that tightens as it falls.
HERO.blade = function(h)
	local ctx, st, sz = h.ctx, h.st, h.S
	local sp = h.species
	local T = h.T
	if h.dist <= 0 then
		T = groundUnder(h.C0 + h.fwd * (sz * 0.35))
	end
	local ax = (UP + h.fwd * 0.12).Unit
	local rv = (h.right - ax * h.right:Dot(ax)).Unit
	local items = {} -- { pc | spk, y (fraction of size along the axis from the tip), z (fraction across) }
	local function blk(size, y, z, o, shape)
		table.insert(items, { pc = h:add(shape or "Block", size * sz, o), y = y, z = z or 0 })
	end
	local function tipSpike(len, width, thick, o)
		table.insert(items, { spk = h:spike(len * sz, width * sz, thick * sz, o), y = len })
	end
	local main = nil
	if sp == "spear" then
		tipSpike(0.17, 0.1, 0.03, { rim = true })
		blk(Vector3.new(0.03, 0.85, 0.03), 0.575, 0, { rim = true })
		blk(Vector3.new(0.05, 0.04, 0.05), 0.18, 0, { kind = "second" })
		main = items[2].pc
	elseif sp == "axe" then
		blk(Vector3.new(0.03, 1, 0.03), 0.5, 0, { rim = true })
		blk(Vector3.new(0.025, 0.2, 0.22), 0.12, 0.11, { rim = true })
		blk(Vector3.new(0.03, 0.24, 0.03), 0.12, 0.23, { kind = "accent" })
		main = items[1].pc
	elseif sp == "hammer" then
		blk(Vector3.new(0.03, 0.9, 0.03), 0.55, 0, { rim = true })
		blk(Vector3.new(0.16, 0.2, 0.32), 0.1, 0, { kind = "second", rim = true })
		main = items[1].pc
	else
		tipSpike(0.12, 0.1, 0.025, { rim = true })
		blk(Vector3.new(0.025, 0.6, 0.1), 0.42, 0, { rim = true })
		blk(Vector3.new(0.03, 0.55, 0.02), 0.44, 0, { kind = "accent" })
		blk(Vector3.new(0.06, 0.04, 0.4), 0.74, 0, { kind = "second", rim = true })
		blk(Vector3.new(0.05, 0.19, 0.05), 0.855, 0, { rim = true })
		blk(Vector3.new(0.08, 0.08, 0.08), 0.98, 0, { kind = "second" }, "Ball")
		main = items[2].pc
	end
	if main and not h.inv then
		local a0, a1 = Instance.new("Attachment"), Instance.new("Attachment")
		a0.Position, a1.Position = Vector3.new(0, 0, sz * 0.05), Vector3.new(0, 0, -sz * 0.05)
		a0.Parent, a1.Parent = main.part, main.part
		local tr = Instance.new("Trail")
		tr.Attachment0, tr.Attachment1 = a0, a1
		tr.Color = ColorSequence.new(st.core, st.color)
		tr.Transparency = seq({ { 0, 0.3 }, { 1, 1 } })
		tr.LightEmission, tr.LightInfluence = 1, 0
		tr.Lifetime, tr.FaceCamera = 0.25, true
		tr.Parent = main.part
	end
	local portalPos = T + UP * (sz * 2.2)
	local portalCF = CFrame.new(portalPos)
	local disc = h:add("Cylinder", V(0.4, 1, 1), { color = (st.inverted and st.body) or st.color:Lerp(BLACK, 0.6),
		mat = Enum.Material.SmoothPlastic, t = 0.1 })
	local nring = ctx:take(12, 8)
	local _, ringUpd = segmentRing(ctx, portalCF, nring, st.rim, Enum.Material.Neon, math.max(sz * 0.015, 0.3))
	local shadow = h:add("Cylinder", V(0.2, 1, 1), { color = BLACK, mat = Enum.Material.SmoothPlastic, t = 0.45 })
	local host = h:host(CFrame.new(T))
	h:emitter(ctx:motifEmitter(host, clamp(sz * 0.03, 0.8, 3), 2, 8, { rate = 20 }))
	h:light(host, sz, 4)
	h.hit, h.hitScale = T, clamp(sz * 0.1, 3, 10)
	local frameRot = CFrame.fromMatrix(ZERO, ax:Cross(rv), ax, rv)
	return function(t)
		local q = t / h.strike
		local drop = sz * 2 * (1 - easeIn(math.min(q, 1)))
		local tipPos = T + UP * (drop - sz * 0.12)
		local wob = 0
		if q > 1 then
			wob = math.sin((t - h.strike) * 40) * 0.04 * math.max(0, 1 - (t - h.strike) / 0.4)
		end
		local F = CFrame.new(tipPos) * frameRot * CFrame.Angles(wob, 0, 0)
		host.CFrame = F * CFrame.new(0, sz * 0.4, 0)
		for _, it in ipairs(items) do
			if it.spk then
				h:putSpike(it.spk, F * CFrame.new(0, it.y * sz, 0) * CFrame.Angles(math.pi, 0, 0))
			else
				h:put(it.pc, F * CFrame.new(0, it.y * sz, it.z * sz))
			end
		end
		local open = easeOut(q / 0.3) * (1 - easeIn((t - h.strike) / 0.45))
		local pr = math.max(sz * 0.25 * open, 0.05)
		h:put(disc, portalCF * CYL_UP, V(0.4, pr * 2, pr * 2))
		disc.alpha = clamp(open * 1.5, 0, 1)
		ringUpd(portalCF, pr, math.max(sz * 0.02, 0.4), lerp(0.05, 1, 1 - h.vis * clamp(open * 1.5, 0, 1)), t * 1.5)
		local sr = sz * 0.2 * (0.3 + math.min(q, 1))
		h:put(shadow, CFrame.new(T + UP * 0.1) * CYL_UP, V(0.2, sr * 2, sr * 2))
		shadow.alpha = clamp(1.4 - q, 0, 1)
	end
end

-- meteor (meteor / mountain): a giant burning rock (or upturned peak) falling diagonally with a fire trail and a
-- growing shadow; it vanishes into a big burst of rubble at `strike`.
HERO.meteor = function(h)
	local ctx, st, sz = h.ctx, h.st, h.S
	local rng = h.rng
	local T = h.T
	if h.dist <= 0 then
		T = groundUnder(h.C0 + h.fwd * (sz * 2))
	end
	local mountain = h.species == "mountain"
	local src = T + UP * (sz * 9) - h.fwd * (sz * 4) + h.right * (sz * 2.5)
	local finish = T + UP * (sz * 0.6)
	local rock = { color = C(72, 60, 54), mat = Enum.Material.Slate, t = 0, rim = true }
	if h.inv then
		rock = { rim = true }
	end
	local chunks, spikes = {}, {}
	if mountain then
		spikes[1] = h:spike(sz * 1.6, sz * 2.2, sz * 1.2, rock)
		spikes[2] = h:spike(sz * 1.6, sz * 2.2, sz * 1.2, rock)
		chunks[1] = { pc = h:add("Block", V(sz * 2, sz * 0.4, sz * 2), rock), off = CFrame.new(0, -sz * 0.2, 0) }
	else
		for i = 1, h:count(5, 3) do
			local s = sz * rng:NextNumber(0.5, 0.9)
			chunks[i] = { pc = h:add("Block", V(s, s * rng:NextNumber(0.7, 1), s * rng:NextNumber(0.7, 1)), rock),
				off = CFrame.new(rng:NextUnitVector() * (sz * 0.25)) * CFrame.Angles(rng:NextNumber(0, TAU), rng:NextNumber(0, TAU), 0) }
		end
	end
	local shell
	if h.inv then
		shell = h:add("Ball", V1(sz * 1.7), { color = st.rim, mat = Enum.Material.ForceField, t = 0 })
	else
		shell = h:add("Ball", V1(sz * 1.7), { t = 0.55 })
	end
	local a0, a1 = Instance.new("Attachment"), Instance.new("Attachment")
	a0.Position, a1.Position = Vector3.new(0, sz * 0.6, 0), Vector3.new(0, -sz * 0.6, 0)
	a0.Parent, a1.Parent = shell.part, shell.part
	local tr = Instance.new("Trail")
	tr.Attachment0, tr.Attachment1 = a0, a1
	tr.Color = ColorSequence.new(st.inverted and st.rim or st.core, st.inverted and st.body or st.color)
	tr.Transparency = seq({ { 0, 0.05 }, { 1, 1 } })
	tr.WidthScale = seq({ { 0, 1 }, { 1, 0 } })
	tr.LightEmission, tr.LightInfluence = st.glow, 0
	tr.Lifetime, tr.FaceCamera = 0.45, true
	tr.Parent = shell.part
	local fireTex = TEX.fire
	if h.inv then
		fireTex = TEX.smoke
	end
	local fire = h:emitter(ctx:emitter(shell.part, { texture = fireTex, colorSeq = ColorSequence.new({
		ColorSequenceKeypoint.new(0, st.inverted and st.body or st.core), ColorSequenceKeypoint.new(0.4, st.inverted and st.body or st.color),
		ColorSequenceKeypoint.new(1, st.inverted and st.rim or h.st2.color) }), glow = st.glow,
		size = seq({ { 0, sz * 0.9 }, { 1, sz * 0.2 } }), lifetime = nrange(0.4, 0.7), speed = nrange(1, 4), rate = 50,
		shape = Enum.ParticleEmitterShape.Sphere }))
	local shadow = h:add("Cylinder", V(0.2, 1, 1), { color = BLACK, mat = Enum.Material.SmoothPlastic, t = 0.45 })
	h:light(shell.part, sz * 6, 4)
	h.hit, h.hitScale = T, clamp(sz * 0.5, 3, 14)
	h.onStrike = function()
		fire.Enabled = false
		tr.Enabled = false
		chunkSpray(ctx, T + UP, 14, clamp(sz * 0.25, 1, 6), sz * 3 + 20, 1.2, { motif = "rock", up = 1 })
	end
	local dir = (finish - src).Unit
	return function(t)
		local q = t / h.strike
		local u = easeIn(math.min(q, 1))
		local P = src:Lerp(finish, u)
		local spin = CFrame.Angles(t * 2.2, t * 1.3, 0)
		if mountain then
			spin = CFrame.new()
		end
		local gone = q >= 1
		for _, c in ipairs(chunks) do
			h:put(c.pc, CFrame.new(P) * spin * c.off)
			c.pc.hidden = gone
		end
		for i, s in ipairs(spikes) do
			h:putSpike(s, lookAlong(P, h.fwd) * CFrame.Angles(0, (i - 1) * math.pi / 2, 0))
			h:hideSpike(s, gone)
		end
		h:put(shell, lookAlong(P, dir))
		shell.hidden = gone
		local sr = sz * (0.6 + 1.5 * u)
		h:put(shadow, CFrame.new(T + UP * 0.1) * CYL_UP, V(0.2, sr * 2, sr * 2))
		shadow.hidden = gone
	end
end

-- rain (arrows / stars / coins): many small projectiles falling out of a glowing disc over an area; arrows stay
-- stuck in the ground, stars and coins ping into motif sparks.
HERO.rain = function(h)
	local ctx, st, sz = h.ctx, h.st, h.S
	local rng = h.rng
	local sp = h.species
	local Cc = h.T
	local cloud = h:add("Cylinder", V(0.4, 1, 1), { t = 0.75, rim = true })
	local n = h:count(18, 6)
	local drops = {}
	local slant = UP * 60 - h.fwd * 14 + h.right * 8
	for i = 1, n do
		local a, r = rng:NextNumber(0, TAU), sz * math.sqrt(rng:NextNumber(0, 1))
		local G = groundUnder(Cc + Vector3.new(math.cos(a) * r, 0, math.sin(a) * r))
		local pc
		if sp == "arrows" then
			pc = h:add("Block", V(0.3, 0.3, 4.5), { kind = "accent" })
		elseif sp == "coins" then
			local o = { color = C(255, 200, 60):Lerp(st.color, 0.2), t = 0 }
			if h.inv then
				o = {}
			end
			pc = h:add("Cylinder", V(0.3, 2, 2), o)
		else
			pc = h:add("Block", V(1.4, 1.4, 0.3), { kind = "accent" })
		end
		drops[i] = { pc = pc, G = G, src = G + slant, tt = h.strike - 0.25 + rng:NextNumber(0, 0.9), landed = false }
	end
	local landHost = h:host(CFrame.new(Cc))
	local ping = ctx:motifEmitter(landHost, 0.7, 4, 10)
	h:light(cloud.part, sz, 2)
	h.hit, h.hitScale = Cc, clamp(sz * 0.05, 2, 5)
	local cloudPos = Cc + UP * 60
	return function(t)
		local grow = easeOut(t / 0.35)
		local cr = math.max(sz * 1.1 * grow, 0.1)
		h:put(cloud, CFrame.new(cloudPos) * CYL_UP * CFrame.Angles(t * 0.3, 0, 0), V(0.4, cr * 2, cr * 2))
		for _, d in ipairs(drops) do
			local b = t - d.tt
			if b < -0.3 then
				d.pc.hidden = true
			elseif b < 0 then
				local u = (b + 0.3) / 0.3
				local P = d.src:Lerp(d.G, u)
				d.pc.hidden = false
				h:put(d.pc, lookAlong(P, d.G - d.src) * CFrame.Angles(0, 0, t * 6))
			else
				if not d.landed then
					d.landed = true
					landHost.CFrame = CFrame.new(d.G + UP * 0.3)
					ctx:emit(ping, 4)
					if sp == "arrows" then
						h:put(d.pc, lookAlong(d.G + (d.G - d.src).Unit * -1.2, d.G - d.src))
					end
				end
				d.pc.hidden = sp ~= "arrows"
			end
		end
	end
end

-- wave: a wall of water / the element sweeping forward from the caster to `dist`, columns with a curling lip.
HERO.wave = function(h)
	local ctx, sz = h.ctx, h.S
	local hgt = sz * 0.3
	local travel = math.max(h.dist, 10)
	local n = math.max(5, math.floor(h:count(20, 10) / 2))
	local cols = {}
	for i = 1, n do
		cols[i] = { body = h:add("Block", V1(1), { t = 0.35, rim = true }), lip = h:add("Wedge", V1(1), { kind = "second", t = 0.2 }),
			y = -sz / 2 + sz * (i - 0.5) / n }
	end
	local host = h:host(CFrame.new(h.C0), V(sz, 1, 2))
	local motif = nil
	if ctx.element == "water" then
		motif = "drop"
	end
	h:emitter(ctx:motifEmitter(host, clamp(sz * 0.025, 0.8, 3), 6, 16, { rate = 40, motif = motif,
		shape = Enum.ParticleEmitterShape.Box, spread = Vector2.new(40, 40) }))
	h:emitter(ctx:elementEmitter(host, clamp(sz * 0.04, 1, 4), 25, { shape = Enum.ParticleEmitterShape.Box }))
	h:light(host, sz * 0.6, 3)
	h.hitScale = clamp(sz * 0.06, 2, 8)
	local fwd, right, C0 = h.fwd, h.right, h.C0
	local w = sz / n * 1.06
	return function(t)
		local u = easeInOut(t / (h.strike + 0.5))
		local x = -2 + (travel + 2) * u
		local hh = hgt * math.min(1, t / 0.3) * (1 - easeInOut((t - h.strike - 0.5) / 0.6))
		local g = groundUnder(C0 + fwd * x)
		h.hit = g
		local base = lookAlong(g, fwd)
		host.CFrame = base * CFrame.new(0, hh, 0)
		host.Size = V(sz, 1, 2)
		local depth = hgt
		for _, c in ipairs(cols) do
			local wob = 1 + 0.15 * math.sin(c.y / sz * 12 + t * 6)
			local ch = math.max(hh * wob, 0.1)
			local ccf = base * CFrame.new(c.y, ch * 0.5, depth * 0.35) * CFrame.Angles(-0.15, 0, 0)
			h:put(c.body, ccf, V(w, ch, depth))
			local lh = ch * 0.35
			h:put(c.lip, ccf * CFrame.new(0, ch * 0.5 + lh * 0.5, -depth * 0.1) * CFrame.Angles(0, math.pi, 0), V(w, lh, depth * 0.8))
			c.body.hidden, c.lip.hidden = hh < 0.2, hh < 0.2
		end
	end
end

-- tornado (tornado / waterspout): a tall swaying funnel of spinning streaks with debris and element swirl.
HERO.tornado = function(h)
	local ctx, st, sz = h.ctx, h.st, h.S
	local rng = h.rng
	local T = h.T
	local m = h:count(26, 10)
	local streaks = {}
	for i = 1, m do
		local kind = "body"
		if i % 3 == 0 then
			kind = "accent"
		elseif i % 3 == 1 then
			kind = "second"
		end
		streaks[i] = { pc = h:add("Block", V1(1), { kind = kind, t = 0.25 }), hf = (i - 1) / m, a = rng:NextNumber(0, TAU),
			len = rng:NextNumber(0.8, 1.2) }
	end
	local host = h:host(CFrame.new(T), V(sz * 0.4, sz, sz * 0.4))
	h:emitter(ctx:elementEmitter(host, clamp(sz * 0.05, 1, 5), 40, { shape = Enum.ParticleEmitterShape.Box,
		speed = nrange(2, 6) }))
	local debrisMotif = "rock"
	if h.species == "waterspout" then
		debrisMotif = "drop"
	end
	local baseHost = h:host(CFrame.new(T + UP))
	h:emitter(ctx:motifEmitter(baseHost, clamp(sz * 0.03, 1, 3), sz * 0.2, sz * 0.4, { rate = 30, motif = debrisMotif,
		spread = Vector2.new(70, 70) }))
	h:light(baseHost, sz * 0.5, 3)
	h.hit, h.hitScale = T, clamp(sz * 0.05, 2, 6)
	local rb, rt = sz * 0.05, sz * 0.32
	local thick = clamp(sz * 0.006, 0.12, 0.6)
	local wid = clamp(sz * 0.012, 0.3, 1.5)
	return function(t)
		local grow = easeOut(t / 0.4) * (1 - easeInOut((t - h.dur + 0.5) / 0.5))
		local hT = math.max(sz * grow, 0.5)
		host.CFrame = CFrame.new(T + UP * (hT * 0.5))
		host.Size = V(sz * 0.4, hT, sz * 0.4)
		for _, s in ipairs(streaks) do
			local hf = (s.hf + t * 0.35) % 1
			local r = rb + (rt - rb) * hf ^ 1.5
			local a = s.a + t * (9 - 4 * hf)
			local c = T + UP * (hf * hT) + h.right * (math.sin(hf * 3 + t * 2) * sz * 0.05)
			local p = c + Vector3.new(math.cos(a) * r, 0, math.sin(a) * r)
			h:put(s.pc, lookAlong(p, Vector3.new(-math.sin(a), 0.18, math.cos(a))), V(thick, wid * (0.6 + hf), r * 0.9 * s.len))
			s.pc.alpha = clamp(grow * 1.5, 0, 1)
		end
	end
end

-- storm: a dark cloud over the area (puffs + smoke) that rains jagged lightning strikes from just before `strike`.
HERO.storm = function(h)
	local ctx, st, sz = h.ctx, h.st, h.S
	local rng = h.rng
	local T = h.T
	local cl = T + UP * math.max(55, sz * 1.2)
	local puffs = {}
	local po = { color = C(40, 38, 50):Lerp(st.color, 0.15), mat = Enum.Material.SmoothPlastic, t = 0.2 }
	if h.inv then
		po = { rim = true }
	end
	for i = 1, h:count(10, 5) do
		local a, r = rng:NextNumber(0, TAU), sz * 0.9 * math.sqrt(rng:NextNumber(0, 1))
		puffs[i] = { pc = h:add("Ball", V1(1), po), a = a, r = r, y = rng:NextNumber(-3, 3), d = sz * 0.45 * rng:NextNumber(0.7, 1.2) }
	end
	local cloudHost = h:host(CFrame.new(cl), V(sz * 1.6, 6, sz * 1.6))
	h:emitter(ctx:emitter(cloudHost, { texture = TEX.smoke, color = po.color or st.body, glow = 0,
		size = seq({ { 0, sz * 0.15 }, { 1, sz * 0.3 } }), transparency = seq({ { 0, 0.5 }, { 1, 1 } }),
		lifetime = nrange(1, 1.6), speed = nrange(0.5, 2), rate = 10, shape = Enum.ParticleEmitterShape.Box }))
	local cloudLight = ctx:light(cloudHost, st.light, 60, 2)
	local nb = 3
	local segs = math.max(3, math.floor(h:count(18, 9) / nb))
	local w = clamp(sz * 0.012, 0.3, 1)
	local bolts = {}
	for b = 1, nb do
		local parts = {}
		for j = 1, segs do
			parts[j] = h:add("Block", V(w, w, 1), { kind = "accent" })
			parts[j].alpha = 0
		end
		bolts[b] = { parts = parts, age = 99 }
	end
	local groundHost = h:host(CFrame.new(T))
	local sparks = ctx:motifEmitter(groundHost, 0.9, 6, 16, { motif = "spark" })
	local flash = h.ctx:light(groundHost, st.light, 40, 0)
	local function fire(bolt, G)
		bolt.age = 0
		local o = cl + (G - T) * 0.3
		local span = G - o
		local side = span:Cross(UP)
		if side.Magnitude < 1e-3 then
			side = h.right
		end
		side = side.Unit
		local up2 = side:Cross(span.Unit).Unit
		local prev = o
		for j = 1, segs do
			local f = j / segs
			local amp = span.Magnitude * 0.07 * math.sin(math.pi * f)
			local p = o:Lerp(G, f) + side * rng:NextNumber(-amp, amp) + up2 * rng:NextNumber(-amp, amp)
			h:put(bolt.parts[j], lookAlong((prev + p) * 0.5, p - prev), V(w, w, (p - prev).Magnitude + w))
			prev = p
		end
		groundHost.CFrame = CFrame.new(G + UP * 0.3)
		ctx:emit(sparks, 6)
		flash.Brightness = 6
	end
	local nextBolt, which = 0, 0
	h.hit, h.hitScale = T, 3
	h.onStrike = function()
		which = which % nb + 1
		fire(bolts[which], T)
	end
	return function(t, dt)
		local grow = easeOut(t / 0.5)
		for i, p in ipairs(puffs) do
			local a = p.a + t * 0.1
			h:put(p.pc, CFrame.new(cl + Vector3.new(math.cos(a) * p.r * grow, p.y, math.sin(a) * p.r * grow)), V1(math.max(p.d * grow, 0.2)))
		end
		local q = t / h.strike
		if q >= 0.8 and t < h.dur - 0.4 and t >= nextBolt then
			nextBolt = t + rng:NextNumber(0.1, 0.22)
			which = which % nb + 1
			fire(bolts[which], groundUnder(T + Vector3.new(rng:NextNumber(-1, 1), 0, rng:NextNumber(-1, 1)) * (sz * 0.7)))
		end
		for _, b in ipairs(bolts) do
			b.age = b.age + (dt or 0)
			local a = clamp(1 - (b.age - 0.06) / 0.12, 0, 1)
			for _, p in ipairs(b.parts) do
				p.alpha = a
			end
		end
		flash.Brightness = math.max(flash.Brightness - (dt or 0) * 40, 0)
		cloudLight.Brightness = (2 + 3 * math.max(0, math.sin(t * 23)) * clamp(q - 0.8, 0, 1)) * h.vis
	end
end

-- army (army / ghosts): ranks of translucent soldiers (the summon figure, with spears) charging from behind the
-- caster to `dist`; ghosts float without weapons.
HERO.army = function(h)
	local ctx, sz = h.ctx, h.S
	local ghosts = h.species == "ghosts"
	local per = #FIGURE + 1
	if ghosts then
		per = #FIGURE
	end
	local n = qcount(clamp(math.floor(ctx.budget / per), 1, 7), 1)
	n = math.max(1, math.min(n, math.floor(ctx.budget / per)))
	local k = clamp(sz * 0.05, 1.2, 2.6)
	local soldiers = {}
	for i = 1, n do
		local row, colm = math.floor((i - 1) / 3), (i - 1) % 3
		local parts = {}
		for j, spec in ipairs(FIGURE) do
			parts[j] = h:add(spec[3], spec[2] * k, { kind = "ghost", t = 0.55 })
		end
		local spear = nil
		if not ghosts then
			spear = h:add("Block", V(0.25, 0.25, 7) * k, { kind = "accent", t = 0.3 })
		end
		soldiers[i] = { parts = parts, spear = spear, lat = (colm - 1) * sz * 0.28 + (row % 2) * sz * 0.14,
			start = -10 - row * 6 * k, delay = 0.05 * i, ph = i * 1.7 }
	end
	local host = h:host(CFrame.new(h.C0), V(sz * 0.8, 1, 4))
	local motif = "dust"
	if ghosts then
		motif = nil
	end
	h:emitter(ctx:motifEmitter(host, clamp(k, 1, 3), 2, 6, { rate = 28, motif = motif, shape = Enum.ParticleEmitterShape.Box }))
	h:light(host, sz, 2)
	h.hit, h.hitScale = h.T, clamp(sz * 0.05, 1.5, 3)
	local fwd, right, C0 = h.fwd, h.right, h.C0
	local dist = math.max(h.dist, 8)
	return function(t)
		local rise = easeOut(t / 0.35)
		local front = nil
		for _, s in ipairs(soldiers) do
			local x = s.start + (dist + 6 - s.start) * easeOut((t - s.delay) / (h.strike + 0.4))
			local g = groundUnder(C0 + fwd * x + right * s.lat)
			local y = -3 * k * (1 - rise)
			local sw = 0.7 * math.sin(t * 12 + s.ph)
			if ghosts then
				y = y + k * (1.5 + 0.3 * math.sin(t * 4 + s.ph))
				sw = 0.15 * math.sin(t * 3 + s.ph)
			end
			local base = lookAlong(g + UP * y, fwd)
			front = front or base
			for j, p in ipairs(s.parts) do
				local off = FIGURE[j][1]
				if j >= 3 then
					local sg = 1
					if j == 4 or j == 5 then
						sg = -1
					end
					local pivotY = 4.1
					if j >= 5 then
						pivotY = 2
					end
					local a = sw * sg
					if j == 4 and s.spear then
						a = 1.2
					end
					h:put(p, base * CFrame.new(off.X * k, pivotY * k, 0) * CFrame.Angles(a, 0, 0) * CFrame.new(0, -k, 0))
				else
					h:put(p, base * CFrame.new(off * k))
				end
			end
			if s.spear then
				h:put(s.spear, base * CFrame.new(1.5 * k, 2.8 * k, -1.8 * k) * CFrame.Angles(-0.12, 0, 0))
			end
		end
		if front then
			host.CFrame = front * CFrame.new(0, 0.5, 0)
		end
	end
end

-- wings: great wings unfurling from the caster's back (a bone and a fan of feathers each side), following the
-- body; one big flap at `strike` with a feather burst.
HERO.wings = function(h)
	local ctx, sz = h.ctx, h.S
	local root = rootPart(ctx.character)
	local m = math.max(3, math.floor(h:count(14, 6) / 2))
	local wings = {}
	for k = 1, 2 do
		local feathers = {}
		for j = 1, m do
			local kind = "body"
			if j % 2 == 0 then
				kind = "second"
			end
			feathers[j] = h:add("Block", V1(1), { kind = kind, t = 0.25 })
		end
		wings[k] = { bone = h:add("Block", V1(1), { kind = "accent", t = 0.1 }), feathers = feathers }
	end
	local host = h:host(CFrame.new(h.C0))
	local burst = ctx:motifEmitter(host, clamp(sz * 0.03, 0.8, 3), 6, 18, { motif = "feather" })
	h:emitter(ctx:motifEmitter(host, clamp(sz * 0.025, 0.6, 2.5), 1, 4, { rate = 10, motif = "feather" }))
	h:light(host, sz, 3)
	h.hit, h.hitScale = h.C0, clamp(sz * 0.05, 2, 5)
	h.onStrike = function()
		ctx:emit(burst, 30)
	end
	local thick = clamp(sz * 0.006, 0.2, 0.5)
	return function(t)
		local rcf = lookAlong(h.C0 + UP * 3, h.fwd)
		if root and root.Parent then
			rcf = root.CFrame
		end
		local back = rcf * CFrame.new(0, 1, 0.7)
		host.CFrame = back
		local spread = easeOut(t / 0.45)
		local flap = math.sin(clamp((t - h.strike) / 0.35, 0, 1) * math.pi) * 0.7
		local up = rcf.UpVector
		for k, w in ipairs(wings) do
			local sg = k * 2 - 3
			local sw = math.rad(lerp(70, 15, spread))
			local e = math.rad(lerp(-60, 20, spread)) - flap
			local out = rcf.RightVector * (sg * math.cos(sw)) - rcf.LookVector * math.sin(sw)
			local nrm = out:Cross(up).Unit
			local S0 = back.Position + rcf.RightVector * (sg * 0.5)
			local A = sz * 0.45 * (0.4 + 0.6 * spread)
			local d = out * math.cos(e) + up * math.sin(e)
			h:put(w.bone, lookAlong(S0 + d * (A * 0.5), d, nrm), V(sz * 0.035, sz * 0.035, A))
			for j, f in ipairs(w.feathers) do
				local u = j / m
				local phi = e - math.rad(100 - 70 * u)
				local fdir = out * math.cos(phi) + up * math.sin(phi)
				local lf = sz * (0.28 + 0.25 * u) * (0.4 + 0.6 * spread)
				h:put(f, lookAlong(S0 + d * (A * u) + fdir * (lf * 0.5), fdir, nrm), V(sz * 0.07, thick, lf))
			end
		end
	end
end

-- cage: bars and hoops slamming down around the strike point, bursting outward before it fades.
HERO.cage = function(h)
	local ctx, st, sz = h.ctx, h.st, h.S
	local T = h.T
	local R, Hh = sz * 0.5, sz * 1.1
	local w = clamp(sz * 0.05, 0.3, 1.2)
	local bars = {}
	for i = 1, h:count(12, 6) do
		bars[i] = h:add("Block", V(w, w, Hh), { rim = true })
	end
	local cap = h:add("Ball", V1(w * 3), { kind = "accent" })
	local nh = ctx:take(10, 6)
	local _, hoopLo = segmentRing(ctx, CFrame.new(T), nh, st.rim, Enum.Material.Neon, w)
	local _, hoopHi = segmentRing(ctx, CFrame.new(T), ctx:take(10, 6), st.rim, Enum.Material.Neon, w)
	h.hit, h.hitScale = T, 2
	return function(t)
		local q = t / h.strike
		local drop = 40 * (1 - easeIn(math.min(q, 1)))
		local burst = easeOut((t - h.strike - 0.6) / 0.4)
		local r = R * (1 + burst * 1.5)
		local n = #bars
		for i, b in ipairs(bars) do
			local a = i / n * TAU
			local radial = Vector3.new(math.cos(a), 0, math.sin(a))
			local dir = (UP + radial * (burst * 0.8)).Unit
			h:put(b, lookAlong(T + radial * r + UP * drop + dir * (Hh * 0.5), dir))
			b.alpha = 1 - burst
		end
		h:put(cap, CFrame.new(T + UP * (drop + Hh)))
		cap.alpha = 1 - burst
		local tr = lerp(0.05, 1, 1 - h.vis * (1 - burst))
		hoopLo(CFrame.new(T + UP * (drop + Hh * 0.08)), r, w * 1.5, tr, 0)
		hoopHi(CFrame.new(T + UP * (drop + Hh * 0.92)), r, w * 1.5, tr, 0)
	end
end

-- chains: six chains erupting from the ground around the strike point, arching in and converging on it.
HERO.chains = function(h)
	local ctx, sz = h.ctx, h.S
	local T = h.T
	if h.dist <= 0 then
		T = groundUnder(h.C0 + h.fwd * 8)
	end
	local nc = 6
	local kk = math.max(3, math.floor(h:count(36, 12) / nc))
	local w = clamp(sz * 0.05, 0.6, 2.5)
	local chains = {}
	for i = 1, nc do
		local a = i / nc * TAU + 0.3
		local S0 = groundUnder(T + Vector3.new(math.cos(a), 0, math.sin(a)) * sz)
		local M = (S0 + T) * 0.5 + UP * (sz * 0.5)
		local P2 = T + UP * (sz * 0.2)
		local E = T + UP * 2.5
		local links = {}
		for j = 1, kk do
			local kind = "body"
			if j % 2 == 0 then
				kind = "second"
			end
			links[j] = h:add("Block", V1(1), { kind = kind, t = 0.1, rim = j % 2 == 1 })
		end
		local plen = (M - S0).Magnitude + (P2 - M).Magnitude + (E - P2).Magnitude
		chains[i] = { S0 = S0, M = M, P2 = P2, E = E, links = links, plen = plen }
	end
	local host = h:host(CFrame.new(T + UP * 2.5))
	h:emitter(ctx:motifEmitter(host, 0.8, 2, 6, { rate = 16 }))
	h:light(host, sz, 3)
	h.hit, h.hitScale = T, clamp(sz * 0.06, 1.5, 4)
	local rng = h.rng
	return function(t)
		local q = t / h.strike
		local grow = easeOut((q - 0.15) / 0.85)
		local jit = 0
		if q > 1 then
			jit = w * 0.3 * math.max(0, 1 - (t - h.strike) / 0.3)
		end
		for _, c in ipairs(chains) do
			local ll = math.max(c.plen * grow / kk * 1.15, 0.05)
			for j, l in ipairs(c.links) do
				local v = grow * (j - 0.5) / kk
				local p = bezier(c.S0, c.M, c.P2, c.E, v)
				local dir = bezier(c.S0, c.M, c.P2, c.E, math.min(v + 0.01, 1)) - bezier(c.S0, c.M, c.P2, c.E, math.max(v - 0.01, 0))
				if jit > 0 then
					p = p + rng:NextUnitVector() * jit
				end
				h:put(l, lookAlong(p, dir) * CFrame.Angles(0, 0, (j % 2) * math.pi / 2), V(w * 0.9, w * 0.3, ll))
				l.hidden = grow < 0.02
			end
		end
	end
end

-- tree (tree / vine roots): a trunk and two levels of branches growing out of the ground at the strike point,
-- with glowing leaf clusters at the tips shedding leaves.
HERO.tree = function(h)
	local ctx, st, sz = h.ctx, h.st, h.S
	local rng = h.rng
	local T = h.T
	if h.dist <= 0 then
		T = groundUnder(h.C0 - h.fwd * (sz * 0.2) + h.right * (sz * 0.2))
	end
	local wood = { color = C(92, 64, 44):Lerp(st.color, 0.15), mat = Enum.Material.Wood, t = 0, rim = true }
	if h.inv then
		wood = { rim = true }
	end
	local branches = {}
	local function branch(parent, attach, dir, len, w, s)
		local b = { parent = parent, attach = attach, dir = dir.Unit, len = len, w = w, s = s, cur = 0 }
		b.pc = h:add("Cylinder", V(1, w, w), wood)
		table.insert(branches, b)
		return b
	end
	local function horiz()
		local a = rng:NextNumber(0, TAU)
		return Vector3.new(math.cos(a), 0, math.sin(a))
	end
	local trunk = {}
	local prev = nil
	for i = 1, 3 do
		local dir = UP + h.right * 0.12 + horiz() * 0.12
		prev = branch(prev, 1, dir, sz * 0.2, sz * lerp(0.09, 0.055, (i - 1) / 2), (i - 1) * 0.12)
		trunk[i] = prev
	end
	local tips = {}
	local mains = math.min(3, h:count(3, 2))
	for i = 1, mains do
		local m = branch(trunk[2 + (i % 2)], 0.6 + 0.4 * (i % 2), UP * rng:NextNumber(0.4, 0.9) + horiz(), sz * 0.33, sz * 0.045, 0.4)
		table.insert(tips, m)
		for _ = 1, math.min(2, h:count(2, 1)) do
			table.insert(tips, branch(m, 1, m.dir + horiz() * 0.8 + UP * 0.3, sz * 0.18, sz * 0.025, 0.6))
		end
	end
	local leafO = { kind = "second", t = 0.35, rim = true }
	local leaves = {}
	for i = 1, math.min(#tips, h:count(9, 3)) do
		leaves[i] = { pc = h:add("Ball", V1(sz * 0.16), leafO), b = tips[#tips - i + 1] }
	end
	local motif = "leaf"
	if h.inv then
		motif = nil
	end
	local canopy = h:host(CFrame.new(T + UP * (sz * 0.7)), V(sz * 0.6, sz * 0.3, sz * 0.6))
	h:emitter(ctx:motifEmitter(canopy, clamp(sz * 0.02, 0.8, 3), 1, 4, { rate = 22, motif = motif,
		shape = Enum.ParticleEmitterShape.Box }))
	local base = h:host(CFrame.new(T + UP))
	local dust = ctx:motifEmitter(base, clamp(sz * 0.04, 1, 4), 4, 10, { motif = "dust" })
	ctx:emit(dust, 16)
	h:light(canopy, sz, 2)
	h.hit, h.hitScale = T, clamp(sz * 0.05, 2, 6)
	return function(t)
		local g = easeOut(math.min(1, t / h.strike * 1.05))
		for _, b in ipairs(branches) do
			local f = easeOut((g - b.s) / 0.4)
			local origin = T
			if b.parent then
				origin = b.parent.origin + b.parent.dir * (b.parent.cur * b.attach)
			end
			local sway = Vector3.new(math.sin(t * 1.3 + b.s * 9), 0, math.cos(t * 1.1 + b.s * 7)) * (0.03 * b.s)
			local dir = (b.dir + sway).Unit
			b.origin, b.cur = origin, b.len * f
			h:put(b.pc, lookAlong(origin + dir * (b.cur * 0.5), dir) * CYL_FWD, V(math.max(b.cur, 0.05), b.w, b.w))
			b.pc.hidden = b.cur < 0.05
		end
		for _, l in ipairs(leaves) do
			local f = easeOut((g - 0.7) / 0.3)
			local tip = l.b.origin + l.b.dir * l.b.cur
			h:put(l.pc, CFrame.new(tip), V1(math.max(sz * 0.16 * f, 0.1)))
			l.pc.hidden = f <= 0.01
		end
	end
end

-- wall (wall / glacier): a crenellated wall rising across the path at the strike point (stone for earth /
-- nature / wealth, glass-ice for ice, energy otherwise), sinking at the end.
HERO.wall = function(h)
	local ctx, st, sz = h.ctx, h.st, h.S
	local T = h.T
	if h.dist <= 0 then
		T = groundUnder(h.C0 + h.fwd * (sz * 0.3))
	end
	local el = ctx.element
	local o = { t = 0.35, rim = true }
	if h.species == "glacier" or el == "ice" then
		o = { mat = Enum.Material.Glass, t = 0.3, rim = true }
	elseif (el == "earth" or el == "nature" or el == "wealth") and not h.inv then
		o = { color = st.color:Lerp(C(120, 112, 104), 0.6), mat = Enum.Material.Slate, t = 0 }
	end
	local n = h:count(10, 5)
	local hgt, th = sz * 0.25, clamp(sz * 0.06, 2, 6)
	local blocks = {}
	for i = 1, n do
		local top = hgt * (1 + 0.18 * (i % 2))
		blocks[i] = { pc = h:add("Block", V(sz / n * 0.96, top, th), o), x = -sz / 2 + sz * (i - 0.5) / n, top = top }
	end
	local baseCF = lookAlong(T, h.fwd)
	local host = h:host(baseCF * CFrame.new(0, 0.5, 0), V(sz, 1, th))
	local dust = h:emitter(ctx:motifEmitter(host, clamp(sz * 0.04, 1, 4), 4, 12, { rate = 40, motif = "dust",
		shape = Enum.ParticleEmitterShape.Box }))
	ctx:later(h.strike + 0.3, function()
		dust.Enabled = false
	end)
	h:light(host, sz * 0.6, 2)
	h.hit, h.hitScale = T, clamp(sz * 0.05, 2, 6)
	return function(t)
		local rise = easeOut(t / clamp(h.strike, 0.2, 0.6)) * (1 - easeInOut((t - (h.dur - 0.5)) / 0.5))
		for _, b in ipairs(blocks) do
			h:put(b.pc, baseCF * CFrame.new(b.x, b.top * (rise - 0.5), 0))
			b.pc.hidden = rise <= 0.01
		end
	end
end

-- tower (tower / crystal): a prism column with a pointed cap and glowing bands, or a cluster of leaning crystal
-- spires (crystal species or ice recipes), rising out of the ground.
HERO.tower = function(h)
	local ctx, sz = h.ctx, h.S
	local rng = h.rng
	local T = h.T
	if h.dist <= 0 then
		T = groundUnder(h.C0 - h.fwd * (sz * 0.15) + h.right * (sz * 0.2))
	end
	local crystal = h.species == "crystal" or ctx.element == "ice"
	local spires = { { off = ZERO, hf = 1, wf = 0.1 } }
	if crystal then
		for _ = 1, math.min(4, math.floor(h:count(20, 5) / 5)) do
			table.insert(spires, { off = Vector3.new(rng:NextNumber(-1, 1), 0, rng:NextNumber(-1, 1)) * (sz * 0.12),
				hf = rng:NextNumber(0.4, 0.75), wf = 0.06 })
		end
	end
	for _, s in ipairs(spires) do
		local w = sz * s.wf
		s.w = w
		s.B = groundUnder(T + s.off)
		s.lean = (UP + s.off * 0.02).Unit
		if crystal then
			s.body = h:add("Block", V(w * 2, w * 2, 1), { t = 0.25, rim = true })
		else
			s.body = h:add("Cylinder", V(1, w * 2, w * 2), { t = 0.25, rim = true })
			s.bands = { h:add("Cylinder", V(w * 0.3, w * 2.6, w * 2.6), { kind = "accent" }),
				h:add("Cylinder", V(w * 0.3, w * 2.6, w * 2.6), { kind = "accent" }) }
		end
		s.caps = { h:spike(w * 3, w * 2.2, w * 0.8, { kind = "second" }), h:spike(w * 3, w * 2.2, w * 0.8, { kind = "second" }) }
	end
	local host = h:host(CFrame.new(T + UP))
	local motif = "dust"
	if crystal then
		motif = "shard"
	end
	local puff = ctx:motifEmitter(host, clamp(sz * 0.04, 1, 4), 4, 12, { motif = motif })
	ctx:emit(puff, 18)
	local top = h:host(CFrame.new(T + UP * sz))
	h:light(top, sz * 0.4, 3)
	h.hit, h.hitScale = T, clamp(sz * 0.04, 2, 5)
	return function(t)
		local grow = easeOut(math.min(1, t / h.strike)) * (1 - easeInOut((t - h.dur + 0.5) / 0.5))
		for _, s in ipairs(spires) do
			local hl = math.max(sz * s.hf * grow * 0.85, 0.05)
			local frame = lookAlong(s.B + s.lean * (hl * 0.5), s.lean)
			if crystal then
				h:put(s.body, frame * CFrame.Angles(0, 0, math.pi / 4), V(s.w * 2, s.w * 2, hl))
			else
				h:put(s.body, frame * CYL_FWD, V(hl, s.w * 2, s.w * 2))
				for i, b in ipairs(s.bands) do
					h:put(b, lookAlong(s.B + s.lean * (hl * (0.25 + 0.4 * i)), s.lean) * CYL_FWD)
					b.hidden = grow < 0.05
				end
			end
			local capCF = lookAlong(s.B + s.lean * hl, s.lean) * CFrame.Angles(-math.pi / 2, 0, 0)
			for i, c in ipairs(s.caps) do
				h:putSpike(c, capCF * CFrame.Angles(0, (i - 1) * math.pi / 2, 0))
				h:hideSpike(c, grow < 0.02)
			end
			s.body.hidden = grow < 0.02
			if s.off == ZERO then
				top.CFrame = CFrame.new(s.B + s.lean * hl)
			end
		end
	end
end

-- emblem / sigil: a glowing ground circle (two rings, a hexagram, orbiting glyphs) that flares at `strike` and
-- throws up six light beams. Also the fallback for unknown shapes and species.
local function emblemSigil(h)
	local ctx, st, sz = h.ctx, h.st, h.S
	local C0 = h.T
	local R = sz * 0.6
	local disc = h:add("Cylinder", V(0.15, 1, 1), { t = 0.82 })
	local lineW = clamp(R * 0.03, 0.4, 2.5)
	if h.inv then
		lineW = clamp(R * 0.012, 0.2, 0.8)
	end
	local lineColor = st.inverted and st.rim or st.color
	local _, outer = segmentRing(ctx, CFrame.new(C0), ctx:take(20, 10), lineColor, Enum.Material.Neon, 0.25)
	local _, inner = segmentRing(ctx, CFrame.new(C0), ctx:take(12, 8), lineColor, Enum.Material.Neon, 0.25)
	local chords = {}
	for k = 1, 6 do
		chords[k] = h:add("Block", V1(1), { kind = "accent" })
	end
	local glyphs = {}
	for k = 1, h:count(8, 4) do
		glyphs[k] = h:add("Block", V1(1), { kind = "second", t = 0.1 })
	end
	local beams = {}
	for k = 1, math.min(6, h:count(6, 0)) do
		beams[k] = h:add("Cylinder", V1(1), { t = 0.3 })
		beams[k].alpha = 0
	end
	local host = h:host(CFrame.new(C0 + UP * 0.5), V(R * 1.4, 0.3, R * 1.4))
	h:emitter(ctx:motifEmitter(host, clamp(R * 0.02, 0.6, 2.5), 1.5, 5, { rate = clamp(R * 1.2, 10, 50), motif = "glyph",
		shape = Enum.ParticleEmitterShape.Box, spread = Vector2.new(10, 10) }))
	h:light(host, R, 3)
	h.hit, h.hitScale = C0, clamp(R * 0.06, 2, 8)
	local g = C0 + UP * 0.14
	return function(t)
		local r = R * math.max(backOut(t / math.min(0.5, h.strike + 0.1)), 0.02)
		local rev = easeOut(t / math.max(h.strike, 0.25))
		local rot = t * 0.6
		local flare = 1
		local since = t - h.strike
		if since >= 0 and since < 0.25 then
			flare = 1.8
		end
		local tr = lerp(0.05, 1, 1 - h.vis)
		h:put(disc, CFrame.new(g - UP * 0.04) * CYL_UP, V(0.15, r * 2, r * 2))
		outer(CFrame.new(g), r, lineW * flare, tr, rot)
		inner(CFrame.new(g), r * 0.55, lineW * 0.8 * flare, tr, -rot)
		local verts = {}
		for k = 1, 6 do
			local a = rot + k / 6 * TAU
			verts[k] = g + Vector3.new(math.cos(a), 0, math.sin(a)) * (r * 0.92)
		end
		for k, c in ipairs(chords) do
			local a = verts[k]
			local b = a:Lerp(verts[(k + 1) % 6 + 1], rev)
			h:put(c, lookAlong((a + b) * 0.5, b - a), V(lineW * flare, 0.2, math.max((b - a).Magnitude, 0.05)))
		end
		for k, gl in ipairs(glyphs) do
			local a = -rot * 1.5 + k / #glyphs * TAU
			h:put(gl, CFrame.new(g + Vector3.new(math.cos(a), 0, math.sin(a)) * (r * 0.74)) * CFrame.Angles(0, -a + math.pi / 4, 0),
				V(r * 0.08, 0.2, r * 0.08))
			gl.alpha = rev
		end
		for k, b in ipairs(beams) do
			if since >= 0 then
				local hb = math.max(sz * 1.2 * easeOut(since / 0.2), 0.1)
				h:put(b, CFrame.new(verts[k] + UP * (hb * 0.5)) * CYL_UP, V(hb, R * 0.05, R * 0.05))
				b.alpha = 1 - clamp((since - 0.2) / 1, 0, 1)
			end
		end
	end
end

-- crown / halo: a floating ring above the caster's head (crowns add a ring of spikes); huge ones float high.
local function emblemCrown(h, halo)
	local ctx, st, sz = h.ctx, h.st, h.S
	local character = ctx.character
	local head = character:FindFirstChild("Head")
	if not (head and head:IsA("BasePart")) then
		head = rootPart(character)
	end
	local big = sz > 60
	local R, above = 1.8, 1.6
	if big then
		R = sz * 0.22
		above = R * 0.5 + 6
	end
	local w = clamp(R * 0.06, 0.15, 1.5)
	if h.inv then
		w = clamp(R * 0.02, 0.1, 0.5)
	end
	local _, ring = segmentRing(ctx, CFrame.new(h.C0), ctx:take(14, 8), st.inverted and st.rim or st.color, Enum.Material.Neon, w)
	local inner = nil
	if halo then
		local _, u = segmentRing(ctx, CFrame.new(h.C0), ctx:take(10, 6), st.inverted and st.rim or h.st2.color, Enum.Material.Neon, w * 0.6)
		inner = u
	end
	local spikes = {}
	if not halo then
		for k = 1, math.max(3, math.floor(h:count(14, 6) / 2)) do
			spikes[k] = h:spike(R * 0.7, R * 0.45, math.max(R * 0.06, 0.1), { kind = "second", t = 0.1, rim = true })
		end
	end
	local host = h:host(CFrame.new(h.C0), V(R * 2, 0.3, R * 2))
	h:emitter(ctx:emitter(host, { texture = TEX.sparkles, color = st.inverted and st.rim or st.core, glow = 1,
		size = seq({ { 0, clamp(R * 0.12, 0.3, 3) }, { 1, 0 } }), lifetime = nrange(0.4, 0.8), speed = nrange(0.5, 2),
		rate = 20, shape = Enum.ParticleEmitterShape.Box }))
	h:light(host, math.max(R * 2, 10), 3)
	h.hit, h.hitScale = h.C0, clamp(sz * 0.04, 1.5, 4)
	return function(t)
		local base = h.C0 + UP * 5
		if head and head.Parent then
			base = head.Position
		end
		local s = math.max(backOut(t / 0.35), 0.02)
		local C = base + UP * above
		local rot = t * 0.7
		local tr = lerp(0.05, 1, 1 - h.vis)
		ring(CFrame.new(C), R * s, w * 2, tr, rot)
		if inner then
			inner(CFrame.new(C + UP * 0.05), R * s * 0.8, w * 1.2, tr, -rot)
		end
		host.CFrame = CFrame.new(C)
		local n = #spikes
		for k, sp in ipairs(spikes) do
			local a = rot + k / n * TAU
			local p = C + Vector3.new(math.cos(a), 0, math.sin(a)) * (R * s)
			h:putSpike(sp, CFrame.lookAt(p, p + Vector3.new(-math.sin(a), 0, math.cos(a)), UP), R * 0.7 * s, R * 0.45 * s)
		end
	end
end

-- clock / gear: a vertical disc behind the caster facing forward; clock hands race until `strike`, gears turn.
local function emblemDial(h, gear)
	local ctx, st, sz = h.ctx, h.st, h.S
	local fwd = h.fwd
	local C = h.C0 - fwd * (sz * 0.1) + UP * (sz * 0.45)
	local R = sz * 0.4
	local Fd = CFrame.lookAt(C, C + fwd)
	local ringCF = Fd * CFrame.Angles(math.pi / 2, 0, 0)
	local fill = h:add("Cylinder", V(0.3, 1, 1), { t = 0.75 })
	local lineW = clamp(R * 0.04, 0.3, 2)
	if h.inv then
		lineW = clamp(R * 0.015, 0.15, 0.6)
	end
	local _, ring = segmentRing(ctx, ringCF, ctx:take(16, 10), st.inverted and st.rim or st.color, Enum.Material.Neon, 0.3)
	local marks = {}
	for k = 1, h:count(12, 6) do
		if gear then
			marks[k] = h:add("Block", V(R * 0.14, R * 0.12, R * 0.08), { kind = "second", rim = true })
		else
			marks[k] = h:add("Block", V(R * 0.03, R * 0.1, 0.25), { kind = "accent" })
		end
	end
	local hands = {}
	if gear then
		for k = 1, 3 do
			hands[k] = { pc = h:add("Block", V(R * 0.06, R * 1.8, 0.3), { kind = "accent" }), len = 0, off = k / 3 * math.pi }
		end
	else
		hands[1] = { pc = h:add("Block", V(R * 0.04, R * 0.75, 0.3), { kind = "accent" }), len = R * 0.75, spd = 1 }
		hands[2] = { pc = h:add("Block", V(R * 0.07, R * 0.5, 0.3), { kind = "accent" }), len = R * 0.5, spd = 0.25 }
	end
	local host = h:host(Fd, V(R * 1.6, R * 1.6, 0.3))
	h:emitter(ctx:motifEmitter(host, clamp(R * 0.03, 0.6, 2.5), 1, 4, { rate = 14, shape = Enum.ParticleEmitterShape.Box }))
	h:light(host, R * 2, 3)
	h.hit, h.hitScale = groundUnder(h.C0 + fwd * 6), 3
	local ang = 0
	return function(t, dt)
		local s = math.max(backOut(t / 0.4), 0.02)
		local spd = 9
		if t >= h.strike then
			spd = 0.3
		end
		ang = ang + spd * (dt or 0)
		local spin = 0
		if gear then
			spin = t * 0.5
		end
		local tr = lerp(0.05, 1, 1 - h.vis)
		h:put(fill, Fd * CYL_FWD, V(0.3, R * 2 * s, R * 2 * s))
		ring(ringCF, R * s, lineW, tr, spin)
		local n = #marks
		for k, m in ipairs(marks) do
			local a = k / n * TAU + spin
			local rr = R * 0.86
			if gear then
				rr = R * 1.04
			end
			h:put(m, Fd * CFrame.Angles(0, 0, a) * CFrame.new(0, rr * s, -0.2))
		end
		for _, hd in ipairs(hands) do
			if gear then
				h:put(hd.pc, Fd * CFrame.Angles(0, 0, spin + hd.off) * CFrame.new(0, 0, -0.3), V(R * 0.06, R * 1.8 * s, 0.3))
			else
				h:put(hd.pc, Fd * CFrame.Angles(0, 0, -ang * hd.spd) * CFrame.new(0, hd.len * 0.5 * s, -0.4), V(hd.pc.size.X, hd.len * s, 0.3))
			end
		end
	end
end

-- coin: a giant coin spinning on its edge as it falls onto the strike point, then landing flat.
local function emblemCoin(h)
	local ctx, st, sz = h.ctx, h.st, h.S
	local T = h.T
	if h.dist <= 0 then
		T = groundUnder(h.C0 + h.fwd * (sz * 0.4))
	end
	local R = sz * 0.3
	local o = { color = C(255, 200, 60):Lerp(st.color, 0.25), t = 0 }
	if h.inv then
		o = { rim = true }
	end
	local face = h:add("Cylinder", V(R * 0.15, R * 2, R * 2), o)
	local boss = h:add("Cylinder", V(R * 0.2, R * 1.4, R * 1.4), { kind = "second", t = 0.1 })
	local star = h:add("Block", V(R * 0.24, R * 0.6, R * 0.6), { kind = "accent" })
	local host = h:host(CFrame.new(T))
	h:emitter(ctx:motifEmitter(host, clamp(R * 0.05, 0.6, 2.5), 2, 6, { rate = 20, motif = "coin" }))
	h:light(host, R * 4, 3)
	h.hit, h.hitScale = T, clamp(R * 0.2, 2, 6)
	local spin0 = 0
	return function(t)
		local q = t / h.strike
		local cf
		if q < 1 then
			spin0 = t * 8
			cf = CFrame.new(T + UP * (R + 30 * (1 - easeInOut(q)))) * CFrame.Angles(0, spin0, 0)
		else
			local f = easeOut((t - h.strike) / 0.3)
			cf = CFrame.new(T + UP * lerp(R, R * 0.08 + 0.2, f)) * CFrame.Angles(0, spin0, 0) * CFrame.Angles(0, 0, f * math.pi / 2)
		end
		h:put(face, cf)
		h:put(boss, cf)
		h:put(star, cf * CFrame.Angles(math.pi / 4, 0, 0))
		host.CFrame = cf
	end
end

HERO.emblem = function(h)
	local sp = h.species
	if sp == "crown" or sp == "halo" then
		return emblemCrown(h, sp == "halo")
	elseif sp == "clock" or sp == "gear" then
		return emblemDial(h, sp == "gear")
	elseif sp == "coin" then
		return emblemCoin(h)
	end
	return emblemSigil(h)
end

-- orb (sun / moon / egg): a sun (white core, coloured shell, flickering corona), a crescent moon or a cracking egg
-- hanging in the sky over the strike point; at `strike` a broad beam falls onto it (the egg bursts).
HERO.orb = function(h)
	local ctx, st, sz = h.ctx, h.st, h.S
	local sp = h.species
	local T = h.T
	local fwd = h.fwd
	local parts = {} -- { pc, x, y (camera-plane offsets in units of size), d (diameter in units of size) }
	local rays = {}
	local cracks = {}
	local shell = nil
	if sp == "moon" then
		local o = { color = C(225, 230, 255):Lerp(st.color, 0.3), t = 0.1, rim = true }
		if h.inv then
			o = { rim = true }
		end
		local nm = h:count(9, 5)
		for i = 1, nm do
			local a = math.rad(-110 + 220 * (i - 1) / math.max(nm - 1, 1))
			table.insert(parts, { pc = h:add("Ball", V1(1), o), x = math.cos(a) * 0.5, y = math.sin(a) * 0.5,
				d = 0.34 * (0.25 + 0.75 * math.cos(a * 0.8)) })
		end
		local ho = { t = 0.7 }
		if h.inv then
			ho = { color = st.rim, mat = Enum.Material.ForceField, t = 0.3 }
		end
		table.insert(parts, { pc = h:add("Ball", V1(1), ho), x = 0, y = 0, d = 1.3 })
	elseif sp == "egg" then
		local o = { kind = "second", t = 0.15, rim = true }
		table.insert(parts, { pc = h:add("Ball", V1(1), o), x = 0, y = -0.12, d = 0.8 })
		table.insert(parts, { pc = h:add("Ball", V1(1), o), x = 0, y = 0.05, d = 0.72 })
		table.insert(parts, { pc = h:add("Ball", V1(1), o), x = 0, y = 0.25, d = 0.55 })
		for i = 1, h:count(6, 3) do
			cracks[i] = { pc = h:add("Block", V(sz * 0.02, sz * 0.25, 0.3), { kind = "accent" }), x = h.rng:NextNumber(-0.25, 0.25),
				y = h.rng:NextNumber(-0.3, 0.3), a = h.rng:NextNumber(-1, 1) }
			cracks[i].pc.alpha = 0
		end
	else
		if h.inv then
			table.insert(parts, { pc = h:add("Ball", V1(1), {}), x = 0, y = 0, d = 1 })
			shell = h:add("Ball", V1(1), { color = st.rim, mat = Enum.Material.ForceField, t = 0 })
		else
			table.insert(parts, { pc = h:add("Ball", V1(1), { kind = "accent" }), x = 0, y = 0, d = 0.55 })
			shell = h:add("Ball", V1(1), { t = 0.45 })
		end
		for i = 1, h:count(10, 6) do
			rays[i] = h:add("Block", V1(1), { kind = "second", t = 0.2 })
		end
	end
	local beam = h:add("Cylinder", V1(1), { t = 0.45, rim = true })
	beam.alpha = 0
	local host = h:host(CFrame.new(T))
	h:emitter(ctx:elementEmitter(host, clamp(sz * 0.08, 1, 5), 25, { shape = Enum.ParticleEmitterShape.Sphere,
		speed = nrange(1, 4) }))
	h:light(host, sz * 5, 4)
	h.hit, h.hitScale = T, clamp(sz * 0.15, 2, 10)
	if sp == "egg" then
		h.onStrike = function()
			for _, p in ipairs(parts) do
				p.pc.hidden = true
			end
			for _, c in ipairs(cracks) do
				c.pc.hidden = true
			end
			chunkSpray(ctx, host.Position, 12, clamp(sz * 0.12, 0.8, 4), sz * 2 + 10, 1, { motif = "shard", color = h.st2.color })
		end
	end
	return function(t)
		local q = t / h.strike
		local Cpos = T + UP * (sz * 1.1 + 12 - 6 * easeOut(math.min(q, 1))) - fwd * (sz * 0.2)
		local grow = math.max(easeOut(t / 0.5), 0.02)
		local F = facingCamera(Cpos, -fwd)
		host.CFrame = F
		for _, p in ipairs(parts) do
			h:put(p.pc, F * CFrame.new(p.x * sz * grow, p.y * sz * grow, 0), V1(math.max(p.d * sz * grow, 0.1)))
		end
		if shell then
			h:put(shell, F, V1(sz * grow * 1.04))
		end
		local n = #rays
		for i, r in ipairs(rays) do
			local a = i / n * TAU + t * 0.4
			local len = sz * (0.35 + 0.12 * math.sin(t * 5 + i))
			h:put(r, F * CFrame.Angles(0, 0, a) * CFrame.new(0, sz * 0.55 * grow + len * 0.5, -0.2), V(sz * 0.05, len * grow, 0.4))
		end
		for i, c in ipairs(cracks) do
			c.pc.alpha = clamp((q - (i - 1) / #cracks * 0.7) / 0.15, 0, 1)
			h:put(c.pc, F * CFrame.new(c.x * sz, c.y * sz, -sz * 0.36) * CFrame.Angles(0, 0, c.a))
		end
		local since = t - h.strike
		if since >= 0 then
			local span = Cpos - T
			local wb = sz * lerp(0.5, 0.9, clamp(since / 1.4, 0, 1))
			h:put(beam, CFrame.new((Cpos + T) * 0.5) * CYL_UP, V(span.Magnitude, wb, wb))
			beam.alpha = clamp(since / 0.05, 0, 1) * (1 - clamp((since - 0.3) / 1.1, 0, 1))
		end
	end
end

-- The hero layer: build the shape, then one frame job runs its pose, the visibility envelope and the strike.
FX.hero = function(ctx)
	local L = ctx.layer
	ctx.budget = math.max(math.floor(tonumber(PowerVFX.MaxPartsPerHero) or 64), 16)
	local h = newHero(ctx)
	local shape = tostring(L.shape or "emblem")
	local build = HERO[shape]
	if not build then
		warnOnce("hero:" .. shape, "unknown hero shape '" .. shape .. "', drawing a sigil")
		build = HERO.emblem
		h.species = "sigil"
	end
	local pose = build(h)
	local dur, strike = h.dur, h.strike
	local fadeOut = h.fadeOut or clamp((dur - strike) * 0.45, 0.3, 1.2)
	ctx:job(function(t, dt)
		h.vis = math.min(clamp(t / 0.15, 0, 1), clamp((dur - t) / fadeOut, 0, 1))
		if pose then
			pose(t, dt)
		end
		h:apply(h.vis)
		if not h.struck and t >= strike then
			h.struck = true
			if h.hit ~= false then
				h:impact(h.hit or h.T, h.hitScale or clamp(h.S * 0.06, 1.5, 10))
			end
			if h.onStrike then
				h.onStrike(t)
			end
		end
		if t >= dur then
			h:finish()
			return false
		end
		return true
	end)
	return dur + 1.8
end

-- Debris (the ground's own colour, a few glowing bits) and motes rising out of an area of `radius` while the
-- ultimate gathers, spiralling slowly upward; `count` pieces (capped by the part budget), a faint ground glow.
FX.lift = function(ctx)
	local L, st, rng = ctx.layer, ctx.st, ctx.rng
	local R = math.max(scaled(L.radius or 20), 2)
	local count = tonumber(L.count) or 24
	local dur = math.max(tonumber(L.dur) or 1, 0.2)
	local c = ctx.getAnchor().Position
	local _, res = groundBelow(c + UP * 3, 10)
	local gColor, gMat = groundLook(res)
	local disc = ctx:part("Cylinder", V(0.12, 0.1, 0.1), CFrame.new(c + UP * 0.1) * CYL_UP, st.body, st.material, 1)
	ctx.budget = ctx.budget - 1
	local pieces = {}
	for i = 1, ctx:take(math.min(count, 18), 3) do
		local s = clamp(R * 0.03, 0.6, 2.2) * rng:NextNumber(0.6, 1.4)
		local a, rad = rng:NextNumber(0, TAU), R * math.sqrt(rng:NextNumber(0.05, 1))
		local p0 = groundAt(c + Vector3.new(math.cos(a) * rad, 0, math.sin(a) * rad), 12)
		local part
		if i % 3 == 0 then
			part = ctx:part("Block", V1(s * 0.7), CFrame.new(p0), st.inverted and st.rim or st.color, Enum.Material.Neon, 1)
		else
			part = ctx:part("Block", V(s, s * 0.7, s * 0.9), CFrame.new(p0), gColor, Enum.Material.Slate, 1)
			pcall(function()
				part.Material = gMat
			end)
		end
		pieces[i] = { part = part, y0 = p0.Y, a = a, rad = rad, ph = rng:NextNumber(0, math.min(0.6, dur * 0.5)),
			rot = CFrame.Angles(rng:NextNumber(0, TAU), rng:NextNumber(0, TAU), 0), sx = rng:NextNumber(-3, 3),
			sy = rng:NextNumber(-3, 3) }
	end
	local host = ctx:host(CFrame.new(c + UP * 1), V(R * 1.6, 1, R * 1.6))
	local box = Enum.ParticleEmitterShape.Box
	local sc = clamp(R / 30, 0.8, 2.5)
	local motes = ctx:elementEmitter(host, sc, clamp(count * 1.5, 10, 70), { shape = box, speed = nrange(1, 3),
		accel = Vector3.new(0, 8, 0), lifetime = nrange(0.8, 1.4) })
	local bits = ctx:motifEmitter(host, 0.7 * sc, 3, 8, { rate = clamp(count * 0.6, 6, 30), shape = box,
		spread = Vector2.new(15, 15) })
	local light = ctx:light(host, st.light, R, 0)
	heroShake(c, 0.12, dur)
	local discT = 0.82
	if st.inverted then
		discT = 0.4
	end
	ctx:job(function(t)
		local g = clamp(t / dur, 0, 1)
		local fade = clamp((t - dur) / 0.35, 0, 1)
		local r = R * (0.3 + 0.7 * easeOut(g))
		disc.Size = V(0.12, r * 2, r * 2)
		disc.Transparency = lerp(lerp(1, discT, math.min(t / 0.3, 1)), 1, fade)
		light.Brightness = 2.5 * g * (1 - fade)
		for _, pc in ipairs(pieces) do
			local b = t - pc.ph
			if b < 0 then
				pc.part.Transparency = 1
			else
				local hgt = b * b * 14 + b * 3
				local a = pc.a + b * 0.6
				pc.rot = pc.rot * CFrame.Angles(pc.sx * 0.016, pc.sy * 0.016, 0)
				pc.part.CFrame = CFrame.new(c.X + math.cos(a) * pc.rad, pc.y0 + hgt, c.Z + math.sin(a) * pc.rad) * pc.rot
				pc.part.Transparency = lerp(1 - clamp(b / 0.15, 0, 1), 1, fade)
			end
		end
		if t >= dur then
			motes.Enabled, bits.Enabled = false, false
		end
		return t < dur + 0.4
	end)
	return dur + 1.2
end

-- Vertical god-ray shafts (tapering Beams, wide at the sky end) from `height` studs up onto `count` spots inside
-- `radius`; inverted recipes draw dark shafts with a hairline bright core.
FX.rays = function(ctx)
	local L, st, rng = ctx.layer, ctx.st, ctx.rng
	local R = math.max(scaled(L.radius or 20), 1)
	local H = math.max(scaled(L.height or 160), 10)
	local dur = math.max(tonumber(L.dur) or 1.6, 0.2)
	local c = ctx.getAnchor().Position
	local host = ctx:host(CFrame.new(c))
	ctx.budget = ctx.budget - 1
	local n = qcount(clamp(math.floor(tonumber(L.count) or 7), 1, 24), 1)
	local beams = {}
	local function addBeam(a0, a1, w0, w1, color, glow)
		local b = Instance.new("Beam")
		b.Attachment0, b.Attachment1 = a0, a1
		b.Width0, b.Width1 = w0, w1
		b.Color = cseq(color)
		b.LightEmission, b.LightInfluence = glow, 0
		b.FaceCamera = true
		b.Segments = 1
		b.Transparency = NumberSequence.new(1)
		b.Parent = host
		table.insert(beams, b)
		return b
	end
	for _ = 1, n do
		local a, rr = rng:NextNumber(0, TAU), R * math.sqrt(rng:NextNumber(0, 1))
		local p0 = groundAt(c + Vector3.new(math.cos(a) * rr, 0, math.sin(a) * rr), 20)
		local p1 = p0 + UP * H + Vector3.new(rng:NextNumber(-15, 15), 0, rng:NextNumber(-15, 15))
		local a0, a1 = Instance.new("Attachment"), Instance.new("Attachment")
		a0.Position, a1.Position = p0 - c, p1 - c
		a0.Parent, a1.Parent = host, host
		local w = rng:NextNumber(1.5, 4) * (1 + R / 60)
		if st.inverted then
			addBeam(a0, a1, w, w * 3.5, st.body, 0)
			addBeam(a0, a1, math.max(w * 0.08, 0.15), math.max(w * 0.25, 0.3), st.rim, 1)
		else
			addBeam(a0, a1, w, w * 3.5, st.color, 1)
			addBeam(a0, a1, w * 0.3, w, st.core, 1)
		end
	end
	local moteHost = ctx:host(CFrame.new(c + UP * (H * 0.2)), V(R * 1.6, H * 0.4, R * 1.6))
	local motes = ctx:motifEmitter(moteHost, clamp(R * 0.03, 0.6, 2.5), 0.5, 2, { rate = clamp(R, 8, 40),
		shape = Enum.ParticleEmitterShape.Box })
	local light = ctx:light(host, st.light, R, 0)
	local base = 0.72
	if st.inverted then
		base = 0.4
	end
	ctx:job(function(t)
		local e = math.min(clamp(t / 0.05, 0, 1), clamp((dur - t) / 0.8, 0, 1))
		local tr = lerp(1, base, e)
		local ns = NumberSequence.new({ NumberSequenceKeypoint.new(0, clamp(tr + 0.1, 0, 1)),
			NumberSequenceKeypoint.new(0.15, tr), NumberSequenceKeypoint.new(0.75, clamp(tr + 0.12, 0, 1)),
			NumberSequenceKeypoint.new(1, 1) })
		for _, b in ipairs(beams) do
			b.Transparency = ns
		end
		light.Brightness = 3 * e
		if t >= dur then
			motes.Enabled = false
			for _, b in ipairs(beams) do
				b.Enabled = false
			end
			return false
		end
		return true
	end)
	return dur + 1
end

-- Lingering aftermath on the ground over `radius`, styled by the recipe's Element: fire = flames and embers,
-- ice = frost spikes, lightning = crackling arcs, water / mist / wind = shimmer and ripples, nature = petals and
-- leaves, earth = rubble, shadow or inverted = black ooze with a hairline rim, anything else = motif particles.
FX.field = function(ctx)
	local L, st, rng = ctx.layer, ctx.st, ctx.rng
	local R = math.max(scaled(L.radius or 30), 2)
	local dur = math.max(tonumber(L.dur) or 3, 0.5)
	local c = ctx.getAnchor().Position
	local el = ctx.element
	local ooze = st.inverted or el == "shadow"
	local pal = ctx.recipe.Palette or DEFAULT_PALETTE
	local dark = pal.dark or DEFAULT_PALETTE.dark
	local sc = clamp(R / 40, 1, 3)
	local box = Enum.ParticleEmitterShape.Box
	local discColor, discMat, discT = st.body, st.material, 0.82
	if ooze then
		discColor, discMat, discT = dark, Enum.Material.SmoothPlastic, 0.18
	end
	local disc = ctx:part("Cylinder", V(0.12, 0.1, 0.1), CFrame.new(c + UP * 0.1) * CYL_UP, discColor, discMat, 1)
	local host = ctx:host(CFrame.new(c + UP * 0.4), V(R * 1.6, 0.4, R * 1.6))
	ctx.budget = ctx.budget - 2
	local emitters = {}
	local function E(e)
		table.insert(emitters, e)
		return e
	end
	local function scatter(frac)
		local a, r = rng:NextNumber(0, TAU), R * (frac or 0.9) * math.sqrt(rng:NextNumber(0, 1))
		return groundAt(c + Vector3.new(math.cos(a) * r, 0, math.sin(a) * r), 12)
	end
	local update = nil -- fn(t, fade, r)
	if ooze then
		E(ctx:emitter(host, { texture = TEX.smoke, color = dark, glow = 0, size = seq({ { 0, 2 * sc }, { 1, 5 * sc } }),
			transparency = seq({ { 0, 0.4 }, { 1, 1 } }), lifetime = nrange(1, 1.8), speed = nrange(0.5, 2),
			accel = Vector3.new(0, 1.5, 0), rate = clamp(R * 0.8, 10, 60), shape = box }))
		local bubbles = {}
		for i = 1, ctx:take(10, 4) do
			bubbles[i] = { part = ctx:part("Ball", V1(1), CFrame.new(c), dark, Enum.Material.SmoothPlastic, 1), p = scatter(0.85),
				off = rng:NextNumber(0, 1), rate = rng:NextNumber(0.5, 0.9) }
		end
		local rimUpd = nil
		if st.inverted then
			local _, u = segmentRing(ctx, CFrame.new(c + UP * 0.14), ctx:take(16, 8), st.rim, Enum.Material.Neon, 0.15)
			rimUpd = u
		end
		update = function(t, fade, r)
			for _, b in ipairs(bubbles) do
				local ph = (t * b.rate + b.off) % 1
				local d = sc * (1.5 + 2.5 * ph)
				b.part.Size = V1(d)
				b.part.CFrame = CFrame.new(b.p + UP * (d * 0.15))
				b.part.Transparency = lerp(0.1 + 0.8 * ph * ph, 1, fade)
			end
			if rimUpd then
				rimUpd(CFrame.new(c + UP * 0.14), r, clamp(R * 0.006, 0.12, 0.5), lerp(0.05, 1, fade), t * 0.1)
			end
		end
	elseif el == "fire" then
		E(ctx:elementEmitter(host, 3 * sc, clamp(R * 1.2, 15, 120), { shape = box, speed = nrange(0.5, 2) }))
		E(ctx:motifEmitter(host, 0.8 * sc, 1, 4, { rate = clamp(R * 0.4, 6, 40), motif = "ember", shape = box }))
	elseif el == "ice" then
		local spikes = {}
		for i = 1, math.floor(ctx:take(16, 6) / 2) do
			local hgt = sc * rng:NextNumber(2, 5)
			local sz = V(hgt * 0.24, hgt, hgt * 0.3)
			local color = st.color
			if i % 3 == 0 then
				color = st.core
			end
			spikes[i] = { a = ctx:part("Wedge", sz, CFrame.new(c), color, Enum.Material.Neon, 1),
				b = ctx:part("Wedge", sz, CFrame.new(c), color, Enum.Material.Neon, 1), h = hgt,
				cf = CFrame.new(scatter()) * CFrame.Angles(0, rng:NextNumber(0, TAU), 0)
					* CFrame.Angles(rng:NextNumber(-0.3, 0.3), 0, rng:NextNumber(-0.3, 0.3)), at = rng:NextNumber(0, 0.4) }
		end
		E(ctx:motifEmitter(host, 0.6 * sc, 0.5, 2, { rate = clamp(R * 0.5, 8, 40), motif = "snow", shape = box }))
		update = function(t, fade)
			for _, s in ipairs(spikes) do
				local y = lerp(-s.h - 0.3, 0, backOut((t - s.at) / 0.25)) - fade * s.h
				local c0 = s.cf * CFrame.new(0, y, 0)
				s.a.CFrame = c0 * CFrame.new(0, s.h * 0.5, -s.h * 0.15)
				s.b.CFrame = c0 * CFrame.new(0, s.h * 0.5, s.h * 0.15) * CFrame.Angles(0, math.pi, 0)
				local tr = 0.15
				if t < s.at then
					tr = 1
				end
				s.a.Transparency, s.b.Transparency = lerp(tr, 1, fade), lerp(tr, 1, fade)
			end
		end
	elseif el == "lightning" then
		local na = 3
		local segs = math.max(3, math.floor(ctx:take(15, 6) / na))
		local arcs = {}
		for i = 1, na do
			local parts = {}
			for j = 1, segs do
				parts[j] = ctx:part("Block", V1(0.2), CFrame.new(c), st.core, Enum.Material.Neon, 1)
			end
			arcs[i] = parts
		end
		local sparks = E(ctx:motifEmitter(host, 0.6 * sc, 3, 8, { rate = clamp(R * 0.4, 6, 30), motif = "spark", shape = box }))
		local nextT = 0
		local w = clamp(sc * 0.18, 0.15, 0.5)
		update = function(t, fade)
			if t >= nextT then
				nextT = t + 0.08
				for _, parts in ipairs(arcs) do
					local p = scatter()
					local a = rng:NextNumber(0, TAU)
					local q = p + Vector3.new(math.cos(a), 0, math.sin(a)) * (sc * rng:NextNumber(3, 7))
					local prev = p + UP * 0.2
					for j, part in ipairs(parts) do
						local f = j / segs
						local pt = p:Lerp(q, f) + Vector3.new(rng:NextNumber(-0.6, 0.6) * sc, rng:NextNumber(0.2, 1) * sc,
							rng:NextNumber(-0.6, 0.6) * sc)
						part.CFrame = lookAlong((prev + pt) * 0.5, pt - prev)
						part.Size = V(w, w, (pt - prev).Magnitude + w)
						prev = pt
					end
				end
			end
			local flick = 0
			if math.floor(t * 30) % 3 == 0 then
				flick = 0.5
			end
			for _, parts in ipairs(arcs) do
				for _, part in ipairs(parts) do
					part.Transparency = lerp(flick, 1, fade)
				end
			end
			sparks.Enabled = fade < 0.5 and quality() > 0
		end
	elseif el == "water" or el == "mist" or el == "wind" then
		local motif = "drop"
		if el == "mist" then
			motif = "smoke"
		elseif el == "wind" then
			motif = "dust"
		end
		E(ctx:motifEmitter(host, 0.7 * sc, 0.5, 2, { rate = clamp(R * 0.4, 6, 30), motif = motif, shape = box }))
		local nextRipple = 0
		update = function(t, fade, r)
			disc.Transparency = lerp(discT + 0.06 * math.sin(t * 5), 1, fade)
			if t >= nextRipple and fade < 0.6 then
				nextRipple = t + 0.6
				flatWave(ctx, CFrame.new(scatter(0.7) + UP * 0.15), R * 0.25, 1)
			end
		end
	elseif el == "nature" then
		local air = ctx:host(CFrame.new(c + UP * 6), V(R * 1.6, 8, R * 1.6))
		E(ctx:motifEmitter(air, 0.8 * sc, 0.5, 2, { rate = clamp(R * 0.5, 8, 50), motif = "petal", shape = box }))
		E(ctx:motifEmitter(air, 0.8 * sc, 0.5, 2, { rate = clamp(R * 0.4, 6, 40), motif = "leaf", shape = box }))
	elseif el == "earth" then
		local _, res = groundBelow(c + UP * 3, 10)
		local gColor, gMat = groundLook(res)
		local rubble = {}
		for i = 1, ctx:take(14, 5) do
			local s = sc * rng:NextNumber(0.8, 2)
			local part = ctx:part("Block", V(s, s * 0.7, s * 0.9), CFrame.new(c), gColor, Enum.Material.Slate, 1)
			pcall(function()
				part.Material = gMat
			end)
			rubble[i] = { part = part, s = s, cf = CFrame.new(scatter()) * CFrame.Angles(rng:NextNumber(-0.5, 0.5),
				rng:NextNumber(0, TAU), rng:NextNumber(-0.5, 0.5)) }
		end
		E(ctx:motifEmitter(host, 1.2 * sc, 1, 3, { rate = clamp(R * 0.3, 5, 25), motif = "dust", shape = box }))
		update = function(t, fade)
			local up = easeOut(t / 0.3)
			for _, rb in ipairs(rubble) do
				rb.part.CFrame = rb.cf * CFrame.new(0, lerp(-rb.s, -rb.s * 0.2, up) - fade * rb.s, 0)
				rb.part.Transparency = fade
			end
		end
	else
		E(ctx:motifEmitter(host, 0.8 * sc, 1, 4, { rate = clamp(R * 0.6, 8, 60), shape = box }))
		E(ctx:emitter(host, { texture = TEX.sparkles, color = st.core, glow = 1, size = seq({ { 0, 0.6 * sc }, { 1, 0 } }),
			lifetime = nrange(0.5, 1), speed = nrange(0.5, 2), rate = clamp(R * 0.3, 5, 30), shape = box }))
	end
	local light = ctx:light(host, st.light, R, 2)
	ctx:job(function(t)
		local r = math.max(R * easeOut(t / 0.5), 0.1)
		local fade = clamp((t - (dur - 1.2)) / 1.2, 0, 1)
		disc.Size = V(0.12, r * 2, r * 2)
		disc.Transparency = lerp(discT, 1, fade)
		light.Brightness = 2 * (1 - fade)
		if update then
			update(t, fade, r)
		end
		if fade > 0.6 then
			for _, e in ipairs(emitters) do
				e.Enabled = false
			end
		end
		return t < dur
	end)
	return dur + 1.5
end

-- ----------------------------------------------------------------------------------------------- scheduling
local holds = {} -- [track] = { character, handles, conns, done }
local watched = setmetatable({}, { __mode = "k" })

local function stopHold(track)
	local entry = holds[track]
	if not entry or entry.done then
		return
	end
	entry.done = true
	holds[track] = nil
	for _, c in ipairs(entry.conns) do
		pcall(function()
			c:Disconnect()
		end)
	end
	for _, h in ipairs(entry.handles) do
		releaseHandle(h, 0.25)
	end
end

-- End lasting effects when the character dies or leaves.
local function watchCharacter(character)
	if watched[character] then
		return
	end
	watched[character] = true
	knownCharacters[character] = true
	character.AncestryChanged:Connect(function(_, parent)
		if parent == nil then
			PowerVFX.StopAura(character)
			for track, entry in pairs(holds) do
				if entry.character == character then
					stopHold(track)
				end
			end
		end
	end)
	local hum = humanoidOf(character)
	if hum then
		hum.Died:Connect(function()
			PowerVFX.StopAura(character)
		end)
	end
end

local function withinView(pos)
	local cam = workspace.CurrentCamera
	if not cam then
		return true
	end
	return (cam.CFrame.Position - pos).Magnitude <= (tonumber(PowerVFX.MaxDistance) or 400)
end

local function makeCtx(character, layer, recipe, opts, index, handle)
	local forward = facingOf(character, opts)
	local getAnchor = anchorGetter(character, layer.anchor or "root", layer, forward)
	local aim = forward
	if typeof(opts.Target) == "Vector3" then
		local d = opts.Target - getAnchor().Position
		if d.Magnitude > 0.5 then
			aim = d.Unit
		end
	end
	local seed = math.floor(((tonumber(recipe.Seed) or 1) * 7 + (index or 1) * 7919) % 2147483000) + 1
	return setmetatable({
		character = character, layer = layer, recipe = recipe, opts = opts, handle = handle, folder = handle.Folder,
		rng = Random.new(seed), st = makeStyle(recipe, layer.color),
		budget = math.max(math.floor(tonumber(PowerVFX.MaxPartsPerLayer) or 40), 4),
		getAnchor = getAnchor, forward = forward, aim = aim, motif = layer.motif or recipe.Motif or "spark",
		element = recipe.Element or "light", endless = false,
	}, Ctx)
end

-- Build one layer now. hold = true makes `loop` layers endless (until released). Returns the handle or nil.
local function spawnNow(character, layer, recipe, opts, index, hold)
	if not IS_CLIENT or not PowerVFX.Enabled or type(layer) ~= "table" then
		return nil
	end
	recipe = recipe or DEFAULT_RECIPE
	opts = opts or {}
	local fx = layer.fx
	local root = rootPart(character)
	local screen = SCREEN[fx]
	if screen then
		local pos = (root and root.Position) or opts.Position
		if pos then
			local ok, err = pcall(screen, layer, recipe, pos)
			if not ok then
				warnOnce("screen:" .. tostring(fx), tostring(fx) .. " failed: " .. tostring(err))
			end
		end
		return nil
	end
	local builder = FX[fx]
	if not builder then
		warnOnce("fx:" .. tostring(fx), "unknown effect type '" .. tostring(fx) .. "'")
		return nil
	end
	if not root or not withinView(root.Position) then
		return nil
	end
	watchCharacter(character)
	if layer.persist then
		PowerVFX.StopAura(character) -- a new form replaces the old aura
	end
	local handle = newHandle(character, fx)
	local okCtx, ctx = pcall(makeCtx, character, layer, recipe, opts, index, handle)
	if not okCtx then
		warnOnce("ctx:" .. tostring(fx), tostring(fx) .. " setup failed: " .. tostring(ctx))
		killHandle(handle)
		return nil
	end
	ctx.endless = layer.persist == true or (layer.loop == true and hold == true)
	layerQuality = handle.Quality or 1
	local ok, life = pcall(builder, ctx)
	layerQuality = 1
	if not ok then
		warnOnce("build:" .. tostring(fx), tostring(fx) .. " failed: " .. tostring(life))
		killHandle(handle)
		return nil
	end
	if ctx.endless then
		if layer.persist then
			auras[character] = auras[character] or {}
			auras[character][handle] = true
		end
	else
		life = tonumber(life) or 2
		task.delay(life, killHandle, handle)
		Debris:AddItem(handle.Folder, life + 5)
	end
	return handle
end

local function spawnLayer(character, layer, recipe, opts, index)
	local delay = tonumber(layer.delay) or 0
	if delay > 0 then
		task.delay(delay, function()
			if character.Parent then
				spawnNow(character, layer, recipe, opts, index, false)
			end
		end)
		return
	end
	spawnNow(character, layer, recipe, opts, index, false)
end

-- Start a Charge clip's Hold layers once and keep them until the track stops.
local function startHold(character, track, recipe, opts, markerName)
	if holds[track] then
		return
	end
	local entry = { character = character, handles = {}, conns = {}, done = false }
	holds[track] = entry
	for i, layer in ipairs(recipe.Hold or {}) do
		if layer.at == nil or layer.at == markerName then
			local h = spawnNow(character, layer, recipe, opts, 100 + i, true)
			if h then
				table.insert(entry.handles, h)
			end
		end
	end
	local function stop()
		stopHold(track)
	end
	if type(track.Stopped) == "table" and track.Stopped.Connect then
		table.insert(entry.conns, track.Stopped:Connect(stop))
	end
	if type(track.Ended) == "table" and track.Ended.Connect then
		table.insert(entry.conns, track.Ended:Connect(stop))
	end
	-- Watchdog: DataAnimator:Destroy() and removed characters fire nothing, so also poll the track.
	addJob({ Dead = false }, function()
		if entry.done then
			return false
		end
		if track.IsPlaying == false or track.Stopping == true or not character.Parent then
			stopHold(track)
			return false
		end
		return true
	end, "hold")
end

-- ------------------------------------------------------------------------------------------------ auto mode
local Map_ForClip = Map.ForClip
local clipCache = {}
local attached = setmetatable({}, { __mode = "k" }) -- [animator] = connection
local started = false
local startOptions = {}

local function lookupClip(name)
	local info = clipCache[name]
	if info == nil then
		local recipe, kit, key, phase, index = Map_ForClip(name)
		info = false
		if recipe then
			info = { recipe = recipe, kit = kit, key = key, phase = phase, index = index }
		end
		clipCache[name] = info
	end
	return info or nil
end

local function autoOptions(character, info)
	local o = {}
	local getTarget = startOptions.GetTarget
	if type(getTarget) == "function" then
		local ok, target = pcall(getTarget, character, info.kit, info.key, info.phase)
		if ok and typeof(target) == "Vector3" then
			o.Target = target
		end
	end
	return o
end

-- v5: a per-character palette override (a kit state's colour, e.g. Musashi's lit ring). Recipes are shared
-- tables, so the override makes a cached shallow copy with the palette merged in.
local paletteOverride = setmetatable({}, { __mode = "k" }) -- [character] = palette table
local overrideCache = setmetatable({}, { __mode = "k" }) -- [recipe] = { [palette] = recipe copy }

local function withOverride(character, recipe)
	local pal = character and paletteOverride[character]
	if not pal or type(recipe) ~= "table" then
		return recipe
	end
	local byPal = overrideCache[recipe]
	if not byPal then
		byPal = setmetatable({}, { __mode = "k" })
		overrideCache[recipe] = byPal
	end
	local copy = byPal[pal]
	if not copy then
		copy = table.clone(recipe)
		local merged = table.clone(recipe.Palette or DEFAULT_PALETTE)
		for k, v in pairs(pal) do
			merged[k] = v
		end
		copy.Palette = merged
		byPal[pal] = copy
	end
	return copy
end

-- v5: a setup was cashed in. A short white outline on the caster, on top of the clip's own effects.
local function payoffFlash(character)
	if not PowerVFX.Highlights or not character or not character.Parent then
		return
	end
	local h = Instance.new("Highlight")
	h.Name = "PowerVFX_Payoff"
	h.FillTransparency = 1
	h.OutlineColor = WHITE
	h.OutlineTransparency = 0
	h.DepthMode = Enum.HighlightDepthMode.Occluded
	h.Adornee = character
	h.Parent = character
	TweenService:Create(h, TweenInfo.new(0.22, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
		{ OutlineTransparency = 1 }):Play()
	Debris:AddItem(h, 0.3)
end

local function onMarker(animator, track, markerName)
	if not PowerVFX.Enabled or type(track) ~= "table" then
		return
	end
	local anim = track.Animation
	local clipName = (type(anim) == "table" and anim.name) or track.Name
	if type(clipName) ~= "string" then
		return
	end
	local info = lookupClip(clipName)
	local character = animator.Character
	if not info or not character or not character.Parent then
		return
	end
	local opts = autoOptions(character, info)
	local recipe = withOverride(character, info.recipe)
	if markerName == "VFX_ChargeLoop" and info.phase == "Charge" then
		startHold(character, track, recipe, opts, markerName)
		return
	end
	for i, layer in ipairs(layersFor(recipe, info.phase)) do
		if layer.at == markerName then
			spawnLayer(character, layer, recipe, opts, i)
		end
	end
end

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

-- ----------------------------------------------------------------------------------------------- public API
-- Play effects on this animator's markers (idempotent).
function PowerVFX.Attach(animator)
	if not IS_CLIENT or type(animator) ~= "table" or type(animator.MarkerReached) ~= "table" then
		return false
	end
	if attached[animator] then
		return true
	end
	attached[animator] = animator.MarkerReached:Connect(function(track, name)
		local ok, err = pcall(onMarker, animator, track, name)
		if not ok then
			warnOnce("marker", "marker handler failed: " .. tostring(err))
		end
	end)
	if animator.Character then
		watchCharacter(animator.Character)
	end
	return true
end

function PowerVFX.Detach(animator)
	local conn = attached[animator]
	if conn then
		attached[animator] = nil
		pcall(function()
			conn:Disconnect()
		end)
	end
	for track in pairs(holds) do
		if track.Owner == animator then
			stopHold(track)
		end
	end
end

-- Attach to a character's DataAnimator through AnimationReplication (creates it if needed). Returns it.
function PowerVFX.AttachCharacter(character)
	if not IS_CLIENT or not character or not character.Parent then
		return nil
	end
	local Rep = replication()
	local animator = Rep and Rep.Client and Rep.Client.GetAnimator(character)
	if animator then
		PowerVFX.Attach(animator)
	end
	return animator
end

--[[ Start(options): auto mode. options:
	GetTarget(character, kitName, key, phase) -> Vector3?   aim point for shots and the `front` anchor
	HookAnimators (default true)   also attach animators created later (DataAnimator.new) or fetched through
	                               AnimationReplication.Client.GetAnimator, e.g. server-animated NPCs ]]
function PowerVFX.Start(options)
	if not IS_CLIENT then
		warn("[PowerVFX] Start must run on a client")
		return
	end
	if started then
		return
	end
	started = true
	startOptions = options or {}
	local hs = script.Parent:FindFirstChild("PowerHitstop")
	if hs then
		local ok, Hitstop = pcall(require, hs)
		if ok then
			Hitstop.OnLanded(function(attacker, _victims, _tier, payoff)
				if payoff and PowerVFX.Enabled then
					payoffFlash(attacker)
				end
			end)
		end
	end
	local Rep = replication()
	if startOptions.HookAnimators ~= false then
		local newAnimator = DataAnimator.new
		DataAnimator.new = function(character, animatorOptions)
			local a = newAnimator(character, animatorOptions)
			if a then
				PowerVFX.Attach(a)
			end
			return a
		end
		if Rep and Rep.Client and Rep.Client.GetAnimator then
			local getAnimator = Rep.Client.GetAnimator
			Rep.Client.GetAnimator = function(character)
				local a = getAnimator(character)
				if a then
					PowerVFX.Attach(a)
				end
				return a
			end
		end
	end
	local function onCharacter(character)
		task.defer(function()
			if character.Parent then
				PowerVFX.AttachCharacter(character)
				return
			end
			local conn
			conn = character.AncestryChanged:Connect(function()
				if character.Parent then
					conn:Disconnect()
					PowerVFX.AttachCharacter(character)
				end
			end)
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

local powerAnimationMap = nil
local function animationMap()
	if powerAnimationMap == nil then
		powerAnimationMap = false
		local m = script.Parent:FindFirstChild("PowerAnimationMap")
		if m then
			local ok, res = pcall(require, m)
			if ok then
				powerAnimationMap = res
			end
		end
	end
	return powerAnimationMap or nil
end

-- { [markerName] = seconds } from opts.MarkerTimes, else from the ability's clip (DataAnimator.GetMarkerTimes).
local function markerTimes(kitName, key, opts)
	local times = {}
	local given = opts.MarkerTimes
	if type(given) == "table" then
		for k, v in pairs(given) do
			if type(k) == "string" and type(v) == "number" then
				times[k] = v
			elseif type(v) == "table" and type(v.name) == "string" and type(v.t) == "number" and times[v.name] == nil then
				times[v.name] = v.t
			end
		end
		return times
	end
	local clipName = opts.Clip
	local pam = animationMap()
	if not clipName and pam then
		local ok, res = pcall(function()
			if key == "M1" then
				return pam.M1(kitName, opts.Hit or 1)
			elseif key == "Awaken" then
				return pam.Awaken(kitName)
			end
			return pam.Clip(kitName, key, opts.Phase or "Tap")
		end)
		if ok then
			clipName = res
		end
	end
	if clipName then
		local ok, list = pcall(function()
			return DataAnimator.GetMarkerTimes(DataAnimator.Resolve(clipName), nil, opts.Speed or 1)
		end)
		if ok and type(list) == "table" then
			for _, m in ipairs(list) do
				if times[m.name] == nil then
					times[m.name] = m.t
				end
			end
		end
	end
	return times
end

local function newPlayback()
	local pb = { Handles = {}, Threads = {}, Stopped = false }
	function pb.Stop(a, b)
		local fade = 0.2
		if type(a) == "number" then
			fade = a
		elseif type(b) == "number" then
			fade = b
		end
		if pb.Stopped then
			return
		end
		pb.Stopped = true
		for _, th in ipairs(pb.Threads) do
			pcall(task.cancel, th)
		end
		for _, h in ipairs(pb.Handles) do
			releaseHandle(h, fade)
		end
	end
	return pb
end

--[[ Play(character, kitName, key, opts) -> playback { Stop(fade?) }
	key "Z" "X" "C" "V" "F" "Awaken", a v5 variant ("C_Water") or extra ("M1Hold"), or "M1" (opts.Hit = hit index). opts: Target (Vector3), Phase ("Tap" default,
	"Release", or "Charge" = start the Hold layers until playback.Stop()), MarkerTimes ({ name = seconds } or a
	GetMarkerTimes list), Clip (clip name to read marker times from), Speed (clip speed). ]]
function PowerVFX.Play(character, kitName, key, opts)
	opts = opts or {}
	local pb = newPlayback()
	if not IS_CLIENT or not character then
		return pb
	end
	local recipe
	if key == "M1" then
		recipe = Map.M1(kitName, opts.Hit or 1)
	else
		recipe = Map.Get(kitName, key)
	end
	if not recipe then
		local what = tostring(kitName) .. " " .. tostring(key)
		warnOnce("recipe:" .. what, "no recipe for " .. what)
		return pb
	end
	recipe = withOverride(character, recipe)
	if opts.Phase == "Charge" then
		for i, layer in ipairs(recipe.Hold or {}) do
			local h = spawnNow(character, layer, recipe, opts, 100 + i, true)
			if h then
				table.insert(pb.Handles, h)
			end
		end
		return pb
	end
	local times = markerTimes(kitName, key, opts)
	for i, layer in ipairs(layersFor(recipe, opts.Phase)) do
		local t = times[layer.at]
		if t == nil then
			t = DEFAULT_TIMES[layer.at] or 0.3
		end
		t = t + (tonumber(layer.delay) or 0)
		table.insert(pb.Threads, task.delay(t, function()
			if pb.Stopped then
				return
			end
			local h = spawnNow(character, layer, recipe, opts, i, false)
			if h then
				table.insert(pb.Handles, h)
			end
		end))
	end
	return pb
end

--[[ PlayLayer(character, layer, recipe?, opts?) -> playback { Stop(fade?) }
	Plays one layer now (after its delay) for testing. A Hold layer (loop = true) runs for opts.HoldTime
	(default 2 s) unless opts.Endless; recipe defaults to PowerVFX.DefaultRecipe. ]]
function PowerVFX.PlayLayer(character, layer, recipe, opts)
	opts = opts or {}
	recipe = recipe or DEFAULT_RECIPE
	local pb = newPlayback()
	if not IS_CLIENT or type(layer) ~= "table" then
		return pb
	end
	local function go()
		if pb.Stopped then
			return
		end
		local hold = layer.loop == true and not layer.persist
		local h = spawnNow(character, layer, recipe, opts, opts.Index or 1, hold)
		if h then
			table.insert(pb.Handles, h)
			if hold and not opts.Endless then
				task.delay(tonumber(opts.HoldTime) or 2, releaseHandle, h, 0.25)
			end
		end
	end
	local delay = tonumber(layer.delay) or 0
	if delay > 0 then
		table.insert(pb.Threads, task.delay(delay, go))
	else
		go()
	end
	return pb
end

-- The recipe Play would use for this key (M1: one hit of the string).
local function recipeFor(kitName, key, hitIndex)
	if key == "M1" then
		return Map.M1(kitName, tonumber(hitIndex) or 1)
	end
	return Map.Get(kitName, key)
end

--[[ GetStrike(kitName, key, hitIndex?, phase?) -> table?   what the hit does to targets (generated, read-only data):
	{ at = marker, times = { seconds after `at`, one per hit window }, shape = "cone" | "line" | "circle" | "point",
	reach / radius / angle / width / centre (studs, degrees), knock = "back" | "up" | "down" | "pull" | "none", power }.
	key "M1" reads hit `hitIndex` (default 1, wraps) of the M1 string. phase "Release": the hold version's timing
	(ReleaseStrike). Nil when the recipe has none. v5: damage = false marks a harmless moment (a nudge, a blessing, a
	trap arming): apply its effect there, deal no damage and skip the hitstop. ]]
function PowerVFX.GetStrike(kitName, key, hitIndex, phase)
	local ok, recipe = pcall(recipeFor, kitName, key, hitIndex)
	if ok and type(recipe) == "table" then
		if phase == "Release" and recipe.ReleaseStrike then
			return recipe.ReleaseStrike
		end
		return recipe.Strike
	end
	return nil
end

--[[ GetMotion(kitName, key, phase?) -> table?   how the caster's root moves during the ability (generated data):
	{ type = "dash" | "teleport" | "leap" | "hop" | "rise", from = marker, to = marker?, dist?, height?, hold?, dur? }.
	PowerVFX never moves characters; game code may use this for movement or previews. phase "Release" (v5): the hold
	version's own travel, on its Release clip's markers (nil: it stays put). ]]
function PowerVFX.GetMotion(kitName, key, phase)
	local ok, recipe = pcall(recipeFor, kitName, key)
	if ok and type(recipe) == "table" then
		if phase == "Release" then
			return recipe.ReleaseMotion
		end
		return recipe.Motion
	end
	return nil
end

--[[ GetStageStrike(kitName, key, stage) -> table?   v5: the hits of one stage of a multi-stage move (stage 1 = the
	first press, 2+ = recasts; see PowerAnimationMap Stages). Falls back to the move's Strike. ]]
function PowerVFX.GetStageStrike(kitName, key, stage)
	local ok, recipe = pcall(recipeFor, kitName, key)
	if ok and type(recipe) == "table" then
		local st = type(recipe.Stages) == "table" and recipe.Stages[tonumber(stage) or 1]
		if st and st.Strike then
			return st.Strike
		end
		return recipe.Strike
	end
	return nil
end

--[[ GetStageMotion(kitName, key, stage) -> table?   v5: how one stage moves the caster (nil: it stays put). ]]
function PowerVFX.GetStageMotion(kitName, key, stage)
	local ok, recipe = pcall(recipeFor, kitName, key)
	if ok and type(recipe) == "table" then
		local st = type(recipe.Stages) == "table" and recipe.Stages[tonumber(stage) or 1]
		if st then
			return st.Motion
		end
		return recipe.Motion
	end
	return nil
end

--[[ SetPaletteOverride(character, palette?)   v5: every effect this character plays from now on uses these colours
	({ main = Color3, core = Color3?, rim = Color3?, dark = Color3? }, merged over the recipe's palette). Use it for a
	kit state that recolours the kit (Musashi's lit ring, a form). nil clears it. Call it on every client (e.g. from
	an attribute changed signal) so everyone sees the same colour. ]]
function PowerVFX.SetPaletteOverride(character, palette)
	if character then
		paletteOverride[character] = type(palette) == "table" and table.clone(palette) or nil
	end
end

--[[ HitSpark(position, recipe?, size?) -> boolean   a small impact burst (flash, motif spray, chunks, flat ring)
	at a world position, for game code to call when a target is hit. recipe: a recipe table (e.g. from
	PowerVFX.Map.Get) for its palette, motif and inverted style; defaults to PowerVFX.DefaultRecipe. ]]
function PowerVFX.HitSpark(position, recipe, size)
	if not IS_CLIENT or not PowerVFX.Enabled or typeof(position) ~= "Vector3" or not withinView(position) then
		return false
	end
	if type(recipe) ~= "table" then
		recipe = DEFAULT_RECIPE
	end
	local handle = newHandle(nil, "hitspark")
	local ok, err = pcall(function()
		local cf = CFrame.new(position)
		local ctx = setmetatable({
			character = nil, layer = { fx = "hitspark" }, recipe = recipe, opts = {}, handle = handle,
			folder = handle.Folder, rng = Random.new(), st = makeStyle(recipe, "main"),
			budget = math.max(math.floor(tonumber(PowerVFX.MaxPartsPerLayer) or 40), 4),
			getAnchor = function()
				return cf
			end,
			forward = Vector3.new(0, 0, -1), aim = Vector3.new(0, 0, -1),
			motif = recipe.Motif2 or recipe.Motif or "spark", element = recipe.Element or "light", endless = false,
		}, Ctx)
		impactBurst(ctx, position, clamp(tonumber(size) or 1.2, 0.3, 8), false)
	end)
	if not ok then
		warnOnce("hitspark", "HitSpark failed: " .. tostring(err))
		killHandle(handle)
		return false
	end
	task.delay(1.5, killHandle, handle)
	Debris:AddItem(handle.Folder, 6)
	return true
end

-- End the lasting (persist) auras on a character, e.g. when its Awakening form ends.
function PowerVFX.StopAura(character, fade)
	local set = auras[character]
	if not set then
		return
	end
	auras[character] = nil
	for h in pairs(set) do
		releaseHandle(h, tonumber(fade) or 0.6)
	end
end

-- Destroy every effect at once, for one character or (no argument) everywhere, screen effects included.
-- One camera shake for the whole game: weapons, monsters and world events use this too, so the setting covers them all.
function PowerVFX.Shake(amp, dur)
	addShake(clamp(tonumber(amp) or 0.3, 0, 1.5), math.max(tonumber(dur) or 0.25, 0.05))
end

function PowerVFX.Clear(character)
	local keys = {}
	if character then
		table.insert(keys, character)
	else
		for key in pairs(owned) do
			table.insert(keys, key)
		end
	end
	for _, key in ipairs(keys) do
		local list = {}
		for h in pairs(owned[key] or {}) do
			table.insert(list, h)
		end
		for _, h in ipairs(list) do
			killHandle(h)
		end
	end
	for track, entry in pairs(holds) do
		if character == nil or entry.character == character then
			stopHold(track)
		end
	end
	if character then
		auras[character] = nil
		return
	end
	for k in pairs(auras) do
		auras[k] = nil
	end
	stopShake()
	for inst in pairs(screenItems) do
		inst:Destroy()
	end
	screenItems = {}
end

return PowerVFX
