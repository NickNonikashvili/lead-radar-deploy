--[[
	AFTERSKY UI · ForgeMenu (GDD section 10, Two-Hands Ozzie's anvil in Kindle)
	Services: Craft, Fuse, Temper, Enhance (+1 to +20), Reforge, Socket, Salvage, Celestial.
	Celestial forging: Mythic item + any boss trophy + 3 Fallen Star Fragments + 10 Starshards + 5 Stardust Ingots
	+ 10M Star Dust, drawn as a ring of ingredients around the result with have / need counts.
	Enhance: success chance per step (+1..+5 always succeed, 10% by +20), failure never destroys an item,
	above +10 a failure drops one step unless a Starshard protects it.
]]

local Modules = script.Parent.Parent
local Theme = require(Modules.Theme)
local Util = require(Modules.Util)
local NumberFormat = require(Modules.NumberFormat)

local C = Theme.Colors
local ForgeMenu = {
	Id = "forge", Title = "Forge", Action = "Forge",
	Subtitle = "Craft \194\183 fuse \194\183 temper \194\183 enhance \194\183 reforge \194\183 socket \194\183 salvage",
	DataKeys = { "Inventory", "Currency" },
}

local ui = {}
local service = "Celestial"
local enhanceUid = nil
local protect = false

local SERVICE_INFO = {
	Craft = { Icon = "craft", Text = "Turn materials and Star Dust into a specific item." },
	Fuse = { Icon = "fuse", Text = "Three items of the same slot and rarity become one random item of that slot, one rarity higher. Costs no Star Dust; the odds of every result are shown before you fuse." },
	Temper = { Icon = "temper", Text = "Raise an item's level to your own, for Star Dust and materials. Any item you love can stay with you forever." },
	Enhance = { Icon = "enhance", Text = "+1 to +20, each step +3% to the item's base stats." },
	Reforge = { Icon = "reforge", Text = "Reroll an item's substats. A Starshard can lock one substat in place." },
	Socket = { Icon = "socket", Text = "Set a Starstone into an Epic or better item." },
	Salvage = { Icon = "salvage", Text = "Break an item into materials and Star Dust." },
	Celestial = { Icon = "celestial", Text = "The rarest thing a Stray can make." },
}
local RECIPES = {
	{ "Stop-Sign Cleaver", "Rust Machete, 10 Rusted Bolt", 500 },
	{ "Girder Greatsword", "20 Rusted Bolt, 5 Copper Cable", 800 },
	{ "Broom-Handle Staff", "10 Paper Scrap, 5 Lantern Dust", 600 },
	{ "Wheel-Rim Bow", "10 Copper Cable, 10 Rusted Bolt", 1000 },
	{ "Ash Shroud", "20 Starburnt Ash, 10 Paper Scrap", 25000 },
	{ "Smith's Gloves", "Work Gloves, 20 Avalanche Core, 10 Myth Gear", 60000 },
	{ "Ember of Kindle", "Lamplighter's Sabre, 20 Starburnt Ash, 2 Crater Heartstone", 500000 },
	{ "Fallen Star Setting", "1 Fallen Star Fragment, 5 Starshards", 2000000 },
}

function ForgeMenu.Build(content, ctx)
	local list = Util.new("Frame", { Name = "Services", BackgroundTransparency = 1, Size = UDim2.new(0, 240, 1, -96), Parent = content })
	Util.list(Enum.FillDirection.Vertical, 2, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, list)
	ui.services = {}
	for i, name in ipairs(ctx.DataProvider.Get("Forge").Services) do
		local info = SERVICE_INFO[name]
		local b = Util.new("TextButton", { Name = "Service_" .. name, AutoButtonColor = false, Text = "", BackgroundColor3 = C.WhiteGold, BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 48), LayoutOrder = i, Parent = list })
		local bar = Util.new("Frame", { BackgroundColor3 = C.WhiteGold, BorderSizePixel = 0, Size = UDim2.new(0, 2, 1, 0), Visible = false, Parent = b })
		local icon = Util.icon(info.Icon, 20, C.Bone200, { Position = UDim2.fromOffset(16, 14), Parent = b })
		local label = Util.display(name, 15, C.Bone200, { Position = UDim2.fromOffset(48, 13), Parent = b })
		Util.selectable(b, function(on)
			if service ~= name then
				label.TextColor3 = on and C.Bone50 or C.Bone200
			end
		end)
		b.Activated:Connect(function()
			service = name
			ForgeMenu.Refresh(ctx)
		end)
		ui.services[name] = { b = b, bar = bar, icon = icon, label = label }
	end
	local ozzie = Util.panel({ Name = "Ozzie", AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(0, 240, 0, 70), Parent = content })
	Util.icon("forge", 26, Color3.fromRGB(255, 179, 107), { Position = UDim2.fromOffset(18, 22), Parent = ozzie })
	Util.display("Two-Hands Ozzie", 14, C.Bone100, { Position = UDim2.fromOffset(58, 16), Parent = ozzie })
	Util.caption("Kindle's Forge", C.Ash400, { Position = UDim2.fromOffset(58, 40), TextSize = 9, Parent = ozzie })
	ui.stage = Util.panel({ Name = "Stage", Position = UDim2.fromOffset(268, 0), Size = UDim2.new(1, -268 - 448, 1, 0), ClipsDescendants = true, Parent = content })
	ui.stage.BackgroundColor3 = Color3.fromRGB(13, 14, 17)
	ui.side = Util.panel({ Name = "Side", AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), Size = UDim2.new(0, 420, 1, 0), Parent = content })
	Util.padding(24, 24, 24, 24, ui.side)
