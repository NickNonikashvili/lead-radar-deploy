-- AFTERSKY Bindings (ModuleScript, ReplicatedStorage.Shared.Bindings)
-- Which button does what, for keyboard/mouse and gamepad. InputController, the settings menu, the hotbar and every
-- on-screen hint read it from here, so a changed key changes everywhere at once. Client only.
-- The defaults are the controls table in the v3 design (section 6.3) plus Pause.
local UIS = game:GetService("UserInputService")
local B = {}

-- name, label in the menu, group, default key, default gamepad button
B.Actions = {
	{ "Attack", "Attack", "Combat", "MouseButton1", "ButtonR2" },
	{ "Block", "Block and parry", "Combat", "MouseButton2", "ButtonL2" },
	{ "Dash", "Dash", "Combat", "Q", "ButtonB" },
	{ "MoveZ", "Move 1", "Combat", "Z", "ButtonX" },
	{ "MoveX", "Move 2", "Combat", "X", "ButtonY" },
	{ "MoveC", "Move 3", "Combat", "C", "ButtonR1" },
	{ "MoveV", "Move 4", "Combat", "V", "ButtonL1" },
	{ "MoveF", "Ultimate", "Combat", "F", "ButtonR3" },
	{ "RaceSkill", "Race skill", "Combat", "T", "DPadUp" },
	{ "IronWill", "Iron Will", "Combat", "G", "DPadLeft" },
	{ "Foresight", "Foresight", "Combat", "H", "DPadRight" },
	{ "Starsight", "Starsight", "World", "R", "ButtonL3" },
	{ "Interact", "Interact", "World", "E", "ButtonA" },
	{ "Slot1", "Weapon", "Hotbar", "One", "" },
	{ "Slot2", "Constellation", "Hotbar", "Two", "" },
	{ "Slot3", "Quick item 1", "Hotbar", "Three", "" },
	{ "Slot4", "Quick item 2", "Hotbar", "Four", "" },
	{ "Bag", "Bag", "Menus", "B", "ButtonSelect" },
	{ "Map", "Map", "Menus", "M", "DPadDown" },
	{ "Journal", "Journal", "Menus", "J", "" },
	{ "Pause", "Pause menu", "Menus", "P", "" },
}
B.ByName = {}
B.Current = { Key = {}, Pad = {} }
for i, a in ipairs(B.Actions) do
	B.ByName[a[1]] = { Label = a[2], Group = a[3], Key = a[4], Pad = a[5], Order = i }
	B.Current.Key[a[1]] = a[4]
	B.Current.Pad[a[1]] = a[5]
end

-- Roblox or the system needs these; they can never be bound
B.Reserved = { Escape = true, Slash = true, Tab = true, ButtonStart = true, W = true, A = true, S = true, D = true, Space = true,
	Unknown = true, LeftSuper = true, RightSuper = true, F9 = true, F11 = true, Print = true, Thumbstick1 = true, Thumbstick2 = true }

local changed = Instance.new("BindableEvent")
B.Changed = changed.Event

local SHORT = { MouseButton1 = "LMB", MouseButton2 = "RMB", MouseButton3 = "MMB", One = "1", Two = "2", Three = "3", Four = "4", Five = "5", Six = "6",
	Seven = "7", Eight = "8", Nine = "9", Zero = "0", LeftShift = "L SHIFT", RightShift = "R SHIFT", LeftControl = "L CTRL", RightControl = "R CTRL",
	LeftAlt = "L ALT", RightAlt = "R ALT", CapsLock = "CAPS", Return = "ENTER", Backspace = "BACK", ButtonA = "A", ButtonB = "B", ButtonX = "X", ButtonY = "Y",
	ButtonR1 = "RB", ButtonL1 = "LB", ButtonR2 = "RT", ButtonL2 = "LT", ButtonR3 = "R3", ButtonL3 = "L3", ButtonSelect = "VIEW",
	DPadUp = "D-UP", DPadDown = "D-DOWN", DPadLeft = "D-LEFT", DPadRight = "D-RIGHT" }

function B.IsMouse(name)
	return name:sub(1, 11) == "MouseButton"
end

function B.ToEnum(name)
	if name == nil or name == "" then
		return nil
	end
	if B.IsMouse(name) then
		return Enum.UserInputType[name]
	end
	return Enum.KeyCode[name]
end

-- text for a key cap. device is "Key" or "Pad"
function B.Label(action, device)
	local name = B.Current[device or "Key"][action]
	if not name or name == "" then
		return ""
	end
	return SHORT[name] or string.upper(name)
end

-- which other action already uses this button
function B.UsedBy(name, device, except)
	for action, n in pairs(B.Current[device]) do
		if n == name and action ~= except then
			return action
		end
	end
	return nil
end

-- Bind a button. If another action has it, the two swap, so nothing is ever left without a button by accident.
-- Returns true, or false and a reason to show.
function B.Set(action, device, name)
	if not B.ByName[action] or B.Reserved[name] then
		return false, "That button is reserved."
	end
	local other = B.UsedBy(name, device, action)
	local old = B.Current[device][action]
	if other then
		B.Current[device][other] = old
	end
	B.Current[device][action] = name
	changed:Fire(action, device)
	return true, other
end

function B.Reset()
	for name, a in pairs(B.ByName) do
		B.Current.Key[name] = a.Key
		B.Current.Pad[name] = a.Pad
	end
	changed:Fire()
end

-- only what differs from the defaults is saved
function B.Export()
	local out = { Key = {}, Pad = {} }
	for name, a in pairs(B.ByName) do
		for _, device in ipairs({ "Key", "Pad" }) do
			if B.Current[device][name] ~= a[device] then
				out[device][name] = B.Current[device][name]
			end
		end
	end
	return out
end

function B.Import(saved)
	B.Reset()
	if type(saved) ~= "table" then
		return
	end
	for _, device in ipairs({ "Key", "Pad" }) do
		if type(saved[device]) == "table" then
			for action, name in pairs(saved[device]) do
				if B.ByName[action] and type(name) == "string" and not B.Reserved[name] then
					B.Current[device][action] = name
				end
			end
		end
	end
	changed:Fire()
end

-- "Key", "Pad" or "Touch": what the player is using right now
function B.Device()
	local ok, p = pcall(function()
		return UIS.PreferredInput.Name
	end)
	if ok and p == "Gamepad" then
		return "Pad"
	elseif ok and p == "Touch" then
		return "Touch"
	elseif not ok and UIS.TouchEnabled and not UIS.KeyboardEnabled then
		return "Touch"
	end
	return "Key"
end

return B
