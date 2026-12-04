--[[
	AFTERSKY v3 Hotbar (ModuleScript, client UI): the slim hotbar.
	Visual spec: UI_Mockups/png/09_hotbar.png (anatomy, states, grades, modes, mobile) and 01_hud.png (in the HUD).

	One 60 px glass rail at the bottom centre: items 1-4 | moves Z X C V F. A star line (the kit's name in its grade
	colour, mastery, a 2 px mastery line) sits above the moves and a 3 px XP line under the rail. About 90 px tall in
	all. Sizes are at 1080p: scale the whole ScreenGui with a UIScale. Touch splits the bar: the items stay at the
	bottom centre and the moves get their own rail above the attack button.

	local Hotbar = require(script.Parent.Hotbar)
	local bar = Hotbar.new(screenGui)                                  -- a ScreenGui (IgnoreGuiInset = true)
	bar:SetItem(1, { Image = katanaId, Rotate = true })               -- weapons are drawn diagonally
	bar:SetItem(2, { Image = starLineIconId, Line = true })           -- the constellation slot (UI/Kit/Constellations)
	bar:SetItem(3, { Image = flaskId, Count = 3 })
	bar:SetItem(4, nil)                                                -- empty
	bar:SetHeld(2)                                                     -- 1 weapon, 2 constellation, 3-4 items
	bar:SetStar({ Name = "Joan of Arc", Grade = "Historical", Mastery = 212, Next = 300 })
	bar:SetMove("Z", { Name = "Jacquard Cards", Image = iconId, UnlockAt = 1 })
	                                                                   -- locked while Mastery < UnlockAt; no Image
	                                                                   -- = the name's first two letters
	bar:SetArts({ Name = "Swordmaster arts", Mastery = 120, Next = 150, Moves = { Z = {...}, ..., F = {...} } })
	                                                                   -- Z X C V F while the weapon (slot 1) is held
	                                                                   -- (F = the Starborn Art)
	bar:StartCooldown("X", 9)                                          -- seconds; ends with a 0.25 s white flash
	bar:SetCharge("C", 0.6)                                            -- hold progress 0..1; nil when released
	bar:SetXp(0.63)
	bar:SetInput("Auto")                                               -- or "KeyboardMouse" | "Gamepad" | "Touch"
	bar:SetScale(1)                                                    -- sizes are at 1080p
	bar:Forget(4)                                                      -- move icons and timers vanish for 4 s
	                                                                   -- (the Snow Queen's Second Kiss); keys still work
	bar.Activated:Connect(function(kind, id, state) end)              -- clicks and taps: ("Item", 2, "down"),
	                                                                   -- ("Move", "Z", "down") ... ("Move", "Z", "up")
	bar:Destroy()

	Wire taps the same way as keys: on ("Move", key, state) send Action:FireServer("Move", { Key = key, Slot = held,
	State = state, ... }) exactly like InputController does for Z X C V F; on ("Item", i) do what Slot1-4 do.
	Icons: upload white line-art icons (they are tinted with the grade colour) and pass their rbxassetid.
]]

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")

local Theme = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Theme"))
local new = Theme.new
local rgb = Color3.fromRGB
local C = Theme.Colors

local Hotbar = {}
Hotbar.__index = Hotbar

-- Layout (px at 1080p)
Hotbar.Slot = 48
Hotbar.FWidth = 56
Hotbar.Gap = 6
Hotbar.Pad = 6
Hotbar.GroupGap = 10
Hotbar.Bottom = 16
Hotbar.TouchMovesPosition = UDim2.new(1, -16, 1, -150)    -- bottom-right corner of the move rail on touch
Hotbar.PadLabels = { Z = "X", X = "Y", C = "RB", V = "LB", F = "R3" }   -- InputController's gamepad buttons
Hotbar.ArtsColor = rgb(201, 211, 224)
Hotbar.FlashTime = 0.25

local KEYS = { "Z", "X", "C", "V", "F" }
local WHITE = rgb(255, 255, 255)
local SHADE = rgb(5, 6, 10)
local OUTER_RIM = rgb(240, 240, 255)

local SLOT, FW, GAP, PAD, GG = Hotbar.Slot, Hotbar.FWidth, Hotbar.Gap, Hotbar.Pad, Hotbar.GroupGap
local ITEMS_W = 4 * SLOT + 3 * GAP
local MOVES_W = 4 * SLOT + FW + 4 * GAP
local RAIL_H = SLOT + 2 * PAD

local function kp(t, v)
	return NumberSequenceKeypoint.new(t, v)
end

local function corner(px, parent)
	return new("UICorner", { CornerRadius = UDim.new(0, px) }, parent)
end

local function stroke(color, transparency, thickness, parent)
	return new("UIStroke", { Color = color, Transparency = transparency, Thickness = thickness,
		ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, parent)
end

local function text(parent, props)
	local t = new("TextLabel", { BackgroundTransparency = 1, FontFace = Theme.Fonts.Number, TextColor3 = C.Text,
		TextSize = 10, TextStrokeColor3 = rgb(0, 0, 0), TextStrokeTransparency = 0.55, ZIndex = 6 }, parent)
	for k, v in pairs(props) do
		t[k] = v
	end
	return t
end

local function rail(parent, width, name)
	local r = new("Frame", { Name = name, Size = UDim2.fromOffset(width, RAIL_H), BackgroundColor3 = rgb(12, 14, 20),
		BackgroundTransparency = 0.45, BorderSizePixel = 0 }, parent)
	corner(16, r)
	stroke(WHITE, 0.92, 1, r)
	return r
end

local function gradeColor(grade)
	return Theme.Grades[grade] or C.Gold
end

-- ------------------------------------------------------------------------------------------------ build
local function buildItem(self, i, parent)
	local s = {}
	local b = new("TextButton", { Name = "Item" .. i, Text = "", AutoButtonColor = false, BorderSizePixel = 0,
		Size = UDim2.fromOffset(SLOT, SLOT), LayoutOrder = i, BackgroundColor3 = WHITE, BackgroundTransparency = 0.95 }, parent)
	corner(12, b)
	s.button = b
	s.stroke = stroke(WHITE, 0.9, 1, b)
	s.icon = new("ImageLabel", { Name = "Icon", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(46, 46), ScaleType = Enum.ScaleType.Fit,
		Image = "", ZIndex = 2 }, b)
	s.key = text(b, { Name = "Key", Text = tostring(i), Position = UDim2.fromOffset(5, 3), Size = UDim2.fromOffset(20, 10),
		TextXAlignment = Enum.TextXAlignment.Left, TextTransparency = 0.22 })
	s.count = text(b, { Name = "Count", Text = "", AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, -5, 1, -3),
		Size = UDim2.fromOffset(30, 10), TextXAlignment = Enum.TextXAlignment.Right })
	s.under = new("Frame", { Name = "Held", Position = UDim2.new(0, 12, 1, -2), Size = UDim2.new(1, -24, 0, 2),
		BackgroundColor3 = C.GoldSoft, BorderSizePixel = 0, Visible = false, ZIndex = 3 }, b)
	corner(1, s.under)
	b.Activated:Connect(function()
		self._event:Fire("Item", i, "down")
	end)
	return s
end

local function buildLock(parent)
	local lock = new("Frame", { Name = "Lock", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(14, 16), ZIndex = 5, Visible = false }, parent)
	local shackle = new("Frame", { BackgroundTransparency = 1, Position = UDim2.fromOffset(2, 0), Size = UDim2.fromOffset(10, 11),
		ZIndex = 5 }, lock)
	new("UICorner", { CornerRadius = UDim.new(1, 0) }, shackle)
	stroke(WHITE, 0.6, 1.6, shackle)
	local body = new("Frame", { BackgroundColor3 = rgb(112, 112, 120), BorderSizePixel = 0, Position = UDim2.fromOffset(0, 6),
		Size = UDim2.fromOffset(14, 10), ZIndex = 6 }, lock)
	corner(2, body)
	return lock
end

local function buildMove(self, key, parent, order)
	local s = { key = key }
	local w = key == "F" and FW or SLOT
	local b = new("TextButton", { Name = "Move" .. key, Text = "", AutoButtonColor = false, BorderSizePixel = 0,
		Size = UDim2.fromOffset(w, SLOT), LayoutOrder = order, BackgroundTransparency = 1 }, parent)
	corner(12, b)
	s.button = b
	s.stroke = stroke(C.Gold, 0.62, key == "F" and 1.5 or 1, b)
	-- the face clips its children to the rounded corners
	local face = new("CanvasGroup", { Name = "Face", Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1,
		BorderSizePixel = 0 }, b)
	corner(12, face)
	s.face = face
	-- the glow is its own Frame: a UIGradient on the CanvasGroup itself would fade the icon and numbers too
	s.bg = new("Frame", { Name = "Glow", Size = UDim2.fromScale(1, 1), BackgroundColor3 = C.Gold, BorderSizePixel = 0,
		ZIndex = 1 }, face)
	s.glow = new("UIGradient", { Rotation = 90, Transparency = NumberSequence.new({ kp(0, 0.97), kp(1, 0.72) }) }, s.bg)
	s.hair = new("Frame", { Name = "Hairline", Position = UDim2.fromOffset(8, 0), Size = UDim2.new(1, -16, 0, 1),
		BackgroundColor3 = C.Gold, BackgroundTransparency = 0.2, BorderSizePixel = 0, ZIndex = 2 }, face)
	s.charge = new("Frame", { Name = "Charge", AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1),
		Size = UDim2.fromScale(1, 0), BackgroundColor3 = C.Gold, BorderSizePixel = 0, ZIndex = 2, Visible = false }, face)
	new("UIGradient", { Rotation = 90, Transparency = NumberSequence.new({ kp(0, 0.9), kp(1, 0.4) }) }, s.charge)
	s.icon = new("ImageLabel", { Name = "Icon", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(26, 26), ScaleType = Enum.ScaleType.Fit,
		Image = "", ImageColor3 = C.Gold, ZIndex = 3 }, face)
	s.initials = text(face, { Name = "Initials", Text = "", Size = UDim2.fromScale(1, 1), TextSize = 15, ZIndex = 3,
		TextStrokeTransparency = 1 })
	s.shade = new("Frame", { Name = "Cooldown", Size = UDim2.fromScale(1, 0), BackgroundColor3 = SHADE,
		BackgroundTransparency = 0.28, BorderSizePixel = 0, ZIndex = 4, Visible = false }, face)
	s.number = text(face, { Name = "Seconds", Text = "", Size = UDim2.fromScale(1, 1), TextSize = 16, ZIndex = 5,
		TextStrokeTransparency = 0.3, Visible = false })
	s.lock = buildLock(face)
	s.unlock = text(face, { Name = "UnlockAt", Text = "", AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, -5, 1, -3),
		Size = UDim2.fromOffset(30, 9), TextSize = 9, TextXAlignment = Enum.TextXAlignment.Right, TextTransparency = 0.5,
		TextStrokeTransparency = 1, Visible = false })
	s.keyLabel = text(face, { Name = "Key", Text = key, Position = UDim2.fromOffset(5, 3), Size = UDim2.fromOffset(24, 10),
		TextXAlignment = Enum.TextXAlignment.Left, TextTransparency = 0.22, ZIndex = 7 })
	-- "down" on press; "up" once when that touch or click ends, even if the finger slid off the slot
	b.InputBegan:Connect(function(input)
		local t = input.UserInputType
		if t ~= Enum.UserInputType.Touch and t ~= Enum.UserInputType.MouseButton1 then
			return
		end
		self._event:Fire("Move", key, "down")
		local conn
		conn = input.Changed:Connect(function()
			local st = input.UserInputState
			if st == Enum.UserInputState.End or st == Enum.UserInputState.Cancel then
				conn:Disconnect()
				self._event:Fire("Move", key, "up")
			end
		end)
	end)
	return s
