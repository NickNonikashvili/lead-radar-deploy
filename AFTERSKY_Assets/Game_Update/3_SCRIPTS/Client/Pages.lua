-- AFTERSKY Pages (ModuleScript, StarterPlayerScripts.AfterskyUI.Pages): the simple reading pages of the title and pause menus.
--   Pages.News(layer, onClose)   Pages.Credits(layer, onClose)
local RS = game:GetService("ReplicatedStorage")
local K = require(script.Parent.UIKit)
local Theme = require(RS:WaitForChild("Shared"):WaitForChild("Theme"))
local Info = require(RS:WaitForChild("Shared"):WaitForChild("GameInfo"))
local P = {}

local function page(name, title, layer, onClose)
	local screen = K.Screen(name, layer, { Modal = true })
	K.Backdrop(screen, 0.4)
	local size = screen.Phone and UDim2.new(1, -32, 1, -24) or UDim2.fromOffset(math.min(860, screen.Width - 48), math.min(700, screen.Height - 40))
	local p = K.Panel(screen.Root, { Name = "Page", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = size,
		BackgroundTransparency = Theme.Colors.GlassStrongAlpha }, true)
	K.Text(p, title, "H1", { Position = UDim2.fromOffset(40, 24), Size = UDim2.new(1, -80, 0, 44) })
	local list = K.new("ScrollingFrame", { Name = "List", BackgroundTransparency = 1, BorderSizePixel = 0, Position = UDim2.fromOffset(40, 84), Size = UDim2.new(1, -72, 1, -176),
		CanvasSize = UDim2.fromOffset(0, 0), AutomaticCanvasSize = Enum.AutomaticSize.Y, ScrollBarThickness = 6, ScrollBarImageColor3 = Theme.Colors.GoldDeep }, p)
	K.List(list, 8)
	local unbind
	local function close()
		unbind()
		K.FadeOut(screen, 0.15, onClose)
	end
	local b = K.Button(p, "Back", "glass", { Name = "Back", AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -22), Size = UDim2.fromOffset(200, 52) }, close)
	unbind = K.OnBack(close)
	K.FadeIn(screen)
	K.Focus(b)
	return list
end

local function line(list, text, style, order, props)
	props = props or {}
	props.LayoutOrder = order
	props.TextWrapped = true
	props.AutomaticSize = Enum.AutomaticSize.Y
	props.Size = UDim2.new(1, -16, 0, 0)
	return K.Text(list, text, style, props)
end

function P.News(layer, onClose)
	local list = page("AfterskyNews", "What's new", layer, onClose)
	local n = 0
	for _, e in ipairs(Info.News) do
		n = n + 1
		line(list, e.Title .. "  ·  " .. e.Version, "H2", n, { TextColor3 = Theme.Colors.GoldSoft })
		for _, l in ipairs(e.Lines) do
			n = n + 1
			line(list, "•  " .. l, "Body", n)
		end
	end
end

function P.Credits(layer, onClose)
	local list = page("AfterskyCredits", "Credits", layer, onClose)
	local n = 0
	for _, block in ipairs(Info.Credits) do
		n = n + 1
		line(list, block[1], "H3", n, { TextColor3 = Theme.Colors.GoldSoft })
		for _, name in ipairs(block[2]) do
			n = n + 1
			line(list, name, "Body", n)
		end
	end
end

return P
