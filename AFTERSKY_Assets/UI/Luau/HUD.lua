--[[
	AFTERSKY UI · HUD
	Layout (1920x1080 reference, scaled by UIScale):
	  top-left      level badge with XP ring, name + title, health / stamina, buffs, zone + PvP state
	  top-centre    locked target: name, level, health, posture (Exposed when full)
	  top-right     Star Dust (carried / banked) and the menu bar
	  left          loot feed, new journal line (optional, Settings)
	  right         control hints (ControlHints)
	  bottom        posture (only when > 0), class + channeled constellation, hotbar, XP
	On touch the hotbar becomes TouchControls (two arcs around the attack button) and hints move to the left.
]]

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Theme = require(script.Parent.Theme)
local Util = require(script.Parent.Util)
local Input = require(script.Parent.Input)
local NumberFormat = require(script.Parent.NumberFormat)
local ControlHints = require(script.Parent.ControlHints)
local Hotbar = require(script.Parent.Hotbar)
local MenuBar = require(script.Parent.MenuBar)
local TouchControls = require(script.Parent.TouchControls)

local C = Theme.Colors
local HUD = {}

local function colorOf(name)
	return C[name] or C.Bone100
end

-- ------------------------------------------------------------------ build
function HUD.Start(ctx)
	local DataProvider = ctx.DataProvider
	HUD.ctx = ctx
	local playerGui = Players.LocalPlayer:WaitForChild("PlayerGui")
	local gui = Util.new("ScreenGui", { Name = "AFTERSKY_HUD", ResetOnSpawn = false, IgnoreGuiInset = false, ZIndexBehavior = Enum.ZIndexBehavior.Sibling, DisplayOrder = 5 })
	pcall(function()
		gui.ScreenInsets = Enum.ScreenInsets.CoreUISafeInsets
	end)
	gui.Parent = playerGui
	HUD.Gui = gui

	-- root sized in reference pixels; UIScale maps it to the real viewport
	local root = Util.new("Frame", { Name = "Root", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = gui })
	HUD.Root = root
	HUD.Scale = Util.new("UIScale", { Scale = 1, Parent = root })
	-- the canvas is the scaled area; its size is set in UpdateScale so children can anchor to edges
	local canvas = Util.new("Frame", { Name = "Canvas", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = root })
	HUD.Canvas = canvas
	Util.padding(Theme.Margin.PC, 26, Theme.Margin.PC, 22, canvas)

	HUD._buildPlate(canvas)
	HUD._buildTarget(canvas)
	HUD._buildTopRight(canvas, ctx)
	HUD._buildLeft(canvas)
	HUD._buildBottom(canvas)

	local hintsHolder = Util.new("Frame", { Name = "HintsHolder", BackgroundTransparency = 1, AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, 0, 1, -128), Size = UDim2.fromOffset(460, 520), Parent = canvas })
	HUD.HintsHolder = hintsHolder
	ControlHints:Mount(hintsHolder)

	HUD.Touch = TouchControls.new(canvas, ctx)

	HUD.ToastLabel = Util.new("TextLabel", { Name = "Toast", BackgroundColor3 = C.Ash950, BackgroundTransparency = 0.15, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 96), Size = UDim2.fromOffset(0, 34), AutomaticSize = Enum.AutomaticSize.X, FontFace = Theme.Fonts.UISemi, TextSize = 14, TextColor3 = C.Bone50, Text = "", Visible = false, ZIndex = 30, Parent = canvas })
	Util.corner(4, HUD.ToastLabel)
	Util.padding(14, 0, 14, 0, HUD.ToastLabel)
	HUD.ToastStroke = Util.stroke(C.Lantern, 1, 0.45, HUD.ToastLabel)

	-- data bindings
	DataProvider.Changed:Connect(function(key)
		HUD.Refresh(key)
	end)
	for _, key in ipairs({ "Player", "Vitals", "Currency", "Buffs", "Target", "Constellations", "Skills", "Stats", "Journal", "Settings", "Loot" }) do
		HUD.Refresh(key)
	end

	-- responsive: viewport, device and HUD scale setting
	gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(HUD.UpdateLayout)
	Input.Changed:Connect(HUD.UpdateLayout)
	HUD.UpdateLayout()

	RunService.Heartbeat:Connect(HUD._tick)
	return HUD
