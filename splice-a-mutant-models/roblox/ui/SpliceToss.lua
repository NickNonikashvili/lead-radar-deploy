--[[
	Grow a Mutant - SpliceToss

	The splice animation (design/specs/Splice_Animation.md): the two parents are tossed into the
	Splicer, it gulps them, shakes and charges up while its core light climbs through the tier colours,
	then the child bursts out, lands in front of the player and gets its rarity reveal.

	Client only. Put it in ReplicatedStorage next to UIAnim. A splice runs on a timer, and the client
	only learns the child when it is claimed, so the animation comes in two halves:

		local SpliceToss = require(ReplicatedStorage.SpliceToss)
		-- StartSplice ok: throw the parents in, then keep the Splicer brewing while the timer runs
		SpliceToss.tossIn({
			splicer = plot.Lab_Splicer,          -- the player's Splicer model
			parentA = MutantFactory.build(a),    -- throw-away display models (this module destroys them)
			parentB = MutantFactory.build(b),
			onDone = function() stopBrew = SpliceToss.brew(plot.Lab_Splicer) end,
		})
		-- ClaimSplice ok (OPEN): charge-up, burst, landing and the rarity reveal
		if stopBrew then stopBrew() end
		local run = SpliceToss.open({
			splicer = plot.Lab_Splicer,
			child = MutantFactory.build(child),  -- the model that lands; it is kept, set its Parent in onDone
			tier = DNA.rarityIndex(child),       -- 1..12
			bodyName = child.body, power = DNA.power(child),
			bodyMutated = info.bodyMutated,
			sounds = SpliceToss.DefaultSounds,   -- or your own ids
			onDone = function(childModel) ... end,
		})
		run.skip()   -- e.g. on a tap: plays the rest 4x faster (the reveal still shows)

	SpliceToss.play(opts) runs both halves back to back (previews and tests).

	The Splicer needs four Attachments (made once in Studio, see the spec):
		SAM_PodL, SAM_PodR   just above the two pod nozzles
		SAM_Core             in the middle of the centre chamber
		SAM_Top              on top of the centre chamber, under the helix
	Without them the module works them out from the model's bounding box.
	Lab_Splicer_Helix (a part of the Splicer) spins while it charges.

	Everything made here is parented to one Folder in workspace and destroyed at the end.
]]

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local Lighting = game:GetService("Lighting")
local Debris = game:GetService("Debris")
local GuiService = game:GetService("GuiService")
local UserGameSettings = UserSettings():GetService("UserGameSettings")

local SpliceToss = {}

-- ---------------------------------------------------------------------------------------------
-- Tiers (design/specs/Rarity_Tiers_and_Bodies.md, section 2)
-- ---------------------------------------------------------------------------------------------
SpliceToss.Tiers = {
	{ name = "Common", color = Color3.fromHex("9EA3B8"), edge = Color3.fromHex("6E7488") },
	{ name = "Uncommon", color = Color3.fromHex("5CC23A"), edge = Color3.fromHex("3A8F22") },
	{ name = "Rare", color = Color3.fromHex("4FA8FF"), edge = Color3.fromHex("2C74D6") },
	{ name = "Epic", color = Color3.fromHex("A27BFF"), edge = Color3.fromHex("6F45E0") },
	{ name = "Legendary", color = Color3.fromHex("FFB020"), edge = Color3.fromHex("E07A00") },
	{ name = "Mythic", color = Color3.fromHex("FF4F7B"), edge = Color3.fromHex("C21F4E") },
	{ name = "Secret", color = Color3.fromHex("3DFFB5"), edge = Color3.fromHex("0E0E14"), dark = true },
	{ name = "Divine", color = Color3.fromHex("FFE17A"), edge = Color3.fromHex("FFF6D6") },
	{ name = "Celestial", color = Color3.fromHex("8FE3FF"), edge = Color3.fromHex("B9A2FF") },
	{ name = "Cosmic", color = Color3.fromHex("FF4FD8"), edge = Color3.fromHex("1B1446"), dark = true },
	{ name = "Eternal", color = Color3.fromHex("FF2E4D"), edge = Color3.fromHex("FFB020") },
	{ name = "Glitched", color = Color3.fromHex("00F0FF"), edge = Color3.fromHex("FF00D4"), dark = true, glitch = true },
}

-- Seconds. The charge gets longer for rarer results (section 3 of the spec).
SpliceToss.Timing = {
	windup = 0.25, -- parents crouch before the throw
	toss = 0.85, -- flight into a pod
	tossGap = 0.3, -- parent B leaves this long after A
	suck = 0.22, -- squeezed into the nozzle
	pipe = 0.45, -- DNA pulse from a pod to the core
	chargeBase = 1.7, -- charge time for a Common
	chargePerTier = 0.22, -- + this per tier above Common
	chargeMax = 4.2,
	overload = 1.2, -- extra time when the body mutates
	flight = 0.8, -- child flight from the top to the floor
	reveal = 2.6, -- beam + card
}

-- Same switch as MutantFactory's Kits.FRONT_IS_PLUS_Z: the imported kits face +Z (their front is
-- -LookVector). Set false if your mutants come in facing -Z.
SpliceToss.FRONT_IS_PLUS_Z = true

SpliceToss.DefaultSounds = { -- replace with your uploaded ids; an empty string skips the sound
	whoosh = "", gulp = "", tick = "", charge = "", burst = "", land = "", reveal = "", overload = "", glitch = "",
}

