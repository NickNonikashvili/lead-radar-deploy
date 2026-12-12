--[[
	Splice a Mutant - UIAnim

	Every animation of the UI redesign in one ModuleScript (client only). The times and easings are the ones in
	design/specs/UI_Redesign.md, section 10 ("Motion"), and on the "Motion and tokens" board of the design canvas.

	Put it in ReplicatedStorage (or next to the UI module) and require it from LocalScripts:

		local UIAnim = require(ReplicatedStorage.UIAnim)

		UIAnim.open(panel, { backdrop = dim })          -- panel pops in, backdrop fades to 55 % ink
		UIAnim.close(panel, { backdrop = dim })         -- shrinks, fades, then Visible = false
		UIAnim.press(button)                            -- press feel; still use button.Activated for the action
		UIAnim.countTo(biomassLabel, 1254320)           -- number rolls to the new value
		UIAnim.pop(biomassPill)                         -- pill bumps
		local stop = UIAnim.badge(redDot)               -- bounce and wiggle every 2.2 s; stop() ends it
		UIAnim.shine(bannerFrame)                       -- light sweep every 3 s
		toasts:push(toastFrame)                         -- see newToastStack
		popups:add(function(done) ... end, 1)           -- see newPopupQueue

	Rules
	- Panels, toasts and banners animate best as CanvasGroups (GroupTransparency fades the whole thing). Plain
	  Frames work too; they just skip the fade.
	- Scale tweens use the object's own UIScale (made if missing). Keep the one screen-wide UIScale on the
	  ScreenGui; do not use a second UIScale on an animated object for layout.
	- Objects inside a UIListLayout or UIGridLayout cannot move by Position: pop, badge, wobble and select still
	  work there (they scale and rotate), but dropIn, slideIn and shake need a free-standing object.
	- Every loop returns a stop function and also stops by itself when the object leaves the game.
	- If the player turned on Reduced Motion in Roblox settings, loops, shakes and sweeps are skipped and
	  numbers jump straight to their value. Opening and closing still happen, as quick fades.
]]

local TweenService = game:GetService("TweenService")
local RunService = game:GetService("RunService")
local GuiService = game:GetService("GuiService")

local Back, Quad, Sine, Quint, Linear =
	Enum.EasingStyle.Back, Enum.EasingStyle.Quad, Enum.EasingStyle.Sine, Enum.EasingStyle.Quint, Enum.EasingStyle.Linear
local Out, In, InOut = Enum.EasingDirection.Out, Enum.EasingDirection.In, Enum.EasingDirection.InOut

local UIAnim = {}

-- Section 10 of UI_Redesign.md, one TweenInfo per moment.
UIAnim.Info = {
	PanelOpen = TweenInfo.new(0.26, Back, Out),
	PanelClose = TweenInfo.new(0.12, Quad, In),
	Backdrop = TweenInfo.new(0.2, Quad, Out),
	SmallOpen = TweenInfo.new(0.3, Back, Out),
	Fade = TweenInfo.new(0.15, Quad, Out),
	PressDown = TweenInfo.new(0.08, Quad, Out),
	PressUp = TweenInfo.new(0.15, Back, Out),
	TabSelect = TweenInfo.new(0.12, Quad, Out),
	CardSelect = TweenInfo.new(0.3, Back, Out),
	PopUp = TweenInfo.new(0.1, Quad, Out),
	PopDown = TweenInfo.new(0.25, Back, Out),
	BarFill = TweenInfo.new(0.35, Quad, Out),
	Breathe = TweenInfo.new(0.6, Sine, InOut, -1, true),
	Pulse = TweenInfo.new(0.25, Sine, InOut, -1, true),
	Banner = TweenInfo.new(0.35, Back, Out),
	Shine = TweenInfo.new(0.9, Sine, InOut),
	ToastIn = TweenInfo.new(0.3, Back, Out),
	ToastOut = TweenInfo.new(0.25, Quad, In),
	Shift = TweenInfo.new(0.2, Quad, Out),
	SlideIn = TweenInfo.new(0.35, Back, Out),
	SlideOut = TweenInfo.new(0.3, Quad, In),
	HealthDrop = TweenInfo.new(0.15, Quad, Out),
	HealthLag = TweenInfo.new(0.4, Quad, Out, 0, false, 0.25),
	Letter = TweenInfo.new(0.35, Back, Out),
	Placement = TweenInfo.new(0.8, Sine, InOut, -1, true),
	Turn = TweenInfo.new(0.25, Back, Out),
	Reel = TweenInfo.new(3.5, Quint, Out),
}

