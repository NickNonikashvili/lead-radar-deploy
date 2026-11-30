--[[
	AFTERSKY UI · ConstellationsMenu (GDD sections 2 and 12)
	Your Sky (every constellation you own, by grade, with Mastery 1-100), the three Bonded and the one
	Channeled, Realign (1.5 s channel, 12 s cooldown, blocked 3 s after damage), and the Living Sky:
	one star for every constellation owned by players in this server, no names, plus the Lantern's Count.
	Unowned constellations never appear by name (nothing is marked); the ??? is just a hole in the sky.
]]

local Modules = script.Parent.Parent
local Theme = require(Modules.Theme)
local Util = require(Modules.Util)
local Input = require(Modules.Input)
local NumberFormat = require(Modules.NumberFormat)

local C = Theme.Colors
local ConstellationsMenu = {
	Id = "constellations", Title = "Constellations", Action = "Constellations",
	Subtitle = "Your Sky \194\183 Mastery \194\183 the Living Sky",
	DataKeys = { "Constellations" },
}

local ui = {}
local selectedId = nil
local gradeFilter = "All"

local function tintOf(grade)
	return grade == "Unknown" and C.White or Theme.Grade[grade].Color
end

local function hash(str)
	local h = 7
	for i = 1, string.len(str) do
		h = (h * 31 + string.byte(str, i)) % 1000003
	end
	return h
end

local function glyph(grade, size, props)
	local g = Theme.Grade[grade]
	local p = props or {}
	local img = Theme.image("Grades/grade_" .. string.lower(grade) .. ".png")
	if img then
		p.BackgroundTransparency = 1
		p.Image = img
		p.Size = p.Size or UDim2.fromOffset(size, size)
		return Util.new("ImageLabel", p)
	end
	p.Text = g.Glyph
	p.FontFace = Theme.Fonts.Fallback
	p.TextSize = size
	p.TextColor3 = tintOf(grade)
	p.TextXAlignment = Enum.TextXAlignment.Center
	p.Size = p.Size or UDim2.fromOffset(size, size)
	p.AutomaticSize = Enum.AutomaticSize.None
	local t = Util.text(p)
	if grade == "Unknown" then
		t.TextColor3 = C.Black
		Util.new("UIStroke", { Color = C.White, Thickness = 1, ApplyStrokeMode = Enum.ApplyStrokeMode.Contextual, Parent = t })
	end
	return t
end