end

local function buildStarLine(self, parent)
	local line = new("Frame", { Name = "StarLine", BackgroundTransparency = 1, Position = UDim2.fromOffset(0, -PAD - 21),
		Size = UDim2.new(1, 0, 0, 14) }, parent)
	self._gem = new("Frame", { Name = "Gem", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(4, 7),
		Size = UDim2.fromOffset(7, 7), Rotation = 45, BackgroundColor3 = C.Gold, BorderSizePixel = 0 }, line)
	corner(1, self._gem)
	self._name = text(line, { Name = "Kit", Text = "", Position = UDim2.fromOffset(14, 0), Size = UDim2.new(0.6, 0, 1, 0),
		TextSize = 11, TextXAlignment = Enum.TextXAlignment.Left, TextColor3 = C.Gold, TextStrokeTransparency = 0.6 })
	self._mastery = text(line, { Name = "Mastery", Text = "", AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0),
		Size = UDim2.new(0.5, 0, 1, 0), TextSize = 11, TextXAlignment = Enum.TextXAlignment.Right, TextColor3 = C.Muted,
		TextStrokeTransparency = 0.6 })
	local track = new("Frame", { Name = "MasteryLine", Position = UDim2.new(0, 0, 1, 4), Size = UDim2.new(1, 0, 0, 2),
		BackgroundColor3 = WHITE, BackgroundTransparency = 0.88, BorderSizePixel = 0 }, line)
	corner(1, track)
	self._masteryTrack = track
	self._masteryFill = new("Frame", { Name = "Fill", Size = UDim2.fromScale(0, 1), BackgroundColor3 = C.Gold,
		BorderSizePixel = 0 }, track)
	corner(1, self._masteryFill)