UIAnim.CountTime = 0.4 -- seconds for a number to roll to its new value
UIAnim.PopScale = 1.18 -- how far a counter pill bumps
UIAnim.ToastLife = 3 -- seconds a toast stays
UIAnim.ToastMax = 3 -- toasts on screen at once
UIAnim.PopupGap = 0.4 -- seconds between queued pop-ups
UIAnim.BannerDrop = -30 -- pt a banner drops in from
UIAnim.ToastDrop = -20 -- pt a toast drops in from
UIAnim.ToastFloat = 11 -- pt a toast floats up as it leaves

----------------------------------------------------------------------------------------------------------------
-- Helpers

local function reducedMotion(): boolean
	local ok, on = pcall(function()
		return (GuiService :: any).ReducedMotionEnabled
	end)
	return ok and on == true
end
UIAnim.reducedMotion = reducedMotion

local function play(inst: Instance, info: TweenInfo, props: { [string]: any }): Tween
	local tween = TweenService:Create(inst, info, props)
	tween:Play()
	return tween
end
UIAnim.play = play

-- Runs tweens one after another on the same object, without blocking the caller. Returns cancel().
local function sequence(inst: Instance, steps: { { any } }): () -> ()
	local current: Tween? = nil
	local cancelled = false
	task.spawn(function()
		for _, step in ipairs(steps) do
			if cancelled or not inst.Parent then
				return
			end
			local tween = TweenService:Create(inst, step[1], step[2])
			current = tween
			tween:Play()
			tween.Completed:Wait()
		end
		current = nil
	end)
	return function()
		cancelled = true
		if current then
			current:Cancel()
		end
	end
end
UIAnim.sequence = sequence

-- The object's UIScale and its resting scale (kept in the AnimBase attribute).
local function scaleOf(gui: GuiObject): (UIScale, number)
	local s = gui:FindFirstChildOfClass("UIScale")
	if not s then
		s = Instance.new("UIScale")
		s.Name = "AnimScale"
		s.Parent = gui
	end
	local scale = s :: UIScale
	local base = scale:GetAttribute("AnimBase")
	if type(base) ~= "number" then
		base = scale.Scale
		scale:SetAttribute("AnimBase", base)
	end
	return scale, base :: number
end
UIAnim.scaleOf = scaleOf

-- The resting Position, saved the first time an object moves, so repeated animations never drift.
local function homeOf(gui: GuiObject): UDim2
	local home = gui:GetAttribute("AnimHome")
	if typeof(home) ~= "UDim2" then
		home = gui.Position
		gui:SetAttribute("AnimHome", home)
	end
	return home :: UDim2
end
UIAnim.homeOf = homeOf

local function setFade(gui: GuiObject, value: number, info: TweenInfo?)
	if gui:IsA("CanvasGroup") then
		if info then
			play(gui, info, { GroupTransparency = value })
		else
			(gui :: CanvasGroup).GroupTransparency = value
		end
	end
end

-- Repeats step() every `every` seconds until stopped or until gui leaves the game. step() returns the cancel
-- functions of what it started, so stop() can halt a bounce half way before putting the object back.
local function loop(gui: GuiObject, every: number, step: () -> { () -> () }, onStop: (() -> ())?): () -> ()
	local alive = true
	local running: { () -> () } = {}
	task.spawn(function()
		while alive and gui.Parent do
			if not reducedMotion() then
				running = step()
			end
			task.wait(every)
		end
	end)
	return function()
		if alive then
			alive = false
			for _, cancel in ipairs(running) do
				cancel()
			end
			if onStop then
				onStop()
			end
		end
	end
end

-- 1254320 -> "1,254,320"
function UIAnim.commas(n: number): string
	local s = tostring(math.floor(math.abs(n) + 0.5))
	local out = (s:reverse():gsub("(%d%d%d)", "%1,")):reverse()
	if out:sub(1, 1) == "," then
		out = out:sub(2)
	end
	return (n < 0 and "-" or "") .. out
end

----------------------------------------------------------------------------------------------------------------
-- Panels and small windows

export type OpenOptions = {
	backdrop: GuiObject?, -- full-screen ink Frame behind the panel; fades to 55 % ink
	small: boolean?, -- small windows and confirm boxes start smaller (0.8) and settle a bit slower
	onDone: (() -> ())?,
}

