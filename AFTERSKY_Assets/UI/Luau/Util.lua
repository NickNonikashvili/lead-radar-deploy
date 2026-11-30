--[[
	AFTERSKY UI · Util
	Native UI building blocks: every helper works with no uploaded images. When Theme.UseImages is on and an
	id is filled in Theme.Images, the matching kit image is used instead (with its SliceCenter from KitMap).
]]

local TweenService = game:GetService("TweenService")

local Theme = require(script.Parent.Theme)
local KitMap = require(script.Parent.KitMap)

local C = Theme.Colors
local Util = {}

-- ------------------------------------------------------------------ instances
function Util.new(className, props, children)
	local inst = Instance.new(className)
	local parent = nil
	if props then
		for k, v in pairs(props) do
			if k == "Parent" then
				parent = v
			else
				inst[k] = v
			end
		end
	end
	if children then
		for _, child in ipairs(children) do
			child.Parent = inst
		end
	end
	if parent then
		inst.Parent = parent
	end
	return inst
end
local new = Util.new

function Util.corner(r, parent)
	return new("UICorner", { CornerRadius = (typeof(r) == "UDim") and r or UDim.new(0, r or Theme.Radius.M), Parent = parent })
end

function Util.stroke(color, thickness, transparency, parent)
	return new("UIStroke", {
		Color = color or C.Line,
		Thickness = thickness or 1,
		Transparency = transparency or Theme.Line.Normal,
		ApplyStrokeMode = Enum.ApplyStrokeMode.Border,
		Parent = parent,
	})
end

function Util.padding(l, t, r, b, parent)
	return new("UIPadding", {
		PaddingLeft = UDim.new(0, l or 0), PaddingTop = UDim.new(0, t or l or 0),
		PaddingRight = UDim.new(0, r or l or 0), PaddingBottom = UDim.new(0, b or t or l or 0),
		Parent = parent,
	})
end

function Util.list(direction, gap, hAlign, vAlign, parent)
	return new("UIListLayout", {
		FillDirection = direction or Enum.FillDirection.Vertical,
		Padding = UDim.new(0, gap or 0),
		HorizontalAlignment = hAlign or Enum.HorizontalAlignment.Left,
		VerticalAlignment = vAlign or Enum.VerticalAlignment.Top,
		SortOrder = Enum.SortOrder.LayoutOrder,
		Parent = parent,
	})
end

function Util.gradient(c0, c1, rotation, parent)
	return new("UIGradient", { Color = ColorSequence.new(c0, c1 or c0), Rotation = rotation or 90, Parent = parent })
end

function Util.tween(inst, info, props)
	local t = TweenService:Create(inst, info or Theme.Motion.Normal, props)
	t:Play()
	return t
end

-- thin-space tracking for display caps (TextLabel has no letter-spacing)
local THIN = "\226\128\137"
function Util.track(text, wide)
	text = string.upper(tostring(text or ""))
	if not Theme.Tracking then
		return text
	end
	local out = {}
	for _, code in utf8.codes(text) do
		local ch = utf8.char(code)
		table.insert(out, ch)
	end
	local sep = wide and (THIN .. THIN) or THIN
	return table.concat(out, sep)
end

-- ------------------------------------------------------------------ text
function Util.text(props)
	local p = {
		BackgroundTransparency = 1,
		FontFace = Theme.Fonts.UI,
		TextColor3 = C.Bone100,
		TextSize = Theme.TextSize.Body,
		TextXAlignment = Enum.TextXAlignment.Left,
		TextYAlignment = Enum.TextYAlignment.Center,
		Size = UDim2.new(0, 0, 0, 0),
		AutomaticSize = Enum.AutomaticSize.XY,
		RichText = false,
	}
	for k, v in pairs(props or {}) do
		p[k] = v
	end
	return new("TextLabel", p)
end

-- uppercase Oswald headline
function Util.display(text, size, color, props)
	local p = props or {}
	p.Text = Util.track(text, p.Wide)
	p.Wide = nil
	p.FontFace = p.FontFace or Theme.Fonts.Display
	p.TextSize = size or Theme.TextSize.H3
	p.TextColor3 = color or C.Bone100
	return Util.text(p)
end

-- small uppercase label
function Util.caption(text, color, props)
	local p = props or {}
	p.Text = Util.track(text)
	p.FontFace = p.FontFace or Theme.Fonts.UISemi
	p.TextSize = p.TextSize or Theme.TextSize.Caption
	p.TextColor3 = color or C.Ash400
	return Util.text(p)