end

function Hotbar.new(parent)
	local self = setmetatable({}, Hotbar)
	self._event = Instance.new("BindableEvent")
	self.Activated = self._event.Event
	self._items, self._moves = {}, {}
	self._data = { star = {}, arts = {} }
	self._cooldowns = { star = {}, arts = {} }
	self._charge = {}
	self._flash = {}
	self._held = 2
	self._input = "KeyboardMouse"
	self._star = { Name = "", Grade = "Historical", Mastery = 0 }
	self._arts = nil
	self._parent = parent

	local railW = PAD + ITEMS_W + GG + 1 + GG + MOVES_W + PAD
	local root = new("Frame", { Name = "Hotbar", AnchorPoint = Vector2.new(0.5, 1),
		Position = UDim2.new(0.5, 0, 1, -Hotbar.Bottom), Size = UDim2.fromOffset(railW, RAIL_H + 9),
		BackgroundTransparency = 1 }, parent)
	self.Instance = root
	self._scales = { new("UIScale", { Scale = 1 }, root) }
	self._rail = rail(root, railW, "Rail")
	self._itemsGroup = new("Frame", { Name = "Items", BackgroundTransparency = 1, Position = UDim2.fromOffset(PAD, PAD),
		Size = UDim2.fromOffset(ITEMS_W, SLOT) }, self._rail)
	new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, Padding = UDim.new(0, GAP),
		SortOrder = Enum.SortOrder.LayoutOrder }, self._itemsGroup)
	self._divider = new("Frame", { Name = "Divider", Position = UDim2.fromOffset(PAD + ITEMS_W + GG, (RAIL_H - 32) / 2),
		Size = UDim2.fromOffset(1, 32), BackgroundColor3 = WHITE, BorderSizePixel = 0 }, self._rail)
	new("UIGradient", { Rotation = 90, Transparency = NumberSequence.new({ kp(0, 1), kp(0.5, 0.8), kp(1, 1) }) }, self._divider)
	self._movesGroup = new("Frame", { Name = "Moves", BackgroundTransparency = 1,
		Position = UDim2.fromOffset(PAD + ITEMS_W + GG + 1 + GG, PAD), Size = UDim2.fromOffset(MOVES_W, SLOT) }, self._rail)
	local slots = new("Frame", { Name = "Slots", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1) }, self._movesGroup)
	new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, Padding = UDim.new(0, GAP),
		SortOrder = Enum.SortOrder.LayoutOrder }, slots)
	buildStarLine(self, self._movesGroup)                  -- beside Slots so the list layout leaves it alone

	local xp = new("Frame", { Name = "Xp", Position = UDim2.fromOffset(0, RAIL_H + 6), Size = UDim2.new(1, 0, 0, 3),
		BackgroundColor3 = WHITE, BackgroundTransparency = 0.9, BorderSizePixel = 0 }, root)
	corner(2, xp)
	self._xpFill = new("Frame", { Name = "Fill", Size = UDim2.fromScale(0, 1), BackgroundColor3 = WHITE, BorderSizePixel = 0 }, xp)
	corner(2, self._xpFill)
	new("UIGradient", { Color = ColorSequence.new(rgb(255, 180, 71), C.Xp) }, self._xpFill)

	for i = 1, 4 do
		self._items[i] = buildItem(self, i, self._itemsGroup)
	end
	for order, key in ipairs(KEYS) do
		self._moves[key] = buildMove(self, key, slots, order)
	end

	self._beat = RunService.Heartbeat:Connect(function()
		self:_tick()
	end)
	self:SetItem(1, nil)
	self:SetHeld(2)
	self:_refreshStar()
	return self