function UIAnim.open(panel: GuiObject, opts: OpenOptions?)
	local o: OpenOptions = opts or {}
	local scale, base = scaleOf(panel)
	panel.Visible = true
	if o.backdrop then
		local dim = o.backdrop :: GuiObject
		dim.Visible = true
		dim.BackgroundTransparency = 1
		play(dim, UIAnim.Info.Backdrop, { BackgroundTransparency = 0.45 })
	end
	local tween
	if reducedMotion() then
		scale.Scale = base
		setFade(panel, 1)
		setFade(panel, 0, UIAnim.Info.Fade)
		tween = play(scale, UIAnim.Info.Fade, { Scale = base })
	else
		scale.Scale = base * (o.small and 0.8 or 0.85)
		setFade(panel, 1)
		setFade(panel, 0, UIAnim.Info.Fade)
		tween = play(scale, o.small and UIAnim.Info.SmallOpen or UIAnim.Info.PanelOpen, { Scale = base })
	end
	if o.onDone then
		tween.Completed:Once(o.onDone)
	end
end

function UIAnim.close(panel: GuiObject, opts: OpenOptions?)
	local o: OpenOptions = opts or {}
	local scale, base = scaleOf(panel)
	if o.backdrop then
		local dim = o.backdrop :: GuiObject
		play(dim, UIAnim.Info.PanelClose, { BackgroundTransparency = 1 }).Completed:Once(function()
			dim.Visible = false
		end)
	end
	setFade(panel, 1, UIAnim.Info.PanelClose)
	local target = reducedMotion() and base or base * 0.9
	play(scale, UIAnim.Info.PanelClose, { Scale = target }).Completed:Once(function()
		panel.Visible = false
		scale.Scale = base
		setFade(panel, 0)
		if o.onDone then
			o.onDone()
		end
	end)
end

----------------------------------------------------------------------------------------------------------------
-- Buttons, tabs and cards

-- Press feel: the button shrinks to 0.92 and its face moves down 3 pt onto the lip, then springs back.
-- `face` is the coloured part that sits on the lip (defaults to the button). Returns a disconnect function.
function UIAnim.press(button: GuiButton, face: GuiObject?): () -> ()
	local faceObj: GuiObject = face or button
	local scale, base = scaleOf(button)
	local home = homeOf(faceObj)
	local down = false
	local function setDown(on: boolean)
		if on == down then
			return
		end
		down = on
		if on then
			play(scale, UIAnim.Info.PressDown, { Scale = base * 0.92 })
			play(faceObj, UIAnim.Info.PressDown, { Position = home + UDim2.fromOffset(0, 3) })
		else
			play(scale, UIAnim.Info.PressUp, { Scale = base })
			play(faceObj, UIAnim.Info.PressUp, { Position = home })
		end
	end
	local conns = {
		button.MouseButton1Down:Connect(function()
			setDown(true)
		end),
		button.MouseButton1Up:Connect(function()
			setDown(false)
		end),
		button.MouseLeave:Connect(function()
			setDown(false)
		end),
		button.SelectionLost:Connect(function()
			setDown(false)
		end),
	}
	return function()
		for _, c in ipairs(conns) do
			c:Disconnect()
		end
	end
end

-- Tabs lift 2 pt when chosen.
function UIAnim.tab(tab: GuiObject, chosen: boolean)
	local home = homeOf(tab)
	play(tab, UIAnim.Info.TabSelect, { Position = chosen and home - UDim2.fromOffset(0, 2) or home })
end

-- Cards bump to 1.06 and settle at 1.02 when chosen; back to 1 when not. (Move them up 5 then 3 pt only if
-- they are not in a grid layout.)
function UIAnim.select(card: GuiObject, chosen: boolean)
	local scale, base = scaleOf(card)
	if chosen and not reducedMotion() then
		sequence(scale, {
			{ UIAnim.Info.TabSelect, { Scale = base * 1.06 } },
			{ UIAnim.Info.CardSelect, { Scale = base * 1.02 } },
		})
	else
		play(scale, UIAnim.Info.TabSelect, { Scale = chosen and base * 1.02 or base })
	end
end

-- A quick bump: up to `peak` (default 1.18) and back with a little overshoot.
function UIAnim.pop(gui: GuiObject, peak: number?)
	if reducedMotion() then
		return
	end
	local scale, base = scaleOf(gui)
	sequence(scale, {
		{ UIAnim.Info.PopUp, { Scale = base * (peak or UIAnim.PopScale) } },
		{ UIAnim.Info.PopDown, { Scale = base } },
	})
