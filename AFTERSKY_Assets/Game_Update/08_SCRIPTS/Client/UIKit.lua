-- AFTERSKY UIKit (ModuleScript, StarterPlayerScripts.AfterskyUI.UIKit)
-- The shared parts every menu is built from: screens that fit any device, buttons with all their states, toggles,
-- sliders, choices, transitions, sounds and gamepad focus. Looks come from Shared.Theme, so never style by hand.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")
local UIS = game:GetService("UserInputService")
local GuiService = game:GetService("GuiService")
local SoundService = game:GetService("SoundService")
local CAS = game:GetService("ContextActionService")
local Shared = RS:WaitForChild("Shared")
local Theme = require(Shared:WaitForChild("Theme"))
local Bindings = require(Shared:WaitForChild("Bindings"))
local player = Players.LocalPlayer
local new, C = Theme.new, Theme.Colors
local rgb = Color3.fromRGB

local K = {}
K.new = new

-- one place for the drawing order of every ScreenGui in the game
K.Layer = { World = 1, Hud = 10, Prompt = 40, Menu = 100, Pause = 200, Death = 300, Settings = 400, Loading = 10000, Title = 10010, SettingsOverTitle = 10020,
	Toast = 10090, Dialog = 10100, Fade = 10200 }

-- paste the uploaded sound ids here; anything left at 0 is silent
K.Sounds = { Hover = "rbxassetid://0", Click = "rbxassetid://0", Back = "rbxassetid://0", Toggle = "rbxassetid://0", Error = "rbxassetid://0",
	Reward = "rbxassetid://0" }

function K.Play(name)
	local id = K.Sounds[name]
	if not id or id == "rbxassetid://0" then
		return
	end
	local s = Instance.new("Sound")
	s.SoundId = id
	local group = SoundService:FindFirstChild("Interface", true)
	if group then
		s.SoundGroup = group
	end
	SoundService:PlayLocalSound(s)
	s:Destroy()
end

function K.ReducedMotion()
	local v = player:GetAttribute("S_ReduceMotion")
	if v == "On" then
		return true
	elseif v == "Off" then
		return false
	end
	local ok, r = pcall(function()
		return GuiService.ReducedMotionEnabled
	end)
	return ok and r or false
end

-- size steps for text: the player's setting first, then Roblox's own text size
function K.TextScale()
	local v = player:GetAttribute("S_TextSize")
	if v == "Large" then
		return 1.15
	elseif v == "Largest" then
		return 1.3
	end
	local ok, name = pcall(function()
		return GuiService.PreferredTextSize.Name
	end)
	return ok and ({ Large = 1.15, Larger = 1.25, Largest = 1.3 })[name] or 1
end

function K.Tween(o, t, props, style, dir)
	if K.ReducedMotion() then
		t = math.min(t, 0.12)
	end
	local tw = TweenService:Create(o, TweenInfo.new(t, style or Enum.EasingStyle.Quint, dir or Enum.EasingDirection.Out), props)
	tw:Play()
	return tw
end

-- ------------------------------------------------------------------------------------------- screens
-- Designs are drawn for a 1080 px tall screen. Tablets use 800 and phones 440, so 17 px text is still about 14 px on a
-- small phone and a 52 px button is still 44 px. Check screen.Phone and lay the screen out for about 950 x 440 there.
function K.DesignHeight(v)
	if v.Y < 560 then
		return 440, true
	elseif v.Y < 820 then
		return 800, false
	end
	return 1080, false
end

