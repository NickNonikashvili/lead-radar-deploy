--[[
	AFTERSKY UI · ControlHints
	Context-sensitive, platform-aware button hints.

	Any client code can push or pull a context:

		ControlHints:Set("Combat", {
			{ id = "LightAttack" },                                   -- pulls label + bindings from Input.Actions
			{ id = "Block" },
			{ action = "Exposed: next hit is critical", id = "Heavy", highlight = true },
		}, { title = "Combat", priority = 50 })

		ControlHints:Set("Nearby", { action = "Talk to the Collector", keycode = Enum.KeyCode.E,
			gamepad = Enum.KeyCode.ButtonX, touch = "t_interact" }, { title = "Nearby", priority = 100, essential = true })

		ControlHints:Clear("Nearby")

	Entry fields: action (label), id (Input.Actions key), keycode (Enum.KeyCode / Enum.UserInputType for keyboard and mouse),
	gamepad (Enum.KeyCode or a list pressed together), touch (icon name), sub (small grey note), highlight (lantern colour).
	Options: title, priority (higher shows first), essential (still shown with Settings > Hint detail = Minimal).

	Glyphs follow Input.Mode (keyboard caps, Roblox gamepad images, touch icons) and redraw when the device changes.
	Settings > Control hints (default ON) hides everything; world prompts then keep only their verb.

	DESIGN NOTE: the GDD pillar "nothing is marked" still holds. Never call ControlHints for secret triggers: the
	server never sends secret interactables to the client, and secret interactions use the generic interact key
	with no prompt (GDD section 19). Hints describe controls, never where to go.
]]

local Players = game:GetService("Players")

local Theme = require(script.Parent.Theme)
local Util = require(script.Parent.Util)
local Input = require(script.Parent.Input)

local C = Theme.Colors
local ControlHints = {}
ControlHints.Enabled = true
ControlHints.Detail = "Full" -- "Full" | "Minimal"
ControlHints.Side = "Right"

local contexts = {} -- name -> { hints, title, priority, essential, order }
local orderCounter = 0
local container = nil
local promptGui = nil
local promptInfo = nil

local function normalize(entry)
	local e = {}
	for k, v in pairs(entry) do
		e[k] = v
	end
	local id = e.id
	if not id and e.action and Input.Actions[e.action] and not e.keycode then
		id = e.action
	end
	local def = id and Input.Actions[id] or {}
	e.label = e.action or def.label or "?"
	if e.action and Input.Actions[e.action] and not e.id then
		e.label = def.label
	end
	e.sub = e.sub or def.sub
	local kbm = e.keycode or def.kbm
	local pad = e.gamepad or def.pad
	if pad and typeof(pad) ~= "table" then
		pad = { pad }
	end
	local touch = e.touch or def.touch
	e.spec = { kbm = kbm, pad = pad, touch = touch }
	if Input.Mode == "Touch" and def.touchSub then
		e.sub = def.touchSub
	end
	return e
end

-- ------------------------------------------------------------------ public API
function ControlHints:Set(contextName, hints, opts)
	if hints == nil then
		self:Clear(contextName)
		return
	end
	if hints.action or hints.id or hints.keycode then
		hints = { hints }
	end
	opts = opts or {}
	local existing = contexts[contextName]
	if not existing then
		orderCounter = orderCounter + 1
	end
	contexts[contextName] = {
		hints = hints,
		title = opts.title or contextName,
		priority = opts.priority or 0,
		essential = opts.essential == true,
		order = existing and existing.order or orderCounter,
	}
	self:Refresh()
end

function ControlHints:Clear(contextName)
	if contexts[contextName] then
		contexts[contextName] = nil
		self:Refresh()
	end
end

function ControlHints:ClearAll()
	contexts = {}
	self:Refresh()
end

function ControlHints:Has(contextName)
	return contexts[contextName] ~= nil
end

function ControlHints:SetEnabled(on)
	self.Enabled = on and true or false
	self:Refresh()
	self:_renderPrompt()
