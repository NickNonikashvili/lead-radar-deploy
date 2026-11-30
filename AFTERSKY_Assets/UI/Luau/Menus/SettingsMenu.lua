--[[
	AFTERSKY UI · SettingsMenu
	Interface tab carries the Control hints toggle (default ON, the user's requirement). It is the one switch
	for the HUD hint list, touch button captions and the glyph on world prompts. Hints describe controls only;
	the GDD's "nothing is marked" rule for secrets is unchanged (see README, "Design note: hints vs no markers").
]]

local Modules = script.Parent.Parent
local Theme = require(Modules.Theme)
local Util = require(Modules.Util)
local Input = require(Modules.Input)

local C = Theme.Colors
local SettingsMenu = {
	Id = "settings", Title = "Settings", Action = "Settings",
	Subtitle = "Interface",
	DataKeys = { "Settings" },
}

local ui = {}
local tab = "Interface"
local TABS = { { "settings", "Gameplay" }, { "keyboard", "Controls" }, { "hints", "Interface" }, { "monitor", "Graphics" }, { "sound", "Audio" }, { "accessibility", "Accessibility" } }

local function toggle(parent, on, onChange)
	local b = Util.new("TextButton", { Name = "Toggle", AutoButtonColor = false, Text = "", BackgroundColor3 = on and C.Lantern or C.White, BackgroundTransparency = on and 0.75 or 0.92, Size = UDim2.fromOffset(46, 24), Parent = parent })
	Util.corner(UDim.new(0.5, 0), b)
	local st = Util.stroke(on and C.Lantern or C.Line, 1, on and 0.3 or Theme.Line.Normal, b)
	local knob = Util.new("Frame", { BackgroundColor3 = on and C.Lantern or C.Ash400, Size = UDim2.fromOffset(16, 16), Position = UDim2.fromOffset(on and 26 or 4, 4), Parent = b })
	Util.corner(UDim.new(0.5, 0), knob)
	Util.selectable(b, function(f)
		st.Transparency = f and 0 or (on and 0.3 or Theme.Line.Normal)
	end)
	b.Activated:Connect(function()
		onChange(not on)
	end)
	return b
end

local function segmented(parent, options, current, onChange)
	local f = Util.new("Frame", { Name = "Segmented", BackgroundTransparency = 1, Size = UDim2.fromOffset(0, 34), AutomaticSize = Enum.AutomaticSize.X, Parent = parent })
	Util.list(Enum.FillDirection.Horizontal, 0, Enum.HorizontalAlignment.Right, Enum.VerticalAlignment.Center, f)
	local first = nil
	for i, opt in ipairs(options) do
		local value, label = opt[1], opt[2]
		local on = (value == current)
		local b, api = Util.button(label, "secondary", { Size = UDim2.fromOffset(0, 34), AutomaticSize = Enum.AutomaticSize.X, TextSize = 13, LayoutOrder = i, Parent = f }, function()
			onChange(value)
		end)
		Util.padding(14, 0, 14, 0, b)
		b.BackgroundTransparency = on and 0.86 or 0.97
		b.TextColor3 = on and C.Lantern or C.Bone200
		if i == 1 then
			first = b
		end
	end
	return f, first
end

function SettingsMenu.Build(content, ctx)
	local list = Util.new("Frame", { Name = "Tabs", BackgroundTransparency = 1, Size = UDim2.new(0, 240, 1, 0), Parent = content })
	Util.list(Enum.FillDirection.Vertical, 2, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, list)
	ui.tabs = {}
	for i, t in ipairs(TABS) do
		local b = Util.new("TextButton", { Name = "Tab_" .. t[2], AutoButtonColor = false, Text = "", BackgroundColor3 = C.Lantern, BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 48), LayoutOrder = i, Parent = list })
		local bar = Util.new("Frame", { BackgroundColor3 = C.Lantern, BorderSizePixel = 0, Size = UDim2.new(0, 2, 1, 0), Visible = false, Parent = b })
		Util.icon(t[1], 19, C.Bone200, { Position = UDim2.fromOffset(16, 14), Parent = b })
		local label = Util.display(t[2], 15, C.Bone200, { Position = UDim2.fromOffset(48, 13), Parent = b })
		Util.selectable(b)
		b.Activated:Connect(function()
			tab = t[2]
			SettingsMenu.Refresh(ctx)
		end)
		ui.tabs[t[2]] = { b = b, bar = bar, label = label }
	end
	ui.rows = Util.panel({ Name = "Rows", Position = UDim2.fromOffset(268, 0), Size = UDim2.new(1, -268 - 458, 1, 0), Parent = content })
	Util.padding(18, 18, 18, 18, ui.rows)
	ui.preview = Util.panel({ Name = "Preview", AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), Size = UDim2.new(0, 430, 1, 0), Parent = content })
	Util.padding(22, 22, 22, 22, ui.preview)
	Input.Changed:Connect(function()
		if ui.preview.Parent then
			SettingsMenu._preview(ctx)
		end
	end)
