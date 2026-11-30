--[[
	AFTERSKY UI · StarShopMenu (GDD section 11)
	Tabs: Today (rare shelf rotating every real day + the Fallen Shelf's Historical constellation),
	Consumables (always in stock), Services, Star Dust (Robux packs, first purchase +50%).
	Every Star Shop item is a fixed, known item, so no odds are needed (GDD dev note). Star Dust purchases
	happen at the Collector in Kindle; the menu stays browsable anywhere.
]]

local Modules = script.Parent.Parent
local Theme = require(Modules.Theme)
local Util = require(Modules.Util)
local NumberFormat = require(Modules.NumberFormat)

local C = Theme.Colors
local StarShopMenu = {
	Id = "shop", Title = "Star Shop", Action = "Shop",
	Subtitle = "Spend Star Dust \194\183 buy from the Collector in Kindle",
	DataKeys = { "Shop", "Currency", "Constellations" },
}

local ui = {}
local tab = "Today"
local selectedId = nil

local function priceRow(parent, price, order, robux)
	local r = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromOffset(0, 22), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = order, Parent = parent })
	Util.list(Enum.FillDirection.Horizontal, 6, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, r)
	if robux then
		Util.icon("robux_price", 15, C.Bone100, { LayoutOrder = 1, Parent = r })
		Util.number(NumberFormat.commas(price) .. " Robux", 16, C.Bone50, { LayoutOrder = 2, Parent = r })
	else
		Util.icon("stardust", 15, C.StarDust, { LayoutOrder = 1, Parent = r })
		Util.number(NumberFormat.short(price), 17, C.Bone50, { LayoutOrder = 2, Parent = r })
	end
	return r
end

local function itemArt(parent, ware, size)
	local id = Theme.ItemImages[ware.ItemId or ware.Id]
	if id and Theme.UseImages then
		return Util.new("ImageLabel", { BackgroundTransparency = 1, Image = id, ScaleType = Enum.ScaleType.Fit, Size = UDim2.fromOffset(size, size), AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Parent = parent })
	end
	local rarity = ware.Rarity and Theme.Rarity[ware.Rarity]
	return Util.icon(ware.Dust and "stardust" or "shop", math.floor(size * 0.5), rarity and rarity.Text or C.Bone200, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Parent = parent })
end

function StarShopMenu.Build(content, ctx)
	local tabs = Util.new("Frame", { Name = "Tabs", BackgroundTransparency = 1, Size = UDim2.new(0, 270, 1, 0), Parent = content })
	Util.list(Enum.FillDirection.Vertical, 6, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, tabs)
	ui.tabButtons = {}
	local descs = { Today = "Rare shelf & the Fallen Shelf", Consumables = "Always in stock", Services = "Resets, slots, name colour", ["Star Dust"] = "Robux packs \194\183 first purchase +50%" }
	for i, name in ipairs(ctx.DataProvider.Get("Shop").Tabs) do
		local b = Util.new("TextButton", { Name = "Tab_" .. name, AutoButtonColor = false, Text = "", BackgroundColor3 = C.Lantern, BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 66), LayoutOrder = i, Parent = tabs })
		local bar = Util.new("Frame", { Name = "Bar", BackgroundColor3 = C.Lantern, BorderSizePixel = 0, Size = UDim2.new(0, 2, 1, 0), Visible = false, Parent = b })
		local title = Util.display(name, 16, C.Bone200, { Position = UDim2.fromOffset(16, 14), Parent = b })
		Util.text({ Text = descs[name] or "", TextSize = 12, TextColor3 = C.Ash400, Position = UDim2.fromOffset(16, 38), Parent = b })
		Util.selectable(b, function(on)
			if tab ~= name then
				title.TextColor3 = on and C.Bone50 or C.Bone200
			end
		end)
		b.Activated:Connect(function()
			tab = name
			selectedId = nil
			StarShopMenu.Refresh(ctx)
		end)
		ui.tabButtons[name] = { b = b, bar = bar, title = title }
	end
	local note = Util.panel({ Name = "Note", AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(0, 270, 0, 120), Parent = content })
	Util.padding(18, 18, 18, 18, note)
	Util.text({ Text = "Every Star Shop item is a fixed, known item. Nothing here is random, so no odds are needed.", TextSize = 12, TextColor3 = C.Bone200, TextWrapped = true, Size = UDim2.fromScale(1, 1), AutomaticSize = Enum.AutomaticSize.None, TextYAlignment = Enum.TextYAlignment.Top, Parent = note })
	ui.grid = Util.new("ScrollingFrame", { Name = "Grid", BackgroundTransparency = 1, BorderSizePixel = 0, Position = UDim2.fromOffset(298, 0), Size = UDim2.new(1, -298 - 448, 1, 0), CanvasSize = UDim2.new(0, 0, 0, 0), AutomaticCanvasSize = Enum.AutomaticSize.Y, ScrollBarThickness = 4, ScrollBarImageColor3 = C.Ash500, Parent = content })
	ui.gridLayout = Util.new("UIGridLayout", { CellSize = UDim2.new(1 / 3, -12, 0, 300), CellPadding = UDim2.fromOffset(16, 16), SortOrder = Enum.SortOrder.LayoutOrder, Parent = ui.grid })
	Util.padding(2, 2, 6, 2, ui.grid)
	ui.detail = Util.panel({ Name = "Detail", AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), Size = UDim2.new(0, 420, 1, 0), Parent = content })
	Util.padding(22, 22, 22, 22, ui.detail)