end

local function slotCard(parent, name, rarity, size, props)
	local r = Theme.Rarity[rarity]
	local f = Util.new("Frame", { BackgroundColor3 = C.Ash900, Size = UDim2.fromOffset(size, size) })
	for k, v in pairs(props or {}) do
		f[k] = v
	end
	Util.corner(6, f)
	Util.new("UIStroke", { Color = r.Color, Thickness = 1.5, Transparency = 0.15, Parent = f })
	Util.new("UIGradient", { Rotation = 90, Color = ColorSequence.new(Color3.fromRGB(26, 28, 32), r.Color:Lerp(Color3.fromRGB(26, 28, 32), 0.65)), Parent = f })
	Util.icon(rarity == "Celestial" and "celestial" or "inventory", math.floor(size * 0.42), r.Text, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Parent = f })
	f.Parent = parent
	return f
end

local function kv(parent, k, v, order, color)
	local r = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 24), LayoutOrder = order, Parent = parent })
	Util.text({ Text = k, FontFace = Theme.Fonts.UISemi, TextSize = 13, TextColor3 = C.Ash400, Position = UDim2.fromOffset(0, 3), Parent = r })
	Util.number(v, 15, color or C.Bone50, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, 2), TextXAlignment = Enum.TextXAlignment.Right, Parent = r })
end

function ForgeMenu.Refresh(ctx)
	if not ui.stage then
		return
	end
	for name, s in pairs(ui.services) do
		local on = (name == service)
		s.bar.Visible = on
		s.b.BackgroundTransparency = on and 0.9 or 1
		s.label.TextColor3 = on and C.WhiteGold or C.Bone200
		if s.icon:IsA("TextLabel") then
			s.icon.TextColor3 = on and C.WhiteGold or C.Bone200
		end
	end
	Util.clear(ui.stage, true)
	Util.clear(ui.side, true)
	if service == "Celestial" then
		ForgeMenu._celestial(ctx)
	elseif service == "Enhance" then
		ForgeMenu._enhance(ctx)
	elseif service == "Craft" then
		ForgeMenu._craft(ctx)
	else
		ForgeMenu._generic(ctx)
	end
end

