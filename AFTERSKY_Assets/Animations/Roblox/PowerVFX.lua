--[[
	AFTERSKY v3 PowerVFX (ModuleScript, ReplicatedStorage.AFTERSKY_Animations.PowerVFX)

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

	Settings: Quality (0..1, part and particle counts), Scale (size multiplier for radius / size / width /
	height; reach such as dist, range and length is kept so effects line up with hitboxes), MaxDistance (skip
	effects farther from the camera), Textures (motif -> texture), ElementTextures (element -> texture),
	MaxPartsPerLayer, ScreenEffects (flash / darken / shake on this screen), Highlights (aura outlines), Enabled.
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
PowerVFX.ScreenEffects = true
PowerVFX.Highlights = true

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

local function quality()
	return clamp(tonumber(PowerVFX.Quality) or 1, 0, 1)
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
	local h = { Character = character, Folder = folder, Dead = false, Releasing = false, OnRelease = {}, Threads = {} }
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
			local ok, res = pcall(job.fn, job.t, dt)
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
			fn()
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

-- A crescent arc round the body: `radius`, `arc` degrees, `tilt` (0 flat, 90 vertical), `spin` direction.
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
	local light = ctx:light(ctx:host(base), st.light, R * 1.5, 3)
	ctx:tween(light, dur * 1.3, { Brightness = 0 })
	local sweep, fadeT = dur * 0.45, dur * 0.8
	local thick = 0.12 + W * 0.06
	local segLen = R * (arc / n) * 1.18
	local bodyT = st.inverted and 0 or 0.12
	ctx:job(function(t)
		local grow = 1 + 0.14 * easeOut(t / (sweep + fadeT))
		local r = R * grow
		local alive = false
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
	local i = clamp((tonumber(layer.intensity) or 0.5) * f, 0, 1)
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
	local ok, life = pcall(builder, ctx)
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
		local recipe, kit, key, phase = Map_ForClip(name)
		info = false
		if recipe then
			info = { recipe = recipe, kit = kit, key = key, phase = phase }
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
	if markerName == "VFX_ChargeLoop" and info.phase == "Charge" then
		startHold(character, track, info.recipe, opts, markerName)
		return
	end
	for i, layer in ipairs(info.recipe.Layers or {}) do
		if layer.at == markerName then
			spawnLayer(character, layer, info.recipe, opts, i)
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
	key "Z" "X" "C" "V" "F" "Awaken" or "M1" (opts.Hit = hit index). opts: Target (Vector3), Phase ("Tap" default,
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
	for i, layer in ipairs(recipe.Layers or {}) do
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