function ConstellationsMenu.Build(content, ctx)
	-- left: bonded + your sky
	local left = Util.new("Frame", { Name = "Left", BackgroundTransparency = 1, Size = UDim2.new(0, 380, 1, 0), Parent = content })
	local bonded = Util.panel({ Name = "Bonded", Size = UDim2.new(1, 0, 0, 196), Parent = left })
	Util.padding(16, 14, 16, 14, bonded)
	Util.display("Bonded \194\183 3", 15, C.Bone100, { Wide = true, Parent = bonded })
	ui.bonded = Util.new("Frame", { BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 30), Size = UDim2.new(1, 0, 1, -30), Parent = bonded })
	Util.list(Enum.FillDirection.Horizontal, 10, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, ui.bonded)
	local sky = Util.panel({ Name = "YourSky", Position = UDim2.fromOffset(0, 212), Size = UDim2.new(1, 0, 1, -212), Parent = left })
	Util.padding(16, 14, 16, 14, sky)
	Util.display("Your Sky", 15, C.Bone100, { Wide = true, Parent = sky })
	ui.ownedCount = Util.number("", 14, C.Bone50, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), RichText = true, Parent = sky })
	local chips = Util.new("Frame", { BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 30), Size = UDim2.new(1, 0, 0, 26), Parent = sky })
	Util.list(Enum.FillDirection.Horizontal, 6, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, chips)
	ui.chips = {}
	for i, f in ipairs({ "All", "Historical", "Fable", "GodTier" }) do
		local b = Util.button(f == "GodTier" and "God Tier" or f, "secondary", { Size = UDim2.fromOffset(0, 24), AutomaticSize = Enum.AutomaticSize.X, TextSize = 10, LayoutOrder = i, Parent = chips }, function()
			gradeFilter = f
			ConstellationsMenu.Refresh(ctx)
		end)
		Util.padding(9, 0, 9, 0, b)
		ui.chips[f] = b
	end
	ui.list = Util.new("ScrollingFrame", { Name = "List", BackgroundTransparency = 1, BorderSizePixel = 0, Position = UDim2.fromOffset(0, 66), Size = UDim2.new(1, 0, 1, -66), CanvasSize = UDim2.new(0, 0, 0, 0), AutomaticCanvasSize = Enum.AutomaticSize.Y, ScrollBarThickness = 3, ScrollBarImageColor3 = C.Ash500, Parent = sky })
	Util.list(Enum.FillDirection.Vertical, 2, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, ui.list)

	-- centre: the Living Sky
	local skyPanel = Util.panel({ Name = "LivingSky", Position = UDim2.fromOffset(404, 0), Size = UDim2.new(1, -404 - 444, 1, 0), ClipsDescendants = true, Parent = content })
	skyPanel.BackgroundColor3 = Color3.fromRGB(7, 8, 11)
	ui.skyField = Util.new("Frame", { Name = "Field", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = skyPanel })
	Util.display("The Living Sky", 16, C.Bone100, { Position = UDim2.fromOffset(24, 20), Wide = true, ZIndex = 5, Parent = skyPanel })
	ui.serverStars = Util.caption("", C.Ash400, { Position = UDim2.fromOffset(24, 46), TextSize = 9, ZIndex = 5, Parent = skyPanel })
	Util.caption("The Count", C.Ash400, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -24, 0, 20), TextSize = 9, ZIndex = 5, Parent = skyPanel })
	ui.count = Util.number("", 26, Color3.fromRGB(255, 217, 160), { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -24, 0, 34), TextXAlignment = Enum.TextXAlignment.Right, ZIndex = 5, Parent = skyPanel })
	Util.caption("Stars remembered \194\183 every server, ever", C.Ash400, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -24, 0, 70), TextSize = 9, ZIndex = 5, Parent = skyPanel })
	Util.text({ Text = "\226\151\175 Ring: Mastery 100      \194\183 Other Strays' stars: no names", TextSize = 12, TextColor3 = C.Ash300, AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, 24, 1, -18), ZIndex = 5, Parent = skyPanel })

	-- right: detail
	ui.detail = Util.panel({ Name = "Detail", AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), Size = UDim2.new(0, 420, 1, 0), Parent = content })
	Util.padding(22, 22, 22, 22, ui.detail)
end

local function findOwned(cons, id)
	for _, c in ipairs(cons.Owned) do
		if c.Id == id then
			return c
		end
	end
	return nil
end