-- A full screen: screen.Root is the frame to build in. opts.Modal frees the mouse in first person and shift lock.
function K.Screen(name, layer, opts)
	opts = opts or {}
	local gui = new("ScreenGui", { Name = name, ResetOnSpawn = false, IgnoreGuiInset = true, DisplayOrder = layer,
		ZIndexBehavior = Enum.ZIndexBehavior.Sibling })
	pcall(function()
		gui.ScreenInsets = Enum.ScreenInsets.DeviceSafeInsets      -- keeps clear of notches and rounded corners
		gui.ClipToDeviceSafeArea = false                           -- the backdrop may still run under them
	end)
	-- The group is only used while fading. Afterwards the content moves out of it, because a CanvasGroup can look
	-- soft on low graphics quality.
	local group = new("CanvasGroup", { Name = "Fade", BackgroundTransparency = 1, BorderSizePixel = 0, Size = UDim2.fromScale(1, 1) }, gui)
	local root = new("Frame", { Name = "Root", BackgroundTransparency = 1, BorderSizePixel = 0 }, gui)
	local scale = new("UIScale", {}, root)
	if opts.Modal then
		new("TextButton", { Name = "FreeMouse", Text = "", BackgroundTransparency = 1, Size = UDim2.fromOffset(0, 0), Modal = true, Selectable = false }, gui)
	end
	local screen = { Gui = gui, Root = root, Group = group, Phone = false, Open = true }
	local camera = workspace.CurrentCamera
	local function fit()
		local v = camera.ViewportSize
		local h, phone = K.DesignHeight(v)
		local s = v.Y / h
		scale.Scale = s
		root.Size = UDim2.fromScale(1 / s, 1 / s)
		screen.Phone, screen.Width, screen.Height = phone, v.X / s, h
	end
	fit()
	local conn = camera:GetPropertyChangedSignal("ViewportSize"):Connect(fit)
	function screen:Destroy()
		self.Open = false
		conn:Disconnect()
		gui:Destroy()
	end
	gui.Parent = player:WaitForChild("PlayerGui")
	return screen
end

-- anything a thumb must hit is at least this tall (44 px on a small phone)
function K.TouchHeight(normal)
	return UIS.TouchEnabled and math.max(normal, 52) or normal
end

-- darkens the world behind a menu, right to the edges of the display
function K.Backdrop(screen, transparency, color)
	return new("TextButton", { Name = "Backdrop", Text = "", AutoButtonColor = false, Selectable = false, BorderSizePixel = 0, ZIndex = 0,
		BackgroundColor3 = color or rgb(6, 8, 14), BackgroundTransparency = transparency, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5),
		Size = UDim2.new(1, 400, 1, 400) }, screen.Root)
end

-- open and close: a short fade with a small rise. Reduced motion keeps only the fade.
function K.FadeIn(screen, t)
	local root, group = screen.Root, screen.Group
	root.Parent = group
	group.GroupTransparency = 1
	group.Position = UDim2.fromOffset(0, K.ReducedMotion() and 0 or 18)
	K.Tween(group, t or 0.28, { GroupTransparency = 0, Position = UDim2.fromOffset(0, 0) }).Completed:Connect(function()
		if screen.Open and not screen.Closing then
			root.Parent = screen.Gui
		end
	end)
end

function K.FadeOut(screen, t, after)
	if screen.Closing then
		return
	end
	screen.Closing = true
	screen.Root.Parent = screen.Group
	K.Tween(screen.Group, t or 0.18, { GroupTransparency = 1 }).Completed:Connect(function()
		screen:Destroy()
		if after then
			after()
		end
	end)
end

-- B on a gamepad always goes back one step. Returns a function that removes the binding.
local backs = 0
function K.OnBack(fn)
	backs = backs + 1
	local name = "AfterskyBack" .. backs
	CAS:BindActionAtPriority(name, function(_, state)
		if state == Enum.UserInputState.Begin then
			K.Play("Back")
			fn()
		end
		return Enum.ContextActionResult.Sink
	end, false, 3000 + backs, Enum.KeyCode.ButtonB)
	return function()
		CAS:UnbindAction(name)
	end
end

-- give a gamepad player something selected; mouse and touch players see no box
function K.Focus(button)
	if button and Bindings.Device() == "Pad" then
		GuiService.SelectedObject = button
	end
end

-- ------------------------------------------------------------------------------------------- small parts
function K.Corner(r, parent)
	return new("UICorner", { CornerRadius = type(r) == "number" and UDim.new(0, r) or r }, parent)
