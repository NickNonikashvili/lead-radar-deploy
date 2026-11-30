--[[
	AFTERSKY UI · StatsMenu (GDD section 6)
	Seven stats, no cap. +/- per stat with quick-spend +1 / +10 / +100 or a typed amount, pending changes
	previewed before Confirm. The soft cap (2,000 points count fully, then (points - 2,000)^0.8) is drawn as a
	notch on each bar with the over-cap part hatched, and the effective value is shown.
	Presets (3, more from the Star Shop), Recommended spend, Reset (first free, then a Stat Reset Scroll).
]]

local Modules = script.Parent.Parent
local Theme = require(Modules.Theme)
local Util = require(Modules.Util)
local NumberFormat = require(Modules.NumberFormat)

local C = Theme.Colors
local StatsMenu = {
	Id = "stats", Title = "Stats", Action = "Stats",
	Subtitle = "No cap \194\183 soft cap after 2,000 points in a stat",
	DataKeys = { "Stats", "Player" },
}

local ui = {}
local pending = {}
local quick = 10

local function pendingTotal()
	local t = 0
	for _, v in pairs(pending) do
		t = t + v
	end
	return t
end

local function fmtPct(x)
	return NumberFormat.signedPercent(x, 1)
end

-- effect line for one stat at a given allocation (effective points after the soft cap)
local function effectText(name, points, cfg)
	local e = cfg.Effective(points)
	if name == "Vitality" then
		return string.format("+%s health \194\183 %s DR (cap 30%%)", NumberFormat.commas(20 * points), NumberFormat.percent(math.min(0.30, math.floor(points / 100) * 0.01), 1))
	elseif name == "Strength" then
		return points == 0 and "\226\128\148" or string.format("%s heavy weapon damage \194\183 %s knockback", fmtPct(0.002 * e), fmtPct(0.002 * e))
	elseif name == "Blade" then
		return string.format("%s blade damage \194\183 %s crit damage", fmtPct(0.002 * e), fmtPct(0.001 * e))
	elseif name == "Marksman" then
		return points == 0 and "\226\128\148" or string.format("%s ranged damage \194\183 %s projectile speed", fmtPct(0.002 * e), fmtPct(math.min(0.4, 0.001 * e)))
	elseif name == "Stellar" then
		return string.format("%s power damage \194\183 %s cooldown reduction", fmtPct(0.002 * e), NumberFormat.percent(math.min(0.25, 0.0002 * e), 1))
	elseif name == "Agility" then
		return string.format("+%d stamina \194\183 %s speed \194\183 %s attack speed", math.min(200, math.floor(0.5 * e)), fmtPct(math.min(0.30, 0.0002 * e)), fmtPct(math.min(0.25, 0.0005 * e)))
	elseif name == "Fortune" then
		return string.format("%s Star Dust \194\183 %s materials \194\183 %s luck", fmtPct(0.002 * e), fmtPct(0.001 * e), fmtPct(math.min(0.5, 0.0001 * e)))
	end
	return ""
end

local function derived(alloc, ctx)
	local D = ctx.DataProvider
	local cfg = D.StatsConfig
	local p = D.Get("Player")
	local s = D.Get("Stats")
	local function E(n)
		return cfg.Effective(alloc[n] or 0)
	end
	return {
		{ "Max health", NumberFormat.big(cfg.MaxHealth(p.Level, alloc.Vitality) + (s.Bonus.MaxHealth or 0)), "with gear and titles" },
		{ "Max stamina", tostring(math.min(300, 100 + math.min(200, math.floor(0.5 * E("Agility"))))), "cap 300" },
		{ "Level damage", NumberFormat.commas(cfg.LevelDamage(p.Level)), "10 + level" },
		{ "Damage reduction", NumberFormat.percent(math.min(0.30, math.floor(alloc.Vitality / 100) * 0.01), 1), "Vitality, cap 30%" },
		{ "Blade damage", fmtPct(0.002 * E("Blade")), "" },
		{ "Crit damage", fmtPct(0.001 * E("Blade")), "" },
		{ "Power damage", fmtPct(0.002 * E("Stellar")), "Stellar" },
		{ "Power cooldown", "\226\136\146" .. NumberFormat.percent(math.min(0.25, 0.0002 * E("Stellar")), 1), "cap 25%" },
		{ "Move speed", fmtPct(math.min(0.30, 0.0002 * E("Agility"))), "cap 30%" },
		{ "Attack speed", fmtPct(math.min(0.25, 0.0005 * E("Agility"))), "cap 25%" },
		{ "Star Dust find", fmtPct(0.002 * E("Fortune")), "Fortune" },
		{ "Rare luck", fmtPct(math.min(0.5, 0.0001 * E("Fortune"))), "cap 50%" },
	}