end

-- ------------------------------------------------------------------------------------------------ state
function Hotbar:_setOf(_key)
	if self._held == 1 and self._arts then
		return "arts"
	end
	return "star"
end

function Hotbar:_color(set)
	if set == "arts" then
		return Hotbar.ArtsColor
	end
	return gradeColor(self._star.Grade)
end

function Hotbar:_refreshMove(key)
	local s = self._moves[key]
	local set = self:_setOf(key)
	local d = self._data[set][key] or {}
	local outer = set == "star" and self._star.Grade == "Outer God"
	local g = self:_color(set)
	local mastery = set == "star" and self._star.Mastery or (self._arts and self._arts.Mastery)
	local locked = d.Locked == true or (d.UnlockAt ~= nil and d.UnlockAt > (mastery or 0))
	local charge = self._charge[key]
	local flashing = self._flash[key] ~= nil
	local forgotten = self._forget ~= nil
	s.icon.Image = d.Image or ""
	s.icon.Visible = not locked and not forgotten and d.Image ~= nil
	s.initials.Text = (not locked and not forgotten and not d.Image and d.Name) and string.upper(string.sub(d.Name, 1, 2))
		or ""
	s.initials.TextColor3 = outer and WHITE or g
	s.lock.Visible = locked
	s.unlock.Visible = locked
	s.unlock.Text = locked and (d.LockText or tostring(d.UnlockAt or "")) or ""
	s.hair.Visible = not locked
	s.charge.Visible = charge ~= nil and not locked
	s.charge.Size = UDim2.fromScale(1, math.clamp(charge or 0, 0, 1))
	if locked then
		s.bg.BackgroundColor3 = WHITE
		s.glow.Transparency = NumberSequence.new(0.97)
		s.stroke.Color, s.stroke.Transparency = WHITE, 0.88
	elseif outer then
		s.bg.BackgroundColor3 = Theme.OuterGodBody
		s.glow.Transparency = NumberSequence.new(0)
		s.icon.ImageColor3 = WHITE
		s.hair.BackgroundColor3 = OUTER_RIM
		s.charge.BackgroundColor3 = OUTER_RIM
		s.stroke.Color, s.stroke.Transparency = OUTER_RIM, (charge or key == "F") and 0 or 0.45
	else
		s.bg.BackgroundColor3 = g
		s.glow.Transparency = NumberSequence.new({ kp(0, 0.97), kp(1, 0.72) })
		s.icon.ImageColor3 = g
		s.hair.BackgroundColor3 = g
		s.charge.BackgroundColor3 = g
		s.stroke.Color, s.stroke.Transparency = g, (charge or key == "F") and 0 or 0.62
	end
	if flashing and not locked then
		s.stroke.Color, s.stroke.Transparency, s.stroke.Thickness = WHITE, 0, 1.5
	else
		s.stroke.Thickness = key == "F" and 1.5 or 1
	end
	self:_drawCooldown(key)
