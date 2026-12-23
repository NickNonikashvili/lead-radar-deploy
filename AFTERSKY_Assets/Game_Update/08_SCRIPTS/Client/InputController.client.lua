-- AFTERSKY InputController, polished version (LocalScript, StarterPlayerScripts). REPLACES the v3 InputController.
-- What is new: buttons come from Shared.Bindings, so players can change them; nothing reaches the server while a menu,
-- the title or the death screen is open; Block can be a toggle; a guard is always dropped when the window loses focus;
-- holding View on a gamepad opens the pause menu. The messages to the server are the same as before.
local Players = game:GetService("Players")
local CAS = game:GetService("ContextActionService")
local UIS = game:GetService("UserInputService")
local RS = game:GetService("ReplicatedStorage")
local Bindings = require(RS:WaitForChild("Shared"):WaitForChild("Bindings"))
local Action = RS:WaitForChild("Remotes"):WaitForChild("Action")
local localEvents = RS:WaitForChild("ClientEvents")
local player = Players.LocalPlayer

local held = 1                                              -- 1 weapon, 2 constellation, 3/4 quick items
player:SetAttribute("HeldSlot", held)

local MOVE_KEYS = { MoveZ = "Z", MoveX = "X", MoveC = "C", MoveV = "V", MoveF = "F" }
local MENUS = { Bag = "OpenBag", Map = "OpenMap", Journal = "OpenJournal", Pause = "OpenPause" }
local TOUCH = { Attack = "Attack", Block = "Block", Dash = "Dash", RaceSkill = "Race", IronWill = "Will", Foresight = "Sight" }
local blocking = false
local down = {}                                             -- moves that were pressed, so each one is released once

local function playing()
	local s = player:GetAttribute("GameState")
	return s == nil or s == "Play"
end

local function setHeld(slot)
	if slot ~= held then
		held = slot
		player:SetAttribute("HeldSlot", slot)
		Action:FireServer("Hold", slot)
	end
end

local function move(name, state)
	Action:FireServer("Move", { Key = MOVE_KEYS[name], Slot = held, State = state,
		Aim = workspace.CurrentCamera.CFrame.LookVector, Mouse = UIS:GetMouseLocation() })
end

local function setBlock(on)
	if on ~= blocking then
		blocking = on
		Action:FireServer("Block", on)
	end
end

local function releaseAll()
	setBlock(false)
	for name in pairs(down) do
		down[name] = nil
		if MOVE_KEYS[name] then
			move(name, "up")
		else
			Action:FireServer(name, false)
		end
	end
end

local viewDown
local function onAction(name, state, input)
	if UIS:GetFocusedTextBox() then
		return Enum.ContextActionResult.Pass
	end
	local began = state == Enum.UserInputState.Begin
	local ended = state == Enum.UserInputState.End or state == Enum.UserInputState.Cancel
	if MENUS[name] then
		local pad = input and input.UserInputType and input.UserInputType.Name:find("Gamepad")
		if name == "Bag" and pad then
			-- tap = bag, hold = pause menu
			if began then
				local mark = {}
				viewDown = mark
				task.delay(0.4, function()
					if viewDown == mark then
						viewDown = nil
						localEvents.OpenPause:Fire()
					end
				end)
			elseif ended and viewDown then
				viewDown = nil
				localEvents.OpenBag:Fire()
			end
		elseif began then
			localEvents[MENUS[name]]:Fire()
		end
		return Enum.ContextActionResult.Sink
	end
	if not playing() then
		return Enum.ContextActionResult.Pass               -- menus use the same buttons
	end
	if name:sub(1, 4) == "Slot" then
		if began then
			setHeld(tonumber(name:sub(5)))
		end
	elseif MOVE_KEYS[name] then
		if began then
			down[name] = true
			move(name, "down")
		elseif ended and down[name] then
			down[name] = nil
			move(name, "up")
		end
	elseif name == "Block" then
		if player:GetAttribute("S_BlockMode") == "Toggle" then
			if began then
				setBlock(not blocking)
			end
		elseif began or ended then
			setBlock(began)
		end
	elseif name == "Foresight" then
		if began then
			down[name] = true
			Action:FireServer(name, true)
		elseif ended and down[name] then
			down[name] = nil
			Action:FireServer(name, false)
		end
	elseif began then
		Action:FireServer(name, { Slot = held, Aim = workspace.CurrentCamera.CFrame.LookVector })
	end
	return Enum.ContextActionResult.Sink
end

local function bindAll()
	for _, a in ipairs(Bindings.Actions) do
		local name = a[1]
		CAS:UnbindAction(name)
		local inputs = {}
		for _, device in ipairs({ "Key", "Pad" }) do
			local e = Bindings.ToEnum(Bindings.Current[device][name])
			if e then
				table.insert(inputs, e)
			end
		end
		CAS:BindAction(name, onAction, TOUCH[name] ~= nil, unpack(inputs))
		if TOUCH[name] then
			CAS:SetTitle(name, TOUCH[name])
		end
	end
end
bindAll()

local pending = false
Bindings.Changed:Connect(function()
	if not pending then                                     -- a full import changes many at once: bind once
		pending = true
		task.defer(function()
			pending = false
			releaseAll()
			bindAll()
		end)
	end
end)
player:GetAttributeChangedSignal("GameState"):Connect(function()
	if not playing() then
		releaseAll()
	end
end)
UIS.WindowFocusReleased:Connect(releaseAll)
player.CharacterAdded:Connect(function()
	blocking = false
	down = {}
end)