end

local function change(name, delta, ctx)
	local s = ctx.DataProvider.Get("Stats")
	local cur = pending[name] or 0
	local free = s.Points - pendingTotal()
	if delta > 0 then
		delta = math.min(delta, free)
	else
		delta = math.max(delta, -cur) -- you can only take back what is pending
	end
	if delta == 0 then
		if free <= 0 and delta >= 0 then
			ctx.Toast("No points left", false)
		end
		return
	end
	pending[name] = cur + delta
	if pending[name] == 0 then
		pending[name] = nil
	end
	StatsMenu.Refresh(ctx)
end

-- ------------------------------------------------------------------ build
function StatsMenu.Build(content, ctx)
	-- left: points, quick spend, presets, actions
	local left = Util.panel({ Name = "Left", Size = UDim2.new(0, 360, 1, 0), Parent = content })
	Util.padding(26, 26, 26, 26, left)
	Util.caption("Points available", C.Ash400, { Position = UDim2.fromOffset(0, 0), Parent = left })
	local pointsRow = Util.new("Frame", { BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 14), Size = UDim2.fromOffset(0, 70), AutomaticSize = Enum.AutomaticSize.X, Parent = left })
	Util.list(Enum.FillDirection.Horizontal, 14, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Bottom, pointsRow)
	ui.points = Util.number("0", 64, C.Lantern, { LayoutOrder = 1, Parent = pointsRow })
	ui.pendingLabel = Util.number("", 18, C.Ash400, { LayoutOrder = 2, Parent = pointsRow })
	ui.earned = Util.text({ Text = "", TextSize = 12, TextColor3 = C.Ash400, Position = UDim2.fromOffset(0, 90), Parent = left })
	Util.caption("Quick spend", C.Ash400, { Position = UDim2.fromOffset(0, 124), Parent = left })
	local seg = Util.new("Frame", { Name = "QuickSpend", BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 144), Size = UDim2.new(1, 0, 0, 34), Parent = left })
	Util.list(Enum.FillDirection.Horizontal, 6, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, seg)
	ui.quickButtons = {}
	for i, amount in ipairs({ 1, 10, 100 }) do
		local b, api = Util.button("+" .. amount, "secondary", { Size = UDim2.fromOffset(62, 34), TextSize = 13, LayoutOrder = i, Parent = seg }, function()
			quick = amount
			StatsMenu.Refresh(ctx)
		end)
		ui.quickButtons[amount] = { b = b, api = api }
	end
	ui.typed = Util.new("TextBox", {
		Name = "TypedAmount", PlaceholderText = "Type\226\128\166", Text = "", ClearTextOnFocus = true, BackgroundColor3 = C.White, BackgroundTransparency = 0.96,
		FontFace = Theme.Fonts.Display, TextSize = 14, TextColor3 = C.Bone50, PlaceholderColor3 = C.Ash400, Size = UDim2.fromOffset(100, 34), LayoutOrder = 4, Parent = seg,
	})
	Util.corner(4, ui.typed)
	Util.stroke(C.Line, 1, Theme.Line.Normal, ui.typed)
	ui.typed.FocusLost:Connect(function()
		local v = tonumber(ui.typed.Text)
		if v and v >= 1 then
			quick = math.floor(v)
		end
		StatsMenu.Refresh(ctx)
	end)
	Util.caption("Presets", C.Ash400, { Position = UDim2.fromOffset(0, 198), Parent = left })
	ui.presets = Util.new("Frame", { Name = "Presets", BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 220), Size = UDim2.new(1, 0, 0, 300), Parent = left })
	Util.list(Enum.FillDirection.Vertical, 10, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, ui.presets)
	local actions = Util.new("Frame", { Name = "Actions", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, 0, 1, -26), Size = UDim2.new(1, 0, 0, 42), Parent = left })
	Util.list(Enum.FillDirection.Horizontal, 10, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, actions)
	Util.button("Recommended", "secondary", { Size = UDim2.new(0.5, -5, 1, 0), LayoutOrder = 1, Parent = actions }, function()
		pending = ctx.DataProvider.RecommendStats()
		for k, v in pairs(pending) do
			if v == 0 then
				pending[k] = nil
			end
		end
		StatsMenu.Refresh(ctx)
		ctx.Toast("Recommended spend for your class. Confirm to apply.")
	end)
	Util.button("Reset", "secondary", { Size = UDim2.new(0.5, -5, 1, 0), LayoutOrder = 2, Parent = actions }, function()
		local ok, msg = ctx.DataProvider.ResetStats()
		pending = {}
		ctx.Toast(ok and "Stats reset" or msg, ok)
	end)
	ui.resetNote = Util.text({ Text = "", TextSize = 12, TextColor3 = C.Ash400, AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, 0, 1, 2), Parent = left })

	-- centre: stat rows
	local mid = Util.panel({ Name = "Rows", Position = UDim2.fromOffset(388, 0), Size = UDim2.new(1, -388 - 458, 1, 0), Parent = content })
	Util.padding(18, 18, 18, 18, mid)
	Util.list(Enum.FillDirection.Vertical, 4, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, mid)
	ui.rows = {}
	local order = ctx.DataProvider.Get("Stats").Order
	for i, name in ipairs(order) do
		ui.rows[name] = StatsMenu._row(mid, name, i, ctx)
	end

	-- right: derived numbers + confirm
	local right = Util.panel({ Name = "Derived", AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), Size = UDim2.new(0, 430, 1, 0), Parent = content })
	Util.padding(26, 26, 26, 26, right)
	Util.display("Derived", 15, C.Bone100, { Wide = true, Parent = right })
	ui.derived = Util.new("Frame", { Name = "List", BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 34), Size = UDim2.new(1, 0, 1, -100), Parent = right })
	Util.list(Enum.FillDirection.Vertical, 0, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, ui.derived)
	local confirmRow = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 44), Parent = right })
	Util.list(Enum.FillDirection.Horizontal, 10, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, confirmRow)
	Util.button("Cancel", "ghost", { Size = UDim2.new(0.36, -5, 1, 0), LayoutOrder = 1, Parent = confirmRow }, function()
		pending = {}
		StatsMenu.Refresh(ctx)
	end)
	local _, confirmApi = Util.button("Confirm", "primary", { Size = UDim2.new(0.64, -5, 1, 0), LayoutOrder = 2, Parent = confirmRow }, function()
		if pendingTotal() == 0 then
			return
		end
		local ok, msg = ctx.DataProvider.AllocateStats(pending)
		if ok then
			ctx.Toast("Points spent")
			pending = {}
		else
			ctx.Toast(msg, false)
		end
		StatsMenu.Refresh(ctx)
	end)
	ui.confirm = confirmApi