end

function K.Stroke(color, transparency, parent, thickness)
	return new("UIStroke", { Color = color, Transparency = transparency, Thickness = thickness or 1, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, parent)
end

function K.Pad(l, t, r, b, parent)
	return new("UIPadding", { PaddingLeft = UDim.new(0, l), PaddingTop = UDim.new(0, t), PaddingRight = UDim.new(0, r), PaddingBottom = UDim.new(0, b) }, parent)
end

function K.List(parent, gap, horizontal, h, v)
	return new("UIListLayout", { FillDirection = horizontal and Enum.FillDirection.Horizontal or Enum.FillDirection.Vertical, Padding = UDim.new(0, gap or 0),
		SortOrder = Enum.SortOrder.LayoutOrder, HorizontalAlignment = h or Enum.HorizontalAlignment.Left, VerticalAlignment = v or Enum.VerticalAlignment.Top }, parent)
end

-- Text. style: H1, H2, H3, Body, Small, Label
local STYLE = { H1 = { "Heading", 34 }, H2 = { "Heading", 24 }, H3 = { "Heading", 18 }, Body = { "Body", 17 }, Bold = { "BodyBold", 17 },
	Small = { "Body", 14 }, Label = { "BodyBold", 13 }, Number = { "Number", 17 } }
function K.Text(parent, str, style, props)
	local st = STYLE[style or "Body"]
	if style == "H1" or style == "H2" then
		str = string.upper(str)                      -- headings are always capitals
	end
	local t = new("TextLabel", { Name = "Text", BackgroundTransparency = 1, Text = str, FontFace = Theme.Fonts[st[1]], TextSize = math.floor(st[2] * K.TextScale() + 0.5),
		TextColor3 = C.Text, TextXAlignment = Enum.TextXAlignment.Left, TextYAlignment = Enum.TextYAlignment.Center, Size = UDim2.new(1, 0, 0, st[2] + 8) }, parent)
	for k, v in pairs(props or {}) do
		t[k] = v
	end
	return t
end

function K.Panel(parent, props, ornate)
	local p = Theme.Panel(parent, props, ornate)
	if player:GetAttribute("S_HighContrast") then
		p.BackgroundTransparency = 0
	end
	return p
end

-- the gold ring that marks what a gamepad has selected
local function ring(b)
	local f = new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 8, 1, 8), Position = UDim2.fromOffset(-4, -4) })
	K.Corner(Theme.Radius.Pill, f)
	K.Stroke(C.GoldSoft, 0, f, 3)
	b.SelectionImageObject = f
end

-- Buttons: kind "gold" (the one main action on a screen), "glass", "danger", "quiet" (text only)
function K.Button(parent, text, kind, props, onClick)
	local quiet = kind == "quiet"
	local b = Theme.Button(parent, text, quiet and "glass" or kind, props)
	b.AutoButtonColor = false
	b.TextSize = math.floor((props and props.TextSize or 17) * math.min(K.TextScale(), 1.15) + 0.5)
	local scale = new("UIScale", { Scale = 1 }, b)
	local base = b.BackgroundTransparency
	if quiet then
		base = 1
		b.BackgroundTransparency = 1
		b.TextColor3 = C.Muted
		local st = b:FindFirstChildOfClass("UIStroke")
		if st then
			st.Transparency = 1
		end
	end
	local api = { Button = b, Enabled = true }
	local function look(state)
		if not api.Enabled then
			return
		end
		if kind == "glass" or quiet then
			K.Tween(b, 0.12, { BackgroundTransparency = state == "idle" and base or 0.84, TextColor3 = state == "idle" and (quiet and C.Muted or C.Text) or C.GoldSoft })
		end
		K.Tween(scale, 0.12, { Scale = state == "over" and 1.02 or (state == "down" and 0.97 or 1) })
	end
	ring(b)
	b.MouseEnter:Connect(function()
		look("over")
		if api.Enabled then
			K.Play("Hover")
		end
	end)
	b.MouseLeave:Connect(function()
		look("idle")
	end)
	b.SelectionGained:Connect(function()
		look("over")
	end)
	b.SelectionLost:Connect(function()
		look("idle")
	end)
	b.MouseButton1Down:Connect(function()
		look("down")
	end)
	b.MouseButton1Up:Connect(function()
		look(Bindings.Device() == "Touch" and "idle" or "over")
	end)
	local last = -1
	b.Activated:Connect(function()
		if not api.Enabled then
			K.Play("Error")
			return
		end
		if os.clock() - last < 0.25 then
			return                               -- a double click never fires an action twice
		end
		last = os.clock()
		K.Play(kind == "quiet" and "Back" or "Click")
		if onClick then
			onClick()
		end
	end)
	function api:SetEnabled(on)
		self.Enabled = on
		b.TextTransparency = on and 0 or 0.55
		b.BackgroundTransparency = on and base or math.max(base, 0.6)
	end
	return b, api
