--[[
	AFTERSKY v3 MissionTracker (ModuleScript, client UI): the collapsible mission tracker.
	Visual spec: UI_Mockups/png/10_tracker.png (open, folded, folded states, the fight rule, mobile) and 01_hud.png.

	Open, it is the 360 px rumor/mission panel under the minimap. Tapping or clicking its header folds it into one
	56 px pill (grade gem, title, the next objective, clue or step dots, chevron); tapping again opens it. Its top
	edge never moves. It also folds itself in a fight and opens again 6 s after the last hit. There is no key for it.

	local MissionTracker = require(script.Parent.MissionTracker)
	local tracker = MissionTracker.new(screenGui, { Folded = saved })    -- saved choice, or nil (touch: folded, else open)
	tracker:Set({
		Id = rumor.Uid,                                   -- tracking a new Id opens it for 6 s so it can be read
		Kind = "Rumor",                                   -- "Rumor" (before the start trigger) or "Mission" (started)
		Grade = "Historical",                             -- a Theme.Grades key
		Title = "Joan of Arc",
		Quote = "Where the bells drowned, a banner still waits.",
		Objectives = {                                    -- RichText: <b>...</b> shows in white
			{ Text = "Reach the vicinity in <b>Old Babel</b>", Done = true },
			{ Text = "Find the flooded cathedral", Done = true },
			{ Text = "<b>Ring the sunken bell</b> to begin" },
		},
		Dots = { Done = 2, Total = 3 },                   -- clues found (rumor) or steps done (mission)
		Note = "Clue 2 of 3 · next clue in 6:40 inside the circle",
		Next = nil,                                       -- the folded line; default: the first objective not done
	})
	tracker:Set(nil)                                      -- nothing tracked: hidden
	tracker:Notify("Mission failed: the light went out")  -- news on the folded pill (1.5 s gold glow); Set() already
	                                                      -- does this by itself when a clue, step or objective is done
	tracker:Combat()                                      -- call on every hit the player deals or takes
	tracker:SetInput("Auto")                              -- or "KeyboardMouse" | "Gamepad" | "Touch" (moves it on phones)
	tracker:SetScale(1)                                   -- sizes are at 1080p
	tracker.Toggled:Connect(function(folded) end)         -- the player's own taps only: save it with their settings
	tracker:Destroy()
]]

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")

local Theme = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Theme"))
local new = Theme.new
local rgb = Color3.fromRGB
local C = Theme.Colors

local Tracker = {}
Tracker.__index = Tracker

Tracker.Width = 360
Tracker.FoldedHeight = 56
Tracker.Position = UDim2.new(1, -28, 0, 300)          -- top-right corner, under the minimap
Tracker.TouchPosition = UDim2.new(1, -122, 0, 14)     -- phones: top, left of the minimap (fit it to your phone HUD)
Tracker.FightCalm = 6                                 -- seconds after the last hit before it opens again
Tracker.PeekTime = 6                                  -- a newly tracked rumor stays open this long
Tracker.PulseTime = 1.5
Tracker.Tween = TweenInfo.new(0.22, Enum.EasingStyle.Quad, Enum.EasingDirection.Out)

local W, FH = Tracker.Width, Tracker.FoldedHeight
local PAD_X, PAD_TOP, PAD_BOTTOM = 20, 16, 18
local WHITE = rgb(255, 255, 255)
local CHEV_X = W - 29                                 -- the chevron's centre: shared by both states, it only flips

local function kp(t, v)
	return NumberSequenceKeypoint.new(t, v)
end

local function corner(r, parent)
	return new("UICorner", { CornerRadius = typeof(r) == "UDim" and r or UDim.new(0, r) }, parent)
end

local function label(parent, props)
	local t = new("TextLabel", { BackgroundTransparency = 1, FontFace = Theme.Fonts.Body, TextColor3 = C.Muted, TextSize = 13,
		TextXAlignment = Enum.TextXAlignment.Left, TextYAlignment = Enum.TextYAlignment.Top, RichText = true }, parent)
	for k, v in pairs(props) do
		t[k] = v
	end
	return t
end

local function plain(text)
	return (string.gsub(text or "", "<[^>]+>", ""))
end

-- <b>...</b> also turns white, as in the mockup
local function rich(text)
	return (string.gsub(text or "", "<b>(.-)</b>", '<font color="#F6F2EA"><b>%1</b></font>'))