end

function StatsMenu._row(parent, name, order, ctx)
	local info = ctx.DataProvider.Get("Stats").Info[name]
	local row = Util.new("Frame", { Name = "Stat_" .. name, BackgroundColor3 = C.Lantern, BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 86), LayoutOrder = order, Parent = parent })
	Util.corner(5, row)
	local stroke = Util.stroke(C.Lantern, 1, 1, row)
	Util.new("Frame", { Name = "Under", AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 1), BackgroundColor3 = C.Line, BackgroundTransparency = Theme.Line.Faint, BorderSizePixel = 0, Parent = row })
	local diamond = Util.new("Frame", { Name = "Diamond", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(44, 43), Size = UDim2.fromOffset(44, 44), Rotation = 45, BackgroundColor3 = C.Black, BackgroundTransparency = 0.65, Parent = row })
	Util.stroke(C.Line, 1, Theme.Line.Normal, diamond)
	local icon = Util.icon(info.Icon, 24, C.Bone100, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(44, 43), Parent = row })
	Util.display(name, 18, C.Bone100, { Position = UDim2.fromOffset(86, 16), Parent = row })
	Util.text({ Text = info.Per, TextSize = 12, TextColor3 = C.Ash400, TextWrapped = true, AutomaticSize = Enum.AutomaticSize.Y, Size = UDim2.fromOffset(290, 0), Position = UDim2.fromOffset(86, 44), Parent = row })
	local value = Util.number("0", 26, C.Bone50, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromOffset(530, 16), TextXAlignment = Enum.TextXAlignment.Right, RichText = true, Parent = row })
	local effLabel = Util.caption("", C.Ash400, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromOffset(530, 50), TextXAlignment = Enum.TextXAlignment.Right, TextSize = 9, Parent = row })
	-- soft-cap bar
	local barW = 260
	local barFrame = Util.new("Frame", { Name = "SoftCapBar", BackgroundColor3 = C.Black, BackgroundTransparency = 0.5, Position = UDim2.fromOffset(556, 22), Size = UDim2.fromOffset(barW, 8), ClipsDescendants = true, Parent = row })
	Util.corner(2, barFrame)
	local under = Util.new("Frame", { Name = "Full", BackgroundColor3 = C.White, BorderSizePixel = 0, Size = UDim2.fromScale(0, 1), Parent = barFrame })
	Util.gradient(Color3.fromRGB(140, 133, 119), C.Bone100, 0, under)
	local over = Util.new("Frame", { Name = "OverCap", BackgroundColor3 = C.TitleGold, BorderSizePixel = 0, Size = UDim2.fromScale(0, 1), Parent = barFrame })
	Util.new("UIGradient", { Rotation = 0, Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.5, 0.45), NumberSequenceKeypoint.new(1, 0) }), Parent = over })
	local pend = Util.new("Frame", { Name = "Pending", BackgroundColor3 = C.Lantern, BorderSizePixel = 0, Size = UDim2.fromScale(0, 1), Parent = barFrame })
	local notch = Util.new("Frame", { Name = "SoftCap", BackgroundColor3 = C.TitleGold, BorderSizePixel = 0, Size = UDim2.new(0, 2, 1, 4), Position = UDim2.new(0, 0, 0, -2), ZIndex = 3, Parent = row })
	local capLabel = Util.caption("Soft cap 2,000", C.TitleGold, { AnchorPoint = Vector2.new(0.5, 1), TextSize = 8, Position = UDim2.fromOffset(0, 20), Visible = false, Parent = row })
	local effect = Util.text({ Text = "", TextSize = 12, TextColor3 = C.Bone200, TextWrapped = true, AutomaticSize = Enum.AutomaticSize.Y, Size = UDim2.fromOffset(barW, 0), Position = UDim2.fromOffset(556, 38), Parent = row })
	local minus = Util.iconButton("minus", 32, { AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, -60, 0.5, 0), Parent = row }, function()
		change(name, -quick, ctx)
	end)
	local plus = Util.iconButton("plus", 32, { AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, -18, 0.5, 0), Parent = row }, function()
		change(name, quick, ctx)
	end)
	plus.MouseButton2Click:Connect(function()
		change(name, -quick, ctx)
	end)
	minus.NextSelectionRight = plus
	plus.NextSelectionLeft = minus
	-- focusing any control of the row lights the row
	local function lit(on)
		row.BackgroundTransparency = on and 0.93 or 1
		stroke.Transparency = on and 0.55 or 1
	end
	for _, b in ipairs({ minus, plus }) do
		b.SelectionGained:Connect(function()
			lit(true)
		end)
		b.SelectionLost:Connect(function()
			lit(false)
		end)
		b.MouseEnter:Connect(function()
			lit(true)
		end)
		b.MouseLeave:Connect(function()
			lit(false)
		end)
	end
	return { value = value, eff = effLabel, under = under, over = over, pend = pend, notch = notch, capLabel = capLabel, effect = effect, barW = barW, plus = plus, minus = minus, icon = icon }