end

function ControlHints:SetDetail(detail)
	self.Detail = detail
	self:Refresh()
end

-- ------------------------------------------------------------------ list rendering
function ControlHints:Mount(parent)
	container = Util.new("Frame", {
		Name = "ControlHints",
		BackgroundTransparency = 1,
		AnchorPoint = Vector2.new(1, 1),
		Position = UDim2.new(1, 0, 1, 0),
		Size = UDim2.fromOffset(460, 0),
		AutomaticSize = Enum.AutomaticSize.Y,
		Parent = parent,
	})
	Util.list(Enum.FillDirection.Vertical, 14, Enum.HorizontalAlignment.Right, Enum.VerticalAlignment.Bottom, container)
	Input.Changed:Connect(function()
		self:Refresh()
		self:_renderPrompt()
	end)
	self:Refresh()
	return container
end

function ControlHints:SetSide(side)
	self.Side = side
	if not container then
		return
	end
	local layout = container:FindFirstChildOfClass("UIListLayout")
	if side == "Left" then
		container.AnchorPoint = Vector2.new(0, 0)
		container.Position = UDim2.new(0, 0, 0, 0)
		layout.HorizontalAlignment = Enum.HorizontalAlignment.Left
		layout.VerticalAlignment = Enum.VerticalAlignment.Top
	else
		container.AnchorPoint = Vector2.new(1, 1)
		container.Position = UDim2.new(1, 0, 1, 0)
		layout.HorizontalAlignment = Enum.HorizontalAlignment.Right
		layout.VerticalAlignment = Enum.VerticalAlignment.Bottom
	end
	self:Refresh()
end

local function row(entry, order, left)
	local r = Util.new("Frame", { Name = "Hint", BackgroundTransparency = 1, Size = UDim2.fromOffset(0, 30), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = order })
	Util.list(Enum.FillDirection.Horizontal, 8, left and Enum.HorizontalAlignment.Left or Enum.HorizontalAlignment.Right, Enum.VerticalAlignment.Center, r)
	local color = entry.highlight and C.Lantern or C.Bone100
	local label = Util.text({
		Name = "Label",
		Text = entry.label,
		FontFace = Theme.Fonts.UISemi,
		TextSize = 14,
		TextColor3 = color,
		LayoutOrder = left and 3 or 1,
		Parent = r,
	})
	if entry.highlight then
		Util.new("UIStroke", { Color = C.Lantern, Thickness = 1, Transparency = 0.82, ApplyStrokeMode = Enum.ApplyStrokeMode.Contextual, Parent = label })
	end
	if entry.sub then
		Util.text({ Name = "Sub", Text = entry.sub, FontFace = Theme.Fonts.UI, TextSize = 13, TextColor3 = C.Ash400, LayoutOrder = left and 4 or 2, Parent = r })
	end
	local glyph = Input.Glyph(entry.spec, 24)
	glyph.LayoutOrder = left and 1 or 3
	glyph.Parent = r
	return r
end

function ControlHints:Refresh()
	if not container then
		return
	end
	for _, ch in ipairs(container:GetChildren()) do
		if ch:IsA("Frame") then
			ch:Destroy()
		end
	end
	container.Visible = self.Enabled
	if not self.Enabled then
		return
	end
	local list = {}
	for name, ctx in pairs(contexts) do
		if self.Detail == "Full" or ctx.essential then
			table.insert(list, { name = name, ctx = ctx })
		end
	end
	table.sort(list, function(a, b)
		if a.ctx.priority ~= b.ctx.priority then
			return a.ctx.priority > b.ctx.priority
		end
		return a.ctx.order < b.ctx.order
	end)
	local left = self.Side == "Left"
	for i, item in ipairs(list) do
		local group = Util.new("Frame", { Name = "Context_" .. item.name, BackgroundTransparency = 1, Size = UDim2.fromOffset(0, 0), AutomaticSize = Enum.AutomaticSize.XY, LayoutOrder = i, Parent = container })
		Util.list(Enum.FillDirection.Vertical, 2, left and Enum.HorizontalAlignment.Left or Enum.HorizontalAlignment.Right, Enum.VerticalAlignment.Top, group)
		local header = Util.new("Frame", { Name = "Header", BackgroundTransparency = 1, Size = UDim2.fromOffset(0, 18), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 0, Parent = group })
		Util.list(Enum.FillDirection.Horizontal, 8, left and Enum.HorizontalAlignment.Left or Enum.HorizontalAlignment.Right, Enum.VerticalAlignment.Center, header)
		Util.rule({ Size = UDim2.fromOffset(40, 1), LayoutOrder = left and 2 or 0, Parent = header })
		Util.caption(item.ctx.title, C.Ash300, { LayoutOrder = 1, Parent = header })
		for j, raw in ipairs(item.ctx.hints) do
			row(normalize(raw), j, left).Parent = group
		end
	end