end

function HUD._buildPlate(canvas)
	local plate = Util.new("Frame", { Name = "PlayerPlate", BackgroundTransparency = 1, Size = UDim2.fromOffset(540, 240), Parent = canvas })
	HUD.Plate = plate
	local badgeFrame, badge = Util.levelBadge(64, { Position = UDim2.fromOffset(0, 0), Parent = plate })
	HUD.Badge = badge
	local W = 420
	local col = Util.new("Frame", { Name = "Vitals", BackgroundTransparency = 1, Position = UDim2.fromOffset(78, 2), Size = UDim2.fromOffset(W, 60), Parent = plate })
	local nameRow = Util.new("Frame", { Name = "NameRow", BackgroundTransparency = 1, Position = UDim2.fromOffset(0, -4), Size = UDim2.fromOffset(0, 26), AutomaticSize = Enum.AutomaticSize.X, Parent = col })
	Util.list(Enum.FillDirection.Horizontal, 10, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, nameRow)
	HUD.NameLabel = Util.display("", 22, C.Bone100, { Name = "PlayerName", LayoutOrder = 1, Parent = nameRow })
	HUD.TitleLabel = Util.caption("", C.TitleGold, { Name = "Title", LayoutOrder = 2, TextSize = 10, Parent = nameRow })
	HUD.HealthText = Util.number("", 14, C.Bone50, { Name = "HealthText", AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, 2), RichText = true, TextXAlignment = Enum.TextXAlignment.Right, Parent = col })
	local _, health = Util.bar(C.Health0, C.Health1, W, 14, { Name = "Health", Position = UDim2.fromOffset(0, 26), Ticks = true, Chip = true, Parent = col })
	HUD.HealthBar = health
	local _, stamina = Util.bar(C.Stamina0, C.Stamina1, math.floor(W * 0.72), 5, { Name = "Stamina", Position = UDim2.fromOffset(0, 46), Parent = col })
	HUD.StaminaBar = stamina
	Util.caption("Stamina", C.Ash400, { Position = UDim2.fromOffset(math.floor(W * 0.72) + 10, 41), TextSize = 9, Parent = col })
	HUD.Buffs = Util.new("Frame", { Name = "Buffs", BackgroundTransparency = 1, Position = UDim2.fromOffset(78, 78), Size = UDim2.fromOffset(400, 48), Parent = plate })
	Util.list(Enum.FillDirection.Horizontal, 8, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, HUD.Buffs)
	local zone = Util.new("Frame", { Name = "Zone", BackgroundTransparency = 1, Position = UDim2.fromOffset(2, 140), Size = UDim2.fromOffset(500, 44), Parent = plate })
	local zoneRow = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromOffset(0, 22), AutomaticSize = Enum.AutomaticSize.X, Parent = zone })
	Util.list(Enum.FillDirection.Horizontal, 10, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, zoneRow)
	HUD.ZoneLabel = Util.display("", 13, C.Bone100, { LayoutOrder = 1, Wide = true, Parent = zoneRow })
	HUD.ZonePillHolder = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromOffset(0, 20), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 2, Parent = zoneRow })
	HUD.ZoneSub = Util.caption("", C.Ash400, { Position = UDim2.fromOffset(0, 26), TextSize = 10, Parent = zone })
end

