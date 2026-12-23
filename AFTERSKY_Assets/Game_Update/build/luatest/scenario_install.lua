-- Install.lua: a clean place, a second run, a place with older scripts, and the base pack that must not overwrite anything
local S, bad, n = MockServices, 0, 0
local function check(w, ok, x) n = n + 1 if not ok then bad = bad + 1 print("FAILED: " .. w .. (x and (" (" .. tostring(x) .. ")") or "")) end end
local function mk(class, name, parent, source) local i = MockNewInstance(class) i.__props.Name = name if source then i.__props.Source = source end i.Parent = parent return i end
if not S.StarterPlayer then S.StarterPlayer = MockNewInstance("StarterPlayer") end
local sp = S.StarterPlayer local sps = mk("StarterPlayerScripts", "StarterPlayerScripts", sp) for _, n in ipairs({ "ServerStorage", "ReplicatedFirst" }) do if not S[n] then S[n] = MockNewInstance(n) end end
local quiet, realPrint = {}, print
local function install() print = function(...) table.insert(quiet, table.concat({ ... }, " ")) end MockRun(MockScript("LocalScript", "Install", S.ServerStorage, "Install.lua")) print = realPrint end
local function pack(name, v)
	local p = mk("Folder", name, S.Workspace)
	local sh = mk("Folder", "Shared", mk("Folder", "ReplicatedStorage", p)) mk("ModuleScript", "Theme", sh, "theme" .. v) mk("ModuleScript", "New" .. v, sh, "x")
	local pl = mk("Folder", "StarterPlayerScripts", p) mk("LocalScript", "InputController", pl, "input" .. v) mk("Folder", "Empty", pl)
	local l = mk("LocalScript", "AfterskyLoading", mk("Folder", "ReplicatedFirst", p), "loader" .. v) mk("ModuleScript", "LoadingConfig", l, "config" .. v)
end
local RS = S.ReplicatedStorage
pack("AFTERSKY_Update", "1") install()
check("scripts land in their services", RS.Shared.Theme.Source == "theme1" and sps.InputController.Source == "input1" and S.ReplicatedFirst.AfterskyLoading.LoadingConfig.Source == "config1")
check("the pack is cleaned up", S.Workspace:FindFirstChild("AFTERSKY_Update") == nil)
check("no backup when nothing was replaced", S.ServerStorage:FindFirstChild("AFTERSKY_Backup") == nil)
pack("AFTERSKY_Update", "2") install()
local b = S.ServerStorage:FindFirstChild("AFTERSKY_Backup")
check("new version in place", RS.Shared.Theme.Source == "theme2" and sps.InputController.Source == "input2" and #sps:GetChildren() == 2, #sps:GetChildren())
check("old version backed up with its place", b and b.Theme.Source == "theme1" and b.Theme:GetAttribute("WasAt") == "ReplicatedStorage/Shared/Theme" and b.AfterskyLoading.LoadingConfig.Source == "config1")
check("unrelated scripts untouched", RS.Shared.New1 ~= nil and RS.Shared.New2 ~= nil)
RS.Shared.Theme.__props.Source = "mine" pack("AFTERSKY_Base_v3", "3") install()
check("base pack never overwrites", RS.Shared.Theme.Source == "mine" and sps.InputController.Source == "input2" and RS.Shared.New3 ~= nil)
check("no duplicates", (function() local c = 0 for _, x in ipairs(RS.Shared:GetChildren()) do if x.Name == "Theme" then c = c + 1 end end return c == 1 end)())
print(n .. " installer checks, " .. bad .. " failed, " .. #ERRORS .. " script errors") for i = 1, math.min(#ERRORS, 4) do print("  ERROR " .. ERRORS[i]:sub(1, 300)) end
