-- AFTERSKY loading screen (LocalScript in ReplicatedFirst, named "AfterskyLoading", with LoadingConfig as a child)
-- Shows from the first frame of joining:
--   key art with a slow drift, the AFTERSKY wordmark and tagline, a white-gold progress line with a star riding
--   it, cycling status lines, a rotating lore line and the Lantern's Count.
-- When loading is done, "Press any key to wake" appears (tap / gamepad aware). Waking plays the GDD opening:
-- black, a heartbeat, a truck horn, then the world fades in.
-- Sets player attributes Loading (true while up) and LoadingDone (true after waking). Other client systems
-- (the HUD) should wait for LoadingDone.
local ReplicatedFirst = game:GetService("ReplicatedFirst")
local Players = game:GetService("Players")
local ContentProvider = game:GetService("ContentProvider")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")
local RunService = game:GetService("RunService")
local StarterGui = game:GetService("StarterGui")
local GuiService = game:GetService("GuiService")
local SoundService = game:GetService("SoundService")

ReplicatedFirst:RemoveDefaultLoadingScreen()
local Config = require(script:WaitForChild("LoadingConfig"))
local C, F = Config.Colors, Config.Fonts
local player = Players.LocalPlayer
player:SetAttribute("Loading", true)

local function has(id)
	return type(id) == "string" and id ~= "" and id ~= "rbxassetid://0"
end
local function tween(obj, t, props, style, dir)
	local tw = TweenService:Create(obj, TweenInfo.new(t, style or Enum.EasingStyle.Sine, dir or Enum.EasingDirection.InOut), props)
	tw:Play()
	return tw
end
local function new(class, props, parent)
	local o = Instance.new(class)
	for k, v in pairs(props) do
		o[k] = v
	end
	o.Parent = parent
	return o
end
local reducedMotion = false
pcall(function()
	reducedMotion = GuiService.ReducedMotionEnabled
end)

-- core GUI hidden while loading (can fail very early; retry a few times)
task.spawn(function()
	for _ = 1, 20 do
		if pcall(function() StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.All, false) end) then
			break
		end
		task.wait(0.2)
	end
end)

-------------------------------------------------------------------------------------------- build the screen
local gui = new("ScreenGui", { Name = "AfterskyLoading", IgnoreGuiInset = true, ResetOnSpawn = false,
	DisplayOrder = 10000, ZIndexBehavior = Enum.ZIndexBehavior.Sibling }, player:WaitForChild("PlayerGui"))
local root = new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = C.Ink, BorderSizePixel = 0 }, gui)
local scale = new("UIScale", {}, root)
local function rescale()
	local v = workspace.CurrentCamera and workspace.CurrentCamera.ViewportSize or Vector2.new(1920, 1080)
	local s = math.clamp(math.min(v.X / 1920, v.Y / 1080), 0.5, 2.5)
	scale.Scale = s
	root.Size = UDim2.fromScale(1 / s, 1 / s)      -- the scale shrinks the frame too, so it must start bigger to fill the screen
end
rescale()
if workspace.CurrentCamera then
	workspace.CurrentCamera:GetPropertyChangedSignal("ViewportSize"):Connect(rescale)
end

-- background: key art (or a built-in night sky fallback)
local art = new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1, ClipsDescendants = true }, root)
local bg
local keyArt = Config.DrawKeyArt(art, 1)
if keyArt then
	bg = keyArt.Holder