end

function Hotbar:_drawCooldown(key)
	local s = self._moves[key]
	local cd = self._cooldowns[self:_setOf(key)][key]
	if not cd or self._forget then
		s.shade.Visible, s.number.Visible = false, false
		return
	end
	local left = cd.duration - (os.clock() - cd.start)
	s.shade.Visible, s.number.Visible = true, true
	s.shade.Size = UDim2.fromScale(1, math.clamp(left / cd.duration, 0, 1))
	s.number.Text = left >= 1 and tostring(math.ceil(left)) or string.format("%.1f", math.max(left, 0))
end

function Hotbar:_tick()
	local now = os.clock()
	for set, list in pairs(self._cooldowns) do
		for key, cd in pairs(list) do
			if now - cd.start >= cd.duration then
				list[key] = nil
				if self:_setOf(key) == set then
					self:_flashKey(key)
				end
			end
		end
	end
	for _, key in ipairs(KEYS) do
		if self._cooldowns[self:_setOf(key)][key] then
			self:_drawCooldown(key)
		end
	end
end

function Hotbar:_flashKey(key)
	local token = {}
	self._flash[key] = token
	self:_refreshMove(key)
	task.delay(Hotbar.FlashTime, function()
		if self._flash[key] == token then
			self._flash[key] = nil
			if self._moves then
				self:_refreshMove(key)
			end
		end
	end)