end

local function row(parent, order, label, desc, focus)
	local r = Util.new("Frame", { Name = "Row_" .. label, BackgroundColor3 = C.Lantern, BackgroundTransparency = focus and 0.93 or 1, Size = UDim2.new(1, 0, 0, desc and 82 or 64), LayoutOrder = order, Parent = parent })
	Util.corner(5, r)
	Util.new("UIStroke", { Color = C.Lantern, Thickness = 1, Transparency = focus and 0.5 or 1, Parent = r })
	Util.new("Frame", { AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 1), BackgroundColor3 = C.Line, BackgroundTransparency = Theme.Line.Faint, BorderSizePixel = 0, Parent = r })
	Util.text({ Text = label, FontFace = Theme.Fonts.UIBold, TextSize = 15, TextColor3 = C.Bone50, Position = UDim2.fromOffset(20, desc and 16 or 22), Parent = r })
	if desc then
		Util.text({ Text = desc, TextSize = 12, TextColor3 = C.Ash300, TextWrapped = true, AutomaticSize = Enum.AutomaticSize.None, Size = UDim2.new(1, -460, 0, 34), TextYAlignment = Enum.TextYAlignment.Top, Position = UDim2.fromOffset(20, 40), Parent = r })
	end
	local ctrl = Util.new("Frame", { Name = "Control", BackgroundTransparency = 1, AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, -20, 0.5, 0), Size = UDim2.fromOffset(420, 34), Parent = r })
	return ctrl
end

local function rightAlign(control)
	control.AnchorPoint = Vector2.new(1, 0.5)
	control.Position = UDim2.new(1, 0, 0.5, 0)
	return control
end

function SettingsMenu.Refresh(ctx)
	if not ui.rows then
		return
	end
	SettingsMenu.Subtitle = tab
	for name, t in pairs(ui.tabs) do
		local on = (name == tab)
		t.bar.Visible = on
		t.b.BackgroundTransparency = on and 0.9 or 1
		t.label.TextColor3 = on and C.Bone50 or C.Bone200
	end
	Util.clear(ui.rows, true)
	local D = ctx.DataProvider
	local s = D.Get("Settings")
	local function set(k)
		return function(v)
			D.SetSetting(k, v)
		end
	end
	local holder = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = ui.rows })
	Util.list(Enum.FillDirection.Vertical, 4, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, holder)
	if tab == "Interface" then
		local c1 = row(holder, 1, "Control hints", "Shows the buttons for what you can do right now: combat moves with a weapon out, interact only next to something you can use. Hints never point at secrets.", true)
		ui.first = rightAlign(toggle(c1, s.ControlHints, set("ControlHints")))
		local c2 = row(holder, 2, "Hint glyphs", "Auto follows the last device you touched: keyboard, gamepad or touch.")
		rightAlign(segmented(c2, { { "Auto", "Auto" }, { "KeyboardMouse", "Keyboard" }, { "Gamepad", "Gamepad" }, { "Touch", "Touch" } }, s.HintGlyphs, set("HintGlyphs")))
		local c3 = row(holder, 3, "Hint detail", "Full lists every action; Minimal shows only context actions such as Interact or Break Free.")
		rightAlign(segmented(c3, { { "Full", "Full" }, { "Minimal", "Minimal" } }, s.HintDetail, set("HintDetail")))
		local c4 = row(holder, 4, "Show new journal lines on screen", "The line fades in once at the side of the screen. The journal is never a map.")
		rightAlign(toggle(c4, s.JournalToasts, set("JournalToasts")))
		local c5 = row(holder, 5, "Menu bar")
		rightAlign(segmented(c5, { { "Always", "Always visible" }, { "FadeInCombat", "Fade in combat" } }, s.MenuBar, set("MenuBar")))
		local c6 = row(holder, 6, "Big numbers")
		rightAlign(segmented(c6, { { "Short", "12.5K" }, { "Full", "12,500" } }, s.BigNumbers, set("BigNumbers")))
		local c7 = row(holder, 7, "Damage numbers")
		rightAlign(toggle(c7, s.DamageNumbers, set("DamageNumbers")))
		local c8 = row(holder, 8, "HUD scale", "Phones get bigger buttons automatically; consoles get a little extra for TV distance.")
		rightAlign(segmented(c8, { { 0.85, "85%" }, { 1, "100%" }, { 1.15, "115%" }, { 1.3, "130%" } }, s.HudScale, set("HudScale")))
	elseif tab == "Controls" then
		local c1 = row(holder, 1, "Controls map", "Keyboard, gamepad and touch bindings live in Input.Actions (Input.lua). The README lists them all.")
		ui.first = rightAlign(Util.button("Show hints now", "secondary", { Size = UDim2.fromOffset(200, 34), TextSize = 13, Parent = c1 }, function()
			D.SetSetting("ControlHints", true)
			ctx.Toast("Control hints on")
		end))
		for i, a in ipairs({ "LightAttack", "Heavy", "Block", "Sidestep", "Grab", "LockOn", "Interact", "Ultimate" }) do
			local def = Input.Actions[a]
			local c = row(holder, 1 + i, def.label)
			local g = Input.Glyph(a, 26)
			rightAlign(g).Parent = c
		end
	else
		local c1 = row(holder, 1, tab, "Hook these to your game's own settings. The UI only stores Interface options in DataProvider.Settings.")
		ui.first = rightAlign(toggle(c1, true, function()
			ctx.Toast(tab .. ": connect to your settings service")
		end))
	end
	local actions = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(1, 1), Position = UDim2.fromScale(1, 1), Size = UDim2.fromOffset(420, 44), Parent = ui.rows })
	Util.list(Enum.FillDirection.Horizontal, 12, Enum.HorizontalAlignment.Right, Enum.VerticalAlignment.Center, actions)
	Util.button("Restore defaults", "ghost", { Size = UDim2.fromOffset(200, 42), LayoutOrder = 1, Parent = actions }, function()
		D.SetSetting("ControlHints", true)
		D.SetSetting("HintGlyphs", "Auto")
		D.SetSetting("HintDetail", "Full")
		D.SetSetting("JournalToasts", true)
		D.SetSetting("BigNumbers", "Short")
		D.SetSetting("DamageNumbers", true)
		D.SetSetting("HudScale", 1)
		ctx.Toast("Defaults restored")
	end)
	SettingsMenu._preview(ctx)
