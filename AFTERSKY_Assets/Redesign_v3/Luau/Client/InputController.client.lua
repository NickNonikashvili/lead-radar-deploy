-- AFTERSKY v3 InputController (LocalScript, StarterPlayerScripts)
-- One input map for PC, gamepad and mobile (design doc 05). Fixes the tester's bug "X, LMB, B, V, C, Z, T, G do
-- nothing": every key below is bound and sends a clear action to the server.
--
-- The Blox Fruits model: hotbar slot 1 = weapon, 2 = constellation, 3-4 = quick items. M1 and Z X C V F always act
-- on the HELD slot (weapon arts when the weapon is held, constellation moves when the constellation is held).
local Players = game:GetService("Players")
local CAS = game:GetService("ContextActionService")
local UIS = game:GetService("UserInputService")
local RS = game:GetService("ReplicatedStorage")
local Remotes = RS:WaitForChild("Remotes")
local Action = Remotes:WaitForChild("Action")            -- RemoteEvent: Action:FireServer(name, payload)
local player = Players.LocalPlayer

local held = 1                                              -- 1 weapon, 2 constellation, 3/4 quick items
player:SetAttribute("HeldSlot", held)

local MAP = {
	-- name            PC keys                                      gamepad                    mobile button?
	{ "Attack",       { Enum.UserInputType.MouseButton1 },          { Enum.KeyCode.ButtonR2 }, true },
	{ "Block",        { Enum.UserInputType.MouseButton2 },          { Enum.KeyCode.ButtonL2 }, true },
	{ "Dash",         { Enum.KeyCode.Q },                           { Enum.KeyCode.ButtonB },  true },
	{ "MoveZ",        { Enum.KeyCode.Z },                           { Enum.KeyCode.ButtonX },  false },
	{ "MoveX",        { Enum.KeyCode.X },                           { Enum.KeyCode.ButtonY },  false },
	{ "MoveC",        { Enum.KeyCode.C },                           { Enum.KeyCode.ButtonR1 }, false },
	{ "MoveV",        { Enum.KeyCode.V },                           { Enum.KeyCode.ButtonL1 }, false },
	{ "MoveF",        { Enum.KeyCode.F },                           { Enum.KeyCode.ButtonR3 }, false },
	{ "RaceSkill",    { Enum.KeyCode.T },                           { Enum.KeyCode.DPadUp },   true },
	{ "IronWill",     { Enum.KeyCode.G },                           { Enum.KeyCode.DPadLeft }, true },
	{ "Foresight",    { Enum.KeyCode.H },                           { Enum.KeyCode.DPadRight },true },
	{ "Starsight",    { Enum.KeyCode.R },                           { Enum.KeyCode.ButtonL3 }, false },
	{ "Interact",     { Enum.KeyCode.E },                           { Enum.KeyCode.ButtonA },  false },   -- ProximityPrompts use E too
	{ "Bag",          { Enum.KeyCode.B },                           { Enum.KeyCode.ButtonSelect }, false },
	{ "Map",          { Enum.KeyCode.M },                           { Enum.KeyCode.DPadDown }, false },
	{ "Journal",      { Enum.KeyCode.J },                           {},                         false },
	{ "Slot1",        { Enum.KeyCode.One },                         {},                         false },
	{ "Slot2",        { Enum.KeyCode.Two },                         {},                         false },
	{ "Slot3",        { Enum.KeyCode.Three },                       {},                         false },
	{ "Slot4",        { Enum.KeyCode.Four },                        {},                         false },
}
local MOVE_KEYS = { MoveZ = "Z", MoveX = "X", MoveC = "C", MoveV = "V", MoveF = "F" }
local UI_ACTIONS = { Bag = true, Map = true, Journal = true }
local localEvents = RS:WaitForChild("ClientEvents", 5)      -- BindableEvents the UI listens to (OpenBag, OpenMap...)

local function setHeld(slot)
	held = slot
	player:SetAttribute("HeldSlot", slot)
	Action:FireServer("Hold", slot)
end

local function onAction(name, state, input)
	if UIS:GetFocusedTextBox() then
		return Enum.ContextActionResult.Pass
	end
	local began = state == Enum.UserInputState.Begin
	local ended = state == Enum.UserInputState.End
	if name:sub(1, 4) == "Slot" then
		if began then
			setHeld(tonumber(name:sub(5)))
		end
		return Enum.ContextActionResult.Sink
	end
	if UI_ACTIONS[name] then
		if began and localEvents and localEvents:FindFirstChild("Open" .. name) then
			localEvents["Open" .. name]:Fire()
		end
		return Enum.ContextActionResult.Sink
	end
	if MOVE_KEYS[name] then
		-- tap vs hold: send Begin and End so "hold" moves can charge; the server knows what the held slot is
		if began or ended then
			Action:FireServer("Move", { Key = MOVE_KEYS[name], Slot = held, State = began and "down" or "up",
				Aim = workspace.CurrentCamera.CFrame.LookVector, Mouse = UIS:GetMouseLocation() })
		end
		return Enum.ContextActionResult.Sink
	end
	if name == "Block" or name == "Foresight" then
		if began or ended then
			Action:FireServer(name, began)
		end
		return Enum.ContextActionResult.Sink
	end
	if began then
		Action:FireServer(name, { Slot = held, Aim = workspace.CurrentCamera.CFrame.LookVector })
	end
	return Enum.ContextActionResult.Sink
end

for _, row in ipairs(MAP) do
	local name, pc, pad, touch = row[1], row[2], row[3], row[4]
	local inputs = {}
	for _, k in ipairs(pc) do
		table.insert(inputs, k)
	end
	for _, k in ipairs(pad) do
		table.insert(inputs, k)
	end
	CAS:BindAction(name, onAction, touch, unpack(inputs))
	if touch then
		CAS:SetTitle(name, ({ MoveZ = "Z", MoveX = "X", MoveC = "C", MoveV = "V", MoveF = "F", RaceSkill = "T", IronWill = "G" })[name] or name)
	end
end
-- Mobile: Roblox places the touch buttons for Attack, Block, Dash, T and G. Z X C V F have none here: the slim
-- Hotbar (Luau/Client/Hotbar.lua) is their touch button, a rail of five slots above Attack.
