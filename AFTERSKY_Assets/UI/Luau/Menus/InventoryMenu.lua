--[[
	AFTERSKY UI · InventoryMenu (GDD section 9)
	Equipment: Main Hand, Off Hand, Head, Chest, Cloak, Hands, Feet, Ring x2, Amulet, Relic x2 around a live
	ViewportFrame of your character. Bag grid with rarity frames (seven rarities), enhancement and stack badges,
	filters and sort. Tooltip: item level, enhancement, main stat with compare, unique effect, substats
	(Starshard-locked ones marked), sockets, source and set progress.
]]

local Players = game:GetService("Players")

local Modules = script.Parent.Parent
local Theme = require(Modules.Theme)
local Util = require(Modules.Util)
local NumberFormat = require(Modules.NumberFormat)

local C = Theme.Colors
local InventoryMenu = {
	Id = "inventory", Title = "Inventory", Action = "Inventory",
	Subtitle = "Equipment \194\183 bag \194\183 sockets",
	DataKeys = { "Inventory" },
}

local ui = {}
local filter = "All"
local pinned = nil -- uid of the clicked item
local FILTERS = { "All", "Weapons", "Armor", "Jewelry", "Relics", "Starstones", "Materials", "Consumables" }
local RANK = {}
for i, r in ipairs(Theme.RarityOrder) do
	RANK[r] = i
end

local function matches(it)
	if filter == "All" then
		return true
	end
	local k = it.Kind
	if filter == "Weapons" then
		return it.Slot == "MainHand" or it.Slot == "OffHand"
	elseif filter == "Armor" then
		return it.Slot == "Head" or it.Slot == "Chest" or it.Slot == "Cloak" or it.Slot == "Hands" or it.Slot == "Feet"
	elseif filter == "Jewelry" then
		return it.Slot == "Ring" or it.Slot == "Amulet"
	elseif filter == "Relics" then
		return it.Slot == "Relic"
	elseif filter == "Starstones" then
		return k == "Starstone"
	elseif filter == "Materials" then
		return k == "Material" or k == "Trophy"
	elseif filter == "Consumables" then
		return k == "Consumable"
	end
	return true
end

local SLOT_ICON = { MainHand = "slot_mainhand", OffHand = "slot_offhand", Head = "slot_head", Chest = "slot_chest", Cloak = "slot_cloak", Hands = "slot_hands", Feet = "slot_feet", Ring = "slot_ring", Amulet = "slot_amulet", Relic = "slot_relic" }

