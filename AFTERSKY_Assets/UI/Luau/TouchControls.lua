--[[
	AFTERSKY UI · TouchControls (mobile)
	GDD section 7: on mobile the hotbar sits in two arcs around the attack button.
	  inner arc  class skills 1-4
	  outer arc  constellation powers Z X C V (tinted with the channeled grade's light)
	  above      ultimate (locked unless a God Tier or ??? is channeled), lock-on (soft lock, GDD 14.9)
	  around     block / parry, sidestep, jump, grab, Ember Flask, and a context Interact button
	Movement uses Roblox's dynamic thumbstick. Captions under each button follow Settings > Control hints.

	TouchControls.Pressed:Connect(function(action, state) end)  -- state "Begin" | "End"
]]

local Players = game:GetService("Players")

local Theme = require(script.Parent.Theme)
local Util = require(script.Parent.Util)
local Input = require(script.Parent.Input)
local NumberFormat = require(script.Parent.NumberFormat)
local ControlHints = require(script.Parent.ControlHints)

local C = Theme.Colors
local TouchControls = {}
TouchControls.__index = TouchControls

local W, H = 660, 640
local CX, CY = 430, 420 -- attack button centre inside the cluster

local function polar(radius, deg)
	local a = math.rad(deg)
	return CX + radius * math.cos(a), CY + radius * math.sin(a)
end

function TouchControls.new(canvas, ctx)
	local self = setmetatable({}, TouchControls)
	self.ctx = ctx
	self.Pressed = Util.signal()
	self.buttons = {}
	self.cooldowns = {}
	self.Instance = Util.new("Frame", { Name = "TouchControls", BackgroundTransparency = 1, AnchorPoint = Vector2.new(1, 1), Position = UDim2.fromScale(1, 1), Size = UDim2.fromOffset(W, H), Visible = false, Parent = canvas })
	local layout = {
		{ key = "Attack", action = "LightAttack", x = CX, y = CY, r = 78, icon = "t_attack", caption = "Tap: light \194\183 Hold: heavy", big = true },
		{ key = "Block", action = "Block", r = 46, icon = "t_block", caption = "Block \194\183 tap: parry", pos = { CX - 140, CY + 150 } },
		{ key = "Jump", action = "Jump", r = 44, icon = "t_jump", caption = "Jump", pos = { CX + 150, CY + 118 } },
		{ key = "Sidestep", action = "Sidestep", r = 42, icon = "t_dodge", caption = "Sidestep", pos = { CX + 168, CY - 30 } },
		{ key = "Grab", action = "Grab", r = 36, icon = "t_grab", caption = "Grab", pos = { CX - 300, CY + 150 } },
		{ key = "LockOn", action = "LockOn", r = 34, icon = "t_lockon", caption = "Lock on", pos = { CX + 172, CY - 178 } },
		{ key = "Flask", action = "Flask", r = 36, icon = "flask", caption = "Flask", pos = { 40, H - 52 }, color = Color3.fromRGB(255, 179, 107) },
		{ key = "F", action = "Ultimate", r = 50, icon = "pw_titans", caption = "Ultimate", pos = { CX + 100, CY - 290 } },
		{ key = "Interact", action = "Interact", r = 44, icon = "t_interact", caption = "Interact", pos = { CX - 120, 40 }, hidden = true },
	}
	for i, deg in ipairs({ 180, 213.3, 246.7, 280 }) do
		local x, y = polar(190, deg)
		table.insert(layout, { key = tostring(i), action = "Skill" .. i, r = 46, icon = "lock", caption = "", pos = { x, y } })
	end
	local powerKeys = { "Z", "X", "C", "V" }
	for i, deg in ipairs({ 174, 204.7, 235.3, 266 }) do
		local x, y = polar(300, deg)
		table.insert(layout, { key = powerKeys[i], action = "Power" .. powerKeys[i], r = 42, icon = "lock", caption = "", pos = { x, y } })
	end
	for _, spec in ipairs(layout) do
		self:_makeButton(spec)
	end
	self.conLabel = Util.new("Frame", { Name = "Channeled", BackgroundTransparency = 1, AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromOffset(CX + 60, CY - 418), Size = UDim2.fromOffset(0, 24), AutomaticSize = Enum.AutomaticSize.X, Parent = self.Instance })
	Util.list(Enum.FillDirection.Horizontal, 8, Enum.HorizontalAlignment.Right, Enum.VerticalAlignment.Center, self.conLabel)
	self.conGlyph = Util.text({ Text = "", FontFace = Theme.Fonts.Fallback, TextSize = 18, LayoutOrder = 1, Parent = self.conLabel })
	self.conName = Util.display("", 14, C.WhiteGold, { LayoutOrder = 2, Wide = true, Parent = self.conLabel })
	self.conSub = Util.caption("", C.Ash300, { LayoutOrder = 3, TextSize = 9, Parent = self.conLabel })
	game:GetService("RunService").Heartbeat:Connect(function()
		self:_tick()
	end)
	self.Pressed:Connect(function(action, state)
		if action == "Jump" and state == "Begin" then
			local char = Players.LocalPlayer.Character
			local hum = char and char:FindFirstChildOfClass("Humanoid")
			if hum then
				hum.Jump = true
			end
		end
	end)
	return self
end

function TouchControls:_makeButton(spec)
	local x, y = spec.x, spec.y
	if spec.pos then
		x, y = spec.pos[1], spec.pos[2]
	end
	local r = spec.r
	local holder = Util.new("Frame", { Name = "Touch_" .. spec.key, BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(x, y), Size = UDim2.fromOffset(r * 2, r * 2), Visible = not spec.hidden, Parent = self.Instance })
	local ringBack, ring
	if spec.key == "F" then
		ringBack = Util.new("Frame", { Name = "RingBack", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.new(1, 14, 1, 14), BackgroundColor3 = C.White, BackgroundTransparency = 0.9, Parent = holder })
		Util.corner(UDim.new(0.5, 0), ringBack)
		local _, rapi = Util.sweep(ringBack, C.WhiteGold, 0, "progress", true, 2)
		ring = rapi
	end
	local kitBase = Util.kitImage(spec.big and "Touch/touch_button_attack.png" or "Touch/touch_button.png")
	local b = Util.new("TextButton", {
		Name = "Button", AutoButtonColor = false, Text = "", BorderSizePixel = 0,
		BackgroundColor3 = C.Ash900, BackgroundTransparency = kitBase and 1 or 0.22, Size = UDim2.fromScale(1, 1), ZIndex = 3, ClipsDescendants = true, Parent = holder,
	})
	Util.corner(UDim.new(0.5, 0), b)
	if kitBase then
		kitBase.ZIndex = 3
		kitBase.Parent = b
	else
		Util.gradient(Color3.fromRGB(spec.big and 70 or 50, spec.big and 72 or 52, spec.big and 78 or 58), Color3.fromRGB(12, 13, 15), 90, b)
	end
	local stroke = Util.new("UIStroke", { Color = spec.color or C.Bone100, Thickness = spec.big and 2.5 or 1.8, Transparency = 0.45, ApplyStrokeMode = Enum.ApplyStrokeMode.Border, Parent = b })
	local iconHolder = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), ZIndex = 4, Parent = b })
	local _, sweep = Util.sweep(b, Color3.fromRGB(4, 5, 7), 0.28, "remaining", true, 6)
	local cdText = Util.number("", math.floor(r * 0.62), C.White, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), TextXAlignment = Enum.TextXAlignment.Center, ZIndex = 8, Parent = b })
	local caption = Util.caption(spec.caption or "", C.Bone100, { Name = "Caption", AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 1, 6), TextSize = spec.big and 11 or 10, TextXAlignment = Enum.TextXAlignment.Center, ZIndex = 5, Parent = holder })
	Util.new("UIStroke", { Color = C.Black, Thickness = 1, Transparency = 0.5, ApplyStrokeMode = Enum.ApplyStrokeMode.Contextual, Parent = caption })
	local entry = { holder = holder, button = b, stroke = stroke, iconHolder = iconHolder, sweep = sweep, cdText = cdText, caption = caption, spec = spec, ring = ring, ringBack = ringBack }
	self.buttons[spec.key] = entry
	self:_setIcon(spec.key, spec.icon, spec.color)
	b.InputBegan:Connect(function(io)
		if io.UserInputType == Enum.UserInputType.Touch or io.UserInputType == Enum.UserInputType.MouseButton1 then
			stroke.Color = C.Lantern
			stroke.Transparency = 0
			self.Pressed:Fire(spec.action, "Begin", spec.key)
		end
	end)
	b.InputEnded:Connect(function(io)
		if io.UserInputType == Enum.UserInputType.Touch or io.UserInputType == Enum.UserInputType.MouseButton1 then
			stroke.Color = entry.tint or spec.color or C.Bone100
			stroke.Transparency = 0.45
			self.Pressed:Fire(spec.action, "End", spec.key)
		end
	end)
