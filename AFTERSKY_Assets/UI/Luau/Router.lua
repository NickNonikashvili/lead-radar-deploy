--[[
	AFTERSKY UI · Router
	Opens, closes and switches menus. Every menu is reachable from:
	  - the HUD menu bar (click / tap)
	  - its keybind on keyboard (I P K N Y J B U O)
	  - the gamepad menu wheel (Select), then the tab bar (L1 / R1)
	Inside a menu: Q / E or L1 / R1 switch tabs, B / Backspace closes, the same key closes.

	Menu module contract (see Menus/*):
	  Menu.Id, Menu.Title, Menu.Subtitle, Menu.Action (Input action of its keybind)
	  Menu.Build(content, ctx)      once, the first time it opens
	  Menu.Refresh(ctx)             on open and whenever its data changes
	  Menu.Hints(mode)              footer hints: { { "ActionId" or spec, "Label" }, ... }
	  Menu.DataKeys                 DataProvider keys that trigger Refresh
	  Menu.FirstSelection()         optional: GuiObject to focus on gamepad
	  Menu.HeaderRight(holder, ctx) optional
]]

local Players = game:GetService("Players")
local ContextActionService = game:GetService("ContextActionService")
local GuiService = game:GetService("GuiService")
local Lighting = game:GetService("Lighting")

local Theme = require(script.Parent.Theme)
local Util = require(script.Parent.Util)
local Input = require(script.Parent.Input)
local NumberFormat = require(script.Parent.NumberFormat)

local C = Theme.Colors
local Router = {}
Router.Order = { "inventory", "stats", "skills", "constellations", "titles", "journal", "shop", "forge", "settings" }
Router.Menus = {}
Router.Current = nil
Router.Built = {}

local gui, canvas, uiScale, tabsRow, titleLabel, subLabel, headerRight, content, footer, footerHints, closeHint, toast, blur, wheel
local tabButtons = {}
local contentFrames = {}

-- ------------------------------------------------------------------ build
function Router.Start(ctx, menus)
	Router.ctx = ctx
	ctx.Router = Router
	ctx.Toast = Router.Toast
	for id, m in pairs(menus) do
		Router.Menus[id] = m
	end
	local playerGui = Players.LocalPlayer:WaitForChild("PlayerGui")
	gui = Util.new("ScreenGui", { Name = "AFTERSKY_Menus", ResetOnSpawn = false, IgnoreGuiInset = true, ZIndexBehavior = Enum.ZIndexBehavior.Sibling, DisplayOrder = 20, Enabled = false, Parent = playerGui })
	local back = Util.new("Frame", { Name = "Backdrop", BackgroundColor3 = Color3.fromRGB(6, 7, 8), BackgroundTransparency = 0.3, Size = UDim2.fromScale(1, 1), Parent = gui })
	Util.new("UIGradient", { Rotation = 90, Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.5), NumberSequenceKeypoint.new(1, 0.1) }), Parent = back })
	local root = Util.new("Frame", { Name = "Root", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = gui })
	uiScale = Util.new("UIScale", { Parent = root })
	canvas = Util.new("Frame", { Name = "Canvas", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = root })

	-- top bar with tabs
	local top = Util.new("Frame", { Name = "TopBar", BackgroundColor3 = Color3.fromRGB(8, 9, 11), BackgroundTransparency = 0.2, BorderSizePixel = 0, Size = UDim2.new(1, 0, 0, 74), Parent = canvas })
	Util.new("Frame", { Name = "Line", AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 1), BackgroundColor3 = C.Line, BackgroundTransparency = Theme.Line.Faint, BorderSizePixel = 0, Parent = top })
	tabsRow = Util.new("Frame", { Name = "Tabs", BackgroundTransparency = 1, Position = UDim2.fromOffset(40, 0), Size = UDim2.new(0, 0, 1, 0), AutomaticSize = Enum.AutomaticSize.X, Parent = top })
	Util.list(Enum.FillDirection.Horizontal, 4, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, tabsRow)
	Router._currency = Util.new("Frame", { Name = "Currency", BackgroundTransparency = 1, AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, -40, 0.5, 0), Size = UDim2.fromOffset(0, 40), AutomaticSize = Enum.AutomaticSize.X, Parent = top })
	Util.list(Enum.FillDirection.Horizontal, 8, Enum.HorizontalAlignment.Right, Enum.VerticalAlignment.Center, Router._currency)

	titleLabel = Util.display("", 40, C.Bone50, { Name = "Title", Position = UDim2.fromOffset(64, 100), Wide = true, Parent = canvas })
	subLabel = Util.caption("", C.Ash300, { Name = "Subtitle", Position = UDim2.fromOffset(64, 156), Parent = canvas })
	headerRight = Util.new("Frame", { Name = "HeaderRight", BackgroundTransparency = 1, AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -64, 0, 98), Size = UDim2.fromOffset(0, 60), AutomaticSize = Enum.AutomaticSize.X, Parent = canvas })
	content = Util.new("Frame", { Name = "Content", BackgroundTransparency = 1, Position = UDim2.fromOffset(64, 182), Size = UDim2.new(1, -128, 1, -182 - 76), Parent = canvas })

	footer = Util.new("Frame", { Name = "Footer", BackgroundColor3 = Color3.fromRGB(8, 9, 11), BackgroundTransparency = 0.28, BorderSizePixel = 0, AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 58), Parent = canvas })
	Util.new("Frame", { Name = "Line", Size = UDim2.new(1, 0, 0, 1), BackgroundColor3 = C.Line, BackgroundTransparency = Theme.Line.Faint, BorderSizePixel = 0, Parent = footer })
	footerHints = Util.new("Frame", { Name = "Hints", BackgroundTransparency = 1, Position = UDim2.fromOffset(64, 0), Size = UDim2.new(0, 0, 1, 0), AutomaticSize = Enum.AutomaticSize.X, Parent = footer })
	Util.list(Enum.FillDirection.Horizontal, 22, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, footerHints)
	closeHint = Util.new("TextButton", { Name = "Close", AutoButtonColor = false, Text = "", BackgroundTransparency = 1, AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -64, 0, 0), Size = UDim2.new(0, 0, 1, 0), AutomaticSize = Enum.AutomaticSize.X, Parent = footer })
	Util.list(Enum.FillDirection.Horizontal, 8, Enum.HorizontalAlignment.Right, Enum.VerticalAlignment.Center, closeHint)
	closeHint.Activated:Connect(function()
		Router.Close()
	end)

	toast = Util.new("TextLabel", { Name = "Toast", BackgroundColor3 = C.Ash950, BackgroundTransparency = 0.1, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 96), Size = UDim2.fromOffset(0, 36), AutomaticSize = Enum.AutomaticSize.X, FontFace = Theme.Fonts.UISemi, TextSize = 14, TextColor3 = C.Bone50, Text = "", Visible = false, ZIndex = 50, Parent = canvas })
	Util.corner(4, toast)
	Util.padding(16, 0, 16, 0, toast)
	Router._toastStroke = Util.stroke(C.Lantern, 1, 0.4, toast)

	Router._buildTabs()
	Router._buildWheel()
	Router._bindGlobalKeys()

	gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(Router._layout)
	Input.Changed:Connect(function()
		Router._buildTabs()
		Router._refreshChrome()
		Router._layout()
	end)
	ctx.DataProvider.Changed:Connect(function(key)
		if key == "Currency" then
			Router._refreshCurrency()
		end
		local m = Router.Current and Router.Menus[Router.Current]
		if m and m.DataKeys then
			for _, k in ipairs(m.DataKeys) do
				if k == key then
					m.Refresh(ctx)
					break
				end
			end
		end
	end)
	pcall(function()
		GuiService.AutoSelectGuiEnabled = false -- frees Select for the menu wheel
	end)
	Router._layout()
	Router._refreshCurrency()
	return Router
end

function Router._layout()
	local vp = gui.AbsoluteSize
	if vp.X < 2 then
		return
	end
	local s = vp.Y / Theme.Reference.Y
	if Input.Mode == "Touch" then
		s = s * 1.12
	end
	-- menus are designed for 1920 wide; on narrow screens shrink to fit the width instead
	s = math.min(s, vp.X / 1700)
	s = math.clamp(s * (Theme.Scale.User or 1), 0.45, 1.6)
	uiScale.Scale = s
	canvas.Size = UDim2.fromOffset(vp.X / s, vp.Y / s)
end

function Router._buildTabs()
	Util.clear(tabsRow, true)
	tabButtons = {}
	local mode = Input.Mode
	local prev = Input.Glyph("PrevTab", 24)
	prev.LayoutOrder = 0
	prev.Parent = tabsRow
	for i, id in ipairs(Router.Order) do
		local m = Router.Menus[id]
		if m then
			local b = Util.new("TextButton", { Name = "Tab_" .. id, AutoButtonColor = false, Text = "", BackgroundTransparency = 1, Size = UDim2.new(0, 0, 1, 0), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = i, Parent = tabsRow })
			Util.padding(12, 0, 12, 0, b)
			Util.list(Enum.FillDirection.Horizontal, 8, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, b)
			local icon = Util.icon(id, 18, C.Ash400, { LayoutOrder = 1, Parent = b })
			local label = Util.display(m.Title, 14, C.Ash400, { LayoutOrder = 2, Parent = b })
			if mode == "KeyboardMouse" and m.Action then
				local g = Input.Glyph(m.Action, 18)
				g.LayoutOrder = 3
				g.Parent = b
			end
			local underline = Util.new("Frame", { Name = "Underline", AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.fromScale(0.5, 1), Size = UDim2.new(1, -24, 0, 2), BackgroundColor3 = C.Lantern, BorderSizePixel = 0, Visible = false, Parent = b })
			Util.new("UIStroke", { Color = C.Lantern, Thickness = 2, Transparency = 0.7, Parent = underline })
			Util.selectable(b, function(on)
				if Router.Current ~= id then
					label.TextColor3 = on and C.Bone100 or C.Ash400
				end
			end)
			b.Activated:Connect(function()
				Router.Open(id)
			end)
			tabButtons[id] = { button = b, icon = icon, label = label, underline = underline }
		end
	end
	local nxt = Input.Glyph("NextTab", 24)
	nxt.LayoutOrder = 100
	nxt.Parent = tabsRow
	-- explicit gamepad neighbours along the tab bar
	local prevB = nil
	for _, id in ipairs(Router.Order) do
		local t = tabButtons[id]
		if t then
			if prevB then
				t.button.NextSelectionLeft = prevB
				prevB.NextSelectionRight = t.button
			end
			prevB = t.button
		end
	end
	Router._highlightTab()
end

function Router._highlightTab()
	for id, t in pairs(tabButtons) do
		local on = (id == Router.Current)
		t.underline.Visible = on
		t.label.TextColor3 = on and C.Bone50 or C.Ash400
		if t.icon:IsA("ImageLabel") then
			t.icon.ImageColor3 = on and C.Lantern or C.Ash400
		else
			t.icon.TextColor3 = on and C.Lantern or C.Ash400
		end
	end
end

function Router._refreshCurrency()
	if not Router._currency then
		return
	end
	Util.clear(Router._currency, true)
	local cur = Router.ctx.DataProvider.Get("Currency")
	Util.icon("stardust", 20, C.StarDust, { LayoutOrder = 1, Parent = Router._currency })
	Util.number(NumberFormat.big(cur.Carried), 20, C.Bone50, { LayoutOrder = 2, Parent = Router._currency })
	Util.caption("Carried", C.Ash400, { LayoutOrder = 3, TextSize = 9, Parent = Router._currency })
	Util.new("Frame", { BackgroundColor3 = C.Line, BackgroundTransparency = 0.8, BorderSizePixel = 0, Size = UDim2.fromOffset(1, 28), LayoutOrder = 4, Parent = Router._currency })
	Util.icon("haven", 15, C.Lantern, { LayoutOrder = 5, Parent = Router._currency })
	Util.number(NumberFormat.big(cur.Banked), 16, C.Bone100, { LayoutOrder = 6, Parent = Router._currency })
	Util.caption("Banked", C.Ash400, { LayoutOrder = 7, TextSize = 9, Parent = Router._currency })
end

function Router._refreshChrome()
	local m = Router.Current and Router.Menus[Router.Current]
	if not m then
		return
	end
	titleLabel.Text = Util.track(m.HeaderTitle or m.Title, true)
	subLabel.Text = Util.track(m.Subtitle or "")
	subLabel.Position = UDim2.fromOffset(64 + titleLabel.AbsoluteSize.X / math.max(uiScale.Scale, 0.01) + 22, 128)
	Util.clear(headerRight, true)
	if m.HeaderRight then
		m.HeaderRight(headerRight, Router.ctx)
	end
	Util.clear(footerHints, true)
	local hints = m.Hints and m.Hints(Input.Mode) or {}
	table.insert(hints, 1, { "Confirm", "Select" })
	for i, h in ipairs(hints) do
		local row = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(0, 0, 1, 0), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = i, Parent = footerHints })
		Util.list(Enum.FillDirection.Horizontal, 8, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, row)
		local g = Input.Glyph(h[1], 24)
		g.LayoutOrder = 1
		g.Parent = row
		Util.text({ Text = h[2], FontFace = Theme.Fonts.UISemi, TextSize = 13, TextColor3 = C.Bone100, LayoutOrder = 2, Parent = row })
	end
	Util.clear(closeHint, true)
	local spec = (Input.Mode == "Gamepad") and "Back" or (m.Action or "Back")
	local g = Input.Glyph(spec, 24)
	g.LayoutOrder = 1
	g.Parent = closeHint
	Util.text({ Text = "Close", FontFace = Theme.Fonts.UISemi, TextSize = 13, TextColor3 = C.Bone100, LayoutOrder = 2, Parent = closeHint })
end

-- ------------------------------------------------------------------ open / close
function Router.IsOpen()
	return Router.Current ~= nil
end

function Router.Open(id)
	local m = Router.Menus[id]
	if not m then
		return
	end
	Router.CloseWheel()
	local wasOpen = Router.Current ~= nil
	if Router.Current and Router.Current ~= id then
		local old = Router.Menus[Router.Current]
		if old.OnClose then
			old.OnClose(Router.ctx)
		end
		if contentFrames[Router.Current] then
			contentFrames[Router.Current].Visible = false
		end
	end
	Router.Current = id
	if not Router.Built[id] then
		local frame = Util.new("Frame", { Name = "Menu_" .. id, BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = content })
		contentFrames[id] = frame
		m.Build(frame, Router.ctx)
		Router.Built[id] = true
	end
	contentFrames[id].Visible = true
	m.Refresh(Router.ctx)
	if m.OnOpen then
		m.OnOpen(Router.ctx)
	end
	gui.Enabled = true
	if Router.ctx.HUD and Router.ctx.HUD.Gui then
		Router.ctx.HUD.Gui.Enabled = false
	end
	if not wasOpen then
		blur = Util.new("BlurEffect", { Name = "AFTERSKY_MenuBlur", Size = 0, Parent = Lighting })
		Util.tween(blur, Theme.Motion.Normal, { Size = 18 })
		Router._bindMenuKeys()
	end
	Router._highlightTab()
	Router._refreshChrome()
	task.defer(Router._refreshChrome) -- title width is known after one frame
	if Input.Mode == "Gamepad" then
		local first = m.FirstSelection and m.FirstSelection()
		if first then
			GuiService.SelectedObject = first
		else
			pcall(function()
				GuiService:Select(contentFrames[id])
			end)
		end
	end
end

function Router.Close()
	if not Router.Current then
		return
	end
	local m = Router.Menus[Router.Current]
	if m.OnClose then
		m.OnClose(Router.ctx)
	end
	if contentFrames[Router.Current] then
		contentFrames[Router.Current].Visible = false
	end
	Router.Current = nil
	gui.Enabled = false
	if Router.ctx.HUD and Router.ctx.HUD.Gui then
		Router.ctx.HUD.Gui.Enabled = true
	end
	if blur then
		blur:Destroy()
		blur = nil
	end
	GuiService.SelectedObject = nil
	Router._unbindMenuKeys()
end

function Router.Toggle(id)
	if Router.Current == id then
		Router.Close()
	else
		Router.Open(id)
	end
end

function Router.Step(dir)
	local idx = 1
	for i, id in ipairs(Router.Order) do
		if id == Router.Current then
			idx = i
		end
	end
	idx = ((idx - 1 + dir) % #Router.Order) + 1
	Router.Open(Router.Order[idx])
end

function Router.Toast(text, ok)
	if not toast then
		return
	end
	toast.Text = text
	toast.TextColor3 = (ok == false) and C.Hostile or C.Bone50
	Router._toastStroke.Color = (ok == false) and C.Bad or C.Lantern
	toast.Visible = true
	toast.TextTransparency = 0
	toast.BackgroundTransparency = 0.1
	local stamp = os.clock()
	Router._toastStamp = stamp
	task.delay(2.4, function()
		if Router._toastStamp == stamp then
			Util.tween(toast, Theme.Motion.Slow, { TextTransparency = 1, BackgroundTransparency = 1 })
			task.wait(0.5)
			if Router._toastStamp == stamp then
				toast.Visible = false
			end
		end
	end)
	-- toasts also show while the HUD is up (e.g. a result from the wheel)
	if not gui.Enabled and Router.ctx.HUD and Router.ctx.HUD.Toast then
		Router.ctx.HUD.Toast(text, ok)
	end
end

-- ------------------------------------------------------------------ gamepad menu wheel (radial)
function Router._buildWheel()
	wheel = Util.new("Frame", { Name = "MenuWheel", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(640, 640), Visible = false, Parent = canvas })
	local disc = Util.new("Frame", { Name = "Disc", BackgroundColor3 = C.Ash950, BackgroundTransparency = 0.25, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(600, 600), Parent = wheel })
	Util.corner(UDim.new(0.5, 0), disc)
	Util.stroke(C.Line, 1, Theme.Line.Faint, disc)
	local centre = Util.display("Menu", 22, C.Bone50, { Name = "Centre", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), TextXAlignment = Enum.TextXAlignment.Center, Wide = true, Parent = wheel })
	Router._wheelCentre = centre
	local buttons = {}
	for i, id in ipairs(Router.Order) do
		local m = Router.Menus[id]
		local a = math.rad(-90 + (i - 1) * (360 / #Router.Order))
		local b = Util.new("TextButton", { Name = "Wheel_" .. id, AutoButtonColor = false, Text = "", BackgroundColor3 = C.Ash900, BackgroundTransparency = 0.1, AnchorPoint = Vector2.new(0.5, 0.5),
			Position = UDim2.new(0.5, math.cos(a) * 225, 0.5, math.sin(a) * 225), Size = UDim2.fromOffset(92, 92), Parent = wheel })
		Util.corner(UDim.new(0.5, 0), b)
		local stroke = Util.stroke(C.Line, 1.5, Theme.Line.Normal, b)
		Util.icon(id, 34, C.Bone100, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.42), Parent = b })
		Util.caption(m and m.Title or id, C.Ash300, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0.66, 0), TextSize = 9, TextXAlignment = Enum.TextXAlignment.Center, Parent = b })
		Util.selectable(b, function(on)
			stroke.Color = on and C.Lantern or C.Line
			stroke.Transparency = on and 0 or Theme.Line.Normal
			if on then
				centre.Text = Util.track(m and m.Title or id, true)
			end
		end)
		b.Activated:Connect(function()
			Router.Open(id)
		end)
		buttons[i] = b
	end
	for i, b in ipairs(buttons) do
		local nextB = buttons[(i % #buttons) + 1]
		local prevB = buttons[((i - 2) % #buttons) + 1]
		b.NextSelectionRight = nextB
		b.NextSelectionDown = nextB
		b.NextSelectionLeft = prevB
		b.NextSelectionUp = prevB
	end
	Router._wheelButtons = buttons
end

function Router.OpenWheel()
	if Router.Current then
		Router.Close()
	end
	gui.Enabled = true
	for _, ch in ipairs(canvas:GetChildren()) do
		if ch ~= wheel and ch:IsA("GuiObject") then
			ch.Visible = false
		end
	end
	wheel.Visible = true
	GuiService.SelectedObject = Router._wheelButtons[1]
	Router._bindMenuKeys()
end

function Router.CloseWheel()
	if not wheel or not wheel.Visible then
		return
	end
	wheel.Visible = false
	for _, ch in ipairs(canvas:GetChildren()) do
		if ch ~= wheel and ch:IsA("GuiObject") and ch.Name ~= "Toast" then
			ch.Visible = true
		end
	end
	if not Router.Current then
		gui.Enabled = false
		GuiService.SelectedObject = nil
		Router._unbindMenuKeys()
	end
end

-- ------------------------------------------------------------------ input bindings
local MENU_KEYS = {
	inventory = Enum.KeyCode.I, stats = Enum.KeyCode.P, skills = Enum.KeyCode.K, constellations = Enum.KeyCode.N,
	titles = Enum.KeyCode.Y, journal = Enum.KeyCode.J, shop = Enum.KeyCode.B, forge = Enum.KeyCode.U, settings = Enum.KeyCode.O,
}

function Router._bindGlobalKeys()
	for id, key in pairs(MENU_KEYS) do
		ContextActionService:BindActionAtPriority("AFTERSKY_Menu_" .. id, function(_, state)
			if state == Enum.UserInputState.Begin then
				Router.Toggle(id)
			end
			return Enum.ContextActionResult.Sink
		end, false, 2000, key)
	end
	ContextActionService:BindActionAtPriority("AFTERSKY_MenuWheel", function(_, state)
		if state == Enum.UserInputState.Begin then
			if wheel.Visible then
				Router.CloseWheel()
			elseif Router.Current then
				Router.Close()
			else
				Router.OpenWheel()
			end
		end
		return Enum.ContextActionResult.Sink
	end, false, 2000, Enum.KeyCode.ButtonSelect)
end

function Router._bindMenuKeys()
	ContextActionService:BindActionAtPriority("AFTERSKY_MenuPrev", function(_, state)
		if state == Enum.UserInputState.Begin and Router.Current then
			Router.Step(-1)
		end
		return Enum.ContextActionResult.Sink
	end, false, 3000, Enum.KeyCode.Q, Enum.KeyCode.ButtonL1)
	ContextActionService:BindActionAtPriority("AFTERSKY_MenuNext", function(_, state)
		if state == Enum.UserInputState.Begin and Router.Current then
			Router.Step(1)
		end
		return Enum.ContextActionResult.Sink
	end, false, 3000, Enum.KeyCode.E, Enum.KeyCode.ButtonR1)
	ContextActionService:BindActionAtPriority("AFTERSKY_MenuBack", function(_, state)
		if state == Enum.UserInputState.Begin then
			if wheel.Visible then
				Router.CloseWheel()
			else
				Router.Close()
			end
		end
		return Enum.ContextActionResult.Sink
	end, false, 3000, Enum.KeyCode.ButtonB, Enum.KeyCode.Backspace)
end

function Router._unbindMenuKeys()
	ContextActionService:UnbindAction("AFTERSKY_MenuPrev")
	ContextActionService:UnbindAction("AFTERSKY_MenuNext")
	ContextActionService:UnbindAction("AFTERSKY_MenuBack")
end

return Router