function HUD._buildTarget(canvas)
	local t = Util.new("Frame", { Name = "Target", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 8), Size = UDim2.fromOffset(600, 70), Visible = false, Parent = canvas })
	HUD.Target = t
	local head = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.fromScale(0.5, 0), Size = UDim2.fromOffset(0, 26), AutomaticSize = Enum.AutomaticSize.X, Parent = t })
	Util.list(Enum.FillDirection.Horizontal, 12, Enum.HorizontalAlignment.Center, Enum.VerticalAlignment.Center, head)
	HUD.TargetLevel = Util.caption("", C.Ash300, { LayoutOrder = 1, Parent = head })
	HUD.TargetName = Util.display("", 19, C.Bone50, { LayoutOrder = 2, Wide = true, Parent = head })
	HUD.TargetTagHolder = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromOffset(0, 18), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 3, Parent = head })
	local _, hp = Util.bar(C.Health0, C.Health1, 600, 10, { Position = UDim2.fromOffset(0, 32), Chip = true, Parent = t })
	HUD.TargetHealth = hp
	local post = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 50), Size = UDim2.fromOffset(470, 14), Parent = t })
	HUD.TargetPostureIcon = Util.icon("posture", 13, C.Amber, { Position = UDim2.fromOffset(0, 0), Parent = post })
	local _, tp = Util.bar(C.Posture0, C.Posture1, 380, 6, { Position = UDim2.fromOffset(22, 4), CenterOut = true, Parent = post })
	HUD.TargetPosture = tp
	HUD.TargetPostureLabel = Util.caption("Posture", C.Ash300, { Position = UDim2.fromOffset(412, 0), TextSize = 9, Parent = post })
end

function HUD._buildTopRight(canvas, ctx)
	local tr = Util.new("Frame", { Name = "TopRight", BackgroundTransparency = 1, AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), Size = UDim2.fromOffset(600, 140), Parent = canvas })
	local cur = Util.new("Frame", { Name = "Currency", BackgroundTransparency = 1, AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), Size = UDim2.fromOffset(0, 40), AutomaticSize = Enum.AutomaticSize.X, Parent = tr })
	Util.list(Enum.FillDirection.Horizontal, 18, Enum.HorizontalAlignment.Right, Enum.VerticalAlignment.Center, cur)
	local function block(order, iconName, iconColor, label)
		local b = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromOffset(0, 40), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = order, Parent = cur })
		local row = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), Size = UDim2.fromOffset(0, 24), AutomaticSize = Enum.AutomaticSize.X, Parent = b })
		Util.list(Enum.FillDirection.Horizontal, 6, Enum.HorizontalAlignment.Right, Enum.VerticalAlignment.Center, row)
		Util.icon(iconName, 18, iconColor, { LayoutOrder = 1, Parent = row })
		local num = Util.number("", order == 1 and 20 or 16, C.Bone50, { LayoutOrder = 2, Parent = row })
		Util.caption(label, C.Ash400, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, 25), TextSize = 9, Parent = b })
		return num
	end
	HUD.Carried = block(1, "stardust", C.StarDust, "Carried")
	HUD.Banked = block(3, "haven", C.Lantern, "Banked")
	Util.new("Frame", { Name = "Divider", BackgroundColor3 = C.Line, BackgroundTransparency = 0.8, BorderSizePixel = 0, Size = UDim2.fromOffset(1, 32), LayoutOrder = 2, Parent = cur })
	local barHolder = Util.new("Frame", { Name = "MenuBarHolder", BackgroundTransparency = 1, AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, 58), Size = UDim2.fromOffset(0, 70), AutomaticSize = Enum.AutomaticSize.X, Parent = tr })
	HUD.MenuBar = MenuBar.new(barHolder, function(id)
		if ctx.Router then
			ctx.Router.Toggle(id)
		end
	end)
end