end

----------------------------------------------------------------------------------------------------------------
-- Numbers and bars

export type CountOptions = {
	from: number?, -- default: the last value countTo showed on this label
	time: number?,
	format: ((number) -> string)?, -- default UIAnim.commas
	prefix: string?,
	suffix: string?,
}

local counting: { [TextLabel]: RBXScriptConnection } = setmetatable({}, { __mode = "k" }) :: any

-- Rolls a TextLabel's number to `to` (Quad Out, 0.4 s). A new call cancels a roll still running.
function UIAnim.countTo(label: TextLabel, to: number, opts: CountOptions?)
	local o: CountOptions = opts or {}
	local last = label:GetAttribute("AnimValue")
	local from: number = o.from or (type(last) == "number" and last or to)
	local time = o.time or UIAnim.CountTime
	local format = o.format or UIAnim.commas
	local prefix, suffix = o.prefix or "", o.suffix or ""
	local running = counting[label]
	if running then
		running:Disconnect()
		counting[label] = nil
	end
	label:SetAttribute("AnimValue", to)
	if from == to or time <= 0 or reducedMotion() then
		label.Text = prefix .. format(to) .. suffix
		return
	end
	local started = os.clock()
	local conn: RBXScriptConnection
	conn = RunService.Heartbeat:Connect(function()
		local a = math.min((os.clock() - started) / time, 1)
		local e = TweenService:GetValue(a, Quad, Out)
		label.Text = prefix .. format(from + (to - from) * e) .. suffix
		if a >= 1 then
			conn:Disconnect()
			counting[label] = nil
		end
	end)
	counting[label] = conn
end

-- Fills a bar: `fill` is the inner Frame, sized by X scale (0..1).
function UIAnim.fill(fill: GuiObject, alpha: number, info: TweenInfo?)
	local a = math.clamp(alpha, 0, 1)
	local size = fill.Size
	play(fill, info or UIAnim.Info.BarFill, { Size = UDim2.new(a, 0, size.Y.Scale, size.Y.Offset) })
end

-- Health bars: the red fill drops at once, the yellow `lag` bar follows 0.25 s later. Healing snaps the lag bar.
function UIAnim.health(fill: GuiObject, lag: GuiObject, alpha: number)
	local a = math.clamp(alpha, 0, 1)
	local lagNow = lag.Size.X.Scale
	UIAnim.fill(fill, a, UIAnim.Info.HealthDrop)
	if a >= lagNow then
		lag.Size = UDim2.new(a, 0, lag.Size.Y.Scale, lag.Size.Y.Offset)
	else
		UIAnim.fill(lag, a, UIAnim.Info.HealthLag)
	end
end

----------------------------------------------------------------------------------------------------------------
-- Loops (each returns stop())

-- Red badges: every 2.2 s scale 1 -> 1.35 -> 1 with a +-12 degree wiggle.
function UIAnim.badge(badge: GuiObject, every: number?): () -> ()
	local scale, base = scaleOf(badge)
	return loop(badge, every or 2.2, function()
		return {
			sequence(scale, {
			{ TweenInfo.new(0.2, Quad, Out), { Scale = base * 1.35 } },
				{ TweenInfo.new(0.3, Back, Out), { Scale = base } },
			}),
			sequence(badge, {
				{ TweenInfo.new(0.08, Sine, Out), { Rotation = 12 } },
				{ TweenInfo.new(0.14, Sine, InOut), { Rotation = -12 } },
				{ TweenInfo.new(0.12, Sine, InOut), { Rotation = 6 } },
				{ TweenInfo.new(0.16, Back, Out), { Rotation = 0 } },
			}),
		}
	end, function()
		scale.Scale = base
		badge.Rotation = 0
	end)
end

-- CLAIM! chips (and "Hatch!"): every 2.4 s a +-5 degree wobble with a 1.06 bump.
function UIAnim.wobble(chip: GuiObject, every: number?): () -> ()
	local scale, base = scaleOf(chip)
	return loop(chip, every or 2.4, function()
		return {
			sequence(scale, {
				{ TweenInfo.new(0.15, Sine, Out), { Scale = base * 1.06 } },
				{ TweenInfo.new(0.45, Sine, InOut), { Scale = base } },
			}),
			sequence(chip, {
				{ TweenInfo.new(0.1, Sine, InOut), { Rotation = 5 } },
				{ TweenInfo.new(0.15, Sine, InOut), { Rotation = -5 } },
				{ TweenInfo.new(0.15, Sine, InOut), { Rotation = 4 } },
				{ TweenInfo.new(0.2, Sine, InOut), { Rotation = 0 } },
			}),
		}
	end, function()
		scale.Scale = base
		chip.Rotation = 0
	end)