end

function Util.number(text, size, color, props)
	local p = props or {}
	p.Text = tostring(text)
	p.FontFace = Theme.Fonts.Display
	p.TextSize = size or Theme.TextSize.Number
	p.TextColor3 = color or C.Bone50
	return Util.text(p)
end

-- ------------------------------------------------------------------ images (optional kit)
function Util.kitImage(path, props)
	local id = Theme.image(path)
	if not id then
		return nil
	end
	local meta = KitMap[path]
	local p = { BackgroundTransparency = 1, Image = id, Size = UDim2.fromScale(1, 1) }
	if meta then
		p.ScaleType = meta.ScaleType
		if meta.SliceCenter then
			p.SliceCenter = meta.SliceCenter
		end
	end
	for k, v in pairs(props or {}) do
		p[k] = v
	end
	return new("ImageLabel", p)
end

-- icon: kit PNG if uploaded, otherwise a native glyph
function Util.icon(name, size, color, props)
	size = size or 24
	local id = Theme.image(Theme.iconPath(name))
	local p = props or {}
	if id then
		p.BackgroundTransparency = 1
		p.Image = id
		p.ImageColor3 = color or C.Bone100
		p.Size = p.Size or UDim2.fromOffset(size, size)
		p.ScaleType = Enum.ScaleType.Fit
		p.Name = p.Name or ("Icon_" .. name)
		return new("ImageLabel", p)
	end
	local glyph = Theme.Glyphs[name]
	local text = glyph or string.upper(string.sub(string.gsub(name, "^%a+_", ""), 1, 2))
	p.Name = p.Name or ("Icon_" .. name)
	p.Text = text
	p.TextColor3 = color or C.Bone100
	p.TextSize = math.floor(size * (glyph and 0.9 or 0.55))
	p.FontFace = glyph and Theme.Fonts.Fallback or Theme.Fonts.DisplayBold
	p.TextXAlignment = Enum.TextXAlignment.Center
	p.Size = p.Size or UDim2.fromOffset(size, size)
	p.AutomaticSize = Enum.AutomaticSize.None
	return Util.text(p)
end

-- ------------------------------------------------------------------ panels
-- Crafted ash panel: gradient fill, faint bone border, corner ticks top-left and bottom-right.
function Util.panel(props)
	local p = props or {}
	local ticks = p.Ticks ~= false
	p.Ticks = nil
	local img = Util.kitImage("Frames/panel.png")
	local frame = new("Frame", {
		Name = p.Name or "Panel",
		BackgroundColor3 = C.Ash850,
		BackgroundTransparency = img and 1 or Theme.PanelTransparency,
		BorderSizePixel = 0,
	})
	for k, v in pairs(p) do
		if k ~= "Name" then
			frame[k] = v
		end
	end
	if img then
		img.ZIndex = frame.ZIndex
		img.Parent = frame
		return frame
	end
	Util.corner(Theme.Radius.M, frame)
	Util.stroke(C.Line, 1, Theme.Line.Faint, frame)
	new("UIGradient", {
		Color = ColorSequence.new(Color3.fromRGB(26, 28, 31), Color3.fromRGB(12, 13, 15)),
		Rotation = 90,
		Parent = frame,
	})
	if ticks then
		local tc = C.Bone100
		local function tick(anchor, pos, w, h)
			new("Frame", { Name = "Tick", AnchorPoint = anchor, Position = pos, Size = UDim2.fromOffset(w, h), BackgroundColor3 = tc, BackgroundTransparency = 0.55, BorderSizePixel = 0, ZIndex = frame.ZIndex + 1, Parent = frame })
		end
		tick(Vector2.new(0, 0), UDim2.fromOffset(0, 0), 12, 1)
		tick(Vector2.new(0, 0), UDim2.fromOffset(0, 0), 1, 12)
		tick(Vector2.new(1, 1), UDim2.fromScale(1, 1), 12, 1)
		tick(Vector2.new(1, 1), UDim2.fromScale(1, 1), 1, 12)
	end
	return frame
end

function Util.glass(props)
	local p = props or {}
	local frame = new("Frame", { Name = p.Name or "Glass", BackgroundColor3 = C.Ash950, BackgroundTransparency = 0.38, BorderSizePixel = 0 })
	for k, v in pairs(p) do
		if k ~= "Name" then
			frame[k] = v
		end
	end
	Util.corner(Theme.Radius.M, frame)
	Util.stroke(C.Line, 1, Theme.Line.Faint, frame)
	return frame
end