function HUD._buildLeft(canvas)
	HUD.Loot = Util.new("Frame", { Name = "LootFeed", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, 0, 1, -190), Size = UDim2.fromOffset(420, 180), Parent = canvas })
	Util.list(Enum.FillDirection.Vertical, 6, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Bottom, HUD.Loot)
	local j = Util.new("Frame", { Name = "JournalLine", BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 360), Size = UDim2.fromOffset(460, 110), Visible = false, Parent = canvas })
	HUD.JournalToast = j
	local head = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromOffset(300, 18), Parent = j })
	Util.list(Enum.FillDirection.Horizontal, 8, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, head)
	Util.icon("journal", 15, C.TitleGold, { LayoutOrder = 1, Parent = head })
	Util.caption("Journal", C.TitleGold, { LayoutOrder = 2, Parent = head })
	Util.rule({ Size = UDim2.fromOffset(80, 1), LayoutOrder = 3, Parent = head })
	HUD.JournalText = Util.text({ Name = "Line", Position = UDim2.fromOffset(0, 26), Size = UDim2.fromOffset(440, 0), AutomaticSize = Enum.AutomaticSize.Y, TextWrapped = true, FontFace = Theme.Fonts.Lore, TextSize = 19, TextColor3 = C.Bone50, Text = "", Parent = j })
	Util.new("UIStroke", { Color = C.Black, Thickness = 1, Transparency = 0.6, ApplyStrokeMode = Enum.ApplyStrokeMode.Contextual, Parent = HUD.JournalText })
end

function HUD._buildBottom(canvas)
	local b = Util.new("Frame", { Name = "Bottom", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, 0), Size = UDim2.fromOffset(780, 190), Parent = canvas })
	HUD.Bottom = b
	local post = Util.new("Frame", { Name = "Posture", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 0), Size = UDim2.fromOffset(400, 14), Visible = false, Parent = b })
	HUD.PostureRow = post
	HUD.PostureIcon = Util.icon("posture", 13, C.Amber, { Position = UDim2.fromOffset(0, 0), Parent = post })
	local _, pb = Util.bar(C.Posture0, C.Posture1, 300, 6, { Position = UDim2.fromOffset(22, 4), CenterOut = true, Parent = post })
	HUD.PostureBar = pb
	HUD.PostureLabel = Util.caption("Posture", C.Ash300, { Position = UDim2.fromOffset(334, 0), TextSize = 9, Parent = post })
	local labels = Util.new("Frame", { Name = "Labels", BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 34), Size = UDim2.new(1, 0, 0, 22), Parent = b })
	HUD.ClassLabel = Util.caption("", C.Ash300, { Position = UDim2.fromOffset(0, 4), TextSize = 10, Parent = labels })
	local conRow = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), Size = UDim2.fromOffset(0, 22), AutomaticSize = Enum.AutomaticSize.X, Parent = labels })
	Util.list(Enum.FillDirection.Horizontal, 8, Enum.HorizontalAlignment.Right, Enum.VerticalAlignment.Center, conRow)
	HUD.GradeGlyph = Util.text({ Text = "", FontFace = Theme.Fonts.Fallback, TextSize = 18, LayoutOrder = 1, Parent = conRow })
	HUD.ConName = Util.display("", 13, C.WhiteGold, { LayoutOrder = 2, Wide = true, Parent = conRow })
	HUD.ConSub = Util.caption("", C.Ash300, { LayoutOrder = 3, TextSize = 9, Parent = conRow })
	local hbHolder = Util.new("Frame", { Name = "HotbarHolder", BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 62), Size = UDim2.new(1, 0, 0, 84), Parent = b })
	HUD.Hotbar = Hotbar.new(hbHolder)
	HUD.Hotbar.Instance.AnchorPoint = Vector2.new(0.5, 0)
	HUD.Hotbar.Instance.Position = UDim2.fromScale(0.5, 0)
	local xp = Util.new("Frame", { Name = "XP", BackgroundTransparency = 1, Position = UDim2.new(0, 0, 1, -14), Size = UDim2.new(1, 0, 0, 14), Parent = b })
	Util.number("XP", 11, C.Ash300, { Position = UDim2.fromOffset(0, 0), Parent = xp })
	local _, xpBar = Util.bar(C.Xp0, C.Xp1, 620, 3, { Position = UDim2.fromOffset(28, 5), Parent = xp })
	HUD.XPBar = xpBar
	HUD.XPText = Util.number("", 11, C.Bone200, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), TextXAlignment = Enum.TextXAlignment.Right, Parent = xp })