function ForgeMenu._celestial(ctx)
	local D = ctx.DataProvider
	local cel = D.Get("Forge").Celestial
	local stage = ui.stage
	local center = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 20), Size = UDim2.fromOffset(700, 600), Parent = stage })
	local cx, cy, R = 350, 300, 220
	local ringFrame = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(cx, cy), Size = UDim2.fromOffset(R * 2, R * 2), Parent = center })
	Util.corner(UDim.new(0.5, 0), ringFrame)
	Util.new("UIStroke", { Color = C.WhiteGold, Thickness = 1, Transparency = 0.85, Parent = ringFrame })
	local missing = nil
	for i, ing in ipairs(cel.Ingredients) do
		local a = math.rad(-90 + (i - 1) * 72)
		local x, y = cx + R * math.cos(a), cy + R * math.sin(a)
		local have = D.CountOf(ing.Id)
		local ok = have >= ing.Need
		if not ok and not missing then
			missing = string.format("Missing %d %s", ing.Need - have, ing.Name)
		end
		-- spoke from the centre to the ingredient
		local len = R - 50
		local spoke = Util.new("Frame", { BackgroundColor3 = ok and C.WhiteGold or C.Bad, BackgroundTransparency = ok and 0.55 or 0.4, BorderSizePixel = 0, AnchorPoint = Vector2.new(0, 0.5),
			Position = UDim2.fromOffset(cx + 70 * math.cos(a), cy + 70 * math.sin(a)), Size = UDim2.fromOffset(len - 70, 1.5), Rotation = math.deg(a), Parent = center })
		spoke.ZIndex = 1
		local holder = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(x, y + 20), Size = UDim2.fromOffset(170, 130), ZIndex = 2, Parent = center })
		slotCard(holder, ing.Name, ing.Rarity, 76, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.fromScale(0.5, 0) })
		Util.text({ Text = ing.Name, FontFace = Theme.Fonts.UIBold, TextSize = 12, TextColor3 = C.Bone100, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 82), TextXAlignment = Enum.TextXAlignment.Center, Parent = holder })
		Util.number((ok and "\226\156\147 " or "\226\156\149 ") .. have .. " / " .. ing.Need, 13, ok and C.Good or C.Bad, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 102), TextXAlignment = Enum.TextXAlignment.Center, Parent = holder })
	end
	local res = slotCard(center, cel.Result.Name, "Celestial", 132, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(cx, cy), ZIndex = 3 })
	local glow = Util.new("Frame", { BackgroundColor3 = C.WhiteGold, BackgroundTransparency = 0.88, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.new(1, 50, 1, 50), ZIndex = 2, Parent = res })
	Util.corner(UDim.new(0.5, 0), glow)
	Util.display(cel.Result.Name, 30, C.WhiteGold, { AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -76), TextXAlignment = Enum.TextXAlignment.Center, Wide = true, Parent = stage })
	Util.caption("Celestial " .. string.lower(cel.Result.Kind) .. " \194\183 forge only", Theme.Rarity.Celestial.Color, { AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -54), TextXAlignment = Enum.TextXAlignment.Center, Parent = stage })
	Util.text({ Text = cel.Result.Effect, TextSize = 13, TextColor3 = C.Bone200, AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -24), TextXAlignment = Enum.TextXAlignment.Center, Parent = stage })
	-- side panel
	local col = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = ui.side })
	Util.list(Enum.FillDirection.Vertical, 10, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, col)
	Util.display("Celestial forging", 15, C.Bone100, { Wide = true, LayoutOrder = 1, Parent = col })
	Util.text({ Text = "Mythic item + any boss trophy + 3 Fallen Star Fragments + 10 Starshards + 5 Stardust Ingots. " .. SERVICE_INFO.Celestial.Text, TextSize = 13, TextColor3 = C.Bone200, TextWrapped = true, Size = UDim2.new(1, 0, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, LayoutOrder = 2, Parent = col })
	Util.rule({ LayoutOrder = 3, Parent = col })
	kv(col, "Stat multiplier", "\195\1512.30 \226\134\146 \195\1512.80", 4)
	kv(col, "Substats", "4 \226\134\146 5", 5)
	kv(col, "Sockets", "3 (kept)", 6)
	kv(col, "Enhancement / item level", "kept", 7)
	Util.rule({ LayoutOrder = 8, Parent = col })
	local cur = D.Get("Currency")
	kv(col, "Cost", NumberFormat.short(cel.Cost) .. " Star Dust", 9, C.StarDust)
	kv(col, "Paid from", "Banked " .. NumberFormat.short(cur.Banked), 10, C.Bone100)
	local actions = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 108), Parent = ui.side })
	if missing then
		local warn = Util.new("Frame", { BackgroundColor3 = C.Bad, BackgroundTransparency = 0.92, Size = UDim2.new(1, 0, 0, 42), Parent = actions })
		Util.corner(4, warn)
		Util.new("UIStroke", { Color = C.Bad, Thickness = 1, Transparency = 0.5, Parent = warn })
		Util.text({ Text = missing, FontFace = Theme.Fonts.UISemi, TextSize = 13, TextColor3 = C.Hostile, Position = UDim2.fromOffset(14, 12), Parent = warn })
	end
	local _, forge = Util.button("Forge \194\183 " .. NumberFormat.short(cel.Cost), "primary", { AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 50), TextSize = 16, Parent = actions }, function()
		local ok, msg = D.Forge("Celestial")
		ctx.Toast(ok and "Ozzie lights the Celestial furnace (hook the server forge)" or msg, ok)
	end)
	forge.SetEnabled(missing == nil)
	ui.first = ui.services.Celestial.b