function ConstellationsMenu.Refresh(ctx)
	if not ui.list then
		return
	end
	local D = ctx.DataProvider
	local cons = D.Get("Constellations")
	selectedId = selectedId or cons.Channeled
	ui.ownedCount.Text = string.format('%d <font color="#787c83">/ %d</font>', #cons.Owned, cons.TotalInGame)
	ui.serverStars.Text = Util.track("Tonight in this server \194\183 " .. cons.ServerStars .. " stars")
	ui.count.Text = NumberFormat.commas(cons.Count)
	for f, b in pairs(ui.chips) do
		b.TextColor3 = (f == gradeFilter) and C.Lantern or C.Bone200
	end
	-- bonded cards
	Util.clear(ui.bonded, true)
	ui.firstBonded = nil
	for i = 1, 3 do
		local c = findOwned(cons, cons.Bonded[i] or "")
		local channeled = c and c.Id == cons.Channeled
		local tint = c and tintOf(c.Grade) or C.Ash500
		local b = Util.new("TextButton", { Name = "Bonded" .. i, AutoButtonColor = false, Text = "", BackgroundColor3 = tint, BackgroundTransparency = channeled and 0.9 or 0.98, Size = UDim2.new(1 / 3, -7, 1, 0), LayoutOrder = i, Parent = ui.bonded })
		Util.corner(5, b)
		local st = Util.stroke(channeled and tint or C.Line, 1, channeled and 0.2 or Theme.Line.Normal, b)
		if c then
			local img = Theme.ConstellationImages[c.Id]
			if img and Theme.UseImages then
				Util.new("ImageLabel", { BackgroundTransparency = 1, Image = img, ScaleType = Enum.ScaleType.Fit, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 10), Size = UDim2.fromOffset(62, 62), Parent = b })
			else
				glyph(c.Grade, 46, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 14), Parent = b })
			end
			Util.text({ Text = string.upper(string.gsub(c.Name, "^The ", "")), FontFace = Theme.Fonts.Display, TextSize = 12, TextColor3 = tint, TextWrapped = true, AutomaticSize = Enum.AutomaticSize.None, Size = UDim2.new(1, -8, 0, 30), AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 80), TextXAlignment = Enum.TextXAlignment.Center, Parent = b })
			Util.caption(channeled and "Channeled" or "Bonded", channeled and tint or C.Ash400, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 118), TextSize = 8, TextXAlignment = Enum.TextXAlignment.Center, Parent = b })
		else
			Util.caption("Empty", C.Ash500, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Parent = b })
		end
		Util.selectable(b, function(on)
			st.Transparency = on and 0 or (channeled and 0.2 or Theme.Line.Normal)
		end)
		b.Activated:Connect(function()
			if c then
				selectedId = c.Id
				ConstellationsMenu.Refresh(ctx)
			end
		end)
		if i == 1 then
			ui.firstBonded = b
		end
	end
	-- owned list
	Util.clear(ui.list, true)
	for i, c in ipairs(cons.Owned) do
		if gradeFilter == "All" or c.Grade == gradeFilter then
			local sel = (c.Id == selectedId)
			local tint = tintOf(c.Grade)
			local row = Util.new("TextButton", { Name = "Owned_" .. c.Id, AutoButtonColor = false, Text = "", BackgroundColor3 = C.WhiteGold, BackgroundTransparency = sel and 0.93 or 1, Size = UDim2.new(1, -6, 0, 38), LayoutOrder = i, Parent = ui.list })
			Util.corner(4, row)
			local st = Util.stroke(C.WhiteGold, 1, sel and 0.6 or 1, row)
			glyph(c.Grade, 18, { Position = UDim2.fromOffset(10, 10), Parent = row })
			Util.text({ Text = c.Name, FontFace = Theme.Fonts.UIBold, TextSize = 13, TextColor3 = C.Bone100, Position = UDim2.fromOffset(40, 10), Parent = row })
			local track = Util.new("Frame", { BackgroundColor3 = C.White, BackgroundTransparency = 0.92, BorderSizePixel = 0, AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, -46, 0.5, 0), Size = UDim2.fromOffset(90, 4), Parent = row })
			Util.new("Frame", { BackgroundColor3 = tint, BorderSizePixel = 0, Size = UDim2.fromScale(c.Mastery / 100, 1), Parent = track })
			Util.number(tostring(c.Mastery), 12, c.Mastery >= 100 and tint or C.Bone200, { AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, -10, 0.5, 0), TextXAlignment = Enum.TextXAlignment.Right, Parent = row })
			Util.selectable(row, function(on)
				st.Transparency = (on or sel) and 0.6 or 1
			end)
			row.Activated:Connect(function()
				selectedId = c.Id
				ConstellationsMenu.Refresh(ctx)
			end)
		end
	end
	ConstellationsMenu._sky(ctx, cons)
	ConstellationsMenu._detail(ctx, cons)
end

