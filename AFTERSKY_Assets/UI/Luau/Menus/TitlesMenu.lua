--[[
	AFTERSKY UI · TitlesMenu (GDD section 8)
	1 slot at the start, a 2nd at Lv 500, a 3rd at Lv 5,000. Swapped at any campfire. Each equipped title
	gives its buff; the first one shows under your name. Secret titles are a blank line until earned
	(the server only sends how many exist).
]]

local Modules = script.Parent.Parent
local Theme = require(Modules.Theme)
local Util = require(Modules.Util)
local NumberFormat = require(Modules.NumberFormat)

local C = Theme.Colors
local TitlesMenu = {
	Id = "titles", Title = "Titles", Action = "Titles",
	Subtitle = "1 slot \194\183 2nd at Lv 500 \194\183 3rd at Lv 5,000",
	DataKeys = { "Titles", "Player" },
}

local ui = {}
local category = "All"
local selectedId = nil
local CATS = { "All", "Level", "Combat", "PvP", "Constellation", "Story & Economy", "Secret" }

function TitlesMenu.Build(content, ctx)
	local left = Util.new("Frame", { Name = "Left", BackgroundTransparency = 1, Size = UDim2.new(0, 420, 1, 0), Parent = content })
	local tag = Util.panel({ Name = "NameTag", Size = UDim2.new(1, 0, 0, 200), Parent = left })
	tag.BackgroundColor3 = Color3.fromRGB(24, 20, 16)
	Util.caption("Name tag preview", C.Ash300, { Position = UDim2.fromOffset(16, 14), TextSize = 9, Parent = tag })
	ui.tagLevel = Util.number("", 12, C.Bone200, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 58), TextXAlignment = Enum.TextXAlignment.Center, Parent = tag })
	ui.tagName = Util.display("", 26, C.White, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 76), TextXAlignment = Enum.TextXAlignment.Center, Wide = true, Parent = tag })
	ui.tagTitle = Util.text({ Text = "", FontFace = Theme.Fonts.Lore, TextSize = 15, TextColor3 = Color3.fromRGB(255, 217, 160), AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 112), TextXAlignment = Enum.TextXAlignment.Center, Parent = tag })
	local eq = Util.panel({ Name = "Equipped", Position = UDim2.fromOffset(0, 216), Size = UDim2.new(1, 0, 0, 330), Parent = left })
	Util.padding(18, 16, 18, 16, eq)
	Util.display("Equipped", 15, C.Bone100, { Wide = true, Parent = eq })
	ui.slots = Util.new("Frame", { BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 32), Size = UDim2.new(1, 0, 1, -60), Parent = eq })
	Util.list(Enum.FillDirection.Vertical, 10, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, ui.slots)
	ui.campfire = Util.text({ Text = "", FontFace = Theme.Fonts.UISemi, TextSize = 12, TextColor3 = C.Good, AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Parent = eq })
	ui.sel = Util.panel({ Name = "Selected", Position = UDim2.fromOffset(0, 562), Size = UDim2.new(1, 0, 1, -562), Parent = left })
	Util.padding(18, 16, 18, 16, ui.sel)

	local right = Util.panel({ Name = "List", Position = UDim2.fromOffset(448, 0), Size = UDim2.new(1, -448, 1, 0), Parent = content })
	Util.padding(24, 22, 24, 22, right)
	local chips = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 28), Parent = right })
	Util.list(Enum.FillDirection.Horizontal, 6, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, chips)
	ui.chips = {}
	for i, cat in ipairs(CATS) do
		local b = Util.button(cat, "secondary", { Size = UDim2.fromOffset(0, 26), AutomaticSize = Enum.AutomaticSize.X, TextSize = 11, LayoutOrder = i, Parent = chips }, function()
			category = cat
			TitlesMenu.Refresh(ctx)
		end)
		Util.padding(10, 0, 10, 0, b)
		ui.chips[cat] = b
	end
	ui.earned = Util.number("", 14, C.Bone50, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, 4), RichText = true, Parent = right })
	local header = Util.new("Frame", { BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 44), Size = UDim2.new(1, 0, 0, 18), Parent = right })
	Util.caption("Title", C.Ash400, { Position = UDim2.fromOffset(16, 0), TextSize = 9, Parent = header })
	Util.caption("How to earn it", C.Ash400, { Position = UDim2.fromOffset(262, 0), TextSize = 9, Parent = header })
	Util.caption("Buff when equipped", C.Ash400, { Position = UDim2.fromOffset(590, 0), TextSize = 9, Parent = header })
	Util.caption("Status", C.Ash400, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -16, 0, 0), TextSize = 9, Parent = header })
	ui.list = Util.new("ScrollingFrame", { BackgroundTransparency = 1, BorderSizePixel = 0, Position = UDim2.fromOffset(0, 68), Size = UDim2.new(1, 0, 1, -98), CanvasSize = UDim2.new(0, 0, 0, 0), AutomaticCanvasSize = Enum.AutomaticSize.Y, ScrollBarThickness = 3, ScrollBarImageColor3 = C.Ash500, Parent = right })
	Util.list(Enum.FillDirection.Vertical, 0, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, ui.list)
	Util.text({ Text = "Secret titles stay a blank line until you earn them.", TextSize = 12, TextColor3 = C.Ash400, AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Parent = right })