end

-- ------------------------------------------------------------------ refresh from data
function HUD.Refresh(key)
	local D = HUD.ctx.DataProvider
	if key == "Player" or key == "Stats" or key == "Skills" or key == "Journal" then
		local p = D.Get("Player")
		HUD.NameLabel.Text = Util.track(p.Name, true)
		HUD.TitleLabel.Text = Util.track(p.Title)
		HUD.Badge.Set(NumberFormat.commas(p.Level), p.XP / math.max(1, p.XPNext))
		HUD.XPBar.Set(p.XP / math.max(1, p.XPNext))
		HUD.XPText.Text = string.format("%s / %s \194\183 %d%%", NumberFormat.short(p.XP), NumberFormat.short(p.XPNext), math.floor(p.XP / math.max(1, p.XPNext) * 100))
		HUD.ZoneLabel.Text = Util.track(p.Zone, true)
		HUD.ZoneSub.Text = Util.track(p.ZoneSub)
		Util.clear(HUD.ZonePillHolder)
		if p.ZoneRule == "Haven" then
			Util.pill("Haven", C.Lantern, "haven", { Parent = HUD.ZonePillHolder })
		elseif p.ZoneRule == "PvPOn" or p.ZoneRule == "Deadzone" then
			Util.pill(p.ZoneRule == "Deadzone" and "Deadzone" or "PvP on", C.Hostile, "hostile", { Parent = HUD.ZonePillHolder })
		end
		if p.Hostile and p.Hostile > os.clock() then
			Util.pill("Hostile", C.Bad, "hostile", { Parent = HUD.ZonePillHolder })
		end
		local skills = D.Get("Skills")
		local evo = skills.Evolution and skills.Evolution.Options[skills.Evolution.Chosen]
		HUD.ClassLabel.Text = Util.track((evo and (evo.Name .. " \194\183 ") or "") .. skills.Class)
		local stats = D.Get("Stats")
		local journal = D.Get("Journal")
		HUD.MenuBar:SetBadges({ stats = stats.Points, skills = skills.Points, journal = (journal.Unread or 0) > 0 })
	end
	if key == "Vitals" then
		local v = D.Get("Vitals")
		HUD.HealthBar.Set(v.Health / math.max(1, v.MaxHealth), true)
		HUD.HealthText.Text = NumberFormat.big(v.Health) .. ' <font color="#787c83">/ ' .. NumberFormat.big(v.MaxHealth) .. "</font>"
		HUD.StaminaBar.Set(v.Stamina / math.max(1, v.MaxStamina), true)
		HUD.PostureRow.Visible = (v.Posture or 0) > 0.001
		HUD.PostureBar.Set(v.Posture or 0)
		HUD.PostureBar.SetColors(v.Exposed and C.Exposed or C.Posture0, v.Exposed and C.Star or C.Posture1)
		HUD.PostureLabel.Text = Util.track(v.Exposed and "Exposed" or "Posture")
		HUD.PostureLabel.TextColor3 = v.Exposed and C.Exposed or C.Ash300
	end
	if key == "Currency" then
		local cur = D.Get("Currency")
		HUD.Carried.Text = NumberFormat.big(cur.Carried)
		HUD.Banked.Text = NumberFormat.big(cur.Banked)
	end
	if key == "Buffs" then
		HUD._buildBuffs()
	end
	if key == "Target" then
		local t = D.Get("Target")
		HUD.Target.Visible = t ~= nil
		if t then
			HUD.TargetName.Text = Util.track(t.Name, true)
			HUD.TargetLevel.Text = Util.track("Lv " .. NumberFormat.commas(t.Level))
			Util.clear(HUD.TargetTagHolder)
			if t.Tag then
				Util.pill(t.Tag, C.SilverBlue, nil, { Parent = HUD.TargetTagHolder })
			end
			HUD.TargetHealth.Set(t.Health, true)
			HUD.TargetPosture.Set(t.Posture)
			HUD.TargetPosture.SetColors(t.Exposed and C.Exposed or C.Posture0, t.Exposed and C.Star or C.Posture1)
			HUD.TargetPostureLabel.Text = Util.track(t.Exposed and "Exposed" or "Posture")
			HUD.TargetPostureLabel.TextColor3 = t.Exposed and C.Exposed or C.Ash300
		end
	end
	if key == "Constellations" or key == "Skills" then
		HUD._refreshHotbar()
	end
	if key == "Settings" then
		local s = D.Get("Settings")
		ControlHints:SetEnabled(s.ControlHints)
		ControlHints:SetDetail(s.HintDetail)
		NumberFormat.Mode = s.BigNumbers
		Theme.Scale.User = s.HudScale or 1
		Input.SetOverride(s.HintGlyphs == "KeyboardMouse" and "KeyboardMouse" or (s.HintGlyphs == "Gamepad" and "Gamepad" or (s.HintGlyphs == "Touch" and "Touch" or "Auto")))
		HUD.UpdateLayout()
		HUD.Refresh("Currency")
		HUD.Refresh("Vitals")
	end
	if key == "Loot" then
		HUD._buildLoot()
	end
	if key == "Journal" then
		local j = D.Get("Journal")
		local s = D.Get("Settings")
		local newest = j.Lines[1]
		if newest and newest.New and s.JournalToasts and not HUD.shownLine then
			HUD.shownLine = newest.Text
			HUD.ShowJournalLine(newest.Text)
		end
	end