end

local function breatheWith(gui: GuiObject, info: TweenInfo, peak: number): () -> ()
	local scale, base = scaleOf(gui)
	if reducedMotion() then
		return function() end
	end
	local tween = play(scale, info, { Scale = base * peak })
	local stopped = false
	local watch: RBXScriptConnection
	local function stop()
		if not stopped then
			stopped = true
			watch:Disconnect()
			tween:Cancel()
			scale.Scale = base
		end
	end
	watch = gui.AncestryChanged:Connect(function()
		if not gui.Parent then
			stop()
		end
	end)
	return stop
end

-- The wrench "+" chip while an upgrade is affordable: breathes 1 <-> 1.12, 0.6 s each way.
function UIAnim.breathe(gui: GuiObject): () -> ()
	return breatheWith(gui, UIAnim.Info.Breathe, 1.12)
end

-- Countdown pills in their last 10 s: a faster pulse (turn the pill red yourself).
function UIAnim.pulse(gui: GuiObject): () -> ()
	return breatheWith(gui, UIAnim.Info.Pulse, 1.1)
end

-- A light sweep across `gui` every `every` seconds (banners, Legendary and Mythic frames, CLAIM!).
-- Adds a white "AnimShine" Frame with a narrow UIGradient band, shaped like gui's UICorner.
function UIAnim.shine(gui: GuiObject, every: number?): () -> ()
	local shine = gui:FindFirstChild("AnimShine") :: Frame?
	if not shine then
		local f = Instance.new("Frame")
		f.Name = "AnimShine"
		f.Size = UDim2.fromScale(1, 1)
		f.BackgroundColor3 = Color3.new(1, 1, 1)
		f.BorderSizePixel = 0
		f.ZIndex = gui.ZIndex + 1
		local corner = gui:FindFirstChildOfClass("UICorner")
		if corner then
			corner:Clone().Parent = f
		end
		local g = Instance.new("UIGradient")
		g.Rotation = 20
		g.Transparency = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 1),
			NumberSequenceKeypoint.new(0.42, 1),
			NumberSequenceKeypoint.new(0.5, 0.45),
			NumberSequenceKeypoint.new(0.58, 1),
			NumberSequenceKeypoint.new(1, 1),
		})
		g.Offset = Vector2.new(-1, 0)
		g.Parent = f
		f.Parent = gui
		shine = f
	end
	local frame = shine :: Frame
	local gradient = frame:FindFirstChildOfClass("UIGradient") :: UIGradient
	return loop(gui, every or 3, function()
		gradient.Offset = Vector2.new(-1, 0)
		local tween = play(gradient, UIAnim.Info.Shine, { Offset = Vector2.new(1, 0) })
		return {
			function()
				tween:Cancel()
			end,
		}
	end, function()
		frame:Destroy()
	end)
end

-- Placement ghost: bobs 3 pt while placing.
function UIAnim.bob(gui: GuiObject): () -> ()
	if reducedMotion() then
		return function() end
	end
	local home = homeOf(gui)
	local tween = play(gui, UIAnim.Info.Placement, { Position = home - UDim2.fromOffset(0, 3) })
	return function()
		tween:Cancel()
		gui.Position = home
	end
end

----------------------------------------------------------------------------------------------------------------
-- Moving in and out

-- Drops in from `dy` pt above its resting place (banners -30, toasts -20) with a bounce.
function UIAnim.dropIn(gui: GuiObject, dy: number?, info: TweenInfo?)
	local home = homeOf(gui)
	gui.Visible = true
	setFade(gui, 1)
	setFade(gui, 0, UIAnim.Info.Fade)
	if reducedMotion() then
		gui.Position = home
		return
	end
	gui.Position = home + UDim2.fromOffset(0, dy or UIAnim.BannerDrop)
	play(gui, info or UIAnim.Info.Banner, { Position = home })
end

-- Floats up `dy` pt (default 11) while fading, then hides (or destroys, if destroy is true).
function UIAnim.floatOut(gui: GuiObject, destroy: boolean?, dy: number?)
	local home = homeOf(gui)
	setFade(gui, 1, UIAnim.Info.ToastOut)
	play(gui, UIAnim.Info.ToastOut, { Position = home - UDim2.fromOffset(0, dy or UIAnim.ToastFloat) }).Completed:Once(function()
		if destroy then
			gui:Destroy()
		else
			gui.Visible = false
			gui.Position = home
			setFade(gui, 0)
		end
	end)