local PARTICLE = {
	spark = "rbxasset://textures/particles/sparkles_main.dds",
	smoke = "rbxasset://textures/particles/smoke_main.dds",
	fire = "rbxasset://textures/particles/fire_main.dds",
}

-- ---------------------------------------------------------------------------------------------
-- helpers
-- ---------------------------------------------------------------------------------------------
-- the player's Reduced Motion setting: GuiService (as UIAnim reads it), with UserGameSettings as a fallback
local function reducedMotion(): boolean
	local ok, v = pcall(function()
		return (GuiService :: any).ReducedMotionEnabled
	end)
	if ok and v ~= nil then
		return v == true
	end
	ok, v = pcall(function()
		return (UserGameSettings :: any).ReducedMotion
	end)
	return ok and v == true
end

local function lerp(a, b, t)
	return a + (b - a) * t
end

local function clamp01(t)
	return math.clamp(t, 0, 1)
end

local function easeInQuad(t)
	return t * t
end

local function easeOutQuad(t)
	return 1 - (1 - t) * (1 - t)
end

-- 550000 -> "550,000"
local function commas(n: number): string
	local digits = tostring(math.floor(n + 0.5)):reverse():gsub("(%d%d%d)", "%1,"):reverse()
	return (digits:gsub("^,", ""))
end

-- a CFrame at p whose model front points along dir (see FRONT_IS_PLUS_Z)
local function facing(p: Vector3, dir: Vector3): CFrame
	return CFrame.lookAt(p, p + (SpliceToss.FRONT_IS_PLUS_Z and -dir or dir))
end

-- how far a model's pivot sits above its lowest point. MutantFactory pivots on the Core's centre, not
-- the feet (MutantWander lifts by the same amount), so a model put at floor height would sink into it.
local function liftOf(model: Model): number
	local cf, size = model:GetBoundingBox()
	local h = size / 2
	local lowest = math.huge
	for _, sx in { -1, 1 } do
		for _, sy in { -1, 1 } do
			for _, sz in { -1, 1 } do
				lowest = math.min(lowest, cf:PointToWorldSpace(Vector3.new(h.X * sx, h.Y * sy, h.Z * sz)).Y)
			end
		end
	end
	return math.max(model:GetPivot().Position.Y - lowest, 0)
end

local function bezier(p0: Vector3, p1: Vector3, p2: Vector3, t: number): Vector3
	local u = 1 - t
	return p0 * (u * u) + p1 * (2 * u * t) + p2 * (t * t)
end

-- runs fn(alpha) every frame for `dur` seconds (scaled by the run's speed), then fn(1)
local function over(run, dur: number, fn: (number) -> ())
	local t = 0
	while t < dur do
		if run.cancelled then
			return
		end
		fn(clamp01(t / dur))
		t += RunService.RenderStepped:Wait() * run.speed
	end
	fn(1)
end

local function wait(run, dur: number)
	over(run, dur, function() end)
end

local function playSound(run, key: string, parent: Instance?, pitch: number?)
	local id = run.sounds and run.sounds[key]
	if not id or id == "" then
		return
	end
	local s = Instance.new("Sound")
	s.SoundId = id
	s.PlaybackSpeed = pitch or 1
	s.Volume = 0.8
	s.Parent = parent or run.folder
	s:Play()
	Debris:AddItem(s, 6)
end

local function fxPart(run, props): BasePart
	local p = Instance.new("Part")
	p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = true, false, false, false, false
	p.Material = Enum.Material.Neon
	p.TopSurface, p.BottomSurface = Enum.SurfaceType.Smooth, Enum.SurfaceType.Smooth
	for k, v in props do
		(p :: any)[k] = v
	end
	p.Parent = run.folder
	return p
end

local function burstParticles(run, at: Vector3, color: Color3, count: number, opts)
	if run.lowEffects then
		return
	end
	opts = opts or {}
	local a = Instance.new("Part")
	a.Anchored, a.CanCollide, a.CanQuery, a.Transparency = true, false, false, 1
	a.Size = Vector3.new(0.2, 0.2, 0.2)
	a.CFrame = CFrame.new(at)
	a.Parent = run.folder
	local e = Instance.new("ParticleEmitter")
	e.Texture = opts.texture or PARTICLE.spark
	e.Color = ColorSequence.new(color)
	e.LightEmission = 1
	e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, opts.size or 0.6), NumberSequenceKeypoint.new(1, 0) })
	e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.05), NumberSequenceKeypoint.new(1, 1) })
	e.Lifetime = NumberRange.new(opts.life or 0.6, (opts.life or 0.6) * 1.6)
	e.Speed = NumberRange.new(opts.speed or 12, (opts.speed or 12) * 1.8)
	e.SpreadAngle = Vector2.new(180, 180)
	e.Acceleration = opts.accel or Vector3.new(0, -8, 0)
	e.Drag = opts.drag or 2
	e.Rate = 0
	e.Parent = a
	e:Emit(count)
	Debris:AddItem(a, 4)
end

-- a flat disc on the floor that grows and fades (shockwave / dust ring / portal)
local function ring(run, at: CFrame, color: Color3, from: number, to: number, dur: number, startT: number?)
	local p = fxPart(run, {
		Shape = Enum.PartType.Cylinder,
		Color = color,
		Transparency = startT or 0.15,
		Size = Vector3.new(0.12, from, from),
		CFrame = at * CFrame.Angles(0, 0, math.rad(90)),
	})
	task.spawn(function()
		over(run, dur, function(a)
			local d = lerp(from, to, easeOutQuad(a))
			p.Size = Vector3.new(0.12, d, d)
			p.Transparency = lerp(startT or 0.15, 1, a)
		end)
		p:Destroy()
	end)
	return p