else
	bg = new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromScale(1.08, 1.08),
		BackgroundColor3 = Color3.new(1, 1, 1), BackgroundTransparency = 0, BorderSizePixel = 0 }, art)
	new("UIGradient", { Rotation = 90, Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, Color3.fromRGB(6, 7, 11)),
		ColorSequenceKeypoint.new(0.62, Color3.fromRGB(26, 29, 37)), ColorSequenceKeypoint.new(1, Color3.fromRGB(14, 13, 12)) }) }, bg)
	-- the broken moon: three pale shards, upper right
	local shards = { { 0.74, 0.12, 64, 18 }, { 0.785, 0.19, 52, 140 }, { 0.825, 0.105, 58, 260 } }
	for _, s in ipairs(shards) do
		local sh = new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(s[1], s[2]), Size = UDim2.fromOffset(s[3], s[3]),
			BackgroundColor3 = Color3.fromRGB(214, 210, 198), BorderSizePixel = 0, Rotation = s[4] }, bg)
		new("UICorner", { CornerRadius = UDim.new(0.5, 0) }, sh)
		new("UIGradient", { Rotation = 0, Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.5, 0),
			NumberSequenceKeypoint.new(0.501, 1), NumberSequenceKeypoint.new(1, 1) }) }, sh)
	end
	-- the Lantern's warm glow low on the horizon
	local glow = new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.86), Size = UDim2.fromScale(0.5, 0.3),
		BackgroundColor3 = C.Amber, BorderSizePixel = 0, BackgroundTransparency = 0.82 }, bg)
	new("UICorner", { CornerRadius = UDim.new(0.5, 0) }, glow)
	new("UIGradient", { Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.5, 0.2), NumberSequenceKeypoint.new(1, 1) }) }, glow)
end
-- vignette + bottom shade for legibility
local function shade(rot, keys)
	local f = new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = C.Ink, BorderSizePixel = 0, BackgroundTransparency = 0 }, art)
	new("UIGradient", { Rotation = rot, Transparency = NumberSequence.new(keys) }, f)
	return f
end
shade(90, { NumberSequenceKeypoint.new(0, 0.7), NumberSequenceKeypoint.new(0.25, 1), NumberSequenceKeypoint.new(0.65, 1), NumberSequenceKeypoint.new(1, 0.25) })
shade(0, { NumberSequenceKeypoint.new(0, 0.3), NumberSequenceKeypoint.new(0.35, 0.65), NumberSequenceKeypoint.new(0.62, 1), NumberSequenceKeypoint.new(1, 1) })

-- Everything stands on the calm left side of the picture. The logo is exactly where the title screen shows it, so only
-- the menu appears around it when loading is done.
local small = workspace.CurrentCamera and workspace.CurrentCamera.ViewportSize.Y < 560
local LEFT = small and 80 or 120
-- wordmark + tagline
local titleGroup = new("CanvasGroup", { Position = UDim2.fromOffset(LEFT - 76, small and 24 or 118),
	Size = UDim2.fromOffset(900, 290), BackgroundTransparency = 1, GroupTransparency = 1 }, root)
if has(Config.Images.Logo) then
	new("ImageLabel", { Image = Config.Images.Logo, BackgroundTransparency = 1, Size = UDim2.fromOffset(660, 180), ScaleType = Enum.ScaleType.Fit }, titleGroup)
else
	local t = "A  F  T  E  R  S  K  Y"
	new("TextLabel", { Text = t, FontFace = F.Title, TextColor3 = C.WhiteGold, TextTransparency = 0.75, TextSize = 74, BackgroundTransparency = 1, TextXAlignment = Enum.TextXAlignment.Left,
		Size = UDim2.fromOffset(820, 120), Position = UDim2.fromOffset(78, 3) }, titleGroup)
	new("TextLabel", { Text = t, FontFace = F.Title, TextColor3 = C.Bone, TextSize = 73, BackgroundTransparency = 1, TextXAlignment = Enum.TextXAlignment.Left,
		Size = UDim2.fromOffset(820, 120), Position = UDim2.fromOffset(76, 0) }, titleGroup)
	new("Frame", { Position = UDim2.fromOffset(78, 128), Size = UDim2.fromOffset(500, 1),
		BackgroundColor3 = C.Bone, BackgroundTransparency = 0.4, BorderSizePixel = 0 }, titleGroup)