end

-- A line in the title and pause menus: quiet text that turns gold and slides a little when chosen.
function K.MenuItem(parent, text, props, onClick)
	local b = new("TextButton", { Name = "Item", Text = "", AutoButtonColor = false, BorderSizePixel = 0, BackgroundColor3 = C.GoldSoft, BackgroundTransparency = 1, Size = UDim2.fromOffset(380, 52) }, parent)
	for k, v in pairs(props or {}) do
		b[k] = v
	end
	K.Corner(Theme.Radius.M, b)
	new("UIGradient", { Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(1, 1) }) }, b)
	local gem = new("Frame", { Name = "Gem", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.new(0, 14, 0.5, 0), Size = UDim2.fromOffset(9, 9), Rotation = 45, BackgroundColor3 = C.GoldSoft,
		BackgroundTransparency = 1, BorderSizePixel = 0 }, b)
	local label = K.Text(b, string.upper(text), "H3", { TextSize = math.floor(19 * math.min(K.TextScale(), 1.15) + 0.5), Position = UDim2.fromOffset(4, 0), Size = UDim2.new(1, -8, 1, 0), TextTransparency = 0.12 })
	local function look(on)
		K.Tween(b, 0.14, { BackgroundTransparency = on and 0.86 or 1 })
		K.Tween(gem, 0.14, { BackgroundTransparency = on and 0 or 1 })
		K.Tween(label, 0.14, { Position = UDim2.fromOffset(on and 32 or 4, 0), TextColor3 = on and C.GoldSoft or C.Text, TextTransparency = on and 0 or 0.12 })
	end
	local none = new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1) })
	b.SelectionImageObject = none                         -- the gold line is the selection mark here
	local api = { Button = b, Enabled = true }
	local last = -1
	b.MouseEnter:Connect(function()
		look(true)
		K.Play("Hover")
	end)
	b.MouseLeave:Connect(function()
		look(false)
	end)
	b.SelectionGained:Connect(function()
		look(true)
	end)
	b.SelectionLost:Connect(function()
		look(false)
	end)
	b.Activated:Connect(function()
		if api.Enabled and os.clock() - last >= 0.25 then
			last = os.clock()
			K.Play("Click")
			onClick()
		end
	end)
	function api:SetEnabled(on)
		self.Enabled = on
	end
	return b, api
end