function ConstellationsMenu._sky(ctx, cons)
	local field = ui.skyField
	Util.clear(field)
	-- other Strays' stars: points of light, no names (seeded so they stay put)
	local seed = 5
	local function rnd()
		seed = (seed * 9301 + 49297) % 233280
		return seed / 233280
	end
	local palette = { C.Star, C.Amber, C.SilverBlue, C.WhiteGold }
	for _ = 1, math.max(0, cons.ServerStars - #cons.Owned) do
		local sz = 1 + math.floor(rnd() * 3)
		local dot = Util.new("Frame", { BackgroundColor3 = palette[1 + math.floor(rnd() * 4)], BackgroundTransparency = 0.25 + rnd() * 0.5, BorderSizePixel = 0, Position = UDim2.fromScale(rnd(), rnd()), Size = UDim2.fromOffset(sz, sz), Parent = field })
		Util.corner(UDim.new(0.5, 0), dot)
	end
	-- your stars, placed by a hash of their id ("the correct place in the heavens" lives in the server's sky data)
	for _, c in ipairs(cons.Owned) do
		local h = hash(c.Id)
		local x = 0.12 + (h % 1000) / 1000 * 0.76
		local y = 0.18 + (math.floor(h / 1000) % 1000) / 1000 * 0.66
		local sel = (c.Id == selectedId)
		local tint = tintOf(c.Grade)
		local size = sel and 120 or 74
		local holder = Util.new("TextButton", { Name = "Star_" .. c.Id, AutoButtonColor = false, Text = "", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(x, y), Size = UDim2.fromOffset(size, size), ZIndex = 3, Parent = field })
		local img = Theme.ConstellationImages[c.Id]
		if img and Theme.UseImages then
			Util.new("ImageLabel", { BackgroundTransparency = 1, Image = img, ScaleType = Enum.ScaleType.Fit, Size = UDim2.fromScale(1, 1), ZIndex = 3, Parent = holder })
		else
			glyph(c.Grade, sel and 46 or 28, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), ZIndex = 3, Parent = holder })
		end
		if c.Mastery >= 100 then
			local ring = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.new(1, 16, 1, 16), ZIndex = 2, Parent = holder })
			Util.corner(UDim.new(0.5, 0), ring)
			Util.new("UIStroke", { Color = tint, Thickness = 1.5, Transparency = 0.35, Parent = ring })
		end
		if sel then
			local ring = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.new(1, 34, 1, 34), ZIndex = 2, Parent = holder })
			Util.corner(UDim.new(0.5, 0), ring)
			Util.new("UIStroke", { Color = C.WhiteGold, Thickness = 1, Transparency = 0.55, Parent = ring })
		end
		Util.selectable(holder)
		holder.Activated:Connect(function()
			selectedId = c.Id
			ConstellationsMenu.Refresh(ctx)
		end)
	end
	-- a nameless star: the ??? (a hole with a white edge), only if someone holds it
	if cons.UnknownHeld ~= false then
		local hole = Util.new("Frame", { BackgroundColor3 = C.Black, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.64, 0.46), Size = UDim2.fromOffset(13, 13), ZIndex = 3, Parent = field })
		Util.corner(UDim.new(0.5, 0), hole)
		Util.new("UIStroke", { Color = C.White, Thickness = 1, Parent = hole })
	end
end

