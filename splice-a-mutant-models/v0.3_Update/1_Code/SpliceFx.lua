--[[
	Grow a Mutant v0.3 - SpliceFx (client)

	Location: StarterPlayer/StarterPlayerScripts/MutantClient/SpliceFx  (ModuleScript, next to UI)
	Needs:    ReplicatedStorage/SpliceToss and ReplicatedStorage/GlitchName  (1_Code/SpliceToss.lua, GlitchName.lua)

	The glue between the existing client and the v0.3 visuals:
	  * the splice animation (design/specs/Splice_Animation.md): toss in on START, brew while the
	    timer runs, charge-up and reveal on OPEN, one splice after another, tap to skip
	  * tier names: the Glitched tier never shows its name, it scrambles (GlitchName)
	  * the Glitch screen every player on the server sees when a Glitch is born

	API
	  SpliceFx.init(App)                    once, from MutantClient, after App exists
	  SpliceFx.started(a, b, slot)          after StartSplice ok   (a, b = the parents' DNA, slot = r.slot)
	  SpliceFx.claimed(r, after)            after ClaimSplice ok   (r = the result; after() shows the old
	                                        banner and toasts once the animation is over)
	  SpliceFx.resume(state)                after each full Sync: keeps every running splice's Splicer brewing
	  SpliceFx.tierText(label, tierIndex)   puts a tier name on a TextLabel in its colour; returns stop()
	  SpliceFx.tierName(tierIndex)          the text to show for a tier (Glitched: "?@$73.gndkx!")
	  SpliceFx.glitchScreen(seconds)        the Glitch screen (Effect "GlitchScreen")

	Plain Lua 5.1 + compound operators, like the rest of the codebase.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Lighting = game:GetService("Lighting")
local RunService = game:GetService("RunService")
local GuiService = game:GetService("GuiService")
local ContextActionService = game:GetService("ContextActionService")

local SpliceToss = require(ReplicatedStorage:WaitForChild("SpliceToss"))
local GlitchName = require(ReplicatedStorage:WaitForChild("GlitchName"))

local SpliceFx = {}
SpliceFx.MAX_DISTANCE = 90 -- farther than this from the Splicer: no 3D part, just the old banner and toasts
SpliceFx.LINGER = 2.5 -- seconds the landed child stays before it fades (the server's own copy takes over)
SpliceFx.GLITCH_SECONDS = 1.5

local App
local brewing = {} -- [pad] = stop()
local queue, playing = {}, false

function SpliceFx.init(app)
	App = app
end

-- ---------------------------------------------------------------------------------------------
-- Tier names and colours
-- ---------------------------------------------------------------------------------------------

function SpliceFx.tierName(tierIndex)
	local r = App.Config.Rarities[tierIndex] or App.Config.Rarities[1]
	return r.shown or string.upper(r.name)
end

-- Sets a TextLabel to a tier's name and colour. The Glitched tier scrambles until stop() is called
-- or the label is destroyed. Returns stop().
function SpliceFx.tierText(label, tierIndex)
	local r = App.Config.Rarities[tierIndex] or App.Config.Rarities[1]
	label.Text = SpliceFx.tierName(tierIndex)
	label.TextColor3 = r.color
	if r.shown then
		return GlitchName.attach(label)
	end
	return function() end
end

-- ---------------------------------------------------------------------------------------------
-- Finding the player's Splicer
-- ---------------------------------------------------------------------------------------------

local function padOf(slot)
	if slot and slot >= 2 then
		return 2
	end
	return 1
end

-- The player's own Lab_Splicer for a splice slot: the plot Model whose OwnerId is the player, and
-- in it the Splicer whose SplicerPad matches (MutantServer_v03.lua, EDIT 7). Falls back to the
-- shared Lab machine named "Splicer" (the block-built v0.2 world).
function SpliceFx.splicerFor(slot)
	local me = Players.LocalPlayer.UserId
	local want = padOf(slot)
	local plot, shared
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("Model") then
			if d:GetAttribute("OwnerId") == me then
				plot = d
				break
			elseif shared == nil and d.Name == "Splicer" then
				shared = d
			end
		end
	end
	if plot then
		local first
		for _, d in ipairs(plot:GetDescendants()) do
			if d:IsA("Model") and d:GetAttribute("SplicerPad") then
				if d:GetAttribute("SplicerPad") == want then
					return d
				end
				first = first or d
			end
		end
		if first then
			return first
		end
	end
	return shared
end

local function near(model)
	local character = Players.LocalPlayer.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not (root and model) then
		return false
	end
	return (model:GetPivot().Position - root.Position).Magnitude <= SpliceFx.MAX_DISTANCE
end

local function build(dna)
	local ok, model = pcall(App.Factory.build, dna, {})
	if ok and model then
		return model
	end
	warn("SpliceFx: could not build " .. tostring(dna and dna.body) .. ": " .. tostring(model))
	return nil
end

-- ---------------------------------------------------------------------------------------------
-- Brewing (the soft glow while a splice's timer runs)
-- ---------------------------------------------------------------------------------------------

function SpliceFx.brew(slot, splicer)
	local pad = padOf(slot)
	if brewing[pad] then
		return -- pad 2 hosts slots 2 and 3: one glow is enough
	end
	splicer = splicer or SpliceFx.splicerFor(slot)
	if splicer then
		brewing[pad] = SpliceToss.brew(splicer)
	end
end

local function stopBrew(slot)
	local pad = padOf(slot)
	if brewing[pad] then
		brewing[pad]()
		brewing[pad] = nil
	end
end

-- Call after each full Sync (and on join): every running splice keeps its Splicer brewing.
function SpliceFx.resume(state)
	if playing or not (state and state.splices) then
		return
	end
	local running = {}
	for i, sp in ipairs(state.splices) do
		running[padOf(sp.index or i)] = true
	end
	for pad = 1, 2 do
		if running[pad] then
			SpliceFx.brew(pad)
		else
			stopBrew(pad)
		end
	end
end

-- ---------------------------------------------------------------------------------------------
-- START: toss the parents in
-- ---------------------------------------------------------------------------------------------

function SpliceFx.started(a, b, slot)
	local splicer = SpliceFx.splicerFor(slot)
	if not splicer then
		return
	end
	if not (a and b and near(splicer)) then
		SpliceFx.brew(slot, splicer)
		return
	end
	local parentA, parentB = build(a), build(b)
	if not (parentA and parentB) then
		if parentA then
			parentA:Destroy()
		end
		if parentB then
			parentB:Destroy()
		end
		SpliceFx.brew(slot, splicer)
		return
	end
	SpliceToss.tossIn({
		splicer = splicer,
		parentA = parentA,
		parentB = parentB,
		onDone = function()
			SpliceFx.brew(slot, splicer)
		end,
	})
end

-- ---------------------------------------------------------------------------------------------
-- OPEN: charge-up, burst, landing, reveal
-- ---------------------------------------------------------------------------------------------

-- A full-screen tap (and gamepad A) skips while a reveal plays. Returns unbind().
local function bindSkip(run)
	local gui = Instance.new("ScreenGui")
	gui.Name = "SpliceSkip"
	gui.IgnoreGuiInset = true
	gui.DisplayOrder = 50
	gui.ResetOnSpawn = false
	local button = Instance.new("TextButton")
	button.BackgroundTransparency = 1
	button.Text = ""
	button.Size = UDim2.fromScale(1, 1)
	button.Parent = gui
	button.Activated:Connect(function()
		run.skip()
	end)
	gui.Parent = Players.LocalPlayer:WaitForChild("PlayerGui")
	ContextActionService:BindAction("SpliceSkip", function(_, inputState)
		if inputState == Enum.UserInputState.Begin then
			run.skip()
		end
		return Enum.ContextActionResult.Sink
	end, false, Enum.KeyCode.ButtonA)
	return function()
		ContextActionService:UnbindAction("SpliceSkip")
		gui:Destroy()
	end
end

local function fadeAway(model)
	task.delay(SpliceFx.LINGER, function()
		if model and model.Parent then
			model:Destroy()
		end
	end)
end

local function playOne(r, after)
	local slot = r.slot or 1
	stopBrew(slot)
	local splicer = SpliceFx.splicerFor(slot)
	local child = nil
	if r.child and splicer and near(splicer) then
		child = build(r.child)
	end
	if not child then
		if after then
			after()
		end
		return
	end
	local done = false
	local run = SpliceToss.open({
		splicer = splicer,
		child = child,
		tier = r.tierIndex or App.DNA.rarityIndex(r.child),
		bodyName = r.child.body,
		power = r.power or App.DNA.power(r.child),
		bodyMutated = (r.info and r.info.bodyMutated) == true,
		sounds = SpliceToss.DefaultSounds,
		onDone = function(model)
			done = true
			if model then
				model.Parent = workspace
				fadeAway(model)
			end
		end,
	})
	local unbind = bindSkip(run)
	local waited = 0
	while not done and waited < 30 do
		waited += task.wait(0.1)
	end
	unbind()
	if after then
		after()
	end
end

-- Queues the reveal: several splices opened at once play one after another.
function SpliceFx.claimed(r, after)
	table.insert(queue, { r = r, after = after })
	if playing then
		return
	end
	playing = true
	task.spawn(function()
		while #queue > 0 do
			local item = table.remove(queue, 1)
			local ok, err = pcall(playOne, item.r, item.after)
			if not ok then
				warn("SpliceFx: " .. tostring(err))
				if item.after then
					item.after()
				end
			end
		end
		playing = false
		if App.state then
			SpliceFx.resume(App.state)
		end
	end)
end

-- ---------------------------------------------------------------------------------------------
-- The Glitch screen (every player on the server, when a Glitch is born)
-- ---------------------------------------------------------------------------------------------

local function reducedMotion()
	local ok, value = pcall(function()
		return GuiService.ReducedMotionEnabled
	end)
	return ok and value == true
end

function SpliceFx.glitchScreen(seconds, who)
	seconds = seconds or SpliceFx.GLITCH_SECONDS
	local gui = Instance.new("ScreenGui")
	gui.Name = "GlitchScreen"
	gui.IgnoreGuiInset = true
	gui.DisplayOrder = 60
	gui.ResetOnSpawn = false

	local cyan = Instance.new("Frame")
	cyan.BackgroundColor3 = Color3.fromHex("00F0FF")
	cyan.BackgroundTransparency = 0.88
	cyan.BorderSizePixel = 0
	cyan.Size = UDim2.fromScale(1, 1)
	cyan.Parent = gui
	local magenta = cyan:Clone()
	magenta.BackgroundColor3 = Color3.fromHex("FF00D4")
	magenta.Parent = gui

	local lines = {}
	for i = 1, 14 do
		local line = Instance.new("Frame")
		line.BackgroundColor3 = Color3.new(0, 0, 0)
		line.BackgroundTransparency = 0.7
		line.BorderSizePixel = 0
		line.Size = UDim2.new(1, 0, 0, 3)
		line.Position = UDim2.fromScale(0, i / 15)
		line.Parent = gui
		lines[i] = line
	end

	local name = Instance.new("TextLabel")
	name.BackgroundTransparency = 1
	name.AnchorPoint = Vector2.new(0.5, 0.5)
	name.Position = UDim2.fromScale(0.5, 0.42)
	name.Size = UDim2.fromScale(0.8, 0.14)
	name.Font = Enum.Font.GothamBlack
	name.TextScaled = true
	name.TextColor3 = Color3.fromHex("00F0FF")
	name.TextStrokeColor3 = Color3.fromHex("FF00D4")
	name.TextStrokeTransparency = 0
	name.Text = GlitchName.REST
	name.Parent = gui
	local stopName = GlitchName.attach(name)

	local sub
	if who then
		sub = name:Clone()
		sub.Position = UDim2.fromScale(0.5, 0.53)
		sub.Size = UDim2.fromScale(0.6, 0.05)
		sub.TextColor3 = Color3.new(1, 1, 1)
		sub.Text = who .. " found it"
		sub.Parent = gui
	end

	local tint = Instance.new("ColorCorrectionEffect")
	tint.Name = "GlitchTint"
	tint.Parent = Lighting

	gui.Parent = Players.LocalPlayer:WaitForChild("PlayerGui")
	local calm = reducedMotion()
	local t = 0
	local conn = RunService.RenderStepped:Connect(function(dt)
		t += dt
		if calm then
			return
		end
		local jitter = (math.floor(t * 30) % 3) - 1
		cyan.Position = UDim2.fromOffset(6 * jitter, 0)
		magenta.Position = UDim2.fromOffset(-6 * jitter, 0)
		for i, line in ipairs(lines) do
			line.Position = UDim2.new(0, math.random(-20, 20), (i + (t * 2) % 1) / 15, 0)
		end
		tint.Saturation = -0.4 + 0.4 * math.sin(t * 40)
		tint.TintColor = (math.floor(t * 12) % 2 == 0) and Color3.fromHex("CFFFFF") or Color3.fromHex("FFD6F6")
	end)
	task.delay(seconds, function()
		conn:Disconnect()
		stopName()
		tint:Destroy()
		gui:Destroy()
	end)
end

return SpliceFx