end

function Hotbar:_refreshStar()
	local arts = self._held == 1 and self._arts
	local g = arts and Hotbar.ArtsColor or (self._star.Grade == "Outer God" and OUTER_RIM or gradeColor(self._star.Grade))
	self._gem.BackgroundColor3 = g
	self._name.TextColor3 = g
	self._masteryFill.BackgroundColor3 = g
	if arts then
		local a = self._arts
		self._name.Text = string.upper(a.Name or "Class arts")
		self._masteryTrack.Visible = a.Next ~= nil
		if a.Next then
			self._mastery.Text = string.format("WEAPON MASTERY %d / %d", a.Mastery or 0, a.Next)
			self._masteryFill.Size = UDim2.fromScale(math.clamp((a.Mastery or 0) / a.Next, 0, 1), 1)
		else
			self._mastery.Text = "WEAPON HELD"
		end
	else
		local st = self._star
		self._name.Text = string.upper(st.Name or "")
		self._masteryTrack.Visible = st.Next ~= nil
		if st.Next then
			self._mastery.Text = string.format("MASTERY %d / %d", st.Mastery or 0, st.Next)
			self._masteryFill.Size = UDim2.fromScale(math.clamp((st.Mastery or 0) / st.Next, 0, 1), 1)
		else
			self._mastery.Text = st.Subtitle and string.upper(st.Subtitle) or ""
		end
	end
	for _, key in ipairs(KEYS) do
		self:_refreshMove(key)
	end
end

-- ------------------------------------------------------------------------------------------------ API
-- data: { Image = id, Count = n?, Line = bool? (line-art star icon), Rotate = bool? (weapons) } or nil (empty)
function Hotbar:SetItem(i, data)
	local s = self._items[i]
	if not s then
		return
	end
	s.data = data
	s.icon.Image = data and data.Image or ""
	s.icon.Rotation = (data and data.Rotate) and 40 or 0
	s.icon.Size = (data and data.Line) and UDim2.fromOffset(40, 40) or ((data and data.Rotate) and UDim2.fromOffset(54, 54)
		or UDim2.fromOffset(46, 46))
	s.count.Text = (data and data.Count) and ("x" .. tostring(data.Count)) or ""
	s.button.BackgroundTransparency = data and 0.95 or 0.975
	self:SetHeld(self._held)
end

function Hotbar:SetHeld(slot)
	self._held = slot
	for i, s in ipairs(self._items) do
		local on = i == slot
		s.under.Visible = on
		if on then
			s.stroke.Color, s.stroke.Transparency, s.stroke.Thickness = C.GoldSoft, 0, 1.5
		else
			s.stroke.Color, s.stroke.Transparency, s.stroke.Thickness = WHITE, s.data and 0.9 or 0.93, 1
		end
	end
	self:_refreshStar()
end

-- star: { Name, Grade = "Historical" | "Fable" | "God Tier" | "Outer God", Mastery, Next (next unlock) or Subtitle }
function Hotbar:SetStar(star)
	self._star = star or { Name = "", Grade = "Historical", Mastery = 0 }
	self:_refreshStar()
end

-- move: { Name, Image = id?, UnlockAt = mastery?, Locked = bool?, LockText = string? } for the bonded star's Z X C V F
-- (nil = an empty slot). Locked when Mastery < UnlockAt, or when Locked is true (LockText then shows in the corner).
function Hotbar:SetMove(key, move)
	self._data.star[key] = move
	self:_refreshMove(key)
end

-- arts: { Name = "Swordmaster arts", Mastery = weapon mastery, Next = next unlock?, Moves = { Z = { Name, Image,
-- UnlockAt }, ..., F = { Name = "Starborn Art", Locked = level < 2500, LockText = "Lv 2500" } } } or nil.
-- Shown while slot 1 (the weapon) is held: all five keys switch, in steel grey.
function Hotbar:SetArts(arts)
	self._arts = arts
	self._data.arts = arts and arts.Moves or {}
	self:_refreshStar()
end