end

local function flash(run, at: Vector3, color: Color3, size: number, dur: number)
	local p = fxPart(run, { Shape = Enum.PartType.Ball, Color = color, Transparency = 0, Size = Vector3.one * 0.5 })
	p.CFrame = CFrame.new(at)
	task.spawn(function()
		over(run, dur, function(a)
			p.Size = Vector3.one * lerp(0.5, size, easeOutQuad(a))
			p.Transparency = a
		end)
		p:Destroy()
	end)
end

-- camera shake: add(amount, seconds); decays by itself
local function newShaker(run)
	local cam = workspace.CurrentCamera
	local amp, left, total = 0, 0, 1
	local name = "SpliceTossShake" .. tostring(math.random(1, 1e9))
	RunService:BindToRenderStep(name, Enum.RenderPriority.Camera.Value + 1, function(dt)
		if left <= 0 or reducedMotion() then
			return
		end
		left -= dt
		local k = amp * math.max(left, 0) / total
		cam.CFrame = cam.CFrame * CFrame.new((math.random() - 0.5) * k, (math.random() - 0.5) * k, 0)
	end)
	run.cleanup[#run.cleanup + 1] = function()
		RunService:UnbindFromRenderStep(name)
	end
	return function(amount: number, seconds: number)
		amp, left, total = math.max(amp * (left > 0 and 1 or 0), amount), seconds, seconds
	end
end

local function scaleModel(model: Model, s: number)
	if model and model.Parent then
		model:ScaleTo(math.max(s, 0.01))
	end
end

-- where things are on the Splicer: Attachments first, else the bounding box
local function splicerPoints(splicer: Model, towardPlayer: Vector3)
	local function att(name)
		local a = splicer:FindFirstChild(name, true)
		return a and a:IsA("Attachment") and a.WorldPosition or nil
	end
	local cf, size = splicer:GetBoundingBox()
	local up = Vector3.yAxis
	local fwd = Vector3.new(towardPlayer.X, 0, towardPlayer.Z).Unit
	local right = up:Cross(fwd).Unit -- the player's right as they face the Splicer (PodL, the pink pod, is on their left)
	local base = cf.Position - up * (size.Y / 2)
	local wide = math.max(size.X, size.Z)
	return {
		podL = att("SAM_PodL") or (base - right * wide * 0.32 + up * size.Y * 0.58),
		podR = att("SAM_PodR") or (base + right * wide * 0.32 + up * size.Y * 0.58),
		core = att("SAM_Core") or (base + up * size.Y * 0.42),
		top = att("SAM_Top") or (base + up * size.Y * 0.86),
		base = base,
		fwd = fwd,
		right = right,
	}
end

-- ---------------------------------------------------------------------------------------------
-- the stages
-- ---------------------------------------------------------------------------------------------
local function toss(run, model: Model, from: Vector3, mouth: Vector3, podColor: Color3)
	local s0 = model:GetScale()
	model.Parent = run.folder
	local face0 = facing(Vector3.zero, -run.pts.fwd) -- the parent faces the Splicer
	model:PivotTo(CFrame.new(from) * face0)
	from += Vector3.yAxis * liftOf(model) -- stand on the floor, not in it
	model:PivotTo(CFrame.new(from) * face0)
	-- wind-up: crouch and spring
	over(run, SpliceToss.Timing.windup, function(a)
		scaleModel(model, s0 * (1 - 0.12 * math.sin(a * math.pi)))
	end)
	if run.cancelled then
		model:Destroy()
		return
	end
	playSound(run, "whoosh", nil, 0.9 + math.random() * 0.2)
	local apex = (from + mouth) / 2 + Vector3.yAxis * (math.abs(mouth.Y - from.Y) + 7)
	local spinAxis = (mouth - from):Cross(Vector3.yAxis).Unit
	-- the portal disc opens above the nozzle while the parent is in the air
	task.delay(SpliceToss.Timing.toss * 0.55 / run.speed, function()
		if run.cancelled or not run.folder.Parent then -- skipped or cancelled past it
			return
		end
		ring(run, CFrame.new(mouth), podColor, 0.2, 3.2, 0.45, 0.25) -- ring's over() applies run.speed itself
	end)
	over(run, SpliceToss.Timing.toss, function(a)
		local p = bezier(from, apex, mouth + Vector3.yAxis * 1.2, a)
		local spin = CFrame.fromAxisAngle(spinAxis, -a * math.pi * 2)
		model:PivotTo(CFrame.new(p) * spin * face0)
		scaleModel(model, s0 * lerp(1, 0.7, a))
	end)
	if run.cancelled then
		model:Destroy()
		return
	end
	-- sucked into the nozzle: shrink to nothing while dropping into it
	playSound(run, "gulp", nil, 1 + (math.random() - 0.5) * 0.15)
	over(run, SpliceToss.Timing.suck, function(a)
		model:PivotTo(CFrame.new(mouth + Vector3.yAxis * lerp(1.2, -0.8, easeInQuad(a))) * face0)
		scaleModel(model, s0 * 0.7 * (1 - a * 0.97))
	end)
	burstParticles(run, mouth, podColor, 18, { speed = 9, size = 0.45 })
	model:Destroy()
end

local function gulp(run, at: Vector3, color: Color3)
	local light = Instance.new("PointLight")
	light.Color, light.Range, light.Brightness = color, 14, 0
	local holder = fxPart(run, { Transparency = 1, Size = Vector3.one * 0.2, CFrame = CFrame.new(at) })
	light.Parent = holder
	local s0 = run.splicerScale -- not GetScale(): B's gulp starts while A's is still bumped
	over(run, 0.32, function(a)
		local bump = math.sin(a * math.pi)
		scaleModel(run.splicer, s0 * (1 + 0.035 * bump))
		light.Brightness = 6 * bump
	end)
	scaleModel(run.splicer, s0)
	holder:Destroy()
end

local function pipePulse(run, from: Vector3, to: Vector3, color: Color3)
	local ball = fxPart(run, { Shape = Enum.PartType.Ball, Color = color, Size = Vector3.one * 0.9 })
	local mid = (from + to) / 2 + Vector3.yAxis * 2.2
	over(run, SpliceToss.Timing.pipe, function(a)
		ball.CFrame = CFrame.new(bezier(from, mid, to, easeInQuad(a)))
	end)
	ball:Destroy()
end

local function charge(run, tier: number, bodyMutated: boolean)
	local T = SpliceToss.Timing
	local helix = run.splicer:FindFirstChild("Lab_Splicer_Helix", true)
	local helixPivot = helix and (helix:IsA("Model") and helix:GetPivot() or helix.CFrame)
	local corePart = fxPart(run, { Shape = Enum.PartType.Ball, Size = Vector3.one * 1.6, Transparency = 0.15 })
	corePart.CFrame = CFrame.new(run.pts.core)
	local light = Instance.new("PointLight")
	light.Range, light.Brightness = 18, 4
	light.Parent = corePart
	local hl = Instance.new("Highlight")
	hl.FillTransparency, hl.OutlineTransparency = 0.85, 0.2
	hl.DepthMode = Enum.HighlightDepthMode.Occluded
	hl.Adornee = run.splicer
	hl.Parent = run.folder
	local pivot0 = run.splicer:GetPivot()
	local Tiers = SpliceToss.Tiers
	-- the climb stops one tier early on a body mutation; the overload pushes it up the last step
	local stopAt = bodyMutated and math.max(1, tier - 1) or tier
	local dur = math.min(T.chargeBase + T.chargePerTier * (stopAt - 1), T.chargeMax)
	-- tick times: each step comes sooner than the last (accelerating ticks); the result shows at 85 % of the charge
	local tickAt, acc = {}, 0
	for i = 1, stopAt do
		acc += 1 / (1 + (i - 1) * 0.35)
		tickAt[i] = acc
	end
	for i = 1, stopAt do
		tickAt[i] = (tickAt[i] - tickAt[1]) / math.max(tickAt[stopAt] - tickAt[1], 1e-6) * dur * 0.85
	end
	local nextStep, shown, angle, lastAt = 1, 0, 0, 0
	playSound(run, "charge")
	over(run, dur, function(a)
		local at = a * dur
		-- climb: light the next tier colour when its tick time comes
		while nextStep <= stopAt and at >= tickAt[nextStep] do
			shown = nextStep
			local c = Tiers[shown].color
			corePart.Color, light.Color, hl.FillColor, hl.OutlineColor = c, c, c, c
			corePart.Size = Vector3.one * (1.6 + 0.12 * shown)
			playSound(run, "tick", nil, 0.8 + shown * 0.07)
			nextStep += 1
		end
		-- shake and spin grow with the charge
		local k = a * a
		if not reducedMotion() then
			local j = (0.05 + 0.02 * shown) * k
			run.splicer:PivotTo(pivot0 * CFrame.new((math.random() - 0.5) * j, 0, (math.random() - 0.5) * j))
		end
		angle += (2 + 22 * k) * (at - lastAt) -- rad/s times this frame's (speed-scaled) time, at any frame rate
		lastAt = at
		if helix and not reducedMotion() then
			local cf = helixPivot * CFrame.Angles(0, angle, 0)
			if helix:IsA("Model") then
				helix:PivotTo(cf)
			else
				helix.CFrame = cf
			end
		end
	end)
	if bodyMutated and tier > stopAt and not run.cancelled then
		-- OVERLOAD: red warning blinks, steam at the pods, then the climb jumps one more tier
		playSound(run, "overload")
		run.banner("BODY MUTATION!", Color3.fromHex("FF2846"))
		local nextPuff = 0
		over(run, T.overload, function(a)
			local at = a * T.overload
			local blink = (math.floor(at * 18) % 2 == 0) -- 9 blinks a second, at any frame rate
			local red = Color3.fromHex("FF2846")
			hl.FillColor = blink and red or Tiers[shown].color
			hl.OutlineColor = hl.FillColor
			if not reducedMotion() then
				local j = 0.25 * (0.5 + a)
				run.splicer:PivotTo(pivot0 * CFrame.new((math.random() - 0.5) * j, (math.random() - 0.5) * j * 0.4,
					(math.random() - 0.5) * j))
			end
			if at >= nextPuff then -- a steam puff every 0.11 s, at any frame rate
				nextPuff += 0.11
				burstParticles(run, (math.random() < 0.5) and run.pts.podL or run.pts.podR, Color3.new(0.85, 0.9, 1), 4,
					{ texture = PARTICLE.smoke, speed = 4, size = 1.4, accel = Vector3.new(0, 6, 0), life = 0.9 })
			end
		end)
		shown = tier
		local c = Tiers[tier].color
		corePart.Color, light.Color, hl.FillColor, hl.OutlineColor = c, c, c, c
		playSound(run, "tick", nil, 0.8 + tier * 0.07)
		run.shake(0.6, 0.35)
	end
	run.splicer:PivotTo(pivot0)
	if helix then
		if helix:IsA("Model") then
			helix:PivotTo(helixPivot)
		else
			helix.CFrame = helixPivot
		end
	end
	return corePart, hl
end

local function burstAndLand(run, child: Model, tier: number)
	local T, pts = SpliceToss.Timing, run.pts
	local tc = SpliceToss.Tiers[tier].color
	playSound(run, "burst")
	flash(run, pts.top, Color3.new(1, 1, 1), 14, 0.35)
	ring(run, CFrame.new(pts.base + Vector3.yAxis * 0.15), tc, 2, 34, 0.7, 0.1)
	burstParticles(run, pts.top, tc, 40, { speed = 22, size = 0.8 })
	run.shake(tier >= 9 and 1.4 or 0.8, 0.45)
	-- the child shoots out of the top and lands between the Splicer and the player
	local s1 = child:GetScale()
	child.Parent = run.folder
	child:PivotTo(facing(run.landAt, pts.fwd))
	local land = run.landAt -- the floor under the child
	local stand = land + Vector3.yAxis * liftOf(child) -- where its pivot goes so its feet touch the floor
	local apex = (pts.top + stand) / 2 + Vector3.yAxis * 9
	over(run, T.flight, function(a)
		local p = bezier(pts.top, apex, stand, a)
		local yaw = (1 - a) * math.pi * 2
		child:PivotTo(facing(p, pts.fwd) * CFrame.Angles(0, yaw, 0)) -- one spin, ending face to the player
		scaleModel(child, s1 * lerp(0.45, 1, easeOutQuad(a)))
	end)
	child:PivotTo(facing(stand, pts.fwd))
	scaleModel(child, s1)
	if run.cancelled then
		return
	end
	playSound(run, "land")
	ring(run, CFrame.new(land + Vector3.yAxis * 0.1), Color3.fromHex("D8DEE6"), 1, 12, 0.5, 0.35)
	burstParticles(run, land, Color3.fromHex("C9C2B0"), 16,
		{ texture = PARTICLE.smoke, speed = 7, size = 1.6, accel = Vector3.new(0, 2, 0), life = 0.7 })
	run.shake(0.5, 0.25)
	over(run, 0.36, function(a) -- squash and settle
		scaleModel(child, s1 * (1 + 0.14 * math.sin(a * math.pi * 2) * (1 - a)))
	end)
	scaleModel(child, s1)
end

-- the tier card above the child (BillboardGui) + the beam + the tier's own effect
local function reveal(run, child: Model, tier: number, bodyName: string, power: number)
	local T = SpliceToss.Timing
	local info = SpliceToss.Tiers[tier]
	local land = run.landAt
	local _, size = child:GetBoundingBox()
	local headroom = size.Y - liftOf(child) -- from the pivot (Core centre) to the top of the model
	playSound(run, "reveal", nil, 0.9 + tier * 0.03)

	-- beam of light in the tier colour
	local beam = fxPart(run, {
		Shape = Enum.PartType.Cylinder,
		Color = info.color,
		Transparency = 0.3,
		Size = Vector3.new(60, 0.2, 0.2),
		CFrame = CFrame.new(land + Vector3.yAxis * 30) * CFrame.Angles(0, 0, math.rad(90)),
	})
	task.spawn(function()
		local w = 2.4 + math.min(tier, 12) * 0.18
		over(run, 1.6, function(a)
			local width = w * math.sin(math.min(a * 1.6, 1) * math.pi * 0.5) * (1 - a * 0.65)
			beam.Size = Vector3.new(60, width, width)
			beam.Transparency = lerp(0.25, 1, a ^ 1.6)
		end)
		beam:Destroy()
	end)
	ring(run, CFrame.new(land + Vector3.yAxis * 0.12), info.color, 2, 14, 0.8, 0.2)

	-- card
	local bb = Instance.new("BillboardGui")
	bb.Size = UDim2.fromOffset(320, 120)
	local anchor = child.PrimaryPart or child:FindFirstChildWhichIsA("BasePart", true)
	local anchorY = anchor and anchor.Position.Y or child:GetPivot().Position.Y
	-- 2.2 studs above the head, measured from the part the card hangs on
	bb.StudsOffsetWorldSpace = Vector3.new(0, child:GetPivot().Position.Y + headroom - anchorY + 2.2, 0)
	bb.AlwaysOnTop = true
	bb.LightInfluence = 0
	bb.Adornee = anchor
	bb.Parent = run.folder
	local holder = Instance.new("Frame")
	holder.BackgroundTransparency = 1
	holder.Size = UDim2.fromScale(1, 1)
	holder.Parent = bb
	local scale = Instance.new("UIScale")
	scale.Scale = 0
	scale.Parent = holder
	local function label(text, y, h, color, stroke, font)
		local l = Instance.new("TextLabel")
		l.BackgroundTransparency = 1
		l.Size = UDim2.new(1, 0, 0, h)
		l.Position = UDim2.fromOffset(0, y)
		l.Font = font or Enum.Font.FredokaOne
		l.TextScaled = true
		l.Text = text
		l.TextColor3 = color
		l.TextStrokeColor3 = stroke
		l.TextStrokeTransparency = 0
		l.Parent = holder
		return l
	end
	if info.dark then -- Secret, Cosmic, Glitched: a dark plate with a glowing edge behind the name
		local plate = Instance.new("Frame")
		plate.AnchorPoint = Vector2.new(0.5, 0)
		plate.Position = UDim2.new(0.5, 0, 0, -4)
		plate.Size = UDim2.new(0.86, 0, 0, 60)
		plate.BackgroundColor3 = info.glitch and Color3.fromHex("050507") or info.edge
		plate.Parent = holder
		local corner = Instance.new("UICorner")
		corner.CornerRadius = UDim.new(0, 16)
		corner.Parent = plate
		local stroke = Instance.new("UIStroke")
		stroke.Color, stroke.Thickness = info.color, 3
		stroke.Parent = plate
	end
	local tierLabel = label(info.name:upper(), 0, 52, info.color, info.dark and Color3.new(0, 0, 0) or info.edge)
	label(bodyName, 54, 30, Color3.new(1, 1, 1), Color3.fromHex("231A30"))
	local powerLabel = label("0", 86, 30, Color3.fromHex("FFE58A"), Color3.fromHex("231A30"))
	TweenService:Create(scale, TweenInfo.new(0.45 / run.speed, Enum.EasingStyle.Back, Enum.EasingDirection.Out),
		{ Scale = 1 }):Play()
	task.spawn(function()
		over(run, 0.9, function(a)
			powerLabel.Text = "⚡ " .. commas(power * easeOutQuad(a))
		end)
	end)

	-- the child's roar: two quick pulses
	local s1 = child:GetScale()
	task.spawn(function()
		over(run, 0.5, function(a)
			scaleModel(child, s1 * (1 + 0.08 * math.sin(a * math.pi * 2)))
		end)
		scaleModel(child, s1)
	end)

	-- tier effects (they stack upward)
	if tier >= 5 then
		burstParticles(run, land + Vector3.yAxis * 2, info.color, 30 + tier * 4, { speed = 14, accel = Vector3.new(0, -4, 0) })
	end
	local cc
	if tier == 7 or tier >= 10 then -- Secret / Cosmic and up: the world dims for a moment
		cc = Instance.new("ColorCorrectionEffect")
		cc.Parent = Lighting
		task.spawn(function()
			over(run, 1.2, function(a)
				cc.Brightness = -0.28 * math.sin(a * math.pi)
				cc.TintColor = Color3.new(1, 1, 1):Lerp(info.color, 0.25 * math.sin(a * math.pi))
			end)
			cc:Destroy()
		end)
	end
	if tier == 7 then -- Secret: mint smoke
		burstParticles(run, land, info.color, 24,
			{ texture = PARTICLE.smoke, speed = 5, size = 2.2, accel = Vector3.new(0, 1, 0), life = 1.2 })
	elseif tier == 8 then -- Divine: halo ring rising
		ring(run, CFrame.new(land + Vector3.yAxis * (size.Y + 1)), info.color, 1, 7, 1.0, 0.1)
	elseif tier == 9 then -- Celestial: star motes
		burstParticles(run, land + Vector3.yAxis * size.Y, Color3.new(1, 1, 1), 50, { speed = 6, accel = Vector3.zero, life = 1.4 })
	elseif tier == 10 then -- Cosmic: FOV punch + nebula
		local cam = workspace.CurrentCamera
		local fov0 = cam.FieldOfView
		if not reducedMotion() then
			task.spawn(function()
				over(run, 0.7, function(a)
					cam.FieldOfView = fov0 - 10 * math.sin(a * math.pi)
				end)
				cam.FieldOfView = fov0
			end)
		end
		burstParticles(run, land + Vector3.yAxis * 2, Color3.fromHex("B04DFF"), 30,
			{ texture = PARTICLE.smoke, speed = 8, size = 2.5, accel = Vector3.zero, life = 1.3 })
	elseif tier == 11 then -- Eternal: ember storm
		burstParticles(run, land, Color3.fromHex("FFB020"), 70, { texture = PARTICLE.fire, speed = 16, size = 1.2,
			accel = Vector3.new(0, 10, 0), life = 1.0 })
	end
	if info.glitch then
		run.glitch(child, tierLabel)
	end
	-- hold the card; a skip() tap after 0.8 s closes it early
	run.inReveal, run.revealAge = true, 0
	while run.revealAge < T.reveal and not run.cancelled and not run.closeReveal do
		run.revealAge += RunService.RenderStepped:Wait()
	end
	run.inReveal = false
	TweenService:Create(scale, TweenInfo.new(0.25, Enum.EasingStyle.Quad, Enum.EasingDirection.In), { Scale = 0 }):Play()
	task.wait(0.27)
	bb:Destroy()
end

-- Glitched: RGB ghost copies of the child, scrambled tier name and a screen tear (about 2 s)
local function makeGlitch(run)
	return function(child: Model, tierLabel: TextLabel)
		playSound(run, "glitch")
		local ok, GlitchName = pcall(function()
			return require(script.Parent:WaitForChild("GlitchName", 1))
		end)
		local stopName
		if ok and GlitchName then
			stopName = GlitchName.attach(tierLabel)
		else
			tierLabel.Text = "?@$73.gndkx!"
		end
		local ghosts = {}
		for i, col in { Color3.fromHex("00F0FF"), Color3.fromHex("FF00D4") } do
			local g = child:Clone()
			for _, d in g:GetDescendants() do
				if d:IsA("BasePart") then
					d.Color, d.Material, d.Transparency = col, Enum.Material.Neon, 0.55
					d.CanCollide, d.CanQuery, d.CanTouch, d.CastShadow = false, false, false, false
				elseif d:IsA("Decal") or d:IsA("Texture") or d:IsA("SurfaceAppearance") then
					d:Destroy()
				end
			end
			g.Parent = run.folder
			ghosts[i] = g
		end
		local gui = Instance.new("ScreenGui")
		gui.IgnoreGuiInset, gui.DisplayOrder, gui.ResetOnSpawn = true, 50, false
		gui.Parent = Players.LocalPlayer:WaitForChild("PlayerGui")
		local tear = Instance.new("Frame")
		tear.BorderSizePixel, tear.BackgroundColor3 = 0, Color3.fromHex("00F0FF")
		tear.Parent = gui
		local base = child:GetPivot()
		task.spawn(function()
			over(run, 2.2, function(a)
				local j = (math.random() < 0.3) and 0.35 or 0.12
				if reducedMotion() then
					j = 0.08
				end
				ghosts[1]:PivotTo(base * CFrame.new(-j, 0, 0))
				ghosts[2]:PivotTo(base * CFrame.new(j, 0, 0))
				local on = math.random() < 0.35 and a < 0.9
				tear.Visible = on and not reducedMotion() and not run.lowEffects
				tear.BackgroundColor3 = (math.random() < 0.5) and Color3.fromHex("00F0FF") or Color3.fromHex("FF00D4")
				tear.Position = UDim2.fromScale(0, math.random())
				tear.Size = UDim2.new(1, 0, 0, math.random(2, 16))
				tear.BackgroundTransparency = 0.35
			end)
			for _, g in ghosts do
				g:Destroy()
			end
			gui:Destroy()
			if stopName then
				task.delay(1.5, stopName)
			end
		end)
	end
end

local function makeBanner(run)
	return function(text: string, color: Color3)
		local gui = Instance.new("ScreenGui")
		gui.IgnoreGuiInset, gui.DisplayOrder, gui.ResetOnSpawn = true, 40, false
		gui.Parent = Players.LocalPlayer:WaitForChild("PlayerGui")
		local l = Instance.new("TextLabel")
		l.AnchorPoint = Vector2.new(0.5, 0.5)
		l.Position = UDim2.fromScale(0.5, 0.3)
		l.Size = UDim2.fromScale(0.7, 0.11)
		l.BackgroundTransparency = 1
		l.Font = Enum.Font.FredokaOne
		l.TextScaled = true
		l.Text = text
		l.TextColor3 = color
		l.TextStrokeTransparency = 0
		l.TextStrokeColor3 = Color3.fromHex("231A30")
		l.Parent = gui
		local s = Instance.new("UIScale")
		s.Scale = 2.2
		s.Parent = l
		TweenService:Create(s, TweenInfo.new(0.3, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Scale = 1 }):Play()
		task.delay(1.4, function()
			TweenService:Create(l, TweenInfo.new(0.3), { TextTransparency = 1, TextStrokeTransparency = 1 }):Play()
			task.wait(0.32)
			gui:Destroy()
		end)
	end
end

-- ---------------------------------------------------------------------------------------------
-- public API
-- ---------------------------------------------------------------------------------------------
local function newRun(opts)
	local run = {
		speed = 1,
		cancelled = false,
		cleanup = {},
		sounds = opts.sounds or SpliceToss.DefaultSounds,
		splicer = opts.splicer,
		splicerScale = opts.splicer:GetScale(), -- the gulps bump from this and put it back
		lowEffects = opts.lowEffects == true, -- your "Low effects" setting: no particles, no screen tear
		inReveal = false,
		revealAge = 0,
		closeReveal = false,
	}
	run.folder = Instance.new("Folder")
	run.folder.Name = "SpliceTossFX"
	run.folder.Parent = workspace
	run.shake = newShaker(run)
	run.banner = makeBanner(run)
	run.glitch = makeGlitch(run)

	local player = Players.LocalPlayer
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	local rootPos = root and root.Position or (opts.splicer:GetPivot().Position + Vector3.new(0, 0, 14))
	local toward = rootPos - opts.splicer:GetPivot().Position
	run.pts = splicerPoints(opts.splicer, toward)
	run.rootPos = rootPos
	run.floorY = root and (root.Position.Y - 3) or run.pts.base.Y
	-- the child lands 40 % of the way from the Splicer's front to the player
	local front = run.pts.base + run.pts.fwd * 5
	run.landAt = Vector3.new(lerp(front.X, rootPos.X, 0.4), run.floorY, lerp(front.Z, rootPos.Z, 0.4))
	run.handle = {
		-- before the reveal: play 4x faster; during the reveal (after 0.8 s): close the card
		skip = function()
			if run.inReveal then
				run.closeReveal = run.revealAge >= 0.8
			else
				run.speed = 4
			end
		end,
		cancel = function()
			run.cancelled = true
		end,
	}
	return run
end

local function finish(run)
	for _, f in run.cleanup do
		f()
	end
	run.folder:Destroy()
end

-- 1. toss both parents in (B leaves a little after A), gulp, DNA pulses to the core
local function tossStage(run, parentA: Model, parentB: Model)
	local right, fwd = run.pts.right, run.pts.fwd
	local feet = Vector3.new(run.rootPos.X, run.floorY, run.rootPos.Z)
	local startA = feet - right * 2.6 - fwd
	local startB = feet + right * 2.6 - fwd
	local pink, blue = Color3.fromHex("FF8CC6"), Color3.fromHex("5BB8FF")
	local doneA, doneB = false, false
	task.spawn(function()
		toss(run, parentA, startA, run.pts.podL, pink)
		task.spawn(gulp, run, run.pts.podL, pink)
		pipePulse(run, run.pts.podL, run.pts.core, pink)
		doneA = true
	end)
	wait(run, SpliceToss.Timing.tossGap)
	task.spawn(function()
		toss(run, parentB, startB, run.pts.podR, blue)
		task.spawn(gulp, run, run.pts.podR, blue)
		pipePulse(run, run.pts.podR, run.pts.core, blue)
		doneB = true
	end)
	while not (doneA and doneB) and not run.cancelled do
		RunService.RenderStepped:Wait()
	end
end

-- 2. charge (rarity climb), 3. burst + land, 4. reveal
local function openStage(run, opts)
	local tier = math.clamp(opts.tier or 1, 1, #SpliceToss.Tiers)
	local corePart, hl = charge(run, tier, opts.bodyMutated == true)
	corePart:Destroy()
	if not run.cancelled then -- cancel() stops here: no burst, banner, sounds or card
		burstAndLand(run, opts.child, tier)
	end
	hl:Destroy()
	run.speed = 1 -- the reveal always plays at full length
	if not run.cancelled then
		reveal(run, opts.child, tier, opts.bodyName or opts.child.Name, opts.power or 0)
	end
	opts.child.Parent = nil -- handed back to the caller in onDone
end

--[[ When StartSplice succeeds: the parents are thrown in. The child is not known yet.
	opts: splicer, parentA, parentB (display models, destroyed here), sounds?, onDone?()
	Returns { skip(), cancel() }. Start SpliceToss.brew afterwards while the timer runs. ]]
function SpliceToss.tossIn(opts)
	local run = newRun(opts)
	task.spawn(function()
		tossStage(run, opts.parentA, opts.parentB)
		finish(run)
		if opts.onDone then
			opts.onDone()
		end
	end)
	return run.handle
end

--[[ While a splice runs: the core glows softly and the helix turns slowly. Returns stop(). ]]
function SpliceToss.brew(splicer: Model)
	local pts = splicerPoints(splicer, Vector3.new(0, 0, 1))
	local glow = Instance.new("Part")
	glow.Name = "SpliceBrewGlow"
	glow.Anchored, glow.CanCollide, glow.CanQuery, glow.CanTouch, glow.CastShadow = true, false, false, false, false
	glow.Material = Enum.Material.Neon
	glow.Shape = Enum.PartType.Ball
	glow.Size = Vector3.one * 1.2
	glow.Color = Color3.fromHex("BFF7FF")
	glow.CFrame = CFrame.new(pts.core)
	glow.Parent = workspace
	local light = Instance.new("PointLight")
	light.Color, light.Range, light.Brightness = glow.Color, 10, 1.5
	light.Parent = glow
	local helix = splicer:FindFirstChild("Lab_Splicer_Helix", true)
	local helixPivot = helix and (helix:IsA("Model") and helix:GetPivot() or helix.CFrame)
	local t, alive = 0, true
	local conn = RunService.RenderStepped:Connect(function(dt)
		t += dt
		local pulse = 0.5 + 0.5 * math.sin(t * 2.4)
		glow.Transparency = 0.15 + 0.35 * pulse
		light.Brightness = 1 + 1.2 * pulse
		if helix and not reducedMotion() then
			local turn = helixPivot * CFrame.Angles(0, t * 0.8, 0)
			if helix:IsA("Model") then
				helix:PivotTo(turn)
			else
				helix.CFrame = turn
			end
		end
	end)
	return function()
		if not alive then
			return
		end
		alive = false
		conn:Disconnect()
		glow:Destroy()
		if helix then
			if helix:IsA("Model") then
				helix:PivotTo(helixPivot)
			else
				helix.CFrame = helixPivot
			end
		end
	end
end

--[[ When ClaimSplice succeeds (OPEN): charge-up, burst, landing and the rarity reveal.
	opts: splicer, child (kept: set its Parent in onDone), tier 1..12, bodyName, power, bodyMutated,
	sounds?, onDone?(childModel). Returns { skip(), cancel() }. Stop the brew glow first. ]]
function SpliceToss.open(opts)
	local run = newRun(opts)
	task.spawn(function()
		openStage(run, opts)
		finish(run)
		if opts.onDone then
			opts.onDone(opts.child)
		end
	end)
	return run.handle
end

--[[ Both halves back to back (previews, tests, or a splice that is claimed the moment it starts).
	opts: everything tossIn and open take. ]]
function SpliceToss.play(opts)
	local run = newRun(opts)
	task.spawn(function()
		tossStage(run, opts.parentA, opts.parentB)
		openStage(run, opts)
		finish(run)
		if opts.onDone then
			opts.onDone(opts.child)
		end
	end)
	return run.handle
end

return SpliceToss