end

function HUD._buildBuffs()
	Util.clear(HUD.Buffs, true)
	HUD.buffTimers = {}
	for i, b in ipairs(HUD.ctx.DataProvider.Get("Buffs")) do
		local f = Util.new("Frame", { Name = "Buff_" .. b.Id, BackgroundTransparency = 1, Size = UDim2.fromOffset(32, 48), LayoutOrder = i, Parent = HUD.Buffs })
		local sq = Util.new("Frame", { BackgroundColor3 = C.Ash950, BackgroundTransparency = 0.3, Size = UDim2.fromOffset(30, 30), Parent = f })
		Util.corner(4, sq)
		Util.stroke(b.Debuff and C.Bad or C.Line, 1, b.Debuff and 0.4 or Theme.Line.Normal, sq)
		Util.icon(b.Icon, 18, colorOf(b.Color), { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Parent = sq })
		local t = Util.number("", 11, C.Ash300, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0, 15, 0, 33), TextXAlignment = Enum.TextXAlignment.Center, Parent = f })
		table.insert(HUD.buffTimers, { label = t, data = b })
	end
end

function HUD._buildLoot()
	Util.clear(HUD.Loot, true)
	for i, e in ipairs(HUD.ctx.DataProvider.Get("Loot")) do
		local row = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromOffset(0, 24), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = -i, Parent = HUD.Loot })
		Util.list(Enum.FillDirection.Horizontal, 10, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, row)
		local col = e.Rarity and Theme.Rarity[e.Rarity].Text or colorOf(e.Color)
		Util.new("Frame", { BackgroundColor3 = col, BorderSizePixel = 0, Size = UDim2.fromOffset(3, 22), LayoutOrder = 1, Parent = row })
		if e.Icon then
			Util.icon(e.Icon, 15, col, { LayoutOrder = 2, Parent = row })
		end
		local fade = (i - 1) * 0.16
		Util.text({ Text = e.Text, FontFace = Theme.Fonts.UISemi, TextSize = 13, TextColor3 = col, TextTransparency = fade, LayoutOrder = 3, Parent = row })
		if e.Sub then
			Util.text({ Text = e.Sub, FontFace = Theme.Fonts.UI, TextSize = 13, TextColor3 = C.Ash400, TextTransparency = fade, LayoutOrder = 4, Parent = row })
		end
	end