end

local function spacer(parent, h, order)
	return new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, h), LayoutOrder = order }, parent)
end

local function gradeColor(grade)
	return Theme.Grades[grade] or C.Gold
end

-- ------------------------------------------------------------------------------------------------ build
function Tracker.new(parent, opts)
	opts = opts or {}
	local self = setmetatable({}, Tracker)
	self._event = Instance.new("BindableEvent")
	self.Toggled = self._event.Event
	self._saved = opts.Folded ~= nil
	self._choice = opts.Folded == true
	self._openH = 300
	self._scale = 1
	self._sets = 0
	self._alive = true

	local root = new("Frame", { Name = "MissionTracker", AnchorPoint = Vector2.new(1, 0), Position = Tracker.Position,
		Size = UDim2.fromOffset(W, self._openH), BackgroundTransparency = 1, Visible = false }, parent)
	self.Instance = root
	self._uiScale = new("UIScale", { Scale = 1 }, root)

	local panel = new("Frame", { Name = "Glass", Size = UDim2.fromScale(1, 1), BackgroundColor3 = C.Glass,
		BackgroundTransparency = C.GlassAlpha, BorderSizePixel = 0 }, root)
	corner(Theme.Radius.XL, panel)
	self._stroke = new("UIStroke", { Color = C.Stroke, Transparency = C.StrokeAlpha, Thickness = 1,
		ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, panel)

	-- the gold hairline and diamond on top (open only)
	self._hair = new("Frame", { Name = "Hairline", Size = UDim2.new(1, -72, 0, 2), Position = UDim2.fromOffset(36, -1),
		BackgroundColor3 = C.GoldSoft, BorderSizePixel = 0, ZIndex = 3 }, root)
	new("UIGradient", { Transparency = NumberSequence.new({ kp(0, 1), kp(0.2, 0.1), kp(0.8, 0.1), kp(1, 1) }) }, self._hair)
	self._diamond = new("Frame", { Name = "Diamond", Size = UDim2.fromOffset(12, 12), AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0), Rotation = 45, BackgroundColor3 = C.GoldSoft, BorderSizePixel = 0, ZIndex = 4 }, root)
	corner(2, self._diamond)

	local body = new("Frame", { Name = "Body", Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1,
		ClipsDescendants = true, ZIndex = 2 }, root)

	-- open view
	local open = new("CanvasGroup", { Name = "Open", Size = UDim2.fromOffset(W, self._openH), BackgroundTransparency = 1 }, body)
	self._open = open
	new("UIPadding", { PaddingTop = UDim.new(0, PAD_TOP), PaddingBottom = UDim.new(0, PAD_BOTTOM),
		PaddingLeft = UDim.new(0, PAD_X), PaddingRight = UDim.new(0, PAD_X) }, open)
	self._layout = new("UIListLayout", { SortOrder = Enum.SortOrder.LayoutOrder, Padding = UDim.new(0, 0) }, open)
	self._grade = label(open, { Name = "Grade", Size = UDim2.new(1, -34, 0, 26), LayoutOrder = 1, FontFace = Theme.Fonts.BodyBold,
		TextSize = 12, TextYAlignment = Enum.TextYAlignment.Center, RichText = false })
	spacer(open, 2, 2)
	self._title = label(open, { Name = "Title", Size = UDim2.new(1, 0, 0, 26), LayoutOrder = 3, FontFace = Theme.Fonts.Heading,
		TextSize = 20, TextColor3 = C.Text, TextTruncate = Enum.TextTruncate.AtEnd, RichText = false })
	spacer(open, 4, 4)
	self._quote = label(open, { Name = "Quote", Size = UDim2.new(1, 0, 0, 0), AutomaticSize = Enum.AutomaticSize.Y,
		LayoutOrder = 5, TextWrapped = true, RichText = false })
	spacer(open, 10, 6)
	self._list = new("Frame", { Name = "Objectives", BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 0),
		AutomaticSize = Enum.AutomaticSize.Y, LayoutOrder = 7 }, open)
	new("UIListLayout", { SortOrder = Enum.SortOrder.LayoutOrder, Padding = UDim.new(0, 8) }, self._list)
	spacer(open, 12, 8)
	self._bar = new("Frame", { Name = "Dots", BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 6), LayoutOrder = 9 }, open)
	new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, SortOrder = Enum.SortOrder.LayoutOrder,
		Padding = UDim.new(0, 6) }, self._bar)
	self._noteGap = spacer(open, 8, 10)
	self._note = label(open, { Name = "Note", Size = UDim2.new(1, 0, 0, 0), AutomaticSize = Enum.AutomaticSize.Y,
		LayoutOrder = 11, TextWrapped = true, RichText = false })

	-- folded view
	local folded = new("CanvasGroup", { Name = "Folded", Size = UDim2.fromOffset(W, FH), BackgroundTransparency = 1,
		GroupTransparency = 1 }, body)
	self._folded = folded
	self._gem = new("Frame", { Name = "Gem", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(23, FH / 2),
		Size = UDim2.fromOffset(10, 10), Rotation = 45, BackgroundColor3 = C.Gold, BorderSizePixel = 0 }, folded)
	corner(2, self._gem)
	self._fTitle = label(folded, { Name = "Title", Position = UDim2.fromOffset(40, 10), Size = UDim2.fromOffset(200, 17),
		FontFace = Theme.Fonts.Heading, TextSize = 13, TextColor3 = C.Text, TextTruncate = Enum.TextTruncate.AtEnd, RichText = false })
	self._fLine = label(folded, { Name = "Next", Position = UDim2.fromOffset(40, 29), Size = UDim2.fromOffset(200, 16),
		TextSize = 13, TextTruncate = Enum.TextTruncate.AtEnd })
	self._fDots = new("Frame", { Name = "Dots", AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.fromOffset(CHEV_X - 23, FH / 2),
		Size = UDim2.fromOffset(0, 7), AutomaticSize = Enum.AutomaticSize.X, BackgroundTransparency = 1 }, folded)
	new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, SortOrder = Enum.SortOrder.LayoutOrder,
		Padding = UDim.new(0, 4) }, self._fDots)

	-- the chevron (a "v" of two bars; rotated 180 it points up) and the hit area over the header
	local chev = new("Frame", { Name = "Chevron", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(CHEV_X, 28),
		Size = UDim2.fromOffset(26, 26), BackgroundColor3 = WHITE, BackgroundTransparency = 0.92, ZIndex = 5 }, root)
	corner(UDim.new(1, 0), chev)
	new("UIStroke", { Color = WHITE, Transparency = 0.8, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, chev)
	for _, side in ipairs({ -1, 1 }) do
		local bar = new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.new(0.5, side * 2.6, 0.5, 0),
			Size = UDim2.fromOffset(8, 2.6), Rotation = side * -45, BackgroundColor3 = C.Text, BorderSizePixel = 0, ZIndex = 6 }, chev)
		corner(UDim.new(1, 0), bar)
	end
	self._chev = chev
	self._hit = new("TextButton", { Name = "Header", Text = "", BackgroundTransparency = 1, AutoButtonColor = false,
		Size = UDim2.new(1, 0, 0, 72), ZIndex = 8 }, root)
	self._hit.Activated:Connect(function()
		self:Toggle()
	end)

	self._layout:GetPropertyChangedSignal("AbsoluteContentSize"):Connect(function()
		self:_measure()
	end)
	self:_apply(true)
	return self