end

local function card(parent, ware, order, ctx, robux)
	local rarity = ware.Rarity and Theme.Rarity[ware.Rarity]
	local sel = (selectedId == ware.Id)
	local b = Util.new("TextButton", { Name = "Ware_" .. ware.Id, AutoButtonColor = false, Text = "", BackgroundColor3 = C.White, BackgroundTransparency = 0.975, LayoutOrder = order, Parent = parent })
	Util.corner(6, b)
	local st = Util.stroke(sel and C.Lantern or C.Line, 1, sel and 0.25 or Theme.Line.Normal, b)
	Util.padding(16, 14, 16, 14, b)
	Util.caption(ware.Shelf or (robux and (NumberFormat.commas(ware.Dust) .. " Star Dust") or "Star Shop"), C.Ash400, { TextSize = 9, Parent = b })
	if rarity then
		Util.caption(ware.Rarity, rarity.Text, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), TextSize = 9, Parent = b })
	end
	local art = Util.new("Frame", { BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 24), Size = UDim2.new(1, 0, 0, 140), Parent = b })
	if rarity then
		local glow = Util.new("Frame", { BackgroundColor3 = rarity.Color, BackgroundTransparency = 0.88, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(130, 130), Parent = art })
		Util.corner(UDim.new(0.5, 0), glow)
	end
	itemArt(art, ware, 120)
	Util.display(ware.Name, 15, rarity and rarity.Text or C.Bone100, { Position = UDim2.fromOffset(0, 176), Parent = b })
	local desc = ware.Desc or (robux and (ware.FirstBonus and "First purchase: +50% Star Dust" or "Goes straight to your bank") or "")
	Util.text({ Text = desc, TextSize = 12, TextColor3 = C.Ash400, TextWrapped = true, Size = UDim2.new(1, 0, 0, 32), AutomaticSize = Enum.AutomaticSize.None, TextYAlignment = Enum.TextYAlignment.Top, Position = UDim2.fromOffset(0, 200), Parent = b })
	local bottom = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 22), Parent = b })
	priceRow(bottom, ware.Price, 1, robux)
	local bought = ctx.DataProvider.Get("Shop").BoughtToday[ware.Id]
	local tag = ware.OutOfStock and "Not today" or (bought and "Bought today" or (ware.PerDay and "1 per day" or ""))
	Util.caption(tag, bought and C.Good or C.Ash400, { AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, 0, 0.5, 0), TextSize = 9, Parent = bottom })
	if ware.OutOfStock then
		b.BackgroundTransparency = 0.99
		for _, d in ipairs(b:GetDescendants()) do
			if d:IsA("TextLabel") then
				d.TextTransparency = 0.5
			end
		end
	end
	Util.selectable(b, function(on)
		st.Color = (on or sel) and C.Lantern or C.Line
		st.Transparency = (on or sel) and 0.25 or Theme.Line.Normal
	end)
	b.Activated:Connect(function()
		selectedId = ware.Id
		StarShopMenu.Refresh(ctx)
	end)
	return b
end

function StarShopMenu.Refresh(ctx)
	if not ui.grid then
		return
	end
	local D = ctx.DataProvider
	local shop = D.Get("Shop")
	for name, t in pairs(ui.tabButtons) do
		local on = (name == tab)
		t.bar.Visible = on
		t.b.BackgroundTransparency = on and 0.9 or 1
		t.title.TextColor3 = on and C.Bone50 or C.Bone200
	end
	Util.clear(ui.grid, true)
	local list, robux = {}, false
	if tab == "Today" then
		list = shop.Rare
	elseif tab == "Consumables" then
		list = shop.Consumables
	elseif tab == "Services" then
		list = shop.Services
	else
		list = shop.Packs
		robux = true
	end
	ui.gridLayout.CellSize = UDim2.new(1 / 3, -12, 0, (tab == "Today" or robux) and 300 or 270)
	ui.firstCard = nil
	for i, w in ipairs(list) do
		local b = card(ui.grid, w, i, ctx, robux)
		if i == 1 then
			ui.firstCard = b
		end
	end
	if not selectedId and tab == "Today" then
		selectedId = shop.Fallen.Id
	end
	StarShopMenu._detail(ctx, shop, robux)
end