end

-- live preview of the three glyph styles, highlighting the one in use
function SettingsMenu._preview(ctx)
	local p = ui.preview
	Util.clear(p, true)
	local col = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = p })
	Util.list(Enum.FillDirection.Vertical, 14, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, col)
	Util.display("Hint preview", 15, C.Bone100, { Wide = true, LayoutOrder = 0, Parent = col })
	for i, mode in ipairs({ "KeyboardMouse", "Gamepad", "Touch" }) do
		local active = (Input.Mode == mode)
		local card = Util.new("Frame", { BackgroundColor3 = C.Black, BackgroundTransparency = 0.75, Size = UDim2.new(1, 0, 0, 140), LayoutOrder = i, Parent = col })
		Util.corner(5, card)
		Util.new("UIStroke", { Color = active and C.Lantern or C.Line, Thickness = 1, Transparency = active and 0.5 or Theme.Line.Normal, Parent = card })
		Util.padding(16, 12, 16, 12, card)
		Util.caption(mode == "KeyboardMouse" and "Keyboard & mouse" or mode, active and C.Lantern or C.Ash300, { TextSize = 9, Parent = card })
		if active then
			Util.caption("Active now", C.Lantern, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), TextSize = 8, Parent = card })
		end
		for j, a in ipairs({ "LightAttack", "Block", "Interact" }) do
			local r = Util.new("Frame", { BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 16 + (j - 1) * 36), Size = UDim2.new(1, 0, 0, 32), Parent = card })
			Util.text({ Text = (a == "Block") and "Block \194\183 tap to parry" or Input.Actions[a].label, FontFace = Theme.Fonts.UISemi, TextSize = 13, TextColor3 = C.Bone100, Position = UDim2.fromOffset(0, 8), Parent = r })
			local g = Input.Glyph(a, 24, mode)
			g.AnchorPoint = Vector2.new(1, 0.5)
			g.Position = UDim2.new(1, 0, 0.5, 0)
			g.Parent = r
		end
	end
	Util.text({ Text = "Gamepad glyphs come from Roblox at runtime (UserInputService:GetImageForKeyCode), so they match the controller in your hands.", TextSize = 11, TextColor3 = C.Ash400, TextWrapped = true, AutomaticSize = Enum.AutomaticSize.None, Size = UDim2.new(1, 0, 0, 44), AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Parent = p })
end

function SettingsMenu.FirstSelection()
	return ui.first
end

function SettingsMenu.Hints(mode)
	return {}
end

return SettingsMenu