end

-- ------------------------------------------------------------------------------------------------ internals
function Tracker:_inFight()
	return self._fightUntil ~= nil and os.clock() < self._fightUntil
end

function Tracker:_isFolded()
	local folded = self._choice
	if self._peekUntil and os.clock() < self._peekUntil and not self:_inFight() then
		folded = false
	end
	if self:_inFight() and not self._fightOpen then
		folded = true
	end
	return folded
end

function Tracker:_measure()
	local h = math.ceil(self._layout.AbsoluteContentSize.Y / math.max(self._scale, 0.01)) + PAD_TOP + PAD_BOTTOM
	if h == self._openH then
		return
	end
	self._openH = h
	self._open.Size = UDim2.fromOffset(W, h)
	if self._shown == false then                       -- shown open right now: follow the content without a tween
		self.Instance.Size = UDim2.fromOffset(W, h)
	end
end

function Tracker:_apply(instant)
	if not self._alive then
		return
	end
	if not self._data then
		self.Instance.Visible = false
		self._shown = nil
		return
	end
	self.Instance.Visible = true
	local folded = self:_isFolded()
	if folded == self._shown and not instant then
		return
	end
	self._shown = folded
	local goals = {
		{ self.Instance, { Size = UDim2.fromOffset(W, folded and FH or self._openH) } },
		{ self._open, { GroupTransparency = folded and 1 or 0 } },
		{ self._folded, { GroupTransparency = folded and 0 or 1 } },
		{ self._chev, { Rotation = folded and 0 or 180 } },
	}
	for _, g in ipairs(goals) do
		if instant then
			for k, v in pairs(g[2]) do
				g[1][k] = v
			end
		else
			TweenService:Create(g[1], Tracker.Tween, g[2]):Play()
		end
	end
	self._hair.Visible = not folded
	self._diamond.Visible = not folded
	self._hit.Size = UDim2.new(1, 0, 0, folded and FH or 72)
