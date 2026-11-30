--[[
	AFTERSKY UI · Hotbar
	Ember Flask (H), class skills 1-4, the ultimate (F) and constellation powers Z X C V (GDD section 7).
	Each slot has a native radial cooldown sweep; powers take the channeled constellation's grade light;
	the ultimate wears a Resonance charge ring and is locked unless a God Tier (or ???) is channeled.

	local bar = Hotbar.new(parent)
	bar:SetSlot("Z", { icon = "pw_bolt", name = "Bolt", grade = "GodTier" })
	bar:StartCooldown("Z", 8)          -- seconds
	bar:SetCharge(0.82)                 -- ultimate Resonance
	bar.Activated:Connect(function(key) end)  -- click / tap on a slot
]]

local RunService = game:GetService("RunService")

local Theme = require(script.Parent.Theme)
local Util = require(script.Parent.Util)
local Input = require(script.Parent.Input)
local NumberFormat = require(script.Parent.NumberFormat)

local C = Theme.Colors
local Hotbar = {}
Hotbar.__index = Hotbar

Hotbar.Order = { "Flask", "1", "2", "3", "4", "F", "Z", "X", "C", "V" }
Hotbar.ActionFor = {
	Flask = "Flask", ["1"] = "Skill1", ["2"] = "Skill2", ["3"] = "Skill3", ["4"] = "Skill4",
	F = "Ultimate", Z = "PowerZ", X = "PowerX", C = "PowerC", V = "PowerV",
}
local SIZES = { Flask = 52, F = 82 }
local DEFAULT = 64

local function makeSlot(self, key, order)
	local size = SIZES[key] or DEFAULT
	local round = (key == "F")
	local holder = Util.new("Frame", { Name = "Slot_" .. key, BackgroundTransparency = 1, Size = UDim2.fromOffset(size, size), LayoutOrder = order, Parent = self.Instance })
	local slot = {}
	slot.key = key
	slot.size = size
	slot.holder = holder
	-- charge ring for the ultimate (sits behind the button)
	if round then
		local ringBack = Util.new("Frame", { Name = "RingBack", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.new(1, 12, 1, 12), BackgroundColor3 = C.White, BackgroundTransparency = 0.92, ZIndex = 1, Parent = holder })
		Util.corner(UDim.new(0.5, 0), ringBack)
		local _, ring = Util.sweep(ringBack, C.WhiteGold, 0, "progress", true, 2)
		slot.ring = ring
		slot.ringBack = ringBack
	end
	local button = Util.new("TextButton", {
		Name = "Button", AutoButtonColor = false, Text = "", BorderSizePixel = 0,
		BackgroundColor3 = C.Ash900, BackgroundTransparency = 0.06, ClipsDescendants = true,
		Size = UDim2.fromScale(1, 1), ZIndex = 3, Parent = holder,
	})
	Util.corner(round and UDim.new(0.5, 0) or UDim.new(0, Theme.Radius.M), button)
	Util.gradient(Color3.fromRGB(40, 42, 47), Color3.fromRGB(10, 11, 13), 90, button)
	slot.stroke = Util.stroke(C.Line, 1, Theme.Line.Normal, button)
	slot.button = button
	slot.iconHolder = Util.new("Frame", { Name = "IconHolder", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), ZIndex = 4, Parent = button })
	local _, sweep = Util.sweep(button, Color3.fromRGB(4, 5, 7), 0.26, "remaining", round, 6)
	slot.sweep = sweep
	slot.cdText = Util.number("", math.floor(size * 0.34), C.White, {
		Name = "Cooldown", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), TextXAlignment = Enum.TextXAlignment.Center, ZIndex = 8, Parent = button,
	})
	Util.new("UIStroke", { Color = C.Black, Thickness = 1.2, Transparency = 0.35, ApplyStrokeMode = Enum.ApplyStrokeMode.Contextual, Parent = slot.cdText })
	slot.badge = Util.number("", 12, C.Bone100, { Name = "Badge", AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -4, 0, 2), ZIndex = 8, Parent = button })
	slot.keyHolder = Util.new("Frame", { Name = "Key", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, -6, 1, 9), Size = UDim2.fromOffset(0, 18), AutomaticSize = Enum.AutomaticSize.X, ZIndex = 9, Parent = holder })
	-- ready flash
	slot.flash = Util.new("Frame", { Name = "Flash", BackgroundColor3 = C.White, BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), ZIndex = 7, Parent = button })
	Util.corner(round and UDim.new(0.5, 0) or UDim.new(0, Theme.Radius.M), slot.flash)
	button.Activated:Connect(function()
		self.Activated:Fire(key)
	end)
	Util.selectable(button)
	button.Selectable = false -- only selectable inside menus; the HUD stays out of gamepad navigation
	self.slots[key] = slot
	return slot