end

function ForgeMenu._enhance(ctx)
	local D = ctx.DataProvider
	local inv = D.Get("Inventory")
	local forge = D.Get("Forge")
	local candidates = {}
	for _, slot in ipairs(inv.SlotOrder) do
		local it = inv.Equipped[slot]
		if it then
			table.insert(candidates, it)
		end
	end
	for _, it in ipairs(inv.Bag) do
		if it.Slot then
			table.insert(candidates, it)
		end
	end
	enhanceUid = enhanceUid or (candidates[1] and candidates[1].Uid)
	local picked = enhanceUid and D.FindItem(enhanceUid)
	local listFrame = Util.new("ScrollingFrame", { BackgroundTransparency = 1, BorderSizePixel = 0, Position = UDim2.fromOffset(20, 20), Size = UDim2.new(0, 330, 1, -40), CanvasSize = UDim2.new(0, 0, 0, 0), AutomaticCanvasSize = Enum.AutomaticSize.Y, ScrollBarThickness = 3, ScrollBarImageColor3 = C.Ash500, Parent = ui.stage })
	Util.list(Enum.FillDirection.Vertical, 6, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, listFrame)
	for i, it in ipairs(candidates) do
		local r = Theme.Rarity[it.Rarity]
		local sel = (it.Uid == enhanceUid)
		local b = Util.new("TextButton", { AutoButtonColor = false, Text = "", BackgroundColor3 = C.Lantern, BackgroundTransparency = sel and 0.9 or 1, Size = UDim2.new(1, -8, 0, 46), LayoutOrder = i, Parent = listFrame })
		Util.corner(4, b)
		local st = Util.stroke(sel and C.Lantern or C.Line, 1, sel and 0.4 or 0.9, b)
		Util.new("Frame", { BackgroundColor3 = r.Color, BorderSizePixel = 0, Position = UDim2.fromOffset(0, 8), Size = UDim2.fromOffset(3, 30), Parent = b })
		Util.text({ Text = it.Name, FontFace = Theme.Fonts.UIBold, TextSize = 13, TextColor3 = r.Text, Position = UDim2.fromOffset(14, 6), Parent = b })
		Util.number(string.format("+%d \194\183 Lv %s", it.Enhance or 0, NumberFormat.commas(it.Level or 1)), 12, C.Ash300, { Position = UDim2.fromOffset(14, 24), Parent = b })
		Util.selectable(b, function(on)
			st.Transparency = (on or sel) and 0.4 or 0.9
		end)
		b.Activated:Connect(function()
			enhanceUid = it.Uid
			ForgeMenu.Refresh(ctx)
		end)
		if i == 1 then
			ui.first = b
		end
	end
	if not picked then
		return
	end
	local target = math.min(20, (picked.Enhance or 0) + 1)
	local chance = forge.EnhanceChance(target)
	local cost = forge.EnhanceCost(picked.Level or 1, target)
	local stage = Util.new("Frame", { BackgroundTransparency = 1, Position = UDim2.fromOffset(370, 20), Size = UDim2.new(1, -390, 1, -40), Parent = ui.stage })
	slotCard(stage, picked.Name, picked.Rarity, 150, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 60) })
	Util.display(picked.Name, 24, Theme.Rarity[picked.Rarity].Text, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 230), TextXAlignment = Enum.TextXAlignment.Center, Parent = stage })
	Util.number(string.format("+%d  \226\134\146  +%d", picked.Enhance or 0, target), 40, C.Lantern, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 270), TextXAlignment = Enum.TextXAlignment.Center, Parent = stage })
	if picked.Attack then
		local base = picked.Attack / (1 + 0.03 * (picked.Enhance or 0))
		Util.number(string.format("Attack %s \226\134\146 %s", NumberFormat.commas(picked.Attack), NumberFormat.commas(math.floor(base * (1 + 0.03 * target)))), 16, C.Bone100, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 326), TextXAlignment = Enum.TextXAlignment.Center, Parent = stage })
	end
	local col = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = ui.side })
	Util.list(Enum.FillDirection.Vertical, 10, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, col)
	Util.display("Enhance", 15, C.Bone100, { Wide = true, LayoutOrder = 1, Parent = col })
	Util.text({ Text = SERVICE_INFO.Enhance.Text .. " +1 to +5 always succeed; success drops to 10% by +20. Failing never destroys an item. Above +10 a failure drops it one step, unless a Starshard protects it.", TextSize = 13, TextColor3 = C.Bone200, TextWrapped = true, Size = UDim2.new(1, 0, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, LayoutOrder = 2, Parent = col })
	Util.rule({ LayoutOrder = 3, Parent = col })
	kv(col, "Success chance", NumberFormat.percent(chance, 0), 4, chance >= 0.5 and C.Good or C.Lantern)
	kv(col, "Cost", NumberFormat.short(cost) .. " Star Dust", 5, C.StarDust)
	kv(col, "On failure", target > 10 and (protect and "Protected" or "Drops to +" .. ((picked.Enhance or 0) - 1)) or "Nothing lost", 6, C.Bone100)
	local tog = Util.new("TextButton", { AutoButtonColor = false, Text = "", BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 30), LayoutOrder = 7, Parent = col })
	local box = Util.new("Frame", { BackgroundColor3 = protect and C.Lantern or C.White, BackgroundTransparency = protect and 0.6 or 0.92, Size = UDim2.fromOffset(46, 24), Position = UDim2.fromOffset(0, 3), Parent = tog })
	Util.corner(UDim.new(0.5, 0), box)
	local knob = Util.new("Frame", { BackgroundColor3 = protect and C.Lantern or C.Ash400, Size = UDim2.fromOffset(16, 16), Position = UDim2.fromOffset(protect and 26 or 4, 4), Parent = box })
	Util.corner(UDim.new(0.5, 0), knob)
	Util.text({ Text = string.format("Use a Starshard (you have %d)", D.CountOf("starshard")), FontFace = Theme.Fonts.UISemi, TextSize = 13, TextColor3 = C.Bone100, Position = UDim2.fromOffset(58, 6), Parent = tog })
	Util.selectable(tog)
	tog.Activated:Connect(function()
		protect = not protect
		ForgeMenu.Refresh(ctx)
	end)
	local actions = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 50), Parent = ui.side })
	local _, go = Util.button("Enhance \194\183 " .. NumberFormat.short(cost), "primary", { Size = UDim2.fromScale(1, 1), TextSize = 16, Parent = actions }, function()
		local ok, msg = D.Forge("Enhance", { Uid = picked.Uid, Protect = protect })
		ctx.Toast(msg, ok)
	end)
	go.SetEnabled((picked.Enhance or 0) < 20)
