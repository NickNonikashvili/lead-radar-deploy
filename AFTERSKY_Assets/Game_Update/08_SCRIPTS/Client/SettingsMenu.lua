-- AFTERSKY SettingsMenu (ModuleScript, StarterPlayerScripts.AfterskyUI.SettingsMenu)
-- Drawn completely from SettingsSchema and Bindings. Every change applies at once and saves by itself.
--   SettingsMenu.Open(layer, onClose, tabId)
local RS = game:GetService("ReplicatedStorage")
local UIS = game:GetService("UserInputService")
local K = require(script.Parent.UIKit)
local Settings = require(script.Parent.SettingsClient)
local Toasts = require(script.Parent.Toasts)
local Dialog = require(script.Parent.Dialog)
local Shared = RS:WaitForChild("Shared")
local Theme = require(Shared:WaitForChild("Theme"))
local Schema = require(Shared:WaitForChild("SettingsSchema"))
local Bindings = require(Shared:WaitForChild("Bindings"))
local C = Theme.Colors
local M = {}
local open = false
local lastTab = "Gameplay"

-- settings that do nothing on this device are left out
local function relevant(item)
	if not item.Device then
		return true
	end
	if item.Device == "Touch" then
		return UIS.TouchEnabled
	end
	return UIS.TouchEnabled or UIS.GamepadEnabled
end