function Util.rule(props)
	local p = props or {}
	local f = new("Frame", { Name = "Rule", BackgroundColor3 = C.Line, BackgroundTransparency = 0, BorderSizePixel = 0, Size = UDim2.new(1, 0, 0, 1) })
	for k, v in pairs(p) do
		f[k] = v
	end
	new("UIGradient", {
		Transparency = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.12, 0.78),
			NumberSequenceKeypoint.new(0.88, 0.78), NumberSequenceKeypoint.new(1, 1),
		}),
		Parent = f,
	})
	return f
end

-- ------------------------------------------------------------------ gamepad focus
local focusTemplate = nil
function Util.focusRing()
	if focusTemplate then
		return focusTemplate
	end
	local img = Util.kitImage("Frames/focus_ring.png", { Size = UDim2.new(1, 12, 1, 12), Position = UDim2.fromOffset(-6, -6) })
	if img then
		focusTemplate = img
		return img
	end
	local f = new("Frame", { Name = "FocusRing", BackgroundTransparency = 1, Size = UDim2.new(1, 8, 1, 8), Position = UDim2.fromOffset(-4, -4) })
	Util.corner(Theme.Radius.M + 2, f)
	new("UIStroke", { Color = C.Lantern, Thickness = 2, Transparency = 0, ApplyStrokeMode = Enum.ApplyStrokeMode.Border, Parent = f })
	focusTemplate = f
	return f
end

-- make a GuiButton gamepad friendly and give it hover/focus feedback
function Util.selectable(button, onFocus)
	button.Selectable = true
	button.SelectionImageObject = Util.focusRing()
	if onFocus then
		button.SelectionGained:Connect(function()
			onFocus(true)
		end)
		button.SelectionLost:Connect(function()
			onFocus(false)
		end)
		button.MouseEnter:Connect(function()
			onFocus(true)
		end)
		button.MouseLeave:Connect(function()
			onFocus(false)
		end)
	end
	return button
end

-- ------------------------------------------------------------------ buttons
-- style: "primary" (lantern fill), "secondary" (bone outline), "ghost" (text only)
function Util.button(text, style, props, onClick)
	style = style or "secondary"
	local p = props or {}
	local b = new("TextButton", {
		Name = p.Name or ("Button_" .. tostring(text)),
		AutoButtonColor = false,
		BackgroundColor3 = style == "primary" and C.Lantern or C.White,
		BackgroundTransparency = style == "primary" and 0 or (style == "ghost" and 1 or 0.95),
		BorderSizePixel = 0,
		Text = Util.track(text),
		FontFace = Theme.Fonts.Display,
		TextSize = p.TextSize or 15,
		TextColor3 = style == "primary" and Color3.fromRGB(29, 20, 7) or C.Bone100,
		Size = p.Size or UDim2.fromOffset(180, 42),
	})
	for k, v in pairs(p) do
		if k ~= "Name" and k ~= "TextSize" and k ~= "Size" then
			b[k] = v
		end
	end
	Util.corner(Theme.Radius.S + 1, b)
	local stroke = Util.stroke(style == "primary" and C.WhiteGold or C.Line, 1, style == "primary" and 0.2 or Theme.Line.Normal, b)
	if style == "primary" then
		Util.gradient(Color3.fromRGB(255, 227, 166), Color3.fromRGB(240, 184, 92), 90, b)
	end
	local enabled = true
	local function focus(on)
		if not enabled then
			return
		end
		if style == "primary" then
			stroke.Transparency = on and 0 or 0.2
		else
			stroke.Color = on and C.Lantern or C.Line
			stroke.Transparency = on and 0.2 or Theme.Line.Normal
			b.TextColor3 = on and C.Lantern or C.Bone100
		end
	end
	Util.selectable(b, focus)
	if onClick then
		b.Activated:Connect(function()
			if enabled then
				onClick()
			end
		end)
	end
	local api = { Instance = b }
	function api.SetEnabled(on)
		enabled = on
		b.Active = on
		b.TextTransparency = on and 0 or 0.55
		b.BackgroundTransparency = on and (style == "primary" and 0 or (style == "ghost" and 1 or 0.95)) or 0.92
	end
	function api.SetText(t)
		b.Text = Util.track(t)
	end
	return b, api
end

