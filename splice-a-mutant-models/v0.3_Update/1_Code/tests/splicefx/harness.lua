-- SpliceFx scenarios on the mock engine, with the real SpliceToss and GlitchName
local V = Vector3.new
local pass, failn = 0, 0
local function check(cond, msg)
	if cond then pass += 1; print("ok    " .. msg) else failn += 1; print("FAIL  " .. msg) end
end

local function part(class, name, parent, size, cf, props)
	local p = Instance.new(class)
	p.Name = name
	p.Size = size
	p.CFrame = cf
	p.Anchored = true
	for k, v in props or {} do p[k] = v end
	p.Parent = parent
	return p
end

local function makeSplicer(parent, at, name)
	local m = Instance.new("Model")
	m.Name = name or "Lab_Splicer"
	local origin = CFrame.new(at)
	local base = part("Part", "Base", m, V(11, 0.6, 5), origin * CFrame.new(0, 0.3, 0))
	part("Part", "PodL", m, V(2.4, 4.4, 2.4), origin * CFrame.new(-3.9, 2.8, 0))
	part("Part", "PodR", m, V(2.4, 4.4, 2.4), origin * CFrame.new(3.9, 2.8, 0))
	part("Part", "Chamber", m, V(3, 5.4, 3), origin * CFrame.new(0, 3.3, -0.45))
	part("MeshPart", "Lab_Splicer_Helix", m, V(1.2, 2.2, 1.2), origin * CFrame.new(0, 7.3, -0.45))
	m.PrimaryPart = base
	m.Parent = parent
	return m
end

local function makeMutant(dna)
	local m = Instance.new("Model")
	m.Name = "Mutant_" .. tostring(dna.body)
	local core = part("MeshPart", "Core", m, V(2, 1.6, 2), CFrame.new(0, 0.8, 0))
	local head = part("Part", "Head", m, V(1.3, 1.3, 1.3), CFrame.new(0, 2.1, 0.3), { Anchored = false })
	local w = Instance.new("WeldConstraint")
	w.Part0, w.Part1 = core, head
	w.Parent = head
	m.PrimaryPart = core
	return m
end

local function makeCharacter(at)
	local c = Instance.new("Model")
	c.Name = "Tester"
	local hrp = part("Part", "HumanoidRootPart", c, V(2, 2, 1), CFrame.new(at), { Transparency = 1 })
	Instance.new("Humanoid").Parent = c
	c.PrimaryPart = hrp
	c.Parent = workspace
	game:GetService("Players").LocalPlayer.Character = c
	return c
end

local RARITIES = {}
for i, n in { "Common", "Uncommon", "Rare", "Epic", "Legendary", "Mythic", "Secret", "Divine", "Celestial", "Cosmic", "Eternal", "Glitched" } do
	RARITIES[i] = { name = n, color = Color3.fromRGB(10 * i, 200, 100) }
end
RARITIES[7].color = Color3.fromHex("3DFFB5")
RARITIES[12].shown = "?@$73.gndkx!"

local built = 0
local function newApp()
	return {
		Config = { Rarities = RARITIES },
		DNA = {
			rarityIndex = function(m) return m.tier or 1 end,
			power = function(m) return m.power or 1 end,
		},
		Factory = { build = function(dna, opts) built += 1; return makeMutant(dna) end },
		state = nil,
	}
end

-- world: my plot with two Splicers (pads 1 and 2), someone else's plot, the shared v0.2 Splicer
local function setup(o)
	o = o or {}
	Mock.newWorld()
	local rs = game:GetService("ReplicatedStorage")
	for _, name in { "SpliceToss", "GlitchName" } do
		local ms = Instance.new("ModuleScript")
		ms.Name = name
		ms._source = Mock.sources[name]
		ms.Parent = rs
	end
	local fxm = Instance.new("ModuleScript")
	fxm.Name = "SpliceFx"
	fxm._source = Mock.sources.SpliceFx
	fxm.Parent = rs
	local w = {}
	w.shared = makeSplicer(workspace, V(0, 0, -60), "Splicer")
	local other = Instance.new("Model")
	other.Name = "Plot2"
	other:SetAttribute("OwnerId", 999)
	other.Parent = workspace
	w.otherPad = makeSplicer(other, V(80, 0, 0))
	w.otherPad:SetAttribute("SplicerPad", 1)
	if not o.noPlot then
		local plot = Instance.new("Model")
		plot.Name = "Plot1"
		plot:SetAttribute("OwnerId", game:GetService("Players").LocalPlayer.UserId)
		plot.Parent = workspace
		w.pad1 = makeSplicer(plot, V(-10, 0, 0))
		w.pad1:SetAttribute("SplicerPad", 1)
		w.pad2 = makeSplicer(plot, V(10, 0, 0))
		w.pad2:SetAttribute("SplicerPad", 2)
	end
	w.char = makeCharacter(o.playerAt or V(-10, 3, 14))
	w.app = newApp()
	w.fx = Mock.require(fxm)
	w.fx.init(w.app)
	return w