function K.Toggle(parent, value, onChange)
	local b = new("TextButton", { Name = "Toggle", Text = "", AutoButtonColor = false, BorderSizePixel = 0, Size = UDim2.fromOffset(72, K.TouchHeight(44)), BackgroundTransparency = 1 }, parent)
	ring(b)
	local pill = new("Frame", { Name = "Switch", AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.fromScale(1, 0.5), Size = UDim2.fromOffset(60, 32), BorderSizePixel = 0 }, b)
	K.Corner(Theme.Radius.Pill, pill)
	K.Stroke(C.Stroke, 0.8, pill)
	local knob = new("Frame", { Size = UDim2.fromOffset(24, 24), BorderSizePixel = 0 }, pill)
	K.Corner(Theme.Radius.Pill, knob)
	local function look(t)
		local k = { Position = UDim2.fromOffset(value and 32 or 4, 4), BackgroundColor3 = value and rgb(42, 28, 6) or C.Text }
		local p = { BackgroundColor3 = value and C.Gold or rgb(255, 255, 255), BackgroundTransparency = value and 0 or 0.86 }
		if t then
			K.Tween(knob, t, k)
			K.Tween(pill, t, p)
		else
			for n, v in pairs(k) do
				knob[n] = v
			end
			for n, v in pairs(p) do
				pill[n] = v
			end
		end
	end
	look()
	b.Activated:Connect(function()
		value = not value
		K.Play("Toggle")
		look(0.15)
		onChange(value)
	end)
	return b
end

function K.Choice(parent, options, value, onChange)
	local f = new("Frame", { Name = "Choice", BackgroundColor3 = rgb(0, 0, 0), BackgroundTransparency = 0.65, BorderSizePixel = 0,
		Size = UDim2.fromOffset(0, UIS.TouchEnabled and 58 or 44), AutomaticSize = Enum.AutomaticSize.X }, parent)
	K.Corner(Theme.Radius.Pill, f)
	K.Stroke(C.Stroke, 0.88, f)
	K.Pad(3, 3, 3, 3, f)
	K.List(f, 2, true)
	local list = {}
	local function paint()
		for _, o in ipairs(list) do
			local on = o.Value == value
			o.Button.BackgroundTransparency = on and 0 or 1
			o.Button.TextColor3 = on and rgb(42, 28, 6) or C.Muted
		end
	end
	for i, opt in ipairs(options) do
		local b = new("TextButton", { Name = tostring(opt[1]), Text = opt[2], FontFace = Theme.Fonts.BodyBold, TextSize = 15, AutoButtonColor = false, BorderSizePixel = 0,
			BackgroundColor3 = C.Gold, Size = UDim2.new(0, 0, 1, 0), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = i }, f)
		K.Corner(Theme.Radius.Pill, b)
		K.Pad(14, 0, 14, 0, b)
		ring(b)
		table.insert(list, { Value = opt[1], Button = b })
		b.Activated:Connect(function()
			if value ~= opt[1] then
				value = opt[1]
				K.Play("Toggle")
				paint()
				onChange(value)
			end
		end)
	end
	paint()
	return f, list[1].Button
end

