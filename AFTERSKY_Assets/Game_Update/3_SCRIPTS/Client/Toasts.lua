-- AFTERSKY Toasts (ModuleScript, StarterPlayerScripts.AfterskyUI.Toasts)
-- Short notices at the top of the screen. At most three show; the same notice twice counts up instead of stacking.
--   Toasts.Push({ Text = "Saved", Kind = "Info" })             kinds: Info, Good, Warn, Bad
--   Toasts.Push({ Text = "Rare drop: Lantern Blade", Kind = "Good", Color = Theme.Rarity.Rare, Time = 5 })
-- Rules: never during a boss intro or a story scene (set player attribute "HoldToasts"), never for things the player
-- can already see happen, and never the only place an important fact is written.
local Players = game:GetService("Players")
local K = require(script.Parent.UIKit)
local Theme = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Theme"))
local player = Players.LocalPlayer
local C = Theme.Colors
local T = {}
T.Max = 3
local COLOR = { Info = C.GoldSoft, Good = Theme.Pvp.Safe, Warn = Theme.Pvp.On, Bad = Theme.Pvp.Deadzone }
local screen, holder
local showing, waiting, order = {}, {}, 0

local function ensure()
	if screen then
		return
	end
	screen = K.Screen("AfterskyToasts", K.Layer.Toast)
	holder = K.new("Frame", { Name = "Stack", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, screen.Phone and 12 or 92),
		Size = UDim2.fromOffset(640, 300) }, screen.Root)
	K.List(holder, 8, false, Enum.HorizontalAlignment.Center)
end

local show
local function drop(entry)
	for i, e in ipairs(showing) do
		if e == entry then
			table.remove(showing, i)
			break
		end
	end
	entry.Frame:Destroy()
	if #waiting > 0 then
		show(table.remove(waiting, 1))
	end
end

function show(o)
	ensure()
	for _, e in ipairs(showing) do
		if e.Text == o.Text then
			e.Count = e.Count + 1
			e.Label.Text = o.Text .. "  x" .. e.Count
			e.Ends = os.clock() + (o.Time or 3.5)
			return
		end
	end
	if #showing >= T.Max or player:GetAttribute("HoldToasts") then
		if #waiting < 12 then
			table.insert(waiting, o)
		end
		return
	end
	order = order + 1
	local color = o.Color or COLOR[o.Kind or "Info"]
	local f = K.Panel(holder, { Name = "Toast", LayoutOrder = order, Size = UDim2.fromOffset(0, 46), AutomaticSize = Enum.AutomaticSize.X,
		BackgroundTransparency = C.GlassStrongAlpha })
	K.Pad(20, 0, 24, 0, f)
	K.List(f, 12, true, nil, Enum.VerticalAlignment.Center)
	local dot = K.new("Frame", { BackgroundColor3 = color, BorderSizePixel = 0, Size = UDim2.fromOffset(10, 10), Rotation = 45, LayoutOrder = 1 }, f)
	K.Corner(2, dot)
	local label = K.Text(f, o.Text, "Bold", { Size = UDim2.fromOffset(0, 46), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 2 })
	local entry = { Text = o.Text, Frame = f, Label = label, Count = 1, Ends = os.clock() + (o.Time or 3.5) }
	table.insert(showing, entry)
	task.spawn(function()
		while os.clock() < entry.Ends do
			task.wait(0.2)
		end
		K.Tween(label, 0.2, { TextTransparency = 1 })
		K.Tween(f, 0.2, { BackgroundTransparency = 1 })
		task.wait(0.2)
		drop(entry)
	end)
end

function T.Push(o)
	show(type(o) == "string" and { Text = o } or o)
end

player:GetAttributeChangedSignal("HoldToasts"):Connect(function()
	if not player:GetAttribute("HoldToasts") then
		local list = waiting
		waiting = {}
		for _, o in ipairs(list) do
			show(o)
		end
	end
end)

return T