end

function HUD._refreshHotbar()
	local D = HUD.ctx.DataProvider
	local skills = D.Get("Skills")
	local cons = D.Get("Constellations")
	local bar = HUD.Hotbar
	-- class skills by name -> icon
	local iconByName = {}
	for _, br in ipairs(skills.Branches) do
		for _, node in ipairs(br.Nodes) do
			if node.Kind == "Skill" then
				iconByName[node.Name] = node.Icon
			end
		end
	end
	local evo = skills.Evolution and skills.Evolution.Options[skills.Evolution.Chosen]
	if evo then
		iconByName[evo.Skill.Name] = evo.Skill.Icon
	end
	for i = 1, 4 do
		local name = skills.Assigned[i]
		bar:SetSlot(tostring(i), { icon = name and iconByName[name] or "lock", name = name, locked = name == nil })
	end
	local hb = D.Get("Hotbar")
	bar:SetSlot("Flask", { icon = "flask", name = "Ember Flask", color = Color3.fromRGB(255, 179, 107), badge = hb.Flask.Charges })
	local channeled = nil
	for _, c in ipairs(cons.Owned) do
		if c.Id == cons.Channeled then
			channeled = c
		end
	end
	local kit = channeled and cons.Powers[channeled.Id] or {}
	local keys = { "Z", "X", "C", "V" }
	for i, k in ipairs(keys) do
		local p = kit[i]
		bar:SetSlot(k, { icon = p and p.Icon, name = p and p.Name, grade = channeled and channeled.Grade, locked = p == nil })
	end
	local ult = kit.Ultimate
	bar:SetSlot("F", { icon = ult and ult.Icon, name = ult and ult.Name, grade = channeled and channeled.Grade, locked = ult == nil })
	bar:SetCharge(ult and cons.Resonance or 0)
	if channeled then
		local g = Theme.Grade[channeled.Grade]
		local tint = channeled.Grade == "Unknown" and C.White or g.Color
		HUD.GradeGlyph.Text = g.Glyph
		HUD.GradeGlyph.TextColor3 = tint
		HUD.ConName.Text = Util.track(channeled.Name, true)
		HUD.ConName.TextColor3 = tint
		HUD.ConSub.Text = Util.track(g.Label .. " \194\183 Mastery " .. channeled.Mastery)
	end
	if HUD.Touch then
		HUD.Touch:SetKit(skills, iconByName, channeled, kit)
	end
end

-- short message on the HUD (results of actions taken outside menus)
function HUD.Toast(text, ok)
	local t = HUD.ToastLabel
	t.Text = text
	t.TextColor3 = (ok == false) and C.Hostile or C.Bone50
	HUD.ToastStroke.Color = (ok == false) and C.Bad or C.Lantern
	t.TextTransparency = 0
	t.BackgroundTransparency = 0.15
	t.Visible = true
	local stamp = os.clock()
	HUD._toastStamp = stamp
	task.delay(2.6, function()
		if HUD._toastStamp == stamp then
			Util.tween(t, Theme.Motion.Slow, { TextTransparency = 1, BackgroundTransparency = 1 })
		end
	end)
end

-- ------------------------------------------------------------------ cooldowns (combat client calls this when the server confirms a cast)
function HUD.StartCooldown(key, duration)
	HUD.Hotbar:StartCooldown(key, duration)
	HUD.Touch:StartCooldown(key, duration)
end

-- ------------------------------------------------------------------ effects
function HUD.ShowJournalLine(text)
	HUD.JournalToast.Visible = true
	HUD.JournalText.Text = '"' .. text .. '"'
	HUD.JournalText.TextTransparency = 1
	Util.tween(HUD.JournalText, TweenInfo.new(1.6, Enum.EasingStyle.Sine), { TextTransparency = 0 })
	task.delay(9, function()
		Util.tween(HUD.JournalText, TweenInfo.new(2.5, Enum.EasingStyle.Sine), { TextTransparency = 1 })
		task.wait(2.6)
		HUD.JournalToast.Visible = false
	end)
