-- AFTERSKY JumpFeel (LocalScript, StarterPlayerScripts): two small forgivenesses that make jumping feel right.
--   Late jump:  you can still jump for 0.12 s after running off an edge.
--   Early jump: a jump pressed up to 0.12 s before landing happens the moment you land.
local Players = game:GetService("Players")
local UIS = game:GetService("UserInputService")
local player = Players.LocalPlayer
local LATE, EARLY = 0.12, 0.12

local function onCharacter(character)
	local humanoid = character:WaitForChild("Humanoid")
	local leftGround, wanted, jumped = -1, -1, false
	humanoid.StateChanged:Connect(function(old, new)
		if new == Enum.HumanoidStateType.Jumping then
			jumped = true
		elseif new == Enum.HumanoidStateType.Freefall then
			leftGround = os.clock()
		elseif new == Enum.HumanoidStateType.Landed or new == Enum.HumanoidStateType.Running then
			jumped = false
			if os.clock() - wanted < EARLY then
				wanted = -1
				humanoid:ChangeState(Enum.HumanoidStateType.Jumping)
			end
		end
	end)
	local conn
	conn = UIS.JumpRequest:Connect(function()
		if not character.Parent then
			conn:Disconnect()
			return
		end
		if humanoid:GetState() ~= Enum.HumanoidStateType.Freefall then
			return
		end
		if not jumped and os.clock() - leftGround < LATE then
			jumped = true
			humanoid:ChangeState(Enum.HumanoidStateType.Jumping)
		else
			wanted = os.clock()
		end
	end)
end

player.CharacterAdded:Connect(onCharacter)
if player.Character then
	onCharacter(player.Character)
end