function ConstellationsMenu._detail(ctx, cons)
	local D = ctx.DataProvider
	local d = ui.detail
	Util.clear(d, true)
	local c = findOwned(cons, selectedId)
	if not c then
		return
	end
	local g = Theme.Grade[c.Grade]
	local tint = tintOf(c.Grade)
	local col = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = d })
	Util.list(Enum.FillDirection.Vertical, 12, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, col)
	local head = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 56), LayoutOrder = 1, Parent = col })
	glyph(c.Grade, 46, { Position = UDim2.fromOffset(0, 4), Parent = head })
	Util.display(c.Name, 20, tint, { Position = UDim2.fromOffset(62, 4), Parent = head })
	Util.caption(g.Label .. ((c.Epithet and c.Epithet ~= "") and (" \194\183 " .. c.Epithet) or ""), g.Edge, { Position = UDim2.fromOffset(62, 34), TextSize = 9, Parent = head })
	-- mastery with milestones at 25 / 50 / 75 / 100 (cooldowns -5% each; 100 adds a ring in the Living Sky)
	local m = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 52), LayoutOrder = 2, Parent = col })
	Util.caption("Mastery", C.Ash400, { TextSize = 9, Parent = m })
	Util.number(string.format("%d / 100 \194\183 +%d%% power", c.Mastery, c.Mastery), 14, C.Bone50, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), Parent = m })
	local track = Util.new("Frame", { BackgroundColor3 = C.White, BackgroundTransparency = 0.92, BorderSizePixel = 0, Position = UDim2.fromOffset(0, 24), Size = UDim2.new(1, 0, 0, 6), Parent = m })
	Util.corner(3, track)
	local fill = Util.new("Frame", { BackgroundColor3 = tint, BorderSizePixel = 0, Size = UDim2.fromScale(c.Mastery / 100, 1), Parent = track })
	Util.corner(3, fill)
	for _, v in ipairs({ 25, 50, 75, 100 }) do
		Util.new("Frame", { BackgroundColor3 = (c.Mastery >= v) and tint or C.Ash500, BorderSizePixel = 0, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.new(v / 100, 0, 0.5, 0), Size = UDim2.fromOffset(2, 14), Parent = track })
	end
	Util.text({ Text = "Cooldowns \226\136\1465% at 25, 50, 75 and 100. Mastery 100 adds a ring to its star.", TextSize = 11, TextColor3 = C.Ash400, Position = UDim2.fromOffset(0, 36), Parent = m })
	-- powers (only for bonded constellations; the server sends kits it can use)
	local kit = cons.Powers[c.Id]
	if kit then
		local function power(keyText, name, desc, cd, order, isUlt)
			local r = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 50), LayoutOrder = order, Parent = col })
			Util.new("Frame", { AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 1), BackgroundColor3 = C.Line, BackgroundTransparency = Theme.Line.Faint, BorderSizePixel = 0, Parent = r })
			local g2
			if keyText == "Passive" then
				g2 = Util.icon("passive", 20, tint, { Position = UDim2.fromOffset(4, 6) })
			else
				local action = (keyText == "F") and "Ultimate" or ("Power" .. keyText)
				g2 = Input.Glyph(action, 24)
				g2.Position = UDim2.fromOffset(0, 4)
			end
			g2.Parent = r
			Util.text({ Text = name, FontFace = Theme.Fonts.UIBold, TextSize = 13, TextColor3 = isUlt and tint or C.Bone50, Position = UDim2.fromOffset(44, 2), Parent = r })
			Util.text({ Text = desc, TextSize = 11, TextColor3 = C.Ash300, TextWrapped = true, AutomaticSize = Enum.AutomaticSize.None, Size = UDim2.new(1, -110, 0, 28), TextYAlignment = Enum.TextYAlignment.Top, Position = UDim2.fromOffset(44, 20), Parent = r })
			Util.number(cd or "", 12, C.Ash300, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, 2), Parent = r })
		end
		if kit.Passive then
			power("Passive", kit.Passive.Name, kit.Passive.Desc, "", 3)
		end
		for i, p in ipairs(kit) do
			power(p.Key, p.Name, p.Desc, p.Cooldown .. " s", 3 + i)
		end
		if kit.Ultimate then
			power("F", kit.Ultimate.Name, kit.Ultimate.Desc, "Resonance", 10, true)
		end
	else
		Util.text({ Text = "Bond it at a campfire or in Kindle to put its powers on Z X C V.", TextSize = 13, TextColor3 = C.Ash300, TextWrapped = true, Size = UDim2.new(1, 0, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, LayoutOrder = 3, Parent = col })
	end
	-- actions
	local actions = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, 0, 1, -40), Size = UDim2.new(1, 0, 0, 42), Parent = d })
	Util.list(Enum.FillDirection.Horizontal, 10, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, actions)
	local isChanneled = (c.Id == cons.Channeled)
	local _, realign = Util.button(isChanneled and "Channeled" or "Realign", isChanneled and "secondary" or "primary", { Size = UDim2.new(0.5, -5, 1, 0), LayoutOrder = 1, Parent = actions }, function()
		local ok, msg = D.Realign(c.Id)
		ctx.Toast(ok and ("Channeling " .. c.Name) or msg, ok)
	end)
	realign.SetEnabled(not isChanneled)
	local isBonded = false
	for _, b in ipairs(cons.Bonded) do
		if b == c.Id then
			isBonded = true
		end
	end
	Util.button(isBonded and "Bonded" or "Bond to slot 3", "secondary", { Size = UDim2.new(0.5, -5, 1, 0), LayoutOrder = 2, Parent = actions }, function()
		if isBonded then
			return
		end
		local ok, msg = D.SetBonded(3, c.Id)
		ctx.Toast(ok and (c.Name .. " bonded") or msg, ok)
	end)
	Util.text({ Text = string.format("Realign: %.1f s channel, %d s cooldown, blocked 3 s after taking damage. Bonds change at a campfire or in Kindle.", cons.RealignChannel, cons.RealignCooldown), TextSize = 11, TextColor3 = C.Ash400, TextWrapped = true, AutomaticSize = Enum.AutomaticSize.None, Size = UDim2.new(1, 0, 0, 32), AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Parent = d })
end

function ConstellationsMenu.FirstSelection()
	return ui.firstBonded
end

function ConstellationsMenu.Hints(mode)
	if mode == "Gamepad" then
		return { { { pad = { Enum.KeyCode.ButtonX } }, "Realign" } }
	end
	return { { { kbm = Enum.KeyCode.R }, "Realign" } }
end

return ConstellationsMenu