function StarShopMenu._detail(ctx, shop, robux)
	local D = ctx.DataProvider
	local d = ui.detail
	Util.clear(d, true)
	local ware = nil
	if selectedId == shop.Fallen.Id then
		ware = shop.Fallen
	else
		for _, list in ipairs({ shop.Rare, shop.Consumables, shop.Services, shop.Packs }) do
			for _, w in ipairs(list) do
				if w.Id == selectedId then
					ware = w
				end
			end
		end
	end
	local col = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = d })
	Util.list(Enum.FillDirection.Vertical, 12, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, col)
	if not ware then
		Util.caption("Pick something on the shelf", C.Ash400, { Parent = col })
		return
	end
	local isFallen = (ware == shop.Fallen)
	if isFallen then
		local g = Theme.Grade[ware.Grade]
		Util.caption("The Fallen Shelf \194\183 today", C.Ash400, { LayoutOrder = 1, Parent = col })
		local art = Util.new("Frame", { BackgroundColor3 = C.Black, BackgroundTransparency = 0.4, Size = UDim2.new(1, 0, 0, 230), LayoutOrder = 2, Parent = col })
		Util.corner(6, art)
		local img = Theme.ConstellationImages[ware.ConstellationId]
		if img and Theme.UseImages then
			Util.new("ImageLabel", { BackgroundTransparency = 1, Image = img, ScaleType = Enum.ScaleType.Fit, Size = UDim2.fromScale(0.9, 0.9), AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Parent = art })
		else
			Util.text({ Text = g.Glyph, FontFace = Theme.Fonts.Fallback, TextSize = 90, TextColor3 = g.Color, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Parent = art })
		end
		Util.display(ware.Name, 28, Color3.fromRGB(255, 217, 160), { LayoutOrder = 3, Parent = col })
		Util.caption(ware.Epithet .. " \194\183 " .. g.Label, g.Edge, { LayoutOrder = 4, Parent = col })
	else
		local rarity = ware.Rarity and Theme.Rarity[ware.Rarity]
		Util.caption(ware.Shelf or tab, C.Ash400, { LayoutOrder = 1, Parent = col })
		local art = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 200), LayoutOrder = 2, Parent = col })
		itemArt(art, ware, 180)
		Util.display(ware.Name, 24, rarity and rarity.Text or C.Bone50, { LayoutOrder = 3, Parent = col })
		if robux then
			Util.caption(NumberFormat.commas(ware.Dust) .. " Star Dust" .. (ware.FirstBonus and " \194\183 +50% the first time" or ""), C.StarDust, { LayoutOrder = 4, Parent = col })
		end
	end
	Util.text({ Text = ware.Desc or (robux and "Robux Star Dust goes straight to your bank. Star Dust and constellations can never be traded." or ""), TextSize = 13, TextColor3 = C.Bone200, TextWrapped = true, Size = UDim2.new(1, 0, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, LayoutOrder = 5, Parent = col })
	Util.rule({ LayoutOrder = 6, Parent = col })
	local function kv(k, v, order)
		local r = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 20), LayoutOrder = order, Parent = col })
		Util.text({ Text = k, FontFace = Theme.Fonts.UISemi, TextSize = 12, TextColor3 = C.Ash400, Parent = r })
		Util.text({ Text = v, FontFace = Theme.Fonts.UISemi, TextSize = 12, TextColor3 = C.Bone100, AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), TextXAlignment = Enum.TextXAlignment.Right, Parent = r })
	end
	if isFallen then
		kv("Requires", "Lv " .. ware.MinLevel .. " \194\183 not already owned", 7)
	end
	if tab == "Today" or isFallen then
		kv("Restocks in", NumberFormat.clock(shop.RestockAt - os.clock()), 8)
	end
	local cur = D.Get("Currency")
	if not robux then
		kv("You have", NumberFormat.short(cur.Carried) .. " carried \194\183 " .. NumberFormat.short(cur.Banked) .. " banked", 9)
	end
	local actions = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 46), Parent = d })
	local label = robux and ("Buy \194\183 " .. NumberFormat.commas(ware.Price) .. " Robux") or ("Buy \194\183 " .. NumberFormat.short(ware.Price))
	local _, buy = Util.button(label, "primary", { Size = UDim2.fromScale(1, 1), Parent = actions }, function()
		local ok, msg
		if robux then
			ok, msg = D.BuyPack(ware.Id)
		else
			ok, msg = D.Buy(ware.Id)
		end
		ctx.Toast(ok and ("Bought " .. ware.Name) or msg, ok)
	end)
	buy.SetEnabled(not ware.OutOfStock and not shop.BoughtToday[ware.Id])
end

function StarShopMenu.FirstSelection()
	return ui.firstCard
end

function StarShopMenu.Hints(mode)
	if mode == "Gamepad" then
		return { { { pad = { Enum.KeyCode.ButtonX } }, "Buy" } }
	end
	return { { { kbm = Enum.KeyCode.Return }, "Buy" } }
end

return StarShopMenu
