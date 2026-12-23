-- AFTERSKY Dialog (ModuleScript, StarterPlayerScripts.AfterskyUI.Dialog)
-- Small question boxes. Only one shows at a time; others wait their turn. The safe answer is always selected first.
--   Dialog.Ask({ Title = "Leave this party?", Body = "...", Yes = "Leave", No = "Stay", Danger = true }, function(yes) end)
--   Dialog.Tell({ Title = "...", Body = "...", Ok = "Got it" }, fn)
--   Dialog.Input({ Title = "Enter a code", Placeholder = "CODE", Yes = "Redeem" }, function(text) end)   -- nil when cancelled
local K = require(script.Parent.UIKit)
local Theme = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Theme"))
local D = {}
local queue, showing = {}, false

local function nextOne()
	local job = table.remove(queue, 1)
	if not job then
		showing = false
		return
	end
	showing = true
	local o, done = job[1], job[2]
	local screen = K.Screen("AfterskyDialog", K.Layer.Dialog, { Modal = true })
	K.Backdrop(screen, 0.35)
	local width = screen.Phone and 460 or 560
	local p = K.Panel(screen.Root, { Name = "Box", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(width, 0),
		AutomaticSize = Enum.AutomaticSize.Y, BackgroundTransparency = Theme.Colors.GlassStrongAlpha }, true)
	local body = K.new("Frame", { Name = "Body", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 0), AutomaticSize = Enum.AutomaticSize.Y }, p)
	K.Pad(36, 32, 36, 30, body)
	K.List(body, 14, false, Enum.HorizontalAlignment.Center)
	local center = Enum.TextXAlignment.Center
	K.Text(body, o.Title, "H2", { TextXAlignment = center, TextWrapped = true, AutomaticSize = Enum.AutomaticSize.Y, LayoutOrder = 1 })
	if o.Body then
		K.Text(body, o.Body, "Body", { TextXAlignment = center, TextWrapped = true, TextColor3 = Theme.Colors.Muted, AutomaticSize = Enum.AutomaticSize.Y, LayoutOrder = 2 })
	end
	local box
	if o.Placeholder then
		box = K.new("TextBox", { Name = "Entry", Text = "", PlaceholderText = o.Placeholder, FontFace = Theme.Fonts.BodyBold, TextSize = 20, TextColor3 = Theme.Colors.Text,
			PlaceholderColor3 = Theme.Colors.Dim, BackgroundColor3 = Color3.fromRGB(0, 0, 0), BackgroundTransparency = 0.6, BorderSizePixel = 0, ClearTextOnFocus = false,
			Size = UDim2.new(1, 0, 0, 56), LayoutOrder = 3 }, body)
		K.Corner(Theme.Radius.M, box)
		K.Stroke(Theme.Colors.Stroke, 0.8, box)
	end
	local row = K.new("Frame", { Name = "Buttons", BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 60), LayoutOrder = 4 }, body)
	K.List(row, 14, true, Enum.HorizontalAlignment.Center, Enum.VerticalAlignment.Bottom)
	local unbind
	local closed = false
	local function close(answer)
		if closed then
			return
		end
		closed = true
		unbind()
		K.FadeOut(screen, 0.15, function()
			if done then
				task.spawn(done, answer)
			end
			nextOne()
		end)
	end
	local no
	if not o.Ok then
		no = K.Button(row, o.No or "Cancel", "glass", { Name = "No", Size = UDim2.fromOffset(190, 52), LayoutOrder = 1 }, function()
			close(o.Placeholder == nil and false or nil)
		end)
	end
	local yes = K.Button(row, o.Ok or o.Yes or "Yes", o.Danger and "danger" or "gold", { Name = "Yes", Size = UDim2.fromOffset(190, 52), LayoutOrder = 2 }, function()
		if box then
			close(box.Text)
		else
			close(true)
		end
	end)
	unbind = K.OnBack(function()
		close(o.Placeholder == nil and false or nil)
	end)
	K.FadeIn(screen, 0.2)
	K.Focus(o.Danger and no or yes)
end

local function push(o, done)
	table.insert(queue, { o, done })
	if not showing then
		nextOne()
	end
end

function D.Ask(o, done)
	push(o, done)
end
function D.Tell(o, done)
	o.Ok = o.Ok or "OK"
	push(o, done)
end
function D.Input(o, done)
	o.Placeholder = o.Placeholder or ""
	push(o, done)
end
function D.IsOpen()
	return showing
end

return D