end
new("TextLabel", { Text = Config.Tagline, FontFace = F.Tagline, TextColor3 = C.Bone, TextTransparency = 0.12, TextSize = 26,
	BackgroundTransparency = 1, TextXAlignment = Enum.TextXAlignment.Left, Position = UDim2.fromOffset(80, 184), Size = UDim2.fromOffset(800, 40) }, titleGroup)

-- the Count (bottom right)
local countLabel = new("TextLabel", { Text = "", FontFace = F.Small, TextColor3 = C.BoneDim, TextSize = 18, BackgroundTransparency = 1,
	AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, -72, 1, -58), Size = UDim2.fromOffset(520, 26), TextXAlignment = Enum.TextXAlignment.Right,
	TextTransparency = 1 }, root)
local function commas(n)
	local s = tostring(math.floor(n))
	local out = s:reverse():gsub("(%d%d%d)", "%1,"):reverse()
	return (out:gsub("^,", ""))
end
local function updateCount()
	local n = game:GetService("ReplicatedStorage"):GetAttribute(Config.CountAttribute)
	if type(n) == "number" then
		countLabel.Text = "\u{2726}  " .. commas(n) .. "  stars remembered"
		tween(countLabel, 1.5, { TextTransparency = 0.1 })
	end
end
task.spawn(function()
	local RS = game:GetService("ReplicatedStorage")
	updateCount()
	RS:GetAttributeChangedSignal(Config.CountAttribute):Connect(updateCount)
end)

-- progress line + riding star
local bottom = new("Frame", { AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, LEFT, 1, -110), Size = UDim2.fromOffset(600, 70),
	BackgroundTransparency = 1 }, root)
local status = new("TextLabel", { Text = "", FontFace = F.Status, TextColor3 = C.Bone, TextTransparency = 1, TextSize = 16,
	BackgroundTransparency = 1, TextXAlignment = Enum.TextXAlignment.Left, Size = UDim2.new(1, 0, 0, 22), Position = UDim2.fromOffset(0, 0) }, bottom)
local pct = new("TextLabel", { Text = "", FontFace = F.Small, TextColor3 = C.BoneDim, TextSize = 14, BackgroundTransparency = 1,
	AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, 2), Size = UDim2.fromOffset(60, 20), TextXAlignment = Enum.TextXAlignment.Right,
	TextTransparency = 1 }, bottom)
local track = new("Frame", { Position = UDim2.fromOffset(0, 40), Size = UDim2.new(1, 0, 0, 2), BackgroundColor3 = C.Track,
	BackgroundTransparency = 0.25, BorderSizePixel = 0 }, bottom)
local fill = new("Frame", { Size = UDim2.fromScale(0, 1), BackgroundColor3 = C.WhiteGold, BorderSizePixel = 0 }, track)
new("UIGradient", { Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.6), NumberSequenceKeypoint.new(1, 0) }) }, fill)
local starIcon
if has(Config.Images.Star) then
	starIcon = new("ImageLabel", { Image = Config.Images.Star, BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0, 0.5), Size = UDim2.fromOffset(34, 34) }, track)
else
	starIcon = new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0, 0.5), Size = UDim2.fromOffset(10, 10),
		Rotation = 45, BackgroundColor3 = Color3.new(1, 1, 1), BorderSizePixel = 0 }, track)
	new("UIStroke", { Color = C.WhiteGold, Thickness = 3, Transparency = 0.4 }, starIcon)
end

-- wake prompt (hidden until ready)
local prompt = new("Frame", { AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, LEFT, 1, -128), Size = UDim2.fromOffset(640, 44),
	BackgroundTransparency = 1, Visible = false }, root)
local promptLayout = new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, HorizontalAlignment = Enum.HorizontalAlignment.Left,
	VerticalAlignment = Enum.VerticalAlignment.Center, Padding = UDim.new(0, 12), SortOrder = Enum.SortOrder.LayoutOrder }, prompt)