-- square icon button used for +/- and toolbar actions
function Util.iconButton(iconName, size, props, onClick)
	local p = props or {}
	local b = new("TextButton", {
		Name = p.Name or ("IconButton_" .. iconName),
		AutoButtonColor = false, Text = "", BackgroundColor3 = C.White, BackgroundTransparency = 0.97, BorderSizePixel = 0,
		Size = UDim2.fromOffset(size or 30, size or 30),
	})
	for k, v in pairs(p) do
		if k ~= "Name" then
			b[k] = v
		end
	end
	Util.corner(Theme.Radius.S + 1, b)
	local stroke = Util.stroke(C.Line, 1, Theme.Line.Normal, b)
	local icon = Util.icon(iconName, math.floor((size or 30) * 0.55), C.Bone100, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Parent = b })
	Util.selectable(b, function(on)
		stroke.Color = on and C.Lantern or C.Line
		stroke.Transparency = on and 0.1 or Theme.Line.Normal
		if icon:IsA("ImageLabel") then
			icon.ImageColor3 = on and C.Lantern or C.Bone100
		else
			icon.TextColor3 = on and C.Lantern or C.Bone100
		end
	end)
	if onClick then
		b.Activated:Connect(onClick)
	end
	return b
end

-- ------------------------------------------------------------------ keycap (keyboard glyph)
function Util.keycap(label, size, props)
	size = size or 24
	local p = props or {}
	local img = Util.kitImage("Frames/keycap.png")
	local f = new("Frame", {
		Name = p.Name or "Keycap",
		BackgroundColor3 = Color3.fromRGB(46, 49, 54),
		BackgroundTransparency = img and 1 or 0,
		BorderSizePixel = 0,
		Size = UDim2.fromOffset(size, size),
		AutomaticSize = Enum.AutomaticSize.X,
	})
	for k, v in pairs(p) do
		if k ~= "Name" then
			f[k] = v
		end
	end
	if img then
		img.Parent = f
	else
		Util.corner(4, f)
		Util.stroke(Color3.new(1, 1, 1), 1, 0.84, f)
		Util.gradient(Color3.fromRGB(58, 61, 67), Color3.fromRGB(38, 40, 45), 90, f)
		new("Frame", { Name = "Lip", AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, math.max(2, math.floor(size / 9))), BackgroundColor3 = Color3.fromRGB(20, 21, 24), BorderSizePixel = 0, ZIndex = f.ZIndex, Parent = f })
	end
	Util.padding(math.floor(size / 4), 0, math.floor(size / 4), 0, f)
	Util.text({
		Name = "Label",
		Text = string.upper(label),
		FontFace = Theme.Fonts.Display,
		TextSize = math.floor(size * (string.len(label) > 2 and 0.46 or 0.56)),
		TextColor3 = C.Bone50,
		TextXAlignment = Enum.TextXAlignment.Center,
		AutomaticSize = Enum.AutomaticSize.X,
		Size = UDim2.new(0, 0, 1, -2),
		ZIndex = f.ZIndex + 1,
		Parent = f,
	})
	new("UISizeConstraint", { MinSize = Vector2.new(size, size), Parent = f })
	return f
end