end

local function count(name)
	local n = 0
	for _, d in workspace:GetDescendants() do if d.Name == name then n += 1 end end
	return n
end
local function guiCount(name)
	local pg = game:GetService("Players").LocalPlayer:FindFirstChild("PlayerGui")
	local n = 0
	for _, d in pg:GetChildren() do if d.Name == name then n += 1 end end
	return n
end

-- 1. finding the Splicer
do
	local w = setup()
	check(game:GetService("Players").LocalPlayer.UserId ~= 999, "mock player is not the other plot's owner")
	check(w.fx.splicerFor(1) == w.pad1, "slot 1 -> my pad 1")
	check(w.fx.splicerFor(2) == w.pad2 and w.fx.splicerFor(3) == w.pad2, "slots 2 and 3 -> my pad 2")
	local w2 = setup({ noPlot = true })
	check(w2.fx.splicerFor(1) == w2.shared, "no plot of mine -> the shared v0.2 Splicer")
end

-- 2. START: toss in, then brew
do
	local w = setup()
	w.fx.started({ body = "Blob" }, { body = "Wolf" }, 1)
	check(count("SpliceTossFX") == 1, "tossIn starts (effects folder in workspace)")
	local brewed = Mock.advanceUntil(function() return count("SpliceBrewGlow") == 1 end, 8)
	check(brewed, "the Splicer brews after the toss")
	check(count("SpliceTossFX") == 0, "the toss cleaned up after itself")
	check(#Mock.errors == 0, "no errors during the toss" .. (Mock.errors[1] and (": " .. tostring(Mock.errors[1])) or ""))

	-- 3. OPEN: brew stops, reveal plays, after() runs at the end, child lingers then goes
	local afterAt = nil
	w.fx.claimed({ slot = 1, child = { body = "Reaper", tier = 7 }, tierIndex = 7, power = 1800, info = { bodyMutated = true } },
		function() afterAt = Mock.now() end)
	Mock.advance(0.2)
	check(count("SpliceBrewGlow") == 0, "OPEN stops the brew glow")
	check(guiCount("SpliceSkip") == 1 and Mock.casBound.SpliceSkip ~= nil, "tap-to-skip is bound while it plays")
	check(afterAt == nil, "the old banner waits for the animation")
	local done = Mock.advanceUntil(function() return afterAt ~= nil end, 40)
	check(done, "after() runs when the reveal is over")
	check(guiCount("SpliceSkip") == 0 and Mock.casBound.SpliceSkip == nil, "skip is unbound afterwards")
	check(count("Mutant_Reaper") == 1, "the child stands in the world for a moment")
	Mock.advance(3)
	check(count("Mutant_Reaper") == 0, "then it goes (the server's copy takes over)")
	check(#Mock.errors == 0, "no errors during the reveal" .. (Mock.errors[1] and (": " .. tostring(Mock.errors[1])) or ""))
end

-- 4. skipping really shortens it
do
	local w = setup()
	local tFull, tSkip
	local t0 = Mock.now()
	w.fx.claimed({ slot = 1, child = { body = "Wolf", tier = 4 }, tierIndex = 4, power = 60, info = {} }, function() tFull = Mock.now() - t0 end)
	Mock.advanceUntil(function() return tFull ~= nil end, 40)
	t0 = Mock.now()
	w.fx.claimed({ slot = 1, child = { body = "Wolf", tier = 4 }, tierIndex = 4, power = 60, info = {} }, function() tSkip = Mock.now() - t0 end)
	Mock.advance(0.3)
	for _ = 1, 30 do
		local btn = game:GetService("Players").LocalPlayer.PlayerGui:FindFirstChild("SpliceSkip")
		if btn then Mock.fire(btn:FindFirstChildOfClass("TextButton").Activated) end
		Mock.advance(0.25)
		if tSkip then break end
	end
	Mock.advanceUntil(function() return tSkip ~= nil end, 40)
	print(string.format("      full %.2f s, tapping %.2f s", tFull or -1, tSkip or -1))
	check(tFull and tSkip and tSkip < tFull * 0.7, "tapping skips most of it")
end

-- 5. two OPENs in a row play one after the other, in order
do
	local w = setup()
	local order = {}
	w.fx.claimed({ slot = 1, child = { body = "Frog", tier = 3 }, tierIndex = 3, info = {} }, function() table.insert(order, "first") end)
	w.fx.claimed({ slot = 2, child = { body = "Bat", tier = 3 }, tierIndex = 3, info = {} }, function() table.insert(order, "second") end)
	Mock.advance(0.5)
	check(count("SpliceTossFX") == 1, "only one reveal at a time")
	Mock.advanceUntil(function() return #order == 2 end, 60)
	check(order[1] == "first" and order[2] == "second", "queued reveals keep their order")
end

-- 6. far from the Splicer: no 3D, the banner comes at once
do
	local w = setup({ playerAt = V(300, 3, 300) })
	local got = false
	w.fx.claimed({ slot = 1, child = { body = "Dragon", tier = 6 }, tierIndex = 6, info = {} }, function() got = true end)
	Mock.advance(0.1)
	check(got and count("SpliceTossFX") == 0 and built == built, "far away: straight to the banner, nothing built")
	w.fx.started({ body = "Blob" }, { body = "Blob" }, 1)
	Mock.advance(0.1)
	check(count("SpliceTossFX") == 0 and count("SpliceBrewGlow") == 1, "far away START: no toss, but the Splicer brews")
end

-- 7. resume keeps running splices brewing, one glow per pad
do
	local w = setup()
	w.fx.resume({ splices = { { index = 1 }, { index = 2 }, { index = 3 } } })
	check(count("SpliceBrewGlow") == 2, "three running splices -> two glowing pads")
	w.fx.resume({ splices = { { index = 1 } } })
	check(count("SpliceBrewGlow") == 1, "pad 2 stops when its splices are done")
	w.fx.resume({ splices = {} })
	check(count("SpliceBrewGlow") == 0, "no splices, no glow")
end

-- 8. tier names
do
	local w = setup()
	local gui = Instance.new("ScreenGui")
	gui.Parent = game:GetService("Players").LocalPlayer.PlayerGui
	local label = Instance.new("TextLabel")
	label.Parent = gui
	local stop = w.fx.tierText(label, 7)
	check(label.Text == "SECRET" and label.TextColor3 == Color3.fromHex("3DFFB5"), "Secret label: SECRET in mint")
	stop()
	stop = w.fx.tierText(label, 12)
	local seen, glitchWord = {}, false
	for _ = 1, 40 do
		Mock.advance(0.07)
		seen[label.Text] = true
		if string.find(string.lower(label.Text), "glitched") then glitchWord = true end
	end
	local variants = 0
	for _ in seen do variants += 1 end
	check(variants >= 5 and not glitchWord, "Glitched label scrambles (" .. variants .. " variants) and never says Glitched")
	stop()
	Mock.advance(0.3)
	local still = label.Text
	Mock.advance(0.5)
	check(label.Text == still, "stop() stops the scramble")
	check(w.fx.tierName(12) == "?@$73.gndkx!" and w.fx.tierName(5) == "LEGENDARY", "tierName")
end

-- 9. the Glitch screen
do
	local w = setup()
	w.fx.glitchScreen(1.5, "Mia")
	check(guiCount("GlitchScreen") == 1 and game:GetService("Lighting"):FindFirstChild("GlitchTint") ~= nil, "Glitch screen shows (overlay + tint)")
	Mock.advance(1.6)
	check(guiCount("GlitchScreen") == 0 and game:GetService("Lighting"):FindFirstChild("GlitchTint") == nil, "and cleans up after 1.5 s")
	check(#Mock.errors == 0, "no errors in the Glitch screen" .. (Mock.errors[1] and (": " .. tostring(Mock.errors[1])) or ""))
end

print(string.format("\n%d passed, %d failed", pass, failn))