end

-- Thank you card: slides in from the right edge (dx pt past its place), and back out.
function UIAnim.slideIn(gui: GuiObject, dx: number?)
	local home = homeOf(gui)
	gui.Visible = true
	gui.Position = home + UDim2.fromOffset(dx or 420, 0)
	play(gui, UIAnim.Info.SlideIn, { Position = home })
end

function UIAnim.slideOut(gui: GuiObject, dx: number?)
	local home = homeOf(gui)
	play(gui, UIAnim.Info.SlideOut, { Position = home + UDim2.fromOffset(dx or 420, 0) }).Completed:Once(function()
		gui.Visible = false
		gui.Position = home
	end)
end

-- Short shake (combat hit, sky climb timer under 10 s, a crate before it opens).
function UIAnim.shake(gui: GuiObject, strength: number?, time: number?)
	if reducedMotion() then
		return
	end
	local home = homeOf(gui)
	local power = strength or 6
	local length = time or 0.3
	local started = os.clock()
	local conn: RBXScriptConnection
	conn = RunService.Heartbeat:Connect(function()
		local t = os.clock() - started
		if t >= length or not gui.Parent then
			conn:Disconnect()
			gui.Position = home
			return
		end
		local p = power * (1 - t / length)
		gui.Position = home + UDim2.fromOffset(math.random(-100, 100) / 100 * p, math.random(-100, 100) / 100 * p)
	end)
end

-- Hit flash: a full-screen red edge (an ImageLabel with a vignette, or a Frame) 1 -> 0.2 -> 1 over 0.45 s.
function UIAnim.flash(gui: GuiObject, peak: number?)
	local key = gui:IsA("ImageLabel") and "ImageTransparency" or "BackgroundTransparency"
	gui.Visible = true
	sequence(gui, {
		{ TweenInfo.new(0.08, Quad, Out), { [key] = peak or 0.2 } },
		{ TweenInfo.new(0.37, Quad, Out), { [key] = 1 } },
	})
end