end

function Tracker:_foldedLine()
	local d = self._data
	if d.Next then
		return d.Next
	end
	local list = d.Objectives or {}
	for _, o in ipairs(list) do
		if not o.Done then
			return o.Text
		end
	end
	return list[#list] and list[#list].Text or ""
end

function Tracker:_pulse(text)
	local token = {}
	self._pulseToken = token
	self._fLine.Text = text
	self._fLine.TextColor3 = C.GoldSoft
	self._stroke.Color, self._stroke.Transparency, self._stroke.Thickness = C.GoldSoft, 0, 1.5
	task.delay(Tracker.PulseTime, function()
		if self._pulseToken ~= token or not self._alive then
			return
		end
		self._pulseToken = nil
		self._stroke.Color, self._stroke.Thickness = C.Stroke, 1
		TweenService:Create(self._stroke, Tracker.Tween, { Transparency = C.StrokeAlpha }):Play()
		self._fLine.TextColor3 = C.Muted
		if self._data then
			self._fLine.Text = rich(self:_foldedLine())
		end
	end)
end

local function dot(parent, order, on, size)
	local d = new("Frame", { Size = UDim2.fromOffset(size, size), LayoutOrder = order, BorderSizePixel = 0,
		BackgroundColor3 = on and C.Gold or WHITE, BackgroundTransparency = on and 0 or 0.82 }, parent)
	corner(UDim.new(1, 0), d)
	return d
end

function Tracker:_render()
	local d = self._data
	local g = gradeColor(d.Grade)
	self._grade.Text = string.upper((d.Kind or "Rumor") .. " · " .. (d.Grade or ""))
	self._grade.TextColor3 = g
	self._gem.BackgroundColor3 = g
	self._title.Text = string.upper(d.Title or "")
	self._fTitle.Text = string.upper(d.Title or "")
	self._quote.Text = d.Quote and ('"' .. d.Quote .. '"') or ""
	self._quote.Visible = d.Quote ~= nil

	for _, c in ipairs(self._list:GetChildren()) do
		if c:IsA("GuiObject") then
			c:Destroy()
		end
	end
	for i, o in ipairs(d.Objectives or {}) do
		local row = new("Frame", { Name = "Objective" .. i, BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 0),
			AutomaticSize = Enum.AutomaticSize.Y, LayoutOrder = i }, self._list)
		local ring = new("Frame", { Position = UDim2.fromOffset(0, 2), Size = UDim2.fromOffset(16, 16), BorderSizePixel = 0,
			BackgroundColor3 = C.Gold, BackgroundTransparency = o.Done and 0 or 1 }, row)
		corner(UDim.new(1, 0), ring)
		new("UIStroke", { Color = C.Gold, Thickness = 2, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, ring)
		label(row, { Position = UDim2.fromOffset(26, 0), Size = UDim2.new(1, -26, 0, 0), AutomaticSize = Enum.AutomaticSize.Y,
			TextSize = 14, TextWrapped = true, Text = rich(o.Text) })
	end

	local dots = d.Dots or { Done = 0, Total = 0 }
	local n = math.max(dots.Total or 0, 0)
	for _, holder in ipairs({ self._bar, self._fDots }) do
		for _, c in ipairs(holder:GetChildren()) do
			if c:IsA("GuiObject") then
				c:Destroy()
			end
		end
	end
	for i = 1, n do
		local on = i <= (dots.Done or 0)
		local seg = new("Frame", { Size = UDim2.new(1 / n, -6 * (n - 1) / n, 1, 0), LayoutOrder = i, BorderSizePixel = 0,
			BackgroundColor3 = on and C.Gold or WHITE, BackgroundTransparency = on and 0 or 0.88 }, self._bar)
		corner(UDim.new(1, 0), seg)
		if on then
			new("UIGradient", { Color = ColorSequence.new(C.Gold, C.GoldSoft) }, seg)
		end
		dot(self._fDots, i, on, 7)
	end
	self._bar.Visible = n > 0
	local dotsW = n > 0 and (n * 7 + (n - 1) * 4) or 0
	local textW = (CHEV_X - 23 - dotsW - 12) - 40
	self._fTitle.Size = UDim2.fromOffset(textW, 17)
	self._fLine.Size = UDim2.fromOffset(textW, 16)

	self._note.Text = d.Note or ""
	self._note.Visible = d.Note ~= nil
	self._noteGap.Visible = d.Note ~= nil
	if not self._pulseToken then
		self._fLine.Text = rich(self:_foldedLine())
	end
end

-- ------------------------------------------------------------------------------------------------ API
function Tracker:Set(data)
	local old = self._data
	self._sets = self._sets + 1
	self._data = data
	if not data then
		self:_apply()
		return
	end
	self:_render()

	if self._sets > 1 and (not old or old.Id ~= data.Id) then
		-- a newly tracked rumor: open for PeekTime so it can be read (never during a fight)
		local token = {}
		self._peekToken = token
		self._peekUntil = os.clock() + Tracker.PeekTime
		task.delay(Tracker.PeekTime, function()
			if self._peekToken == token and self._alive then
				self._peekUntil = nil
				self:_apply()
			end
		end)
	elseif old and old.Id == data.Id and self:_isFolded() then
		-- news while folded: the first objective that just got done, or a new clue / step
		local news
		for i, o in ipairs(data.Objectives or {}) do
			local before = old.Objectives and old.Objectives[i]
			if o.Done and not (before and before.Done) then
				news = plain(o.Text)
				break
			end
		end
		local oldDone = old.Dots and old.Dots.Done or 0
		local newDone = data.Dots and data.Dots.Done or 0
		if not news and newDone > oldDone then
			news = data.Kind == "Mission" and "Step done" or "New clue unlocked"
		end
		if news then
			self:_pulse("✓ " .. news)
		end
	end
	self:_apply(old == nil)
end

function Tracker:Notify(text)
	if self._data and self:_isFolded() then
		self:_pulse(text)
	end
end

-- the player's own tap or click on the header
function Tracker:Toggle()
	if not self._data then
		return
	end
	local folded = not self:_isFolded()
	self._choice = folded
	self._saved = true
	self._peekUntil = nil
	if self:_inFight() then
		self._fightOpen = not folded                 -- opened by hand mid-fight: stays open until the fight ends
	end
	self._event:Fire(folded)
	self:_apply()
end

-- fold for a fight; opens again FightCalm seconds after the last call (only if it was open before)
function Tracker:Combat()
	if not self:_inFight() then
		self._fightOpen = false
	end
	self._fightUntil = os.clock() + Tracker.FightCalm
	self:_apply()
	if self._fightCheck then
		return
	end
	self._fightCheck = true
	local function check()
		if not self._alive then
			return
		end
		local left = (self._fightUntil or 0) - os.clock()
		if left > 0 then
			task.delay(left, check)
			return
		end
		self._fightCheck = false
		self._fightUntil = nil
		self._fightOpen = false
		self:_apply()
	end
	task.delay(Tracker.FightCalm, check)
end

function Tracker:SetScale(scale)
	self._scale = scale
	self._uiScale.Scale = scale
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
function Tracker:SetInput(kind)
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

function Tracker:_applyInput(kind)
	if kind == self._input then
		return
	end
	self._input = kind
	local touch = kind == "Touch"
	self.Instance.Position = touch and Tracker.TouchPosition or Tracker.Position
	if touch and not self._saved then
		self._choice = true                          -- phones start folded until the player chooses
		self:_apply()
	end
end

function Tracker:Destroy()
	self._alive = false
	if self._inputConn then
		self._inputConn:Disconnect()
	end
	self.Instance:Destroy()
	self._event:Destroy()
end

return Tracker