-- item slot with rarity frame; it may be nil (empty slot showing placeholder icon)
local function itemSlot(parent, it, size, props, placeholderIcon)
	local rarity = it and Theme.Rarity[it.Rarity]
	local p = props or {}
	local b = Util.new("TextButton", { Name = it and ("Item_" .. it.Uid) or "Empty", AutoButtonColor = false, Text = "", BackgroundColor3 = C.Ash900, BackgroundTransparency = 0.05, Size = UDim2.fromOffset(size, size), ClipsDescendants = true })
	for k, v in pairs(p) do
		b[k] = v
	end
	Util.corner(5, b)
	local frameImg = it and Util.kitImage("Rarity/rarity_" .. string.lower(it.Rarity) .. ".png", { Size = UDim2.new(1, 16, 1, 16), Position = UDim2.fromOffset(-8, -8), ZIndex = b.ZIndex + 3 })
	local stroke = Util.stroke(rarity and rarity.Color or C.Line, rarity and 1.5 or 1, rarity and 0.2 or Theme.Line.Faint, b)
	if frameImg then
		frameImg.Parent = b
		stroke.Transparency = 1
	elseif rarity then
		Util.new("UIGradient", { Rotation = 90, Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, Color3.fromRGB(26, 28, 32)), ColorSequenceKeypoint.new(0.45, Color3.fromRGB(26, 28, 32)), ColorSequenceKeypoint.new(1, rarity.Color:Lerp(Color3.fromRGB(26, 28, 32), 0.7)) }), Parent = b })
		Util.new("Frame", { Name = "RarityLine", AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 2), BackgroundColor3 = rarity.Color, BorderSizePixel = 0, ZIndex = b.ZIndex + 1, Parent = b })
	end
	if it then
		local img = Theme.ItemImages[it.Id]
		if img and Theme.UseImages then
			Util.new("ImageLabel", { BackgroundTransparency = 1, Image = img, ScaleType = Enum.ScaleType.Fit, Size = UDim2.fromScale(0.84, 0.84), AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), ZIndex = b.ZIndex + 1, Parent = b })
		else
			local iconName = SLOT_ICON[it.Slot or ""] or ((it.Kind == "Starstone") and "socket" or ((it.Kind == "Consumable") and "flask" or "inventory"))
			Util.icon(iconName, math.floor(size * 0.45), rarity.Text, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.46), ZIndex = b.ZIndex + 1, Parent = b })
			Util.text({ Text = it.Name, FontFace = Theme.Fonts.UISemi, TextSize = 8, TextColor3 = C.Ash300, TextTruncate = Enum.TextTruncate.AtEnd, AutomaticSize = Enum.AutomaticSize.None, Size = UDim2.new(1, -6, 0, 10), Position = UDim2.new(0, 3, 1, -14), TextXAlignment = Enum.TextXAlignment.Center, ZIndex = b.ZIndex + 1, Parent = b })
		end
		if it.Enhance and it.Enhance > 0 then
			Util.number("+" .. it.Enhance, 11, C.Lantern, { Position = UDim2.fromOffset(4, 1), ZIndex = b.ZIndex + 4, Parent = b })
		end
		if it.Count and it.Count > 1 then
			Util.number(NumberFormat.big(it.Count), 12, C.Bone50, { AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, -4, 1, -2), ZIndex = b.ZIndex + 4, Parent = b })
		end
		if it.Locked then
			Util.icon("lock", 11, C.Bone200, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -3, 0, 3), ZIndex = b.ZIndex + 4, Parent = b })
		elseif it.New then
			local dot = Util.new("Frame", { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -4, 0, 4), Size = UDim2.fromOffset(6, 6), BackgroundColor3 = C.Lantern, ZIndex = b.ZIndex + 4, Parent = b })
			Util.corner(UDim.new(0.5, 0), dot)
		end
	elseif placeholderIcon then
		Util.icon(placeholderIcon, math.floor(size * 0.42), C.Ash500, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Parent = b })
	end
	Util.selectable(b)
	return b
end

-- ------------------------------------------------------------------ tooltip
local function buildTooltip(parent)
	local t = Util.new("Frame", { Name = "Tooltip", BackgroundColor3 = Color3.fromRGB(14, 13, 15), BackgroundTransparency = 0.03, Size = UDim2.fromOffset(390, 0), AutomaticSize = Enum.AutomaticSize.Y, Visible = false, ZIndex = 40, Parent = parent })
	Util.corner(6, t)
	ui.tipStroke = Util.stroke(C.Line, 1, 0.3, t)
	ui.tipBody = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, ZIndex = 41, Parent = t })
	Util.list(Enum.FillDirection.Vertical, 0, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, ui.tipBody)
	return t
end

local function section(order, pad)
	local f = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, LayoutOrder = order, ZIndex = 41, Parent = ui.tipBody })
	Util.padding(20, pad or 12, 20, pad or 12, f)
	Util.list(Enum.FillDirection.Vertical, 7, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, f)
	return f
end