local glyph = new("ImageLabel", { BackgroundTransparency = 1, Size = UDim2.fromOffset(36, 36), LayoutOrder = 2, Visible = false }, prompt)
local promptPre = new("TextLabel", { FontFace = F.Status, TextColor3 = C.Bone, TextSize = 20, BackgroundTransparency = 1, AutomaticSize = Enum.AutomaticSize.X,
	Size = UDim2.fromOffset(0, 36), LayoutOrder = 1, Text = "" }, prompt)
local promptPost = new("TextLabel", { FontFace = F.Status, TextColor3 = C.WhiteGold, TextSize = 20, BackgroundTransparency = 1, AutomaticSize = Enum.AutomaticSize.X,
	Size = UDim2.fromOffset(0, 36), LayoutOrder = 3, Text = "" }, prompt)

-- lore line
local lore = new("TextLabel", { Text = "", FontFace = F.Lore, TextColor3 = C.BoneDim, TextSize = 20, TextTransparency = 1,
	BackgroundTransparency = 1, TextXAlignment = Enum.TextXAlignment.Left, AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, LEFT, 1, -58), Size = UDim2.fromOffset(1100, 30) }, root)

-- black curtain for the wake sequence
local curtain = new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.new(0, 0, 0), BackgroundTransparency = 1,
	BorderSizePixel = 0, ZIndex = 50 }, gui)

-------------------------------------------------------------------------------------------- sounds
local function sound(id, vol, looped)
	if not has(id) then
		return nil
	end
	return new("Sound", { SoundId = id, Volume = vol or 0.6, Looped = looped or false }, SoundService)
end
local ambience = sound(Config.Sounds.Ambience, 0.35, true)
local heartbeat = sound(Config.Sounds.Heartbeat, 0.9)
local horn = sound(Config.Sounds.TruckHorn, 0.8)
local chime = sound(Config.Sounds.Chime, 0.5)
if ambience then
	ambience:Play()
end

-------------------------------------------------------------------------------------------- intro animation
task.wait(0.15)
if keyArt then
	for _, piece in ipairs(keyArt.Images) do
		tween(piece, 2.5, { ImageTransparency = 0 })
	end
end
tween(titleGroup, 2.2, { GroupTransparency = 0 })
tween(status, 1.2, { TextTransparency = 0.1 })
tween(pct, 1.2, { TextTransparency = 0.35 })
if not reducedMotion then
	tween(bg, Config.KenBurnsSeconds, { Size = keyArt and UDim2.fromScale(1.06, 1.06) or UDim2.fromScale(1.16, 1.16) }, Enum.EasingStyle.Linear)
end