end

-- damage numbers at a world position (or a screen position when given a Vector2)
function HUD.ShowDamage(where, amount, crit)
	if not HUD.ctx.DataProvider.Get("Settings").DamageNumbers then
		return
	end
	local camera = Workspace.CurrentCamera
	local pos
	if typeof(where) == "Vector3" then
		local v, onScreen = camera:WorldToViewportPoint(where)
		if not onScreen then
			return
		end
		pos = Vector2.new(v.X, v.Y)
	else
		pos = where
	end
	local gui = HUD.Gui
	local inset = gui.AbsolutePosition
	local label = Util.number(NumberFormat.big(amount), crit and 34 or 20, crit and C.WhiteGold or C.Bone100, {
		AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(pos.X - inset.X, pos.Y - inset.Y), TextXAlignment = Enum.TextXAlignment.Center, ZIndex = 20, Parent = gui,
	})
	Util.new("UIStroke", { Color = C.Black, Thickness = 1.5, Transparency = 0.3, ApplyStrokeMode = Enum.ApplyStrokeMode.Contextual, Parent = label })
	if crit then
		Util.caption("Critical", C.Gold, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 1, -4), TextSize = 9, ZIndex = 20, Parent = label })
	end
	Util.tween(label, TweenInfo.new(0.9, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { Position = label.Position + UDim2.fromOffset(math.random(-20, 20), -60), TextTransparency = 1 })
	task.delay(1, function()
		label:Destroy()
	end)
end

-- ------------------------------------------------------------------ layout and scale
function HUD.UpdateLayout()
	local vp = HUD.Gui.AbsoluteSize
	if vp.X < 2 or vp.Y < 2 then
		vp = Workspace.CurrentCamera.ViewportSize
	end
	if vp.X < 2 or vp.Y < 2 then
		return
	end
	local mode = Input.Mode
	local s = vp.Y / Theme.Reference.Y
	if mode == "Touch" then
		s = s * Theme.Scale.TouchBoost
	elseif Input.IsConsole() then
		s = s * Theme.Scale.ConsoleBoost
	end
	s = math.clamp(s * (Theme.Scale.User or 1), Theme.Scale.Min, Theme.Scale.Max)
	HUD.Scale.Scale = s
	-- canvas in reference pixels so edge anchors still meet the real screen edges
	local w, h = vp.X / s, vp.Y / s
	HUD.Canvas.Size = UDim2.fromOffset(w, h)
	local narrow = (w / h) < 1.55 -- 4:3 and 16:10 tablets
	HUD.Target.Position = narrow and UDim2.new(0.5, 0, 0, 170) or UDim2.new(0.5, 0, 0, 8)
	HUD.Target.Size = UDim2.fromOffset(math.min(600, w - 160), 70)
	local touch = (mode == "Touch")
	HUD.Bottom.Visible = not touch
	HUD.Touch:SetVisible(touch)
	if touch then
		ControlHints:SetSide("Left")
		HUD.HintsHolder.AnchorPoint = Vector2.new(0, 0)
		HUD.HintsHolder.Position = UDim2.fromOffset(0, 270)
		HUD.Loot.Position = UDim2.new(0, 0, 1, -330)
	else
		ControlHints:SetSide("Right")
		HUD.HintsHolder.AnchorPoint = Vector2.new(1, 1)
		HUD.HintsHolder.Position = UDim2.new(1, 0, 1, -128)
		HUD.Loot.Position = UDim2.new(0, 0, 1, -190)
	end
end

function HUD._tick()
	if HUD.buffTimers then
		local now = os.clock()
		for _, bt in ipairs(HUD.buffTimers) do
			if bt.data.EndsAt then
				bt.label.Text = NumberFormat.clock(bt.data.EndsAt - now)
			end
		end
	end
end

return HUD