local function fillTooltip(it, ctx)
	local D = ctx.DataProvider
	Util.clear(ui.tipBody, true)
	local rarity = Theme.Rarity[it.Rarity]
	ui.tipStroke.Color = rarity.Color
	ui.tipStroke.Transparency = 0.3
	local top = section(1, 16)
	Util.display(it.Name, 22, rarity.Text, { ZIndex = 42, LayoutOrder = 1, Parent = top })
	Util.caption(it.Rarity .. " " .. string.lower(it.Kind or "") .. ((it.Slot and SLOT_ICON[it.Slot]) and (" \194\183 " .. it.Slot) or ""), rarity.Text, { ZIndex = 42, TextSize = 10, LayoutOrder = 2, Parent = top })
	if it.Slot then
		Util.number(string.format("Item Lv %s \194\183 +%d / 20", NumberFormat.commas(it.Level or 1), it.Enhance or 0), 13, C.Bone200, { ZIndex = 42, LayoutOrder = 3, Parent = top })
	end
	if it.Attack then
		local row = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 40), LayoutOrder = 4, ZIndex = 42, Parent = top })
		Util.number(NumberFormat.commas(it.Attack), 34, C.Bone50, { ZIndex = 42, Parent = row })
		Util.caption("Attack", C.Ash400, { Position = UDim2.fromOffset(120, 18), ZIndex = 42, Parent = row })
		local eq = D.Get("Inventory").Equipped.MainHand
		if eq and eq ~= it and eq.Attack and it.Slot == "MainHand" then
			local diff = it.Attack - eq.Attack
			Util.number(string.format("%s %s vs equipped", diff >= 0 and "\226\150\178" or "\226\150\188", NumberFormat.commas(math.abs(diff))), 14, diff >= 0 and C.Good or C.Bad, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, 14), ZIndex = 42, Parent = row })
		end
	end
	if it.Effect then
		local eff = section(2, 12)
		eff.BackgroundTransparency = 0.93
		eff.BackgroundColor3 = rarity.Color
		Util.text({ Text = it.Effect, FontFace = Theme.Fonts.UISemi, TextSize = 13, TextColor3 = C.Bone50, TextWrapped = true, Size = UDim2.new(1, 0, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, ZIndex = 42, Parent = eff })
	end
	if it.Substats and #it.Substats > 0 then
		local sub = section(3)
		Util.caption("Substats \194\183 " .. #it.Substats, C.Ash400, { TextSize = 9, ZIndex = 42, Parent = sub })
		for i, s in ipairs(it.Substats) do
			local row = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 20), LayoutOrder = i, ZIndex = 42, Parent = sub })
			Util.number(s[2], 14, C.Bone50, { ZIndex = 42, Parent = row })
			Util.text({ Text = s[1], FontFace = Theme.Fonts.UISemi, TextSize = 13, TextColor3 = C.Bone100, Position = UDim2.fromOffset(70, 0), ZIndex = 42, Parent = row })
			if s[3] then
				Util.caption("Starshard lock", C.Lantern, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, 3), TextSize = 8, ZIndex = 42, Parent = row })
			end
		end
	end
	if it.Sockets and #it.Sockets > 0 then
		local so = section(4)
		local filled = 0
		for _, g in ipairs(it.Sockets) do
			if g ~= "" then
				filled = filled + 1
			end
		end
		Util.caption(string.format("Sockets \194\183 %d / %d", filled, #it.Sockets), C.Ash400, { TextSize = 9, ZIndex = 42, Parent = so })
		for i, g in ipairs(it.Sockets) do
			local row = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 22), LayoutOrder = i, ZIndex = 42, Parent = so })
			Util.icon(g ~= "" and "socket" or "socket_empty", 18, g ~= "" and C.Bone100 or C.Ash500, { ZIndex = 42, Parent = row })
			Util.text({ Text = g ~= "" and g or "Empty socket \194\183 Forge", FontFace = Theme.Fonts.UISemi, TextSize = 12, TextColor3 = g ~= "" and C.Bone100 or C.Ash400, Position = UDim2.fromOffset(28, 2), ZIndex = 42, Parent = row })
		end
	end
	local foot = section(5, 12)
	foot.BackgroundTransparency = 0.6
	foot.BackgroundColor3 = C.Black
	local inv = D.Get("Inventory")
	if it.Set and inv.Sets[it.Set] then
		local have = 0
		for _, e in pairs(inv.Equipped) do
			if e and e.Set == it.Set then
				have = have + 1
			end
		end
		Util.text({ Text = string.format("%s set %d / %d \194\183 2: %s", it.Set, have, inv.Sets[it.Set].Pieces, inv.Sets[it.Set].Bonus2), FontFace = Theme.Fonts.UISemi, TextSize = 11, TextColor3 = Theme.Rarity.Legendary.Text, TextWrapped = true, Size = UDim2.new(1, 0, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, ZIndex = 42, Parent = foot })
	end
	if it.Source then
		Util.text({ Text = "From " .. it.Source, FontFace = Theme.Fonts.UISemi, TextSize = 11, TextColor3 = C.Ash400, TextWrapped = true, Size = UDim2.new(1, 0, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, ZIndex = 42, Parent = foot })
	end
	local actions = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 30), ZIndex = 42, LayoutOrder = 10, Parent = foot })
	Util.list(Enum.FillDirection.Horizontal, 8, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, actions)
	local _, where = D.FindItem(it.Uid)
	if where == "Bag" and it.Slot then
		Util.button("Equip", "primary", { Size = UDim2.fromOffset(96, 30), TextSize = 12, ZIndex = 43, LayoutOrder = 1, Parent = actions }, function()
			local ok, msg = D.Equip(it.Uid)
			ctx.Toast(ok and ("Equipped " .. it.Name) or msg, ok)
		end)
	end
	Util.button(it.Locked and "Unlock" or "Lock", "secondary", { Size = UDim2.fromOffset(86, 30), TextSize = 12, ZIndex = 43, LayoutOrder = 2, Parent = actions }, function()
		D.ToggleLock(it.Uid)
	end)
	if where == "Bag" then
		Util.button("Salvage", "ghost", { Size = UDim2.fromOffset(90, 30), TextSize = 12, ZIndex = 43, LayoutOrder = 3, Parent = actions }, function()
			local ok, msg = D.Salvage(it.Uid)
			pinned = nil
			ctx.Toast(ok and ("Salvaged " .. it.Name) or msg, ok)
		end)
	end