end

function TouchControls:_setIcon(key, iconName, color, locked)
	local e = self.buttons[key]
	if not e then
		return
	end
	Util.clear(e.iconHolder)
	local col = locked and C.Ash500 or (color or C.Bone50)
	Util.icon(locked and "lock" or iconName, math.floor(e.spec.r * (e.spec.big and 0.95 or 0.9)), col, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), ZIndex = 4, Parent = e.iconHolder })
end

-- skills: DataProvider Skills table, iconByName: skill name -> icon, channeled: owned constellation, kit: its powers
function TouchControls:SetKit(skills, iconByName, channeled, kit)
	for i = 1, 4 do
		local name = skills.Assigned[i]
		self:_setIcon(tostring(i), name and iconByName[name] or "lock", nil, name == nil)
		self.buttons[tostring(i)].caption.Text = Util.track(name or "")
	end
	local tint = nil
	if channeled then
		tint = (channeled.Grade == "Unknown") and C.White or Theme.Grade[channeled.Grade].Color
	end
	for i, k in ipairs({ "Z", "X", "C", "V" }) do
		local p = kit and kit[i]
		local e = self.buttons[k]
		self:_setIcon(k, p and p.Icon or "lock", tint, p == nil)
		e.caption.Text = Util.track(p and p.Name or "")
		e.tint = (p and tint) or nil
		e.stroke.Color = e.tint or C.Bone100
	end
	local ult = kit and kit.Ultimate
	self:_setIcon("F", ult and ult.Icon or "lock", tint, ult == nil)
	local f = self.buttons.F
	f.caption.Text = Util.track(ult and ult.Name or "Ultimate")
	if f.ring then
		f.ring.SetColor(tint or C.WhiteGold)
		f.ringBack.Visible = ult ~= nil
		f.ring.Set(ult and self.ctx.DataProvider.Get("Constellations").Resonance or 0)
	end
	if channeled then
		local g = Theme.Grade[channeled.Grade]
		self.conGlyph.Text = g.Glyph
		self.conGlyph.TextColor3 = tint
		self.conName.Text = Util.track(channeled.Name, true)
		self.conName.TextColor3 = tint
		self.conSub.Text = Util.track(g.Label .. " \194\183 Mastery " .. channeled.Mastery)
	end
	self:RefreshCaptions()