end

-- ------------------------------------------------------------------ refresh
function StatsMenu.Refresh(ctx)
	if not ui.rows then
		return
	end
	local D = ctx.DataProvider
	local s = D.Get("Stats")
	local p = D.Get("Player")
	local cfg = D.StatsConfig
	local total = pendingTotal()
	ui.points.Text = NumberFormat.commas(s.Points - total)
	ui.pendingLabel.Text = total > 0 and string.format("\226\136\146%d pending", total) or ""
	ui.earned.Text = string.format("Lv %s \194\183 %d points per level \194\183 %s earned", NumberFormat.commas(p.Level), cfg.PointsPerLevel, NumberFormat.commas(cfg.PointsPerLevel * p.Level))
	for amount, q in pairs(ui.quickButtons) do
		local on = (quick == amount)
		q.b.BackgroundTransparency = on and 0.86 or 0.95
		q.b.TextColor3 = on and C.Lantern or C.Bone100
	end
	ui.typed.PlaceholderText = (quick ~= 1 and quick ~= 10 and quick ~= 100) and ("+" .. quick) or "Type\226\128\166"
	-- rows
	local alloc = {}
	for _, name in ipairs(s.Order) do
		local cur = s.Alloc[name] or 0
		local add = pending[name] or 0
		alloc[name] = cur + add
		local r = ui.rows[name]
		r.value.Text = NumberFormat.commas(cur) .. (add > 0 and string.format(' <font color="#ffd27a" size="18">+%d</font>', add) or "")
		local over = cur + add > cfg.SoftCap
		r.eff.Text = Util.track(over and ("Effective " .. NumberFormat.commas(math.floor(cfg.Effective(cur + add)))) or "Full value")
		r.eff.TextColor3 = over and C.TitleGold or C.Ash400
		local scaleMax = math.max(2600, (cur + add) * 1.15)
		local capX = cfg.SoftCap / scaleMax
		r.under.Size = UDim2.fromScale(math.min(cur, cfg.SoftCap) / scaleMax, 1)
		r.over.Position = UDim2.fromScale(capX, 0)
		r.over.Size = UDim2.fromScale(math.max(0, cur - cfg.SoftCap) / scaleMax, 1)
		r.pend.Position = UDim2.fromScale(cur / scaleMax, 0)
		r.pend.Size = UDim2.fromScale(add / scaleMax, 1)
		r.notch.Position = UDim2.new(0, 556 + math.floor(capX * r.barW), 0, 20)
		r.capLabel.Visible = over
		r.capLabel.Position = UDim2.fromOffset(556 + math.floor(capX * r.barW), 20)
		r.effect.Text = effectText(name, cur + add, cfg)
	end
	-- presets
	Util.clear(ui.presets, true)
	for i = 1, math.max(#s.Presets, s.PresetSlots) do
		local pr = s.Presets[i]
		local on = (i == s.ActivePreset) and total == 0
		local b = Util.new("TextButton", { Name = "Preset" .. i, AutoButtonColor = false, Text = "", BackgroundColor3 = on and C.Lantern or C.White, BackgroundTransparency = on and 0.92 or 0.98, Size = UDim2.new(1, 0, 0, 56), LayoutOrder = i, Parent = ui.presets })
		Util.corner(4, b)
		local st = Util.stroke(on and C.Lantern or C.Line, 1, on and 0.45 or Theme.Line.Normal, b)
		Util.icon("preset", 18, on and C.Lantern or C.Bone200, { Position = UDim2.fromOffset(14, 19), Parent = b })
		Util.display(pr and pr.Name or "Empty", 14, C.Bone100, { Position = UDim2.fromOffset(44, 10), Parent = b })
		local summary = ""
		if pr then
			local parts = {}
			for _, name in ipairs(s.Order) do
				table.insert(parts, NumberFormat.commas(pr.Alloc[name] or 0))
			end
			summary = table.concat(parts, " / ")
		end
		Util.number(summary, 11, C.Ash400, { Position = UDim2.fromOffset(44, 32), Parent = b })
		Util.selectable(b, function(f)
			st.Color = f and C.Lantern or (on and C.Lantern or C.Line)
		end)
		b.Activated:Connect(function()
			local ok, msg = D.LoadPreset(i)
			ctx.Toast(ok and ("Preset: " .. (pr and pr.Name or "")) or msg, ok)
		end)
	end
	local locked = Util.new("Frame", { Name = "LockedSlot", BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 40), LayoutOrder = 99, Parent = ui.presets })
	Util.corner(4, locked)
	Util.new("UIStroke", { Color = C.Line, Thickness = 1, Transparency = Theme.Line.Normal, Parent = locked })
	Util.icon("lock", 15, C.Ash400, { Position = UDim2.fromOffset(14, 12), Parent = locked })
	Util.text({ Text = "Next slot \194\183 Star Shop \194\183 " .. NumberFormat.short(s.ExtraSlotPrice), TextSize = 12, TextColor3 = C.Ash400, Position = UDim2.fromOffset(40, 11), Parent = locked })
	Util.text({ Text = "Swap presets at any campfire or in Kindle.", TextSize = 12, TextColor3 = C.Ash400, LayoutOrder = 100, Parent = ui.presets })
	ui.resetNote.Text = s.FreeResetUsed and string.format("Reset uses a Stat Reset Scroll (you have %d).", s.ResetScrolls) or "Your first reset is free."
	-- derived
	Util.clear(ui.derived, true)
	local now = derived(s.Alloc, ctx)
	local after = derived(alloc, ctx)
	for i, rowData in ipairs(now) do
		local r = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 40), LayoutOrder = i, Parent = ui.derived })
		Util.new("Frame", { AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 1), BackgroundColor3 = C.Line, BackgroundTransparency = Theme.Line.Faint, BorderSizePixel = 0, Parent = r })
		Util.text({ Text = rowData[1] .. '  <font color="#787c83" size="11">' .. rowData[3] .. "</font>", RichText = true, FontFace = Theme.Fonts.UISemi, TextSize = 13, TextColor3 = C.Bone100, Position = UDim2.fromOffset(0, 12), Parent = r })
		local changedValue = after[i][2] ~= rowData[2]
		local text = changedValue and string.format('<font color="#787c83">%s  \226\134\146  </font><font color="#ffd27a">%s</font>', rowData[2], after[i][2]) or rowData[2]
		Util.number(text, 16, C.Bone50, { RichText = true, AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, 10), TextXAlignment = Enum.TextXAlignment.Right, Parent = r })
	end
	ui.confirm.SetText(total > 0 and string.format("Confirm %d points", total) or "Confirm")
	ui.confirm.SetEnabled(total > 0)