-- set: "star" or "arts" (defaults to whichever set the key shows now)
function Hotbar:StartCooldown(key, seconds, set)
	set = set or self:_setOf(key)
	if seconds and seconds > 0 then
		self._cooldowns[set][key] = { start = os.clock(), duration = seconds }
	else
		self._cooldowns[set][key] = nil
	end
	self:_refreshMove(key)
end

function Hotbar:SetCharge(key, alpha)
	self._charge[key] = alpha
	self:_refreshMove(key)
end

-- hides every move icon and cooldown timer for `seconds` (the moves themselves still work); 0 or nil ends it early
function Hotbar:Forget(seconds)
	local token = (seconds and seconds > 0) and {} or nil
	self._forget = token
	self:_refreshStar()
	if token then
		task.delay(seconds, function()
			if self._forget == token and self._moves then
				self._forget = nil
				self:_refreshStar()
			end
		end)
	end
end

-- sizes are at 1080p: scales both rails about their anchors (bottom centre; bottom right for the touch move rail)
function Hotbar:SetScale(scale)
	for _, u in ipairs(self._scales) do
		u.Scale = scale
	end
end

function Hotbar:SetXp(alpha)
	self._xpFill.Size = UDim2.fromScale(math.clamp(alpha or 0, 0, 1), 1)
end

local function inputKind(t)
	if t == Enum.UserInputType.Touch then
		return "Touch"
	elseif t.Name:sub(1, 7) == "Gamepad" then
		return "Gamepad"
	end
	return "KeyboardMouse"
end

-- "KeyboardMouse" | "Gamepad" | "Touch" | "Auto" (follows the last input)
function Hotbar:SetInput(kind)
	if kind == "Auto" then
		if not self._inputConn then
			self._inputConn = UserInputService.LastInputTypeChanged:Connect(function(t)
				self:_applyInput(inputKind(t))
			end)
		end
		kind = UserInputService.TouchEnabled and not UserInputService.KeyboardEnabled and "Touch"
			or inputKind(UserInputService:GetLastInputType())
	end
	self:_applyInput(kind)
end

function Hotbar:_applyInput(kind)
	if kind == self._input and self._applied then
		return
	end
	self._input, self._applied = kind, true
	for i, s in ipairs(self._items) do
		s.key.Visible = kind == "KeyboardMouse"
		s.key.Text = tostring(i)
	end
	for _, key in ipairs(KEYS) do
		local s = self._moves[key]
		s.keyLabel.Visible = kind ~= "Touch"
		s.keyLabel.Text = kind == "Gamepad" and Hotbar.PadLabels[key] or key
	end
	local touch = kind == "Touch"
	if touch and not self._moveRail then
		self._moveRail = rail(self._parent, PAD + MOVES_W + PAD, "HotbarMoves")
		self._moveRail.AnchorPoint = Vector2.new(1, 1)
		self._moveRail.Position = Hotbar.TouchMovesPosition
		table.insert(self._scales, new("UIScale", { Scale = self._scales[1].Scale }, self._moveRail))
	end
	if touch then
		self._movesGroup.Parent = self._moveRail
		self._movesGroup.Position = UDim2.fromOffset(PAD, PAD)
		self._divider.Visible = false
		self._rail.Size = UDim2.fromOffset(PAD + ITEMS_W + PAD, RAIL_H)
		self.Instance.Size = UDim2.fromOffset(PAD + ITEMS_W + PAD, RAIL_H + 9)
		self._moveRail.Visible = true
	else
		local railW = PAD + ITEMS_W + GG + 1 + GG + MOVES_W + PAD
		self._movesGroup.Parent = self._rail
		self._movesGroup.Position = UDim2.fromOffset(PAD + ITEMS_W + GG + 1 + GG, PAD)
		self._divider.Visible = true
		self._rail.Size = UDim2.fromOffset(railW, RAIL_H)
		self.Instance.Size = UDim2.fromOffset(railW, RAIL_H + 9)
		if self._moveRail then
			self._moveRail.Visible = false
		end
	end
end

function Hotbar:Destroy()
	if self._beat then
		self._beat:Disconnect()
	end
	if self._inputConn then
		self._inputConn:Disconnect()
	end
	if self._moveRail then
		self._moveRail:Destroy()
	end
	self.Instance:Destroy()
	self._event:Destroy()
	self._moves = nil
end

return Hotbar