end

function TouchControls:RefreshCaptions()
	for _, e in pairs(self.buttons) do
		e.caption.Visible = ControlHints.Enabled
	end
end

-- context Interact button (shown while a prompt is active on touch)
function TouchControls:SetInteract(verb)
	local e = self.buttons.Interact
	e.holder.Visible = verb ~= nil
	e.caption.Text = Util.track(verb or "")
end

function TouchControls:StartCooldown(key, duration)
	if self.buttons[key] and duration and duration > 0 then
		self.cooldowns[key] = { start = os.clock(), duration = duration }
	end
end

function TouchControls:SetVisible(on)
	self.Instance.Visible = on
	if on then
		self:RefreshCaptions()
		-- our Jump button replaces Roblox's default touch jump button, which would sit under the attack cluster
		pcall(function()
			local touchGui = Players.LocalPlayer.PlayerGui:FindFirstChild("TouchGui")
			local jump = touchGui and touchGui:FindFirstChild("JumpButton", true)
			if jump then
				jump.Visible = false
			end
		end)
	end
end

function TouchControls:_tick()
	local now = os.clock()
	for key, cd in pairs(self.cooldowns) do
		local e = self.buttons[key]
		local remaining = cd.duration - (now - cd.start)
		if remaining <= 0 then
			self.cooldowns[key] = nil
			e.sweep.Set(0)
			e.cdText.Text = ""
		else
			e.sweep.Set(remaining / cd.duration)
			e.cdText.Text = NumberFormat.cooldown(remaining)
		end
	end
end

return TouchControls