end

function ForgeMenu._craft(ctx)
	local list = Util.new("ScrollingFrame", { BackgroundTransparency = 1, BorderSizePixel = 0, Position = UDim2.fromOffset(24, 24), Size = UDim2.new(1, -48, 1, -48), CanvasSize = UDim2.new(0, 0, 0, 0), AutomaticCanvasSize = Enum.AutomaticSize.Y, ScrollBarThickness = 3, ScrollBarImageColor3 = C.Ash500, Parent = ui.stage })
	Util.list(Enum.FillDirection.Vertical, 6, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, list)
	for i, r in ipairs(RECIPES) do
		local b = Util.new("TextButton", { AutoButtonColor = false, Text = "", BackgroundColor3 = C.White, BackgroundTransparency = 0.98, Size = UDim2.new(1, -8, 0, 54), LayoutOrder = i, Parent = list })
		Util.corner(4, b)
		local st = Util.stroke(C.Line, 1, Theme.Line.Faint, b)
		Util.display(r[1], 15, C.Bone50, { Position = UDim2.fromOffset(16, 8), Parent = b })
		Util.text({ Text = r[2], TextSize = 12, TextColor3 = C.Ash300, Position = UDim2.fromOffset(16, 31), Parent = b })
		Util.number(NumberFormat.big(r[3]), 15, C.StarDust, { AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, -16, 0.5, 0), TextXAlignment = Enum.TextXAlignment.Right, Parent = b })
		Util.selectable(b, function(on)
			st.Transparency = on and 0.3 or Theme.Line.Faint
		end)
		b.Activated:Connect(function()
			ctx.Toast("Craft " .. r[1] .. ": hook DataProvider.Forge(\"Craft\") to your server recipe service")
		end)
		if i == 1 then
			ui.first = b
		end
	end
	local col = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = ui.side })
	Util.list(Enum.FillDirection.Vertical, 10, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, col)
	Util.display("Craft", 15, C.Bone100, { Wide = true, LayoutOrder = 1, Parent = col })
	Util.text({ Text = SERVICE_INFO.Craft.Text, TextSize = 13, TextColor3 = C.Bone200, TextWrapped = true, Size = UDim2.new(1, 0, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, LayoutOrder = 2, Parent = col })
end

function ForgeMenu._generic(ctx)
	local info = SERVICE_INFO[service]
	Util.icon(info.Icon, 64, C.Bone200, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.42), Parent = ui.stage })
	Util.display(service, 26, C.Bone50, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.fromScale(0.5, 0.52), TextXAlignment = Enum.TextXAlignment.Center, Wide = true, Parent = ui.stage })
	Util.text({ Text = info.Text, TextSize = 14, TextColor3 = C.Bone200, TextWrapped = true, AutomaticSize = Enum.AutomaticSize.Y, Size = UDim2.fromOffset(520, 0), AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.fromScale(0.5, 0.6), TextXAlignment = Enum.TextXAlignment.Center, Parent = ui.stage })
	local col = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = ui.side })
	Util.list(Enum.FillDirection.Vertical, 10, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, col)
	Util.display(service, 15, C.Bone100, { Wide = true, LayoutOrder = 1, Parent = col })
	Util.text({ Text = "Pick an item from your bag. This service is wired to DataProvider.Forge(\"" .. service .. "\", args); connect it to the server's Forge service.", TextSize = 13, TextColor3 = C.Bone200, TextWrapped = true, Size = UDim2.new(1, 0, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, LayoutOrder = 2, Parent = col })
	Util.button(service, "primary", { AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 50), Parent = ui.side }, function()
		local ok, msg = ctx.DataProvider.Forge(service, {})
		ctx.Toast(msg, ok)
	end)
	ui.first = ui.services[service].b
end

function ForgeMenu.FirstSelection()
	return ui.first or (ui.services and ui.services.Celestial.b)
end

function ForgeMenu.Hints(mode)
	if mode == "Gamepad" then
		return { { { pad = { Enum.KeyCode.ButtonX } }, "Forge" } }
	end
	return { { { kbm = Enum.KeyCode.Return }, "Forge" } }
end

return ForgeMenu