-- ------------------------------------------------------------------ bars
-- Bar with fill gradient, optional damage "chip" and quarter ticks. Returns frame, api{Set(pct, chipPct)}
function Util.bar(c0, c1, width, height, props)
	local p = props or {}
	local track = new("Frame", {
		Name = p.Name or "Bar",
		BackgroundColor3 = C.Black,
		BackgroundTransparency = 0.45,
		BorderSizePixel = 0,
		ClipsDescendants = true,
		Size = UDim2.fromOffset(width, height),
	})
	for k, v in pairs(p) do
		if k ~= "Name" and k ~= "Ticks" and k ~= "Chip" and k ~= "CenterOut" then
			track[k] = v
		end
	end
	Util.corner(2, track)
	Util.stroke(C.White, 1, 0.92, track)
	local chip = new("Frame", { Name = "Chip", BackgroundColor3 = C.HealthChip, BackgroundTransparency = 0.25, BorderSizePixel = 0, Size = UDim2.fromScale(0, 1), Visible = p.Chip == true, ZIndex = track.ZIndex + 1, Parent = track })
	local fill = new("Frame", { Name = "Fill", BackgroundColor3 = C.White, BorderSizePixel = 0, Size = UDim2.fromScale(1, 1), ZIndex = track.ZIndex + 2, Parent = track })
	if p.CenterOut then
		fill.AnchorPoint = Vector2.new(0.5, 0)
		fill.Position = UDim2.fromScale(0.5, 0)
		new("UIGradient", { Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, c1), ColorSequenceKeypoint.new(0.5, c0), ColorSequenceKeypoint.new(1, c1) }), Parent = fill })
	else
		new("UIGradient", { Color = ColorSequence.new(c0, c1), Parent = fill })
	end
	new("Frame", { Name = "Highlight", BackgroundColor3 = C.White, BackgroundTransparency = 0.78, BorderSizePixel = 0, Size = UDim2.new(1, 0, 0.35, 0), ZIndex = track.ZIndex + 3, Parent = track })
	if p.Ticks then
		for _, t in ipairs({ 0.25, 0.5, 0.75 }) do
			new("Frame", { Name = "Tick", BackgroundColor3 = C.Black, BackgroundTransparency = 0.5, BorderSizePixel = 0, Position = UDim2.fromScale(t, 0), Size = UDim2.new(0, 1, 1, 0), ZIndex = track.ZIndex + 4, Parent = track })
		end
	end
	local api = { Instance = track, Fill = fill }
	local last = 1
	function api.Set(pct, animate)
		pct = math.clamp(pct or 0, 0, 1)
		local size = UDim2.fromScale(pct, 1)
		if p.Chip and pct < last then
			chip.Position = UDim2.fromScale(pct, 0)
			chip.Size = UDim2.fromScale(last - pct, 1)
			chip.BackgroundTransparency = 0.25
			Util.tween(chip, TweenInfo.new(0.6, Enum.EasingStyle.Quad, Enum.EasingDirection.In, 0, false, 0.35), { Size = UDim2.fromScale(0, 1), BackgroundTransparency = 1 })
		end
		last = pct
		if animate then
			Util.tween(fill, Theme.Motion.Fast, { Size = size })
		else
			fill.Size = size
		end
	end
	function api.SetColors(a, b)
		local g = fill:FindFirstChildOfClass("UIGradient")
		if g then
			if p.CenterOut then
				g.Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, b), ColorSequenceKeypoint.new(0.5, a), ColorSequenceKeypoint.new(1, b) })
			else
				g.Color = ColorSequence.new(a, b)
			end
		end
	end
	return track, api
end

-- ------------------------------------------------------------------ radial sweep (cooldowns, charge rings)
--[[
	Two-halves technique with UIGradient: each half of the square is clipped; inside it a full-size frame
	carries a hard-edged gradient whose Rotation picks which half-plane shows. No images needed.
	mode "remaining": dark wedge covers what is left of a cooldown (shrinks clockwise from 12 o'clock).
	mode "progress": wedge grows clockwise from 12 o'clock (charge rings).
]]
function Util.sweep(parent, color, transparency, mode, round, zindex)
	mode = mode or "remaining"
	local holder = new("Frame", { Name = "Sweep", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), ZIndex = zindex or 5, Parent = parent })
	local halves = {}
	local visibleAtEnd = (mode == "remaining")
	local seq
	if visibleAtEnd then
		seq = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.5, 1), NumberSequenceKeypoint.new(0.501, 0), NumberSequenceKeypoint.new(1, 0) })
	else
		seq = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.499, 0), NumberSequenceKeypoint.new(0.5, 1), NumberSequenceKeypoint.new(1, 1) })
	end
	for _, side in ipairs({ "Right", "Left" }) do
		local clip = new("Frame", {
			Name = side, BackgroundTransparency = 1, ClipsDescendants = true,
			Size = UDim2.fromScale(0.5, 1), Position = (side == "Right") and UDim2.fromScale(0.5, 0) or UDim2.fromScale(0, 0),
			ZIndex = holder.ZIndex, Parent = holder,
		})
		local fill = new("Frame", {
			Name = "Fill", BorderSizePixel = 0, BackgroundColor3 = color or C.Black, BackgroundTransparency = transparency or 0.25,
			Size = UDim2.fromScale(2, 1), Position = (side == "Right") and UDim2.fromScale(-1, 0) or UDim2.fromScale(0, 0),
			ZIndex = holder.ZIndex, Parent = clip,
		})
		if round then
			Util.corner(UDim.new(0.5, 0), fill)
		else
			Util.corner(Theme.Radius.M, fill)
		end
		local g = new("UIGradient", { Transparency = seq, Rotation = 0, Parent = fill })
		halves[side] = { clip = clip, grad = g, fill = fill }
	end
	local api = { Instance = holder }
	-- fraction: remaining cooldown (mode remaining) or charge (mode progress), 0..1
	function api.Set(fraction)
		fraction = math.clamp(fraction or 0, 0, 1)
		local R, L = halves.Right, halves.Left
		if mode == "remaining" then
			if fraction <= 0 then
				holder.Visible = false
				return
			end
			holder.Visible = true
			local a = (1 - fraction) * 360
			if a >= 180 then
				R.clip.Visible = false
			else
				R.clip.Visible = true
				R.grad.Rotation = a
			end
			L.clip.Visible = true
			L.grad.Rotation = math.max(a, 180)
		else
			if fraction <= 0 then
				holder.Visible = false
				return
			end
			holder.Visible = true
			local a = fraction * 360
			R.clip.Visible = true
			R.grad.Rotation = math.min(a, 180)
			if a <= 180 then
				L.clip.Visible = false
			else
				L.clip.Visible = true
				L.grad.Rotation = a
			end
		end
	end
	function api.SetColor(c)
		halves.Right.fill.BackgroundColor3 = c
		halves.Left.fill.BackgroundColor3 = c
	end
	api.Set(0)
	return holder, api