end

local function find(t, id)
	for _, x in ipairs(t.List) do
		if x.Id == id then
			return x
		end
	end
	return nil
end

function TitlesMenu.Refresh(ctx)
	if not ui.list then
		return
	end
	local D = ctx.DataProvider
	local t = D.Get("Titles")
	local p = D.Get("Player")
	ui.tagLevel.Text = "Lv " .. NumberFormat.commas(p.Level)
	ui.tagName.Text = Util.track(p.Name, true)
	local first = t.Slots[1] and find(t, t.Slots[1])
	ui.tagTitle.Text = first and first.Name or ""
	ui.campfire.Text = p.AtCampfire and "\226\156\147 At a campfire: titles can be swapped" or "Swap titles at any campfire"
	ui.campfire.TextColor3 = p.AtCampfire and C.Good or C.Ash400
	-- slots
	Util.clear(ui.slots, true)
	for i, lv in ipairs(t.SlotLevels) do
		local unlocked = p.Level >= lv
		local x = t.Slots[i] and find(t, t.Slots[i])
		local f = Util.new("Frame", { BackgroundColor3 = C.Lantern, BackgroundTransparency = (unlocked and x) and 0.95 or 1, Size = UDim2.new(1, 0, 0, 64), LayoutOrder = i, Parent = ui.slots })
		Util.corner(5, f)
		Util.new("UIStroke", { Color = (unlocked and x) and C.Lantern or C.Line, Thickness = 1, Transparency = (unlocked and x) and 0.55 or Theme.Line.Normal, Parent = f })
		Util.number(tostring(i), 22, unlocked and C.Lantern or C.Ash500, { Position = UDim2.fromOffset(16, 16), Parent = f })
		if unlocked then
			Util.display(x and x.Name or "Empty", 15, x and C.Bone50 or C.Ash400, { Position = UDim2.fromOffset(48, 12), Parent = f })
			Util.text({ Text = x and x.Buff or "Equip a title from the list", TextSize = 12, TextColor3 = C.Ash300, Position = UDim2.fromOffset(48, 36), Parent = f })
		else
			Util.display("Lv " .. NumberFormat.commas(lv), 15, C.Ash400, { Position = UDim2.fromOffset(48, 12), Parent = f })
			Util.text({ Text = "Slot " .. i, TextSize = 12, TextColor3 = C.Ash400, Position = UDim2.fromOffset(48, 36), Parent = f })
			Util.icon("lock", 16, C.Ash400, { AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, -16, 0.5, 0), Parent = f })
		end
	end
	-- chips + list
	for cat, b in pairs(ui.chips) do
		b.TextColor3 = (cat == category) and C.Lantern or C.Bone200
	end
	local earnedCount = 0
	for _, x in ipairs(t.List) do
		if x.Earned then
			earnedCount = earnedCount + 1
		end
	end
	ui.earned.Text = string.format('%d <font color="#787c83">earned</font>', earnedCount)
	Util.clear(ui.list, true)
	ui.firstRow = nil
	local order = 0
	local equippedSlot = {}
	for i, id in pairs(t.Slots) do
		equippedSlot[id] = i
	end
	for _, x in ipairs(t.List) do
		if category == "All" or x.Category == category then
			order = order + 1
			local sel = (x.Id == selectedId)
			local row = Util.new("TextButton", { Name = "Title_" .. x.Id, AutoButtonColor = false, Text = "", BackgroundColor3 = C.Lantern, BackgroundTransparency = sel and 0.93 or 1, Size = UDim2.new(1, -6, 0, 60), LayoutOrder = order, Parent = ui.list })
			Util.corner(4, row)
			local st = Util.stroke(C.Lantern, 1, sel and 0.5 or 1, row)
			Util.new("Frame", { AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 1), BackgroundColor3 = C.Line, BackgroundTransparency = Theme.Line.Faint, BorderSizePixel = 0, Parent = row })
			Util.display(x.Name, 15, x.Earned and ((x.Category == "Secret") and C.TitleGold or C.Bone50) or C.Bone200, { Position = UDim2.fromOffset(16, 12), Parent = row })
			Util.caption(x.Category, C.Ash400, { Position = UDim2.fromOffset(16, 36), TextSize = 8, Parent = row })
			Util.text({ Text = x.How, FontFace = Theme.Fonts.UISemi, TextSize = 12, TextColor3 = C.Ash300, TextWrapped = true, AutomaticSize = Enum.AutomaticSize.None, Size = UDim2.fromOffset(310, 36), TextYAlignment = Enum.TextYAlignment.Center, Position = UDim2.fromOffset(262, 12), Parent = row })
			Util.text({ Text = x.Buff, FontFace = Theme.Fonts.UISemi, TextSize = 12, TextColor3 = x.Earned and C.Bone100 or C.Ash400, TextWrapped = true, AutomaticSize = Enum.AutomaticSize.None, Size = UDim2.new(1, -810, 0, 36), TextYAlignment = Enum.TextYAlignment.Center, Position = UDim2.fromOffset(590, 12), Parent = row })
			local status = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, -16, 0.5, 0), Size = UDim2.fromOffset(190, 24), Parent = row })
			if equippedSlot[x.Id] then
				Util.pill("Slot " .. equippedSlot[x.Id], C.Lantern, "check", { AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, 0, 0.5, 0), Parent = status })
			elseif x.Earned then
				Util.caption("Earned", C.Bone200, { AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, 0, 0.5, 0), TextSize = 9, Parent = status })
			elseif x.Goal then
				local pct = math.clamp(x.Progress / x.Goal, 0, 1)
				local tr = Util.new("Frame", { BackgroundColor3 = C.White, BackgroundTransparency = 0.92, BorderSizePixel = 0, AnchorPoint = Vector2.new(0, 0.5), Position = UDim2.new(0, 0, 0.5, 0), Size = UDim2.fromOffset(80, 4), Parent = status })
				Util.new("Frame", { BackgroundColor3 = C.Lantern, BorderSizePixel = 0, Size = UDim2.fromScale(pct, 1), Parent = tr })
				Util.number(NumberFormat.big(x.Progress) .. " / " .. NumberFormat.big(x.Goal), 12, C.Bone200, { AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, 0, 0.5, 0), TextXAlignment = Enum.TextXAlignment.Right, Parent = status })
			end
			Util.selectable(row, function(on)
				st.Transparency = (on or sel) and 0.5 or 1
			end)
			row.Activated:Connect(function()
				selectedId = x.Id
				TitlesMenu.Refresh(ctx)
			end)
			if not ui.firstRow then
				ui.firstRow = row
			end
		end
	end
	if category == "All" or category == "Secret" then
		for i = 1, t.SecretUnearned or 0 do
			local blank = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, -6, 0, 50), LayoutOrder = order + i, Parent = ui.list })
			for k = 0, 13 do
				Util.new("Frame", { BackgroundColor3 = C.Ash600, BorderSizePixel = 0, Position = UDim2.fromOffset(16 + k * 16, 24), Size = UDim2.fromOffset(10, 2), Parent = blank })
			end
			Util.caption("Secret", C.Ash500, { Position = UDim2.fromOffset(262, 18), TextSize = 9, Parent = blank })
		end
	end
	-- selected detail + equip buttons
	Util.clear(ui.sel, true)
	local x = selectedId and find(t, selectedId)
	if x then
		Util.caption("Selected", C.Ash400, { TextSize = 9, Parent = ui.sel })
		Util.display(x.Name, 17, C.Bone50, { Position = UDim2.fromOffset(0, 18), Parent = ui.sel })
		Util.text({ Text = x.Buff, TextSize = 12, TextColor3 = C.Bone200, TextWrapped = true, AutomaticSize = Enum.AutomaticSize.None, Size = UDim2.new(1, 0, 0, 34), Position = UDim2.fromOffset(0, 46), Parent = ui.sel })
		if x.Earned then
			local row = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 38), Parent = ui.sel })
			Util.list(Enum.FillDirection.Horizontal, 8, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, row)
			for i = 1, 3 do
				local _, api = Util.button("Slot " .. i, "secondary", { Size = UDim2.new(1 / 3, -6, 1, 0), TextSize = 12, LayoutOrder = i, Parent = row }, function()
					local ok, msg = D.EquipTitle(x.Id, i)
					ctx.Toast(ok and (x.Name .. " in slot " .. i) or msg, ok)
				end)
				api.SetEnabled(p.Level >= t.SlotLevels[i])
			end
		elseif x.Goal then
			Util.number(NumberFormat.big(x.Progress) .. " / " .. NumberFormat.big(x.Goal), 20, C.Lantern, { AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Parent = ui.sel })
		end
	else
		Util.text({ Text = "Pick a title to see its buff and equip it.", TextSize = 12, TextColor3 = C.Ash400, Parent = ui.sel })
	end
end

function TitlesMenu.FirstSelection()
	return ui.firstRow
end

function TitlesMenu.Hints(mode)
	if mode == "Gamepad" then
		return { { { pad = { Enum.KeyCode.ButtonX } }, "Equip to slot 1" } }
	end
	return { { { kbm = { Enum.KeyCode.One, Enum.KeyCode.Two, Enum.KeyCode.Three } }, "Equip to slot (panel)" } }
end

return TitlesMenu