----------------------------------------------------------------------------------------------------------------
-- Mutant Wheel, case style: a strip of cards slides past a centre line, slows down and stops on the prize.
--
--   window (Frame, ClipsDescendants = true, offset width)   <- the centre line is drawn on top of it
--     strip (Frame, Position X = 0, cards side by side, `pitch` pt apart, first card's left edge at x = 0)
--       card 1 .. card N (each with a dark "Shade" Frame inside, BackgroundTransparency 1, for the dim)
--
-- 1. Ask the server first; it picks the prize. 2. Build the strip with reelList. 3. reel(). 4. prize().

export type ReelOptions = {
	width: number?, -- card width in pt (default: pitch - 8)
	center: number?, -- x of the centre line in the window, in pt (default: half the window's offset width)
	time: number?, -- seconds (default 3.5)
	jitter: number?, -- 0..1, how far from the card's middle it may stop (default 0.7), so it is not always dead centre
	onTick: ((index: number) -> ())?, -- each time a new card reaches the line: play the tick sound here
}

-- The cards for the strip: `count` cards with the prize at `prizeAt`; every other card comes from roll(i), which
-- must draw by the odds the player is shown. Never put rare cards next to the prize to fake a near miss.
function UIAnim.reelList<T>(count: number, prizeAt: number, prize: T, roll: (index: number) -> T): { T }
	local list = table.create(count)
	for i = 1, count do
		list[i] = if i == prizeAt then prize else roll(i)
	end
	return list
end

-- Slides `strip` so card `index` stops under the centre line, at a random point inside that card (Quint Out).
function UIAnim.reel(strip: GuiObject, index: number, pitch: number, opts: ReelOptions?): Tween
	local o: ReelOptions = opts or {}
	local width = o.width or (pitch - 8)
	local window = strip.Parent :: GuiObject
	local center = o.center or window.Size.X.Offset / 2
	local reach = (if o.jitter == nil then 0.7 else o.jitter :: number) * math.max(width / 2 - 4, 0)
	local landAt = (math.random() * 2 - 1) * reach
	local y = strip.Position.Y
	local startX = strip.Position.X.Offset
	strip.Position = UDim2.new(0, startX, y.Scale, y.Offset)
	local targetX = center - ((index - 1) * pitch + width / 2) - landAt
	local info = if reducedMotion() then TweenInfo.new(0.6, Quad, Out) else TweenInfo.new(o.time or 3.5, Quint, Out)
	local tween = play(strip, info, { Position = UDim2.new(0, targetX, y.Scale, y.Offset) })
	local onTick = o.onTick
	if onTick then
		local function cardAtLine(x: number): number
			return math.floor((center - x) / pitch) + 1
		end
		local last = cardAtLine(startX)
		local conn = RunService.Heartbeat:Connect(function()
			local n = cardAtLine(strip.Position.X.Offset)
			if n ~= last then
				last = n
				onTick(n)
			end
		end)
		tween.Completed:Once(function()
			conn:Disconnect()
			local n = cardAtLine(strip.Position.X.Offset)
			if n ~= last then
				onTick(n)
			end
		end)
	end
	return tween
end

-- After the strip stops: the prize lifts to 1.12 and settles at 1.08; every other card's "Shade" darkens.
function UIAnim.prize(card: GuiObject, cards: { GuiObject }?)
	local scale, base = scaleOf(card)
	sequence(scale, {
		{ TweenInfo.new(0.15, Quad, Out), { Scale = base * 1.12 } },
		{ UIAnim.Info.CardSelect, { Scale = base * 1.08 } },
	})
	for _, other in ipairs(cards or {}) do
		local shade = other ~= card and other:FindFirstChild("Shade")
		if shade and shade:IsA("GuiObject") then
			play(shade, UIAnim.Info.Fade, { BackgroundTransparency = 0.4 })
		end
	end
end

-- Placement: Turn rotates the arrow (or the preview) by 90 degrees.
function UIAnim.turn(gui: GuiObject, degrees: number?)
	play(gui, UIAnim.Info.Turn, { Rotation = gui.Rotation + (degrees or 90) })
end

-- Press-E hold: `fill` is a Frame inside the round key (a CanvasGroup with a full UICorner, so it clips to the
-- circle), anchored at the bottom (AnchorPoint 0, 1; Position 0, 1). It rises over `hold` seconds; hold = 0
-- empties it. Hook to ProximityPrompt.PromptButtonHoldBegan (hold = prompt.HoldDuration) and ...HoldEnded (0).
function UIAnim.holdFill(fill: GuiObject, hold: number)
	fill.Size = UDim2.fromScale(1, 0)
	if hold > 0 then
		play(fill, TweenInfo.new(hold, Linear), { Size = UDim2.fromScale(1, 1) })
	end
end

-- LEVEL N! and QUEST COMPLETE!: one label per letter, popping in 0.06 s apart. `holder` needs a horizontal
-- UIListLayout; `template` is a TextLabel styled like the banner (Titan One, ink UIStroke). Returns the labels.
function UIAnim.letters(holder: GuiObject, template: TextLabel, text: string, gap: number?): { TextLabel }
	local labels = {}
	local i = 0
	for _, code in utf8.codes(text) do
		i += 1
		local ch = utf8.char(code)
		local label = template:Clone()
		label.Text = ch
		label.LayoutOrder = i
		label.Visible = true
		label.Parent = holder
		table.insert(labels, label)
		if ch ~= " " and not reducedMotion() then
			local scale, base = scaleOf(label)
			scale.Scale = 0
			label.Rotation = -15
			task.delay((i - 1) * (gap or 0.06), function()
				play(scale, UIAnim.Info.Letter, { Scale = base })
				play(label, UIAnim.Info.Letter, { Rotation = 0 })
			end)
		end
	end
	return labels
end

----------------------------------------------------------------------------------------------------------------
-- Toast stack: up to 3 under the banners. Each drops in, stays 3 s, then floats up and fades; the rest slide up.

export type ToastStack = {
	holder: GuiObject,
	max: number,
	gap: number,
	live: { GuiObject },
	push: (self: ToastStack, toast: GuiObject, life: number?) -> (),
	remove: (self: ToastStack, toast: GuiObject) -> (),
	layout: (self: ToastStack) -> (),
}

local ToastStackClass = {}
ToastStackClass.__index = ToastStackClass

-- `holder`: a transparent Frame under the banners, with no layout object. Toasts are placed top-down by
-- AnchorPoint (0.5, 0) at the holder's centre. A toast is best a CanvasGroup with a fixed height.
function UIAnim.newToastStack(holder: GuiObject, max: number?, gap: number?): ToastStack
	local self = setmetatable({ holder = holder, max = max or UIAnim.ToastMax, gap = gap or 8, live = {} }, ToastStackClass)
	return (self :: any) :: ToastStack
end

function ToastStackClass.slot(self: ToastStack, index: number): UDim2
	local y = 0
	for i = 1, index - 1 do
		y += self.live[i].AbsoluteSize.Y + self.gap
	end
	return UDim2.new(0.5, 0, 0, y)
end

function ToastStackClass.layout(self: ToastStack)
	for i, toast in ipairs(self.live) do
		local slot = ToastStackClass.slot(self, i)
		toast:SetAttribute("AnimHome", slot)
		play(toast, UIAnim.Info.Shift, { Position = slot })
	end
end

function ToastStackClass.remove(self: ToastStack, toast: GuiObject)
	local index = table.find(self.live, toast)
	if not index then
		return
	end
	table.remove(self.live, index)
	UIAnim.floatOut(toast, true)
	ToastStackClass.layout(self)
end

function ToastStackClass.push(self: ToastStack, toast: GuiObject, life: number?)
	while #self.live >= self.max do
		ToastStackClass.remove(self, self.live[1])
	end
	toast.AnchorPoint = Vector2.new(0.5, 0)
	toast.Parent = self.holder
	table.insert(self.live, toast)
	toast:SetAttribute("AnimHome", ToastStackClass.slot(self, #self.live))
	UIAnim.dropIn(toast, UIAnim.ToastDrop, UIAnim.Info.ToastIn)
	task.delay(life or UIAnim.ToastLife, function()
		ToastStackClass.remove(self, toast)
	end)
end

----------------------------------------------------------------------------------------------------------------
-- Pop-up line: Daily Reward, Welcome back and gifts wait their turn, one at a time.
--   1. Only one shows at a time; the next waits until this one is closed.
--   2. The line pauses while a panel, a reward screen or the tutorial is open (setPaused).
--   3. Order: lower priority number first (Daily Reward 1, Welcome back 2, gifts 3); equal numbers keep arrival order.
--   4. 0.4 s gap between pop-ups.

export type PopupQueue = {
	items: { { show: (done: () -> ()) -> (), priority: number, key: string?, n: number } },
	busy: boolean,
	paused: boolean,
	gap: number,
	added: number,
	add: (self: PopupQueue, show: (done: () -> ()) -> (), priority: number?, key: string?) -> boolean,
	setPaused: (self: PopupQueue, paused: boolean) -> (),
	waiting: (self: PopupQueue) -> number,
}

local PopupQueueClass = {}
PopupQueueClass.__index = PopupQueueClass

function UIAnim.newPopupQueue(gap: number?): PopupQueue
	local self = setmetatable({ items = {}, busy = false, paused = false, gap = gap or UIAnim.PopupGap, added = 0 }, PopupQueueClass)
	return (self :: any) :: PopupQueue
end

function PopupQueueClass.nextUp(self: PopupQueue)
	if self.busy or self.paused or #self.items == 0 then
		return
	end
	local item = table.remove(self.items, 1)
	self.busy = true
	local finished = false
	item.show(function()
		if finished then
			return
		end
		finished = true
		task.delay(self.gap, function()
			self.busy = false
			PopupQueueClass.nextUp(self)
		end)
	end)
end

-- show(done) opens the pop-up (use UIAnim.open with small = true) and must call done() once it has closed.
-- A key stops the same pop-up from being queued twice. Returns false if that key is already waiting.
function PopupQueueClass.add(self: PopupQueue, show: (done: () -> ()) -> (), priority: number?, key: string?): boolean
	if key then
		for _, item in ipairs(self.items) do
			if item.key == key then
				return false
			end
		end
	end
	self.added += 1
	table.insert(self.items, { show = show, priority = priority or 3, key = key, n = self.added })
	table.sort(self.items, function(a, b)
		if a.priority ~= b.priority then
			return a.priority < b.priority
		end
		return a.n < b.n
	end)
	PopupQueueClass.nextUp(self)
	return true
end

function PopupQueueClass.setPaused(self: PopupQueue, paused: boolean)
	self.paused = paused
	if not paused then
		PopupQueueClass.nextUp(self)
	end
end

-- How many pop-ups are showing or waiting (for the "2 of 3 in line" text).
function PopupQueueClass.waiting(self: PopupQueue): number
	return #self.items + (self.busy and 1 or 0)
end

return UIAnim