end

local function showTooltip(it, anchor, ctx)
	if not it then
		ui.tooltip.Visible = false
		return
	end
	fillTooltip(it, ctx)
	local scale = 1
	local node = ui.root
	while node do
		local u = node:FindFirstChildOfClass("UIScale")
		if u then
			scale = u.Scale
			break
		end
		node = node.Parent
	end
	scale = math.max(scale, 0.01)
	local rel = (anchor.AbsolutePosition - ui.root.AbsolutePosition) / scale
	local size = anchor.AbsoluteSize / scale
	local x = rel.X + size.X + 14
	local maxX = ui.root.AbsoluteSize.X / scale - 400
	if x > maxX then
		x = rel.X - 404
	end
	ui.tooltip.Position = UDim2.fromOffset(x, math.max(0, rel.Y - 20))
	ui.tooltip.Visible = true
end

-- ------------------------------------------------------------------ build
function InventoryMenu.Build(content, ctx)
	ui.root = content
	-- equipment panel
	local eq = Util.panel({ Name = "Equipment", Size = UDim2.new(0, 640, 1, 0), Parent = content })
	Util.padding(24, 22, 24, 22, eq)
	local tabs = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromOffset(240, 32), Parent = eq })
	Util.list(Enum.FillDirection.Horizontal, 0, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, tabs)
	Util.button("Equipment", "secondary", { Size = UDim2.fromOffset(120, 32), TextSize = 12, LayoutOrder = 1, TextColor3 = C.Lantern, Parent = tabs })
	Util.button("Appearance", "ghost", { Size = UDim2.fromOffset(120, 32), TextSize = 12, LayoutOrder = 2, Parent = tabs }, function()
		ctx.Toast("Appearance slots: head, chest, cloak, back, aura, trail (hook to your cosmetics)")
	end)
	ui.gearScore = Util.number("", 15, C.Bone50, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, 6), Parent = eq })
	Util.caption("Gear score", C.Ash400, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -70, 0, 9), Parent = eq })
	ui.viewport = Util.new("ViewportFrame", { Name = "Character", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 44), Size = UDim2.new(0, 280, 1, -150), Ambient = Color3.fromRGB(120, 110, 95), LightColor = Color3.fromRGB(255, 226, 184), LightDirection = Vector3.new(-1, -1, -1), Parent = eq })
	ui.leftCol = Util.new("Frame", { BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 44), Size = UDim2.new(0.5, -140, 1, -150), Parent = eq })
	ui.rightCol = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, 44), Size = UDim2.new(0.5, -140, 1, -150), Parent = eq })
	for _, col in ipairs({ ui.leftCol, ui.rightCol }) do
		local l = Util.list(Enum.FillDirection.Vertical, 0, col == ui.leftCol and Enum.HorizontalAlignment.Right or Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, col)
		l.Padding = UDim.new(0, 18)
	end
	ui.setBox = Util.new("Frame", { Name = "Set", BackgroundColor3 = Theme.Rarity.Legendary.Color, BackgroundTransparency = 0.95, AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 62), Parent = eq })
	Util.corner(5, ui.setBox)
	Util.stroke(Theme.Rarity.Legendary.Color, 1, 0.7, ui.setBox)
	ui.setTitle = Util.display("", 13, Theme.Rarity.Legendary.Text, { Position = UDim2.fromOffset(16, 12), Parent = ui.setBox })
	ui.setText = Util.text({ Text = "", TextSize = 12, TextColor3 = C.Bone200, Position = UDim2.fromOffset(16, 34), Parent = ui.setBox })
	-- bag panel
	local bag = Util.panel({ Name = "Bag", Position = UDim2.fromOffset(668, 0), Size = UDim2.new(1, -668, 1, 0), Parent = content })
	Util.padding(24, 22, 24, 22, bag)
	Util.display("Bag", 15, C.Bone100, { Wide = true, Parent = bag })
	ui.capacity = Util.number("", 14, C.Bone100, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), Parent = bag })
	local chips = Util.new("Frame", { BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 34), Size = UDim2.new(1, 0, 0, 28), Parent = bag })
	Util.list(Enum.FillDirection.Horizontal, 6, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, chips)
	ui.chips = {}
	for i, f in ipairs(FILTERS) do
		local b, api = Util.button(f, "secondary", { Size = UDim2.fromOffset(0, 26), AutomaticSize = Enum.AutomaticSize.X, TextSize = 11, LayoutOrder = i, Parent = chips }, function()
			filter = f
			InventoryMenu.Refresh(ctx)
		end)
		Util.padding(10, 0, 10, 0, b)
		ui.chips[f] = b
	end
	ui.grid = Util.new("ScrollingFrame", { Name = "Grid", BackgroundTransparency = 1, BorderSizePixel = 0, Position = UDim2.fromOffset(0, 76), Size = UDim2.new(1, 0, 1, -110), CanvasSize = UDim2.new(0, 0, 0, 0), AutomaticCanvasSize = Enum.AutomaticSize.Y, ScrollBarThickness = 4, ScrollBarImageColor3 = C.Ash500, Parent = bag })
	Util.new("UIGridLayout", { CellSize = UDim2.fromOffset(80, 80), CellPadding = UDim2.fromOffset(9, 10), SortOrder = Enum.SortOrder.LayoutOrder, Parent = ui.grid })
	Util.padding(3, 3, 3, 3, ui.grid)
	Util.text({ Text = "Sort: rarity \194\183 Locked items can't be salvaged \194\183 +25 slots in the Star Shop", TextSize = 12, TextColor3 = C.Ash400, AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Parent = bag })
	ui.tooltip = buildTooltip(content)
