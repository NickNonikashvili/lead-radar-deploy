-- AFTERSKY Install: moves an imported script pack to its services. Run once per pack in Studio's command bar, Edit mode.
-- 1. File > Save to Roblox (so there is a version to go back to).
-- 2. Drag AFTERSKY_Update.rbxmx into Workspace.   3. Paste this whole file in the command bar and press Enter.
--    If your command bar only takes one line: put this in a ModuleScript, ServerStorage.Install, and run
--    require(game.ServerStorage.Install)
-- Nothing is deleted: a script that gets replaced goes to ServerStorage.AFTERSKY_Backup, where it can't run.
-- For AFTERSKY_Base_v3.rbxmx, scripts you already have are kept and the pack's copy goes to the backup instead.
local PACKS = { AFTERSKY_Base_v3 = "keep", AFTERSKY_Update = "replace" }
local starter = game:GetService("StarterPlayer"):FindFirstChildOfClass("StarterPlayerScripts")
local storage = game:GetService("ServerStorage")
local function target(name)
	return name == "StarterPlayerScripts" and starter or game:GetService(name)
end
local counts = { new = 0, same = 0, replaced = 0, kept = 0 }
local backup

local function park(inst, path)
	if not backup then
		backup = Instance.new("Folder")
		backup.Name = "AFTERSKY_Backup"
		backup.Parent = storage
	end
	inst:SetAttribute("WasAt", path)
	inst.Parent = backup
end

local function sameSource(a, b)
	local ok, same = pcall(function()
		return a.ClassName == b.ClassName and a.Source == b.Source
	end)
	return ok and same and #b:GetChildren() == 0
end

local function merge(from, to, path, mode)
	for _, new in ipairs(from:GetChildren()) do
		local here = path .. "/" .. new.Name
		local old = to:FindFirstChild(new.Name)
		if old and new:IsA("Folder") then
			merge(new, old, here, mode)
			new:Destroy()
		elseif not old then
			counts.new = counts.new + 1
			new.Parent = to
		elseif sameSource(old, new) then
			counts.same = counts.same + 1
			new:Destroy()
		elseif mode == "keep" then
			counts.kept = counts.kept + 1
			print("kept yours:", here)
			park(new, here .. " (pack copy)")
		else
			counts.replaced = counts.replaced + 1
			print("replaced:", here, "- copy your own changes and image or sound ids across from the backup")
			park(old, here)
			new.Parent = to
		end
	end
end

local found = false
for _, name in ipairs({ "AFTERSKY_Base_v3", "AFTERSKY_Update" }) do
	local pack = workspace:FindFirstChild(name)
	if pack then
		found = true
		for _, service in ipairs(pack:GetChildren()) do
			merge(service, target(service.Name), service.Name, PACKS[name])
		end
		pack:Destroy()
	end
end
if found then
	print(("AFTERSKY installed: %d new, %d replaced, %d kept, %d already there"):format(counts.new, counts.replaced, counts.kept, counts.same))
else
	warn("Drag the .rbxmx file into Workspace first.")
end
return true