local running = true
task.spawn(function()   -- status line cycle
	local i = 0
	while running do
		i = i % #Config.StatusLines + 1
		tween(status, 0.4, { TextTransparency = 1 }).Completed:Wait()
		status.Text = string.upper(Config.StatusLines[i]) .. "  \u{2026}"
		tween(status, 0.4, { TextTransparency = 0.1 })
		task.wait(2.4)
	end
end)
task.spawn(function()   -- lore cycle
	local i = math.random(1, #Config.LoreLines)
	while gui.Parent do
		lore.Text = Config.LoreLines[i]
		tween(lore, 1.2, { TextTransparency = 0.25 }).Completed:Wait()
		task.wait(5.5)
		tween(lore, 1.2, { TextTransparency = 1 }).Completed:Wait()
		i = i % #Config.LoreLines + 1
	end
end)

-------------------------------------------------------------------------------------------- loading work
local target, shown = 0.02, 0
local conn = RunService.RenderStepped:Connect(function(dt)
	shown = shown + (target - shown) * math.min(1, dt * 3)
	fill.Size = UDim2.fromScale(shown, 1)
	starIcon.Position = UDim2.fromScale(shown, 0.5)
	starIcon.Rotation = (starIcon:IsA("ImageLabel") and 0 or 45) + math.sin(os.clock() * 2) * 6
	pct.Text = string.format("%d%%", math.floor(shown * 100 + 0.5))
end)
local t0 = os.clock()

local function stage(lo, hi, fn)
	local done = false
	task.spawn(function()      -- creep while waiting so the bar never looks stuck
		while not done do
			target = math.min(target + (hi - target) * 0.02, hi - 0.01)
			task.wait(0.1)
		end
	end)
	pcall(fn)
	done = true
	target = math.max(target, hi)
end

local finishedLoading = false
task.spawn(function()
	stage(0.02, 0.15, function()
		local first = {}
		for _, id in pairs(Config.Images) do
			if has(id) then
				table.insert(first, id)
			end
		end
		if #first > 0 then
			ContentProvider:PreloadAsync(first)
		end
	end)
	stage(0.15, 0.55, function()
		if not game:IsLoaded() then
			game.Loaded:Wait()
		end
	end)
	stage(0.55, 0.75, function()
		local list = Config.PreloadIds
		if #list > 0 then
			local n, total = 0, #list
			ContentProvider:PreloadAsync(list, function()
				n = n + 1
				target = 0.55 + 0.2 * (n / total)
			end)
		end
	end)
	stage(0.75, 0.9, function()
		local char = player.Character or player.CharacterAdded:Wait()
		char:WaitForChild("HumanoidRootPart", 15)
	end)
	stage(0.9, 1.0, function()
		local char = player.Character
		local hrp = char and char:FindFirstChild("HumanoidRootPart")
		if hrp and workspace.StreamingEnabled then
			player:RequestStreamAroundAsync(hrp.Position, Config.StreamRadiusWait)
		end
	end)
	finishedLoading = true
end)

-- freeze the character until the player wakes
local controls
task.spawn(function()
	local ok = pcall(function()
		local pm = require(player:WaitForChild("PlayerScripts"):WaitForChild("PlayerModule"))
		controls = pm:GetControls()
		controls:Disable()
	end)
	if not ok then
		controls = nil
	end
end)

while not finishedLoading and os.clock() - t0 < Config.Timeout do
	task.wait(0.1)
end
while os.clock() - t0 < Config.MinimumShowTime do
	task.wait(0.1)
end
target = 1
running = false
task.wait(0.5)

-------------------------------------------------------------------------------------------- wake prompt
-- wait for the save, so a returning player is never shown the first-time opening again
while player:GetAttribute(Config.FirstJoinAttribute) == nil and os.clock() - t0 < Config.Timeout do
	task.wait(0.1)
end
local firstJoin = player:GetAttribute(Config.FirstJoinAttribute)
if firstJoin == nil then
	firstJoin = true
end
local verb = firstJoin and Config.WakePrompt.First or Config.WakePrompt.Returning
local function setPrompt()
	local touch = UserInputService.TouchEnabled and not UserInputService.KeyboardEnabled
	local pad = UserInputService:GetLastInputType().Name:find("Gamepad") ~= nil
	glyph.Visible = false
	promptPost.Text = ""
	if pad then
		promptPre.Text = "PRESS"
		local ok, img = pcall(function()
			return UserInputService:GetImageForKeyCode(Enum.KeyCode.ButtonA)
		end)
		if ok and img and img ~= "" then
			glyph.Image = img
			glyph.Visible = true
		else
			promptPre.Text = "PRESS  [A]"
		end
		promptPost.Text = "TO " .. string.upper(verb)
	elseif touch then
		promptPre.Text = "TAP"
		promptPost.Text = "TO " .. string.upper(verb)
	else
		promptPre.Text = "PRESS ANY KEY"
		promptPost.Text = "TO " .. string.upper(verb)
	end
end
setPrompt()
UserInputService.LastInputTypeChanged:Connect(setPrompt)
if chime then
	chime:Play()
end
tween(bottom, 0.6, { Position = UDim2.new(0.5, 0, 1, -190) })
for _, o in ipairs({ status, pct }) do
	tween(o, 0.6, { TextTransparency = 1 })
end
tween(track, 0.6, { BackgroundTransparency = 1 })
tween(fill, 0.6, { BackgroundTransparency = 1 })
task.wait(0.6)
bottom.Visible = false
prompt.Visible = true
local pulsing = true
task.spawn(function()
	while pulsing do
		tween(promptPre, 1.1, { TextTransparency = 0.45 })
		tween(promptPost, 1.1, { TextTransparency = 0.35 }).Completed:Wait()
		if not pulsing then
			break
		end
		tween(promptPre, 1.1, { TextTransparency = 0 })
		tween(promptPost, 1.1, { TextTransparency = 0 }).Completed:Wait()
	end
end)

local woke = Instance.new("BindableEvent")
local inputConn = UserInputService.InputBegan:Connect(function(input)
	local t = input.UserInputType
	if t == Enum.UserInputType.Keyboard or t == Enum.UserInputType.MouseButton1 or t == Enum.UserInputType.Touch
		or t.Name:find("Gamepad") then
		woke:Fire()
	end
end)
woke.Event:Wait()
inputConn:Disconnect()
pulsing = false

-------------------------------------------------------------------------------------------- the title screen
-- MainMenu draws over this screen with the same key art, and returns when the player presses Begin or Continue.
local menu
if Config.UseMainMenu then
	for _, o in ipairs({ promptPre, promptPost }) do
		tween(o, 0.3, { TextTransparency = 1 })
	end
	tween(glyph, 0.3, { ImageTransparency = 1 })
	local ok, err = pcall(function()
		local ui = player:WaitForChild("PlayerScripts"):WaitForChild("AfterskyUI", 10)
		menu = require(ui:WaitForChild("MainMenu", 5))
		menu.Open({ FirstJoin = firstJoin })
	end)
	if not ok then
		warn("[AfterskyLoading] title screen skipped: " .. tostring(err))     -- never lock a player out of the game
	end
end

-------------------------------------------------------------------------------------------- the waking (GDD opening)
if menu and menu.Close then
	curtain.BackgroundTransparency = 0        -- black is ready underneath, so the title fades straight into it
	menu.Close(0.9)
	task.wait(0.9)
else
	tween(curtain, 0.9, { BackgroundTransparency = 0 }).Completed:Wait()
end
if ambience then
	tween(ambience, 1.5, { Volume = 0 })
end
root.Visible = false
conn:Disconnect()
if firstJoin then
	task.wait(0.6)
	for _ = 1, 2 do
		if heartbeat then
			heartbeat:Play()
		end
		task.wait(0.9)
	end
	if horn then
		horn:Play()
		task.wait(2.2)
	else
		task.wait(0.8)
	end
end
-- tell the server (optional) first, so the waking cab is ready behind the entrance scene
pcall(function()
	local node = game:GetService("ReplicatedStorage")
	for _, n in ipairs(Config.WokeRemotePath) do
		node = node:WaitForChild(n, 2)
	end
	if node and node:IsA("RemoteEvent") then
		node:FireServer(firstJoin)
	end
end)
-- the entrance scene (first join only): the Voice in the dark, over the world. Optional: if the EntranceScene
-- ModuleScript isn't in ReplicatedFirst, this is skipped. Controls stay frozen until it ends.
if firstJoin and Config.PlayEntranceScene then
	local mod = ReplicatedFirst:FindFirstChild(Config.EntranceModuleName)
	if mod and mod:IsA("ModuleScript") then
		local ok, scene = pcall(require, mod)
		if ok and type(scene) == "table" and scene.Play then
			local played, err = pcall(scene.Play)
			if not played then
				warn("[AfterskyLoading] entrance scene failed: " .. tostring(err))
			end
		end
	end
end
if controls then
	pcall(function() controls:Enable() end)
end
pcall(function() StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.All, true) end)
player:SetAttribute("Loading", false)
player:SetAttribute("LoadingDone", true)
tween(curtain, firstJoin and 3 or 1.4, { BackgroundTransparency = 1 }).Completed:Wait()
if ambience then ambience:Destroy() end
gui:Destroy()
