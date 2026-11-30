--[[
	AFTERSKY InstallAnimations (Script, Disabled by default) - plugin-free.

	Builds a KeyframeSequence for EVERY animation in AFTERSKY_Animations.AnimationIndex and saves them into
	ServerStorage.RBX_ANIMSAVES/<RigName>, where the Animation Editor's "Load" menu (and "Publish to Roblox")
	can see them.

	HOW TO RUN (edit mode, so the result is saved with the place):
	  1. Drag AFTERSKY_Animations.rbxmx into Studio and put the folder in ReplicatedStorage.
	  2. Avatar tab > Rig Builder > R15 Block Rig; rename the rig in Workspace to "AFTERSKY_Rig" (or change
	     RIG_NAME below).
	  3. Select this Script, copy ALL of its source, paste it into View > Command Bar, press Enter.
	     (One-liner alternative:
	      require(game.ReplicatedStorage.AFTERSKY_Animations.AnimationBuilder).InstallAll({RigName="AFTERSKY_Rig"}) )
	  4. Animation Editor > select the rig > ... > Load > pick an animation > Publish to Roblox.

	As a one-off Script (Play/Run mode): move it to ServerScriptService and enable it. That run cannot save
	into the edit-mode place, so use it with REGISTER = true for in-Studio testing: every animation gets an
	Animation object (AnimationId = active://...) under AFTERSKY_Animations.RegisteredAnimations.
]]

local RIG_NAME = "AFTERSKY_Rig"
local REGISTER = false          -- also register temporary active:// ids (Studio testing)
local GROUPS = nil              -- e.g. { "Locomotion", "Weapons/Sword" } to install a subset
local REPLACE = true            -- overwrite saves with the same name

local function findRoot()
	local ok, here = pcall(function()
		return script
	end)
	if ok and here and here.Parent and here.Parent:FindFirstChild("AnimationBuilder") then
		return here.Parent
	end
	for _, service in ipairs({ game:GetService("ReplicatedStorage"), game:GetService("ServerStorage"), workspace }) do
		local found = service:FindFirstChild("AFTERSKY_Animations", true)
		if found and found:FindFirstChild("AnimationBuilder") then
			return found
		end
	end
	return nil
end

local root = findRoot()
if not root then
	error("InstallAnimations: put the AFTERSKY_Animations folder in ReplicatedStorage first")
end

local Builder = require(root:WaitForChild("AnimationBuilder"))
local isRunning = game:GetService("RunService"):IsRunning()
local started = os.clock()
local result = Builder.InstallAll({
	Root = root,
	RigName = RIG_NAME,
	Register = REGISTER or isRunning,
	SaveToAnimSaves = true,
	Groups = GROUPS,
	Replace = REPLACE,
	Yield = isRunning,
})
print(("[AFTERSKY] InstallAnimations: %d KeyframeSequences built into ServerStorage.RBX_ANIMSAVES.%s, %d failed (%.1f s)")
	:format(result.built, RIG_NAME, result.failed, os.clock() - started))
if isRunning then
	print("[AFTERSKY] Running in Play/Run mode: saves are discarded when you stop; registered test animations are in "
		.. root:GetFullName() .. ".RegisteredAnimations")
end