end

-- ------------------------------------------------------------------ world prompt (interact)
-- ControlHints:SetPrompt(part, { verb = "Talk", target = "The Collector", id = "Interact" }); ControlHints:ClearPrompt()
function ControlHints:SetPrompt(adornee, info)
	promptInfo = { adornee = adornee, info = info or {} }
	self:_renderPrompt()
end

function ControlHints:ClearPrompt()
	promptInfo = nil
	if promptGui then
		promptGui:Destroy()
		promptGui = nil
	end
end

function ControlHints:_renderPrompt()
	if promptGui then
		promptGui:Destroy()
		promptGui = nil
	end
	if not promptInfo or not promptInfo.adornee then
		return
	end
	local info = promptInfo.info
	local playerGui = Players.LocalPlayer:WaitForChild("PlayerGui")
	promptGui = Util.new("BillboardGui", {
		Name = "AFTERSKY_Prompt",
		Adornee = promptInfo.adornee,
		AlwaysOnTop = true,
		LightInfluence = 0,
		MaxDistance = info.maxDistance or 40,
		Size = UDim2.fromOffset(300, 90),
		StudsOffsetWorldSpace = info.offset or Vector3.new(0, 3.2, 0),
		ResetOnSpawn = false,
		Parent = playerGui,
	})
	local column = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = promptGui })
	Util.list(Enum.FillDirection.Vertical, 4, Enum.HorizontalAlignment.Center, Enum.VerticalAlignment.Bottom, column)
	local card = Util.new("Frame", { Name = "Card", BackgroundColor3 = C.Ash950, BackgroundTransparency = 0.22, Size = UDim2.fromOffset(0, 48), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 1, Parent = column })
	Util.corner(Theme.Radius.S + 2, card)
	Util.new("UIStroke", { Color = C.Lantern, Thickness = 1, Transparency = 0.65, Parent = card })
	Util.padding(8, 0, 14, 0, card)
	Util.list(Enum.FillDirection.Horizontal, 10, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, card)
	if self.Enabled then
		local e = normalize({ id = info.id or "Interact", keycode = info.keycode, gamepad = info.gamepad, touch = info.touch })
		local g = Input.Glyph(e.spec, 30)
		g.LayoutOrder = 1
		g.Parent = card
	end
	local words = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromOffset(0, 40), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 2, Parent = card })
	Util.list(Enum.FillDirection.Vertical, 1, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, words)
	Util.display(info.verb or "Interact", 15, C.Bone50, { LayoutOrder = 1, Parent = words })
	if info.target then
		Util.caption(info.target, C.TitleGold, { TextSize = 10, LayoutOrder = 2, Parent = words })
	end
	local stem = Util.new("Frame", { Name = "Stem", BackgroundColor3 = C.Lantern, BorderSizePixel = 0, Size = UDim2.fromOffset(1, 22), LayoutOrder = 2, Parent = column })
	Util.new("UIGradient", { Rotation = 90, Transparency = NumberSequence.new(0.4, 1), Parent = stem })
end

return ControlHints