end

-- ------------------------------------------------------------------ misc
function Util.clear(container, keepLayouts)
	for _, ch in ipairs(container:GetChildren()) do
		if not (keepLayouts and (ch:IsA("UIGridStyleLayout") or ch:IsA("UIPadding") or ch:IsA("UICorner") or ch:IsA("UIStroke") or ch:IsA("UIGradient"))) then
			ch:Destroy()
		end
	end
end

function Util.signal()
	local event = Instance.new("BindableEvent")
	local s = {}
	function s:Connect(fn)
		return event.Event:Connect(fn)
	end
	function s:Fire(...)
		event:Fire(...)
	end
	function s:Destroy()
		event:Destroy()
	end
	return s
end

function Util.pill(text, color, iconName, props)
	local p = props or {}
	local f = new("Frame", { Name = p.Name or "Pill", BackgroundColor3 = C.Black, BackgroundTransparency = 0.65, BorderSizePixel = 0, Size = UDim2.fromOffset(0, 20), AutomaticSize = Enum.AutomaticSize.X })
	for k, v in pairs(p) do
		if k ~= "Name" then
			f[k] = v
		end
	end
	Util.corner(UDim.new(0.5, 0), f)
	Util.stroke(color or C.Line, 1, 0.45, f)
	Util.padding(8, 0, 9, 0, f)
	Util.list(Enum.FillDirection.Horizontal, 5, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, f)
	if iconName then
		Util.icon(iconName, 12, color, { LayoutOrder = 1, Parent = f })
	end
	Util.caption(text, color or C.Bone100, { TextSize = 10, LayoutOrder = 2, Size = UDim2.new(0, 0, 1, 0), AutomaticSize = Enum.AutomaticSize.X, Parent = f })
	return f
end

-- level badge: circle with XP progress ring (native sweep)
function Util.levelBadge(size, props)
	local p = props or {}
	local f = new("Frame", { Name = p.Name or "LevelBadge", BackgroundTransparency = 1, Size = UDim2.fromOffset(size, size) })
	for k, v in pairs(p) do
		if k ~= "Name" then
			f[k] = v
		end
	end
	local ringBack = new("Frame", { Name = "RingBack", BackgroundColor3 = C.White, BackgroundTransparency = 0.9, Size = UDim2.fromScale(1, 1), ZIndex = 1, Parent = f })
	Util.corner(UDim.new(0.5, 0), ringBack)
	local _, ring = Util.sweep(f, C.Lantern, 0, "progress", true, 2)
	local inner = new("Frame", { Name = "Inner", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.new(1, -8, 1, -8), BackgroundColor3 = C.Ash900, BorderSizePixel = 0, ZIndex = 3, Parent = f })
	Util.corner(UDim.new(0.5, 0), inner)
	Util.stroke(C.White, 1, 0.88, inner)
	Util.gradient(Color3.fromRGB(42, 44, 49), Color3.fromRGB(13, 14, 16), 90, inner)
	Util.caption("LV", C.Ash300, { Name = "LV", AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0.18, 0), TextSize = math.max(8, math.floor(size * 0.13)), TextXAlignment = Enum.TextXAlignment.Center, ZIndex = 4, Parent = inner })
	local num = Util.number("1", math.floor(size * 0.28), C.Bone50, { Name = "Level", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.6), TextXAlignment = Enum.TextXAlignment.Center, ZIndex = 4, Parent = inner })
	local api = { Instance = f }
	function api.Set(levelText, xpFraction)
		num.Text = levelText
		ring.Set(math.max(0.001, xpFraction or 0))
	end
	return f, api
end

return Util