end

local function refreshViewport()
	local vp = ui.viewport
	vp:ClearAllChildren()
	local char = Players.LocalPlayer.Character
	if not char then
		return
	end
	local ok = pcall(function()
		local was = char.Archivable
		char.Archivable = true
		local copy = char:Clone()
		char.Archivable = was
		for _, d in ipairs(copy:GetDescendants()) do
			if d:IsA("Script") or d:IsA("LocalScript") then
				d:Destroy()
			end
		end
		local world = Instance.new("WorldModel")
		world.Parent = vp
		copy.Parent = world
		local cf, size = copy:GetBoundingBox()
		local cam = Instance.new("Camera")
		cam.FieldOfView = 30
		local dist = size.Y / (2 * math.tan(math.rad(15))) * 1.15
		local look = cf.Position
		local front = cf.LookVector
		cam.CFrame = CFrame.lookAt(look + front * dist + Vector3.new(0, size.Y * 0.05, 0), look)
		cam.Parent = vp
		vp.CurrentCamera = cam
	end)
	if not ok then
		vp:ClearAllChildren()
	end
end

function InventoryMenu.Refresh(ctx)
	if not ui.grid then
		return
	end
	local D = ctx.DataProvider
	local inv = D.Get("Inventory")
	ui.gearScore.Text = NumberFormat.commas(inv.GearScore)
	-- equipment columns
	Util.clear(ui.leftCol, true)
	Util.clear(ui.rightCol, true)
	ui.firstSlot = nil
	local leftSlots = { "Head", "Amulet", "Chest", "Cloak", "Hands", "Feet" }
	local rightSlots = { "MainHand", "OffHand", "Ring1", "Ring2", "Relic1", "Relic2" }
	local function place(col, slotName, order, alignRight)
		local info = inv.SlotInfo[slotName]
		local it = inv.Equipped[slotName]
		local row = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 62), LayoutOrder = order, Parent = col })
		local s = itemSlot(row, it, 62, { AnchorPoint = Vector2.new(alignRight and 1 or 0, 0), Position = UDim2.fromScale(alignRight and 1 or 0, 0), Parent = row }, info.Icon)
		if not ui.firstSlot then
			ui.firstSlot = s
		end
		local labels = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(alignRight and 1 or 0, 0.5), Position = alignRight and UDim2.new(1, -74, 0.5, 0) or UDim2.new(0, 74, 0.5, 0), Size = UDim2.fromOffset(150, 40), Parent = row })
		Util.caption(info.Label, C.Ash400, { TextSize = 9, AnchorPoint = Vector2.new(alignRight and 1 or 0, 0), Position = UDim2.fromScale(alignRight and 1 or 0, 0), TextXAlignment = alignRight and Enum.TextXAlignment.Right or Enum.TextXAlignment.Left, Parent = labels })
		Util.text({ Text = it and it.Name or "Empty", FontFace = Theme.Fonts.UIBold, TextSize = 12, TextColor3 = it and Theme.Rarity[it.Rarity].Text or C.Ash500, AnchorPoint = Vector2.new(alignRight and 1 or 0, 0), Position = UDim2.new(alignRight and 1 or 0, 0, 0, 16), TextXAlignment = alignRight and Enum.TextXAlignment.Right or Enum.TextXAlignment.Left, Parent = labels })
		s.MouseEnter:Connect(function()
			if it and not pinned then
				showTooltip(it, s, ctx)
			end
		end)
		s.SelectionGained:Connect(function()
			if it then
				showTooltip(it, s, ctx)
			end
		end)
		s.MouseLeave:Connect(function()
			if not pinned then
				ui.tooltip.Visible = false
			end
		end)
		s.Activated:Connect(function()
			if it then
				pinned = it.Uid
				showTooltip(it, s, ctx)
			end
		end)
	end
	for i, sl in ipairs(leftSlots) do
		place(ui.leftCol, sl, i, true)
	end
	for i, sl in ipairs(rightSlots) do
		place(ui.rightCol, sl, i, false)
	end
	-- set bonus
	local counts = {}
	for _, it in pairs(inv.Equipped) do
		if it and it.Set then
			counts[it.Set] = (counts[it.Set] or 0) + 1
		end
	end
	local bestSet, bestCount = nil, 0
	for set, n in pairs(counts) do
		if n > bestCount then
			bestSet, bestCount = set, n
		end
	end
	ui.setBox.Visible = bestSet ~= nil
	if bestSet then
		local s = inv.Sets[bestSet]
		ui.setTitle.Text = Util.track(string.format("%s set \194\183 %d / %d", bestSet, bestCount, s.Pieces))
		ui.setText.Text = string.format("2 pieces: %s  \194\183  4 pieces: %s", s.Bonus2, s.Bonus4)
	end
	-- bag
	for f, b in pairs(ui.chips) do
		b.TextColor3 = (f == filter) and C.Lantern or C.Bone200
		b.BackgroundTransparency = (f == filter) and 0.86 or 0.95
	end
	Util.clear(ui.grid, true)
	local items = {}
	for _, it in ipairs(inv.Bag) do
		if matches(it) then
			table.insert(items, it)
		end
	end
	table.sort(items, function(a, b)
		if RANK[a.Rarity] ~= RANK[b.Rarity] then
			return RANK[a.Rarity] > RANK[b.Rarity]
		end
		return a.Name < b.Name
	end)
	ui.capacity.Text = string.format("%d / %d", #inv.Bag, inv.Capacity)
	for i = 1, inv.MaxCapacity do
		local it = items[i]
		if it then
			local s = itemSlot(ui.grid, it, 80, { LayoutOrder = i, Parent = ui.grid })
			s.MouseEnter:Connect(function()
				if not pinned then
					showTooltip(it, s, ctx)
				end
			end)
			s.SelectionGained:Connect(function()
				showTooltip(it, s, ctx)
			end)
			s.MouseLeave:Connect(function()
				if not pinned then
					ui.tooltip.Visible = false
				end
			end)
			s.Activated:Connect(function()
				if pinned == it.Uid then
					local ok, msg = D.Equip(it.Uid)
					pinned = nil
					if it.Slot then
						ctx.Toast(ok and ("Equipped " .. it.Name) or msg, ok)
					end
				else
					pinned = it.Uid
					showTooltip(it, s, ctx)
				end
			end)
		elseif i <= inv.Capacity then
			itemSlot(ui.grid, nil, 80, { LayoutOrder = i, Selectable = false, Parent = ui.grid })
		else
			local lockCell = Util.new("Frame", { BackgroundTransparency = 1, LayoutOrder = i, Parent = ui.grid })
			Util.corner(5, lockCell)
			Util.new("UIStroke", { Color = C.Line, Thickness = 1, Transparency = 0.92, Parent = lockCell })
			Util.icon("lock", 14, C.Ash600, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Parent = lockCell })
		end
	end
	if pinned then
		local it = D.FindItem(pinned)
		if not it then
			pinned = nil
			ui.tooltip.Visible = false
		end
	else
		ui.tooltip.Visible = false
	end
end

function InventoryMenu.OnOpen()
	refreshViewport()
end

function InventoryMenu.OnClose()
	pinned = nil
	if ui.tooltip then
		ui.tooltip.Visible = false
	end
end

function InventoryMenu.FirstSelection()
	return ui.firstSlot
end

function InventoryMenu.Hints(mode)
	if mode == "Gamepad" then
		return { { { pad = { Enum.KeyCode.ButtonA } }, "Pin / equip" }, { { pad = { Enum.KeyCode.ButtonY } }, "Compare" } }
	end
	return { { { kbm = Enum.UserInputType.MouseButton1 }, "Click: pin \194\183 click again: equip" } }
end

return InventoryMenu