function M.Open(layer, onClose, tabId)
	if open then
		return
	end
	open = true
	local screen = K.Screen("AfterskySettings", layer or K.Layer.Settings, { Modal = true })
	local phone = screen.Phone
	K.Backdrop(screen, 0.35)
	local panel = K.Panel(screen.Root, { Name = "Settings", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5),
		Size = phone and UDim2.new(1, -24, 1, -12) or UDim2.fromOffset(math.min(1240, screen.Width - 48), math.min(780, screen.Height - 40)), BackgroundTransparency = C.GlassStrongAlpha }, true)
	local side = phone and 168 or (screen.Width < 1200 and 210 or 270)
	local head = phone and 58 or 96
	local foot = phone and 0 or 88
	K.Text(panel, "Settings", phone and "H2" or "H1", { Position = UDim2.fromOffset(phone and 24 or 44, phone and 10 or 28), Size = UDim2.fromOffset(300, 40) })
	local tabs = K.new("ScrollingFrame", { Name = "Tabs", BackgroundTransparency = 1, BorderSizePixel = 0, Position = UDim2.fromOffset(phone and 14 or 28, head), Size = UDim2.new(0, side - 24, 1, -head - 8),
		CanvasSize = UDim2.fromOffset(0, 0), AutomaticCanvasSize = Enum.AutomaticSize.Y, ScrollBarThickness = 0 }, panel)
	K.List(tabs, phone and 2 or 4)
	local list = K.new("ScrollingFrame", { Name = "List", BackgroundTransparency = 1, BorderSizePixel = 0, Position = UDim2.fromOffset(side + 12, head), Size = UDim2.new(1, -side - 36, 1, -head - foot - 12),
		CanvasSize = UDim2.fromOffset(0, 0), AutomaticCanvasSize = Enum.AutomaticSize.Y, ScrollBarThickness = 6, ScrollBarImageColor3 = C.GoldDeep }, panel)
	K.List(list, 0)

	local current, listening, unbind = nil, nil, nil
	local connections, tabButtons = {}, {}
	local show

	local function close()
		if listening then
			return
		end
		open = false
		unbind()
		for _, c in ipairs(connections) do
			c:Disconnect()
		end
		K.FadeOut(screen, 0.18, onClose)
	end

	local function row(order, label, help, room)
		room = room or 0
		local r = K.new("Frame", { Name = "Row", BackgroundTransparency = 1, Size = UDim2.new(1, -14, 0, help and 84 or 64), LayoutOrder = order }, list)
		K.Text(r, label, "Bold", { Position = UDim2.fromOffset(0, help and 14 or 20), Size = UDim2.new(0.5, 0, 0, 24) })
		if help then
			K.Text(r, help, "Small", { Position = UDim2.fromOffset(0, 39), Size = UDim2.new(1, -room, 0, 36), TextColor3 = C.Muted, TextWrapped = true, TextYAlignment = Enum.TextYAlignment.Top })
		end
		K.new("Frame", { BackgroundColor3 = C.Stroke, BackgroundTransparency = 0.93, BorderSizePixel = 0, Position = UDim2.new(0, 0, 1, -1), Size = UDim2.new(1, 0, 0, 1) }, r)
		return r
	end

	local function place(o)
		o.AnchorPoint = Vector2.new(1, 0.5)
		o.Position = UDim2.fromScale(1, 0.5)
	end

	-- one press: wait for a button, then bind it
	local function listen(button, action, device)
		if listening then
			return
		end
		listening = action
		button.Text = "Press..."
		button.TextColor3 = C.GoldSoft
		task.wait(0.15)                              -- the click that opened this must not count
		local conn
		local function finish(name)
			conn:Disconnect()
			if name then
				local ok, other = Bindings.Set(action, device, name)
				if not ok then
					Toasts.Push({ Text = other, Kind = "Warn" })
				else
					Settings.SaveBindings()
					if other then
						Toasts.Push({ Text = "Swapped with " .. Bindings.ByName[other].Label, Kind = "Info" })
					end
				end
			end
			task.wait(0.1)
			listening = nil
			if open then
				show("Controls", true)
			end
		end
		conn = UIS.InputBegan:Connect(function(input)
			local t = input.UserInputType
			local pad = t.Name:find("Gamepad") ~= nil
			local code = input.KeyCode.Name
			if t == Enum.UserInputType.Keyboard and (code == "Escape" or code == "Backspace") or pad and code == "ButtonStart" then
				finish(nil)
			elseif device == "Key" and t == Enum.UserInputType.Keyboard then
				finish(code)
			elseif device == "Key" and Bindings.IsMouse(t.Name) then
				finish(t.Name)
			elseif device == "Pad" and pad and code:sub(1, 10) ~= "Thumbstick" then
				finish(code)
			end
		end)
		table.insert(connections, conn)
	end

	local function bindingRows(order)
		local group
		for _, a in ipairs(Bindings.Actions) do
			if a[3] ~= group then
				group = a[3]
				order = order + 1
				local h = K.new("Frame", { Name = "Group", BackgroundTransparency = 1, Size = UDim2.new(1, -14, 0, 56), LayoutOrder = order }, list)
				K.Text(h, group, "H3", { Position = UDim2.fromOffset(0, 24), TextColor3 = C.GoldSoft })
				K.Text(h, "Keyboard", "Label", { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -160, 0, 28), Size = UDim2.fromOffset(140, 20), TextXAlignment = Enum.TextXAlignment.Center, TextColor3 = C.Muted })
				K.Text(h, "Gamepad", "Label", { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, 28), Size = UDim2.fromOffset(140, 20), TextXAlignment = Enum.TextXAlignment.Center, TextColor3 = C.Muted })
			end
			order = order + 1
			local r = row(order, a[2])
			for i, device in ipairs({ "Key", "Pad" }) do
				local label = Bindings.Label(a[1], device)
				local b
				b = K.Button(r, label == "" and "-" or label, "glass", { Name = device .. a[1], AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, i == 1 and -160 or 0, 0.5, 0),
					Size = UDim2.fromOffset(140, K.TouchHeight(44)), TextSize = 15 }, function()
					task.spawn(listen, b, a[1], device)
				end)
			end
		end
	end

	function show(id, keepScroll)
		local at = keepScroll and list.CanvasPosition or Vector2.new(0, 0)
		current = id
		lastTab = id
		for _, c in ipairs(list:GetChildren()) do
			if c:IsA("GuiObject") then
				c:Destroy()
			end
		end
		for tid, b in pairs(tabButtons) do
			local on = tid == id
			b.BackgroundTransparency = on and 0.86 or 1
			b.TextColor3 = on and C.GoldSoft or C.Muted
		end
		for _, item in ipairs(Schema.Items) do
			if item.Tab == id and relevant(item) then
				local room = item.Kind == "Toggle" and 100 or (phone and 330 or 440)
				if item.Kind == "Choice" then            -- the help text stops where the buttons begin
					room = 40
					for _, opt in ipairs(item.Options) do
						room = room + #opt[2] * 9 + 30
					end
				end
				local r = row(item.Order, item.Label, item.Help, room)
				local value = Settings.Get(item.Id)
				local function set(v)
					Settings.Set(item.Id, v)
				end
				local control
				if item.Kind == "Toggle" then
					control = K.Toggle(r, value, set)
				elseif item.Kind == "Choice" then
					control = K.Choice(r, item.Options, value, set)
				else
					control = K.Slider(r, item, value, set)
					if phone then
						control.Size = UDim2.fromOffset(310, 52)
					end
				end
				place(control)
			end
		end
		if id == "Controls" and (UIS.KeyboardEnabled or UIS.GamepadEnabled) then
			bindingRows(1000)
		end
		list.CanvasPosition = at
	end

	for i, t in ipairs(Schema.Tabs) do
		local b = K.new("TextButton", { Name = t.Id, Text = t.Label, FontFace = Theme.Fonts.BodyBold, TextSize = phone and 15 or 18, TextXAlignment = Enum.TextXAlignment.Left, AutoButtonColor = false,
			BackgroundColor3 = Color3.fromRGB(255, 255, 255), BackgroundTransparency = 1, BorderSizePixel = 0, Size = UDim2.new(1, 0, 0, 52), LayoutOrder = i }, tabs)
		K.Corner(Theme.Radius.M, b)
		K.Pad(16, 0, 8, 0, b)
		tabButtons[t.Id] = b
		b.Activated:Connect(function()
			if not listening and current ~= t.Id then
				K.Play("Click")
				show(t.Id)
			end
		end)
	end
	local function reset()
		local tab = current
		for _, t in ipairs(Schema.Tabs) do
			if t.Id == tab then
				Dialog.Ask({ Title = "Reset " .. t.Label .. "?", Body = "This page goes back to how the game shipped.", Yes = "Reset", No = "Keep mine", Danger = true }, function(yes)
					if yes then
						Settings.ResetTab(tab)
						if open then
							show(tab)
						end
					end
				end)
			end
		end
	end
	if phone then
		K.Button(panel, "Reset page", "quiet", { Name = "Reset", AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -150, 0, 3), Size = UDim2.fromOffset(120, 52), TextSize = 15 }, reset)
		K.Button(panel, "Done", "gold", { Name = "Done", AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -20, 0, 3), Size = UDim2.fromOffset(120, 52) }, close)
	else
		K.Text(panel, "Changes save by themselves.", "Small", { AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, side + 12, 1, -32), Size = UDim2.fromOffset(300, 24), TextColor3 = C.Dim })
		K.Button(panel, "Reset this page", "glass", { Name = "Reset", AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, -240, 1, -22), Size = UDim2.fromOffset(190, 52) }, reset)
		K.Button(panel, "Done", "gold", { Name = "Done", AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, -28, 1, -22), Size = UDim2.fromOffset(190, 52) }, close)
	end
	-- keep the page honest when a quality level changes the values under it
	table.insert(connections, Settings.Changed:Connect(function(id)
		if id == "GraphicsPreset" and current == "Graphics" then
			task.defer(function()
				if open and current == "Graphics" then
					show("Graphics", true)
				end
			end)
		end
	end))
	unbind = K.OnBack(close)
	M.Close = close
	show(tabId or lastTab)
	K.FadeIn(screen)
	K.Focus(tabButtons[current])
end

function M.IsOpen()
	return open
end

return M