-- drag the track, or use the small buttons (they make it work with a gamepad)
function K.Slider(parent, item, value, onChange)
	local h, side = K.TouchHeight(44), UIS.TouchEnabled and 52 or 34
	local f = new("Frame", { Name = "Slider", BackgroundTransparency = 1, Size = UDim2.fromOffset(420, h) }, parent)
	local label = K.Text(f, "", "Number", { TextXAlignment = Enum.TextXAlignment.Right, AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.fromScale(1, 0.5), Size = UDim2.fromOffset(84, 30) })
	local track = new("TextButton", { Name = "Track", Text = "", AutoButtonColor = false, BorderSizePixel = 0, BackgroundTransparency = 1, Selectable = false,
		AnchorPoint = Vector2.new(0, 0.5), Position = UDim2.new(0, side + 14, 0.5, 0), Size = UDim2.new(1, -side * 2 - 28 - 88, 0, h) }, f)
	local line = new("Frame", { BackgroundColor3 = rgb(255, 255, 255), BackgroundTransparency = 0.85, BorderSizePixel = 0, AnchorPoint = Vector2.new(0, 0.5),
		Position = UDim2.fromScale(0, 0.5), Size = UDim2.new(1, 0, 0, 8) }, track)
	K.Corner(Theme.Radius.Pill, line)
	local fill = new("Frame", { BackgroundColor3 = C.Gold, BorderSizePixel = 0, Size = UDim2.fromScale(0, 1) }, line)
	K.Corner(Theme.Radius.Pill, fill)
	local knob = new("Frame", { BackgroundColor3 = C.GoldSoft, BorderSizePixel = 0, AnchorPoint = Vector2.new(0.5, 0.5), Size = UDim2.fromOffset(22, 22), Position = UDim2.fromScale(0, 0.5) }, line)
	K.Corner(Theme.Radius.Pill, knob)
	local function show()
		local a = (value - item.Min) / (item.Max - item.Min)
		fill.Size = UDim2.fromScale(a, 1)
		knob.Position = UDim2.fromScale(a, 0.5)
		label.Text = tostring(value) .. (item.Unit or "")
	end
	local function set(v)
		v = math.clamp(item.Min + math.floor((v - item.Min) / item.Step + 0.5) * item.Step, item.Min, item.Max)
		if v ~= value then
			value = v
			show()
			onChange(value)
		end
	end
	local function step(text, pos, dir, anchor)
		local b = K.Button(f, text, "glass", { Name = dir > 0 and "More" or "Less", Size = UDim2.fromOffset(side, side), Position = pos, AnchorPoint = anchor, TextSize = 20 }, nil)
		b.Activated:Connect(function()
			set(value + dir * item.Step)
		end)
		return b
	end
	local first = step("-", UDim2.fromScale(0, 0.5), -1, Vector2.new(0, 0.5))
	step("+", UDim2.new(1, -88, 0.5, 0), 1, Vector2.new(1, 0.5))
	local dragging = false
	local function at(x)
		local w = math.max(track.AbsoluteSize.X, 1)
		set(item.Min + math.clamp((x - track.AbsolutePosition.X) / w, 0, 1) * (item.Max - item.Min))
	end
	track.InputBegan:Connect(function(i)
		if i.UserInputType == Enum.UserInputType.MouseButton1 or i.UserInputType == Enum.UserInputType.Touch then
			dragging = true
			at(i.Position.X)
		end
	end)
	local c1 = UIS.InputChanged:Connect(function(i)
		if dragging and (i.UserInputType == Enum.UserInputType.MouseMovement or i.UserInputType == Enum.UserInputType.Touch) then
			at(i.Position.X)
		end
	end)
	local c2 = UIS.InputEnded:Connect(function(i)
		if i.UserInputType == Enum.UserInputType.MouseButton1 or i.UserInputType == Enum.UserInputType.Touch then
			dragging = false
		end
	end)
	f.Destroying:Connect(function()
		c1:Disconnect()
		c2:Disconnect()
	end)
	show()
	return f, first
end

-- [key] text, in the player's current device
function K.Hint(parent, action, text)
	local f = new("Frame", { Name = "Hint", BackgroundTransparency = 1, Size = UDim2.fromOffset(0, 28), AutomaticSize = Enum.AutomaticSize.X }, parent)
	K.List(f, 8, true, nil, Enum.VerticalAlignment.Center)
	local device = Bindings.Device()
	if device ~= "Touch" then
		local label = Bindings.Label(action, device)
		if label ~= "" then
			Theme.KeyCap(f, label)
		end
	end
	K.Text(f, text, "Small", { TextColor3 = C.Muted, Size = UDim2.fromOffset(0, 26), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 2 })
	return f
end

-- 12500 -> 12,500 or 12.5K, by the player's setting
function K.Number(n)
	if player:GetAttribute("S_NumberStyle") ~= "Full" and n >= 10000 then
		for _, u in ipairs({ { 1e12, "T" }, { 1e9, "B" }, { 1e6, "M" }, { 1e3, "K" } }) do
			if n >= u[1] then
				return (string.format("%.1f", math.floor(n / u[1] * 10) / 10):gsub("%.0$", "")) .. u[2]
			end
		end
	end
	local s = tostring(math.floor(n))
	local out = s:reverse():gsub("(%d%d%d)", "%1,"):reverse()
	return (out:gsub("^,", ""))
end

return K