end

function Hotbar.new(parent)
	local self = setmetatable({}, Hotbar)
	self.Activated = Util.signal()
	self.slots = {}
	self.cooldowns = {}
	self.Instance = Util.new("Frame", { Name = "Hotbar", BackgroundTransparency = 1, Size = UDim2.fromOffset(0, 82), AutomaticSize = Enum.AutomaticSize.X, Parent = parent })
	Util.list(Enum.FillDirection.Horizontal, 8, Enum.HorizontalAlignment.Center, Enum.VerticalAlignment.Center, self.Instance)
	for i, key in ipairs(Hotbar.Order) do
		makeSlot(self, key, i * 2)
		if key == "Flask" or key == "4" or key == "F" then
			Util.new("Frame", { Name = "Gap", BackgroundTransparency = 1, Size = UDim2.fromOffset(key == "Flask" and 6 or 4, 10), LayoutOrder = i * 2 + 1, Parent = self.Instance })
		end
	end
	self:RefreshGlyphs()
	self.conn = RunService.Heartbeat:Connect(function()
		self:_tick()
	end)
	Input.Changed:Connect(function()
		self:RefreshGlyphs()
	end)
	return self
end

function Hotbar:RefreshGlyphs()
	for key, slot in pairs(self.slots) do
		for _, ch in ipairs(slot.keyHolder:GetChildren()) do
			ch:Destroy()
		end
		if Input.Mode ~= "Touch" then
			local g = Input.Glyph(Hotbar.ActionFor[key], 18)
			g.Parent = slot.keyHolder
		end
	end
end

-- info: { icon, name, grade, locked, color, badge }
function Hotbar:SetSlot(key, info)
	local slot = self.slots[key]
	if not slot then
		return
	end
	info = info or {}
	slot.info = info
	for _, ch in ipairs(slot.iconHolder:GetChildren()) do
		ch:Destroy()
	end
	local tint = nil
	if info.grade then
		local g = Theme.Grade[info.grade]
		tint = (info.grade == "Unknown") and C.White or g.Color
	end
	local color = info.locked and C.Ash500 or (info.color or tint or C.Bone100)
	local iconName = info.locked and "lock" or (info.icon or "lock")
	Util.icon(iconName, math.floor(slot.size * 0.5), color, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), ZIndex = 4, Parent = slot.iconHolder })
	if tint and not info.locked then
		slot.stroke.Color = tint
		slot.stroke.Transparency = 0.55
	else
		slot.stroke.Color = C.Line
		slot.stroke.Transparency = Theme.Line.Normal
	end
	if slot.ring then
		slot.ring.SetColor(tint or C.WhiteGold)
		slot.ringBack.Visible = not info.locked
	end
	slot.badge.Text = info.badge and tostring(info.badge) or ""
end

function Hotbar:StartCooldown(key, duration)
	if not self.slots[key] or not duration or duration <= 0 then
		return
	end
	self.cooldowns[key] = { start = os.clock(), duration = duration }
end

function Hotbar:IsReady(key)
	local slot = self.slots[key]
	return slot ~= nil and self.cooldowns[key] == nil and not (slot.info and slot.info.locked)
end

function Hotbar:SetCharge(fraction)
	local slot = self.slots.F
	if not slot or not slot.ring then
		return
	end
	slot.ring.Set(fraction)
	local ready = fraction >= 1 and not (slot.info and slot.info.locked)
	if ready ~= slot.ready then
		slot.ready = ready
		slot.stroke.Transparency = ready and 0.05 or 0.55
		slot.stroke.Thickness = ready and 2 or 1
	end
end

function Hotbar:_tick()
	local now = os.clock()
	for key, cd in pairs(self.cooldowns) do
		local slot = self.slots[key]
		local remaining = cd.duration - (now - cd.start)
		if remaining <= 0 then
			self.cooldowns[key] = nil
			slot.sweep.Set(0)
			slot.cdText.Text = ""
			slot.flash.BackgroundTransparency = 0.55
			Util.tween(slot.flash, Theme.Motion.Slow, { BackgroundTransparency = 1 })
		else
			slot.sweep.Set(remaining / cd.duration)
			slot.cdText.Text = NumberFormat.cooldown(remaining)
		end
	end
end

function Hotbar:Destroy()
	if self.conn then
		self.conn:Disconnect()
	end
	self.Instance:Destroy()
end

return Hotbar