end

local CAS = game:GetService("ContextActionService")

function StatsMenu.OnOpen(ctx)
	CAS:BindActionAtPriority("AFTERSKY_StatsQuick", function(_, state)
		if state == Enum.UserInputState.Begin then
			quick = (quick == 1) and 10 or ((quick == 10) and 100 or 1)
			StatsMenu.Refresh(ctx)
			ctx.Toast("Quick spend +" .. quick)
		end
		return Enum.ContextActionResult.Sink
	end, false, 3000, Enum.KeyCode.ButtonX)
	CAS:BindActionAtPriority("AFTERSKY_StatsRecommend", function(_, state)
		if state == Enum.UserInputState.Begin then
			pending = ctx.DataProvider.RecommendStats()
			StatsMenu.Refresh(ctx)
		end
		return Enum.ContextActionResult.Sink
	end, false, 3000, Enum.KeyCode.ButtonY)
	CAS:BindActionAtPriority("AFTERSKY_StatsConfirm", function(_, state)
		if state == Enum.UserInputState.Begin and pendingTotal() > 0 then
			local ok, msg = ctx.DataProvider.AllocateStats(pending)
			if ok then
				pending = {}
			end
			ctx.Toast(ok and "Points spent" or msg, ok)
			StatsMenu.Refresh(ctx)
		end
		return Enum.ContextActionResult.Sink
	end, false, 3000, Enum.KeyCode.Return)
end

function StatsMenu.OnClose()
	pending = {}
	CAS:UnbindAction("AFTERSKY_StatsQuick")
	CAS:UnbindAction("AFTERSKY_StatsRecommend")
	CAS:UnbindAction("AFTERSKY_StatsConfirm")
end

function StatsMenu.FirstSelection()
	return ui.rows and ui.rows.Vitality and ui.rows.Vitality.plus
end

function StatsMenu.Hints(mode)
	if mode == "Gamepad" then
		return { { { pad = { Enum.KeyCode.ButtonX } }, "Quick spend" }, { { pad = { Enum.KeyCode.ButtonY } }, "Recommended" } }
	end
	return { { { kbm = Enum.UserInputType.MouseButton2 }, "Remove" }, { { kbm = Enum.KeyCode.Return }, "Confirm" } }
end

return StatsMenu
