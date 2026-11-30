--[[
	AFTERSKY UI · Input
	Knows which device the player is using right now and how to draw each action's button for it.

	Mode switching: UserInputService.PreferredInput when the engine has it (KeyboardAndMouse / Gamepad / Touch),
	otherwise LastInputTypeChanged. Settings can force a mode ("Auto" by default).

	Glyphs:
	  keyboard / mouse -> native keycap (or the kit's key PNG)
	  gamepad          -> UserInputService:GetImageForKeyCode(keyCode): Roblox's own glyph for the connected pad
	  touch            -> the touch button icon the action lives on
]]

local UserInputService = game:GetService("UserInputService")
local GuiService = game:GetService("GuiService")

local Theme = require(script.Parent.Theme)
local Util = require(script.Parent.Util)

local Input = {}
Input.Mode = "KeyboardMouse" -- "KeyboardMouse" | "Gamepad" | "Touch"
Input.Override = "Auto"
Input.Changed = Util.signal()

-- ------------------------------------------------------------------ the controls map (also documented in README)
-- kbm: Enum.KeyCode or Enum.UserInputType. pad: list of KeyCodes pressed together. touch: icon of the on-screen button.
local K = Enum.KeyCode
local M = Enum.UserInputType
Input.Actions = {
	-- combat
	LightAttack = { label = "Light attack", kbm = M.MouseButton1, pad = { K.ButtonR1 }, touch = "t_attack" },
	Heavy = { label = "Heavy", sub = "hold to charge", kbm = K.R, pad = { K.ButtonR2 }, touch = "t_attack", touchSub = "hold" },
	Block = { label = "Block", sub = "tap to parry", kbm = M.MouseButton2, pad = { K.ButtonL1 }, touch = "t_block" },
	Sidestep = { label = "Sidestep", kbm = K.Q, pad = { K.ButtonB }, touch = "t_dodge" },
	Grab = { label = "Grab", kbm = K.G, pad = { K.ButtonX }, touch = "t_grab" },
	LockOn = { label = "Lock on", kbm = M.MouseButton3, pad = { K.ButtonR3 }, touch = "t_lockon" },
	Flask = { label = "Ember Flask", kbm = K.H, pad = { K.ButtonL2, K.ButtonR1 }, touch = "flask" },
	BreakFree = { label = "Break Free", sub = "50 stamina", kbm = K.Q, pad = { K.ButtonB }, touch = "t_dodge" },
	-- movement
	Sprint = { label = "Sprint", kbm = K.LeftShift, pad = { K.ButtonL3 }, touch = "stick", touchSub = "push far" },
	Jump = { label = "Jump", sub = "wall-run", kbm = K.Space, pad = { K.ButtonA }, touch = "t_jump" },
	Slide = { label = "Slide", kbm = K.LeftControl, pad = { K.ButtonB }, touch = "t_dodge", touchSub = "while sprinting" },
	Grapple = { label = "Grapple", kbm = K.T, pad = { K.ButtonL2, K.ButtonR2 }, touch = "t_grapple" },
	DrawWeapon = { label = "Draw weapon", kbm = M.MouseButton1, pad = { K.ButtonR1 }, touch = "t_attack" },
	Interact = { label = "Interact", kbm = K.E, pad = { K.ButtonX }, touch = "t_interact" },
	-- hotbar
	Skill1 = { label = "Skill 1", kbm = K.One, pad = { K.ButtonL2, K.ButtonX } },
	Skill2 = { label = "Skill 2", kbm = K.Two, pad = { K.ButtonL2, K.ButtonY } },
	Skill3 = { label = "Skill 3", kbm = K.Three, pad = { K.ButtonL2, K.ButtonB } },
	Skill4 = { label = "Skill 4", kbm = K.Four, pad = { K.ButtonL2, K.ButtonA } },
	PowerZ = { label = "Power Z", kbm = K.Z, pad = { K.DPadUp } },
	PowerX = { label = "Power X", kbm = K.X, pad = { K.DPadRight } },
	PowerC = { label = "Power C", kbm = K.C, pad = { K.DPadDown } },
	PowerV = { label = "Power V", kbm = K.V, pad = { K.DPadLeft } },
	Ultimate = { label = "Ultimate", kbm = K.F, pad = { K.ButtonY } },
	-- menus (always reachable from the HUD menu bar too)
	Inventory = { label = "Inventory", kbm = K.I },
	Stats = { label = "Stats", kbm = K.P },
	Skills = { label = "Skill Tree", kbm = K.K },
	Constellations = { label = "Constellations", kbm = K.N },
	Titles = { label = "Titles", kbm = K.Y },
	Journal = { label = "Journal", kbm = K.J },
	Shop = { label = "Star Shop", kbm = K.B },
	Forge = { label = "Forge", kbm = K.U },
	Settings = { label = "Settings", kbm = K.O },
	MenuWheel = { label = "Menu", kbm = K.Tab, pad = { K.ButtonSelect } },
	-- inside menus
	PrevTab = { label = "Previous", kbm = K.Q, pad = { K.ButtonL1 } },
	NextTab = { label = "Next", kbm = K.E, pad = { K.ButtonR1 } },
	Confirm = { label = "Select", kbm = M.MouseButton1, pad = { K.ButtonA }, touch = "tap" },
	Back = { label = "Back", kbm = K.Backspace, pad = { K.ButtonB } },
	Alt = { label = "Compare", kbm = K.LeftAlt, pad = { K.ButtonY } },
}

-- ------------------------------------------------------------------ mode detection
local function modeFromInputType(t)
	if t == nil then
		return nil
	end
	local n = t.Name
	if n == "Touch" then
		return "Touch"
	elseif string.sub(n, 1, 7) == "Gamepad" then
		return "Gamepad"
	elseif n == "Keyboard" or string.sub(n, 1, 5) == "Mouse" or n == "TextInput" then
		return "KeyboardMouse"
	end
	return nil
end

local function modeFromPreferred()
	local ok, value = pcall(function()
		return UserInputService.PreferredInput
	end)
	if not ok or value == nil then
		return nil
	end
	local n = tostring(value)
	if string.find(n, "Gamepad") then
		return "Gamepad"
	elseif string.find(n, "Touch") then
		return "Touch"
	elseif string.find(n, "Keyboard") then
		return "KeyboardMouse"
	end
	return nil
end

local function detect()
	if Input.Override ~= "Auto" then
		return Input.Override
	end
	local m = modeFromPreferred() or modeFromInputType(UserInputService:GetLastInputType())
	if m then
		return m
	end
	if UserInputService.GamepadEnabled and not UserInputService.KeyboardEnabled then
		return "Gamepad"
	elseif UserInputService.TouchEnabled and not UserInputService.KeyboardEnabled then
		return "Touch"
	end
	return "KeyboardMouse"
end

local function setMode(m)
	if m and m ~= Input.Mode then
		Input.Mode = m
		Input.Changed:Fire(m)
	end
end

function Input.SetOverride(value)
	Input.Override = value or "Auto"
	setMode(detect())
end

function Input.IsConsole()
	local ok, tenFoot = pcall(function()
		return GuiService:IsTenFootInterface()
	end)
	return ok and tenFoot == true
end

function Input.Start()
	Input.Mode = detect()
	local hasPreferred = modeFromPreferred() ~= nil
	if hasPreferred then
		pcall(function()
			UserInputService:GetPropertyChangedSignal("PreferredInput"):Connect(function()
				if Input.Override == "Auto" then
					setMode(modeFromPreferred())
				end
			end)
		end)
	end
	-- LastInputTypeChanged also drives switching (and is the only source on older engines)
	UserInputService.LastInputTypeChanged:Connect(function(t)
		if Input.Override ~= "Auto" then
			return
		end
		local m = modeFromInputType(t)
		if m then
			setMode(m)
		end
	end)
end

-- ------------------------------------------------------------------ glyphs
local MOUSE_LABEL = { MouseButton1 = "LMB", MouseButton2 = "RMB", MouseButton3 = "MMB", MouseWheel = "WHEEL" }
local KEY_LABEL = {
	One = "1", Two = "2", Three = "3", Four = "4", Five = "5", Six = "6", Seven = "7", Eight = "8", Nine = "9", Zero = "0",
	LeftShift = "Shift", RightShift = "Shift", LeftControl = "Ctrl", RightControl = "Ctrl", LeftAlt = "Alt", RightAlt = "Alt",
	Space = "Space", Return = "Enter", Backspace = "Back", Escape = "Esc", Tab = "Tab",
}

function Input.KeyLabel(code)
	if code == nil then
		return "?"
	end
	if code.EnumType == Enum.UserInputType then
		return MOUSE_LABEL[code.Name] or code.Name
	end
	if KEY_LABEL[code.Name] then
		return KEY_LABEL[code.Name]
	end
	local ok, s = pcall(function()
		return UserInputService:GetStringForKeyCode(code)
	end)
	if ok and s and s ~= "" and string.len(s) <= 3 then
		return string.upper(s)
	end
	return code.Name
end

-- one gamepad button image from Roblox (correct for Xbox / PlayStation pads)
function Input.PadImage(code)
	local ok, img = pcall(function()
		return UserInputService:GetImageForKeyCode(code)
	end)
	if ok and img and img ~= "" then
		return img
	end
	return nil
end

local function padGlyph(code, size, parent, order)
	local img = Input.PadImage(code)
	if img then
		return Util.new("ImageLabel", { Name = "Pad_" .. code.Name, BackgroundTransparency = 1, Image = img, Size = UDim2.fromOffset(size, size), ScaleType = Enum.ScaleType.Fit, LayoutOrder = order, Parent = parent })
	end
	-- no glyph (e.g. Studio without a pad): neutral round button with the short name
	local short = string.gsub(code.Name, "^Button", "")
	short = string.gsub(short, "^DPad", "D-")
	local f = Util.new("Frame", { Name = "Pad_" .. code.Name, BackgroundColor3 = Color3.fromRGB(46, 49, 54), Size = UDim2.fromOffset(size, size), LayoutOrder = order, Parent = parent })
	Util.corner(UDim.new(0.5, 0), f)
	Util.stroke(Color3.new(1, 1, 1), 1, 0.78, f)
	Util.text({ Text = short, FontFace = Theme.Fonts.DisplayBold, TextSize = math.floor(size * 0.42), TextColor3 = Theme.Colors.Bone50, TextXAlignment = Enum.TextXAlignment.Center, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Parent = f })
	return f
end

-- A horizontal glyph group for an action (or explicit codes) in the current mode.
-- spec: action name string, or { kbm = ..., pad = {...}, touch = "icon" } (ControlHints passes these)
function Input.Glyph(spec, size, mode)
	size = size or 24
	mode = mode or Input.Mode
	if type(spec) == "string" then
		spec = Input.Actions[spec] or {}
	end
	local holder = Util.new("Frame", { Name = "Glyph", BackgroundTransparency = 1, Size = UDim2.fromOffset(0, size), AutomaticSize = Enum.AutomaticSize.X })
	Util.list(Enum.FillDirection.Horizontal, 3, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, holder)
	if mode == "Gamepad" and spec.pad then
		for i, code in ipairs(spec.pad) do
			if i > 1 then
				Util.text({ Text = "+", FontFace = Theme.Fonts.Display, TextSize = math.floor(size * 0.55), TextColor3 = Theme.Colors.Ash400, LayoutOrder = i * 2 - 1, Parent = holder })
			end
			padGlyph(code, size + 2, holder, i * 2)
		end
	elseif mode == "Touch" and spec.touch then
		local f = Util.new("Frame", { Name = "Touch", BackgroundColor3 = Theme.Colors.Ash950, BackgroundTransparency = 0.35, Size = UDim2.fromOffset(size + 4, size + 4), Parent = holder })
		Util.corner(UDim.new(0.5, 0), f)
		Util.stroke(Theme.Colors.Bone100, 1.5, 0.45, f)
		Util.icon(spec.touch, math.floor(size * 0.62), Theme.Colors.Bone50, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Parent = f })
	elseif spec.kbm then
		local codes = spec.kbm
		if typeof(codes) ~= "table" then
			codes = { codes }
		end
		for i, code in ipairs(codes) do
			local path = "Keys/key_" .. code.Name .. ".png"
			local img = Util.kitImage(path, { Size = UDim2.fromOffset(math.floor(size * 1.0), size), ScaleType = Enum.ScaleType.Fit, LayoutOrder = i })
			if img then
				img.Parent = holder
			else
				Util.keycap(Input.KeyLabel(code), size, { LayoutOrder = i, Parent = holder })
			end
		end
	end
	return holder
end

return Input
