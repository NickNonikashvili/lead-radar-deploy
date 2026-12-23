-- A whole play session: load, title, settings, play, pause, rebind, death, respawn, title again.
local S = MockServices
local RS, SSS, RF = S.ReplicatedStorage, S.ServerScriptService, S.ReplicatedFirst
local checks, bad = 0, 0
local function check(name, ok, extra)
	checks = checks + 1
	if not ok then bad = bad + 1 print("  FAIL  " .. name .. (extra and ("  -> " .. tostring(extra)) or "")) end
end
local function folder(name, parent) local f = MockNewInstance("Folder") f.__props.Name = name f.Parent = parent return f end
local shared = folder("Shared", RS)
for _, n in ipairs({ "Theme", "SettingsSchema", "Bindings", "GameInfo", "RealScale" }) do MockScript("ModuleScript", n, shared, "Shared/" .. n .. ".lua") end
local services = folder("Services", SSS)
for _, n in ipairs({ "SettingsService", "SessionService", "CodesService" }) do MockScript("ModuleScript", n, services, "Server/" .. n .. ".lua") end
local ps = folder("PlayerScripts", MockPlayer)
local pm = MockNewInstance("ModuleScript") pm.__props.Name = "PlayerModule"
CONTROLS = { on = true, Enable = function(s) s.on = true end, Disable = function(s) s.on = false end }
pm.__props.__fake = { GetControls = function() return CONTROLS end }
pm.Parent = ps
local ui = folder("AfterskyUI", ps)
for _, n in ipairs({ "UIKit", "SettingsClient", "GameFlow", "Dialog", "Toasts", "Transitions", "Pages", "SettingsMenu", "MainMenu", "PauseMenu", "DeathScreen", "Feel" }) do
	MockScript("ModuleScript", n, ui, "Client/" .. n .. ".lua")
end
local loader = MockScript("LocalScript", "AfterskyLoading", RF, "ReplicatedFirst/AfterskyLoading.client.lua")
MockScript("ModuleScript", "LoadingConfig", loader, "ReplicatedFirst/LoadingConfig.lua")
local hudGui = MockNewInstance("ScreenGui") hudGui.Parent = MockPlayerGui
S.CollectionService:AddTag(hudGui, "AfterskyHud")
local bloom = MockNewInstance("BloomEffect") bloom.Parent = S.Lighting
TOUCH = true MockCamera.__props.ViewportSize = Vector2.new(844, 390) MockServices.UserInputService.__props.PreferredInput = Enum.PreferredInput.Touch
S.UserInputService.__props.TouchEnabled = TOUCH

local function find(name, class, under)
	for _, d in ipairs((under or MockPlayerGui):GetDescendants()) do if d.Name == name and (not class or d:IsA(class)) then return d end end
end
local function click(name, screen)
	local under = screen and MockPlayerGui:FindFirstChild(screen) or MockPlayerGui
	local b = under and find(name, "GuiButton", under)
	check("button " .. name .. " exists", b ~= nil)
	if b then b.MouseEnter:Fire() b.MouseButton1Down:Fire() b.MouseButton1Up:Fire() b.Activated:Fire() b.MouseLeave:Fire() end
	MockAdvance(0.6)
	return b
end
local function key(code, uit)
	S.UserInputService.InputBegan:Fire({ KeyCode = Enum.KeyCode[code or "Unknown"], UserInputType = uit or Enum.UserInputType.Keyboard }, false)
	MockAdvance(0.4)
end
local function state() return MockPlayer:GetAttribute("GameState") end
local function sent(name) for i = #SENT, 1, -1 do if SENT[i][1] == name then return SENT[i] end end end

-- stand-ins for the animation pack's modules
local pack = folder("AFTERSKY_Animations", RS)
VFX, STOP, SFX = { Quality = 1, Shake = function(a) SHOOK = a end }, { OnLanded = function(fn) LANDED = fn end }, {}
for n, t in pairs({ PowerVFX = VFX, PowerHitstop = STOP, PowerSFX = SFX }) do local m = MockNewInstance("ModuleScript") m.__props.Name = n m.__props.__fake = t m.Parent = pack end

-- join
MockRun(MockScript("Script", "AfterskyServer", SSS, "Server/AfterskyServer.server.lua"))
MockRun(loader)
MockRun(MockScript("LocalScript", "AfterskyBoot", ui, "Client/AfterskyBoot.client.lua"))
MockRun(MockScript("LocalScript", "InputController", ps, "Client/InputController.client.lua"))
MockAdvance(8)
check("one character spawned", CHARACTERS == 1, CHARACTERS)
check("held still and safe on the loading screen", MockPlayer:GetAttribute("InMenu") == true and MockPlayer.Character.HumanoidRootPart.Anchored == true and MockPlayer.Character:FindFirstChild("AfterskyShield") ~= nil)
check("first join known", MockPlayer:GetAttribute("FirstJoin") == true)
check("no menu before a key", not MockPlayerGui:FindFirstChild("AfterskyTitle"))
key("Space")
MockAdvance(2)
check("title is open", MockPlayerGui:FindFirstChild("AfterskyTitle") ~= nil and state() == "Title", state())
check("HUD hidden on the title", hudGui.Enabled == false)
check("first timer sees Begin", find("Play", "GuiButton").Text == "Begin")
local n0 = #SENT
MockActions.Attack.fn("Attack", Enum.UserInputState.Begin, { UserInputType = Enum.UserInputType.MouseButton1 })
check("clicks on the title never reach combat", #SENT == n0)

-- settings from the title: every tab, every control
click("Settings", "AfterskyTitle")
check("settings open over the title", MockPlayerGui:FindFirstChild("AfterskySettings") and MockPlayerGui.AfterskySettings.DisplayOrder > MockPlayerGui.AfterskyTitle.DisplayOrder)
local Schema, Settings = require(shared.SettingsSchema), require(ui.SettingsClient)
local shown = 0
for _, t in ipairs(Schema.Tabs) do
	click(t.Id, "AfterskySettings")
	local list = find("List", "ScrollingFrame", MockPlayerGui.AfterskySettings)
	for _, r in ipairs(list:GetChildren()) do
		if r.Name == "Row" then
			shown = shown + 1
			for _, b in ipairs(r:GetDescendants()) do
				if b:IsA("GuiButton") and b.Name:sub(1, 3) ~= "Key" and b.Name:sub(1, 3) ~= "Pad" and b.Parent then b.Activated:Fire() MockAdvance(0.3) end
			end
		end
	end
	MockAdvance(0.5)
end
check("every page has rows", shown > 40, shown)
for id, item in pairs(Schema.ById) do check("value legal: " .. id, Schema.Clean(id, Settings.Get(id)) == Settings.Get(id), Settings.Get(id)) end
-- quality levels
Settings.Set("GraphicsPreset", "Low")
check("Low turns shadows off", S.Lighting.GlobalShadows == false and Settings.Get("OthersEffects") == "Minimal" and bloom.Enabled == false)
check("level stays selected", Settings.Get("GraphicsPreset") == "Low", Settings.Get("GraphicsPreset"))
Settings.Set("Shadows", true)
check("own choice makes it Custom", Settings.Get("GraphicsPreset") == "Custom")
Settings.Set("MasterVolume", 1000)
check("too big is clamped", Settings.Get("MasterVolume") == 100)
Settings.Set("MasterVolume", "loud") Settings.Set("Nonsense", 5)
check("nonsense is ignored", Settings.Get("MasterVolume") == 100)
S.UserInputService.WindowFocusReleased:Fire()
check("mute in background", Settings.Get("MuteUnfocused") == false or S.SoundService.Master.Volume == 0)
S.UserInputService.WindowFocused:Fire()
check("sound back", S.SoundService.Master.Volume == 1)
Settings.Set("BlockMode", "Hold")
Settings.Set("ReduceMotion", "Off")
MockAdvance(4)
-- rebinding: Dash to X swaps with Move 2; Escape cancels; W is refused
local B = require(shared.Bindings)
click("Controls", "AfterskySettings")
click("KeyDash", "AfterskySettings") key("X")
check("Dash is now X", B.Current.Key.Dash == "X", B.Current.Key.Dash)
check("Move 2 got Q", B.Current.Key.MoveX == "Q", B.Current.Key.MoveX)
click("KeyDash", "AfterskySettings") key("Escape")
check("Escape cancels", B.Current.Key.Dash == "X")
click("KeyDash", "AfterskySettings") key("W")
check("W is refused", B.Current.Key.Dash == "X")
local hasX = false
for _, e in ipairs(MockActions.Dash.inputs) do if e == Enum.KeyCode.X then hasX = true end end
check("input controller follows", hasX)
MockAdvance(4)
local Service = require(services.SettingsService)
check("saved on the server", Service.Load(MockPlayer).Bindings and Service.Load(MockPlayer).Bindings.Key.Dash == "X")
check("saved values", Service.Load(MockPlayer).GraphicsPreset == "Custom", Service.Load(MockPlayer).GraphicsPreset)
click("Reset", "AfterskySettings") click("Yes", "AfterskyDialog")
check("reset puts keys back", B.Current.Key.Dash == "Q" and B.Current.Key.MoveX == "X")
click("Done", "AfterskySettings")
check("settings closed", not MockPlayerGui:FindFirstChild("AfterskySettings"))
-- pages and codes
click("News", "AfterskyTitle") check("news open", MockPlayerGui:FindFirstChild("AfterskyNews")) click("Back", "AfterskyNews")
click("Credits", "AfterskyTitle") check("credits open", MockPlayerGui:FindFirstChild("AfterskyCredits")) click("Back", "AfterskyCredits")
click("Invite", "AfterskyTitle") check("invite asked", INVITED == true)
local Codes, gifts = require(services.CodesService), 0
Codes.Codes.WAKEUP = { Ends = os.time() + 1000, Text = "500 Star Dust", Give = function() gifts = gifts + 1 end }
Codes.Codes.OLD = { Ends = os.time() - 1000, Text = "nothing", Give = function() gifts = gifts + 100 end }
for _, t in ipairs({ "wake up", "WAKEUP", "old", "nope" }) do
	click("Codes", "AfterskyTitle")
	find("Entry", "TextBox").Text = t
	click("Yes", "AfterskyDialog")
end
check("a code pays exactly once", gifts == 1, gifts)
click("Codes", "AfterskyTitle") click("No", "AfterskyDialog")
check("too many tries stops", (function() for _ = 1, 8 do Codes.Redeem(MockPlayer, "zz") end local _, m = Codes.Redeem(MockPlayer, "zz") return m:find("Too many") end)())

-- begin
click("Play", "AfterskyTitle") click("Play", "AfterskyTitle")
MockAdvance(12)
check("playing", state() == "Play", state())
check("title gone", not MockPlayerGui:FindFirstChild("AfterskyTitle"))
check("loader gone", not MockPlayerGui:FindFirstChild("AfterskyLoading"))
check("character free", MockPlayer:GetAttribute("InMenu") == false and MockPlayer.Character.HumanoidRootPart.Anchored == false)
check("controls on, HUD on", CONTROLS.on == true and hudGui.Enabled == true)
check("spawn protection ends", MockPlayer.Character:FindFirstChild("AfterskyShield") == nil or MockPlayer:GetAttribute("Protected") == true)
MockAdvance(11)
check("shield gone", MockPlayer.Character:FindFirstChild("AfterskyShield") == nil)

-- combat input
local function act(name, st, uit) MockActions[name].fn(name, Enum.UserInputState[st], { UserInputType = uit or Enum.UserInputType.Keyboard }) end
act("MoveC", "Begin") check("move down", sent("Action")[2] == "Move" and sent("Action")[3].State == "down")
act("MoveC", "End") check("move up", sent("Action")[3].State == "up")
act("Block", "Begin") check("guard up", sent("Action")[2] == "Block" and sent("Action")[3] == true)
S.UserInputService.WindowFocusReleased:Fire() check("guard drops when the window loses focus", sent("Action")[3] == false)
S.UserInputService.WindowFocused:Fire()
Settings.Set("BlockMode", "Toggle")
act("Block", "Begin") act("Block", "End") check("toggle keeps the guard", sent("Action")[2] == "Block" and sent("Action")[3] == true)

-- feel: settings reach the effects, numbers merge and obey the setting, vibration only for you
Settings.Set("ReduceMotion", "Off") Settings.Set("CameraShake", 40) Settings.Set("EffectsDetail", "Full") Settings.Set("OthersEffects", "Minimal") Settings.Set("ReduceFlashes", true)
Settings.Set("CameraDistance", 20) check("camera distance moves the camera", MockPlayer.CameraMinZoomDistance == 20) MockAdvance(0.2) check("zoom is free again", MockPlayer.CameraMinZoomDistance == 0.5 and MockPlayer.CameraMaxZoomDistance == 40)
check("effects follow the settings", math.abs(VFX.ShakeScale - 0.4) < 1e-9 and VFX.OthersQuality == 0.25 and VFX.Quality == 1 and VFX.FlashScale == 0.25)
check("impact sounds use the Effects group", SFX.SoundGroup and SFX.SoundGroup.Name == "Effects")
Settings.Set("ReduceMotion", "On") check("reduced motion stops all shake", VFX.ShakeScale == 0) Settings.Set("ReduceMotion", "Off")
Settings.Set("DamageNumbers", "Mine")
local foe = MockNewInstance("Model") local fp = MockNewInstance("Part") fp.__props.Name = "HumanoidRootPart" fp.__props.Size = Vector3.new(2, 2, 1) fp.Parent = foe
local function numbers() local l = {} for _, d in ipairs(MockPlayerGui:GetChildren()) do if d.Name == "AfterskyDamage" and d.Enabled then table.insert(l, find("Text", "TextLabel", d).Text) end end return l end
RS.Remotes.DamageShown:FireClient(MockPlayer, foe, 100, "Normal", true) RS.Remotes.DamageShown:FireClient(MockPlayer, foe, 150, "Normal", true)
RS.Remotes.DamageShown:FireClient(MockPlayer, foe, 999, "Normal", false)
check("fast hits add up, others' are hidden", #numbers() == 1 and numbers()[1] == "250", table.concat(numbers(), "|"))
for _ = 1, 60 do RS.Remotes.DamageShown:FireClient(MockPlayer, foe, 5, "Crit", true) MockAdvance(0.3) end
check("never too many numbers", #numbers() <= 24, #numbers()) MockAdvance(2) check("numbers clear", #numbers() == 0, #numbers())
LANDED(foe, { foe }, "Ultimate") check("no vibration for other people's hits", VIBRATED == nil) LANDED(foe, { MockPlayer.Character }, "Heavy") check("vibration when you are hit", VIBRATED == 0.75, VIBRATED)
-- jump forgiveness
MockRun(MockScript("LocalScript", "JumpFeel", ps, "Client/JumpFeel.client.lua"))
local hum, FF, J = MockPlayer.Character.Humanoid, Enum.HumanoidStateType.Freefall, S.UserInputService.JumpRequest
local function jumps() local n = 0 for _, x in ipairs(STATES) do if x == "Jumping" then n = n + 1 end end return n end
hum:ChangeState(FF) MockAdvance(0.08) J:Fire() check("late jump works", jumps() == 1, jumps())
hum:ChangeState(FF) J:Fire() check("no free double jump", jumps() == 1, jumps())
hum:ChangeState(Enum.HumanoidStateType.Landed) check("early jump works", jumps() == 2, jumps())
hum:ChangeState(FF) J:Fire() MockAdvance(0.5) hum:ChangeState(Enum.HumanoidStateType.Landed) check("old presses are forgotten", jumps() == 2, jumps())
hum:ChangeState(Enum.HumanoidStateType.Running) hum:ChangeState(FF) MockAdvance(0.3) J:Fire() check("too late is too late", jumps() == 2, jumps())
MockAdvance(1)

-- pause: guard drops, no combat, server untouched
act("Pause", "Begin") MockAdvance(0.5)
check("paused", state() == "Menu" and MockPlayerGui:FindFirstChild("AfterskyPause") ~= nil, state())
check("guard dropped on pause", sent("Action")[3] == false)
check("HUD and controls off", hudGui.Enabled == false and CONTROLS.on == false)
click("Settings", "AfterskyPause") check("settings over pause", MockPlayerGui.AfterskySettings.DisplayOrder > MockPlayerGui.AfterskyPause.DisplayOrder)
act("Pause", "Begin") MockAdvance(0.4) check("pause key does nothing under settings", state() == "Menu")
click("Done", "AfterskySettings") click("Resume", "AfterskyPause")
check("back to play", state() == "Play" and CONTROLS.on)
-- hold View for pause, tap for bag
local bag = 0
RS.ClientEvents.OpenBag.Event:Connect(function() bag = bag + 1 end)
act("Bag", "Begin", Enum.UserInputType.Gamepad1) MockAdvance(0.1) act("Bag", "End", Enum.UserInputType.Gamepad1)
check("tap View opens the bag", bag == 1 and state() == "Play")
act("Bag", "Begin", Enum.UserInputType.Gamepad1) MockAdvance(0.6) act("Bag", "End", Enum.UserInputType.Gamepad1)
check("hold View pauses", bag == 1 and state() == "Menu", state())

-- death while paused
local Session = require(services.SessionService)
Session.OnDeath = function() return { By = "Ash Wolf", Level = 14, Dropped = 1250, Banked = 40000, Campfire = "Lantern Square" } end
MockPlayer.Character.Humanoid.Died:Fire() MockPlayer.Character.Humanoid.Died:Fire()
MockAdvance(1)
check("death closes the menu", state() == "Dead" and not MockPlayerGui:FindFirstChild("AfterskyPause"), state())
check("one death screen", (function() local n = 0 for _, g in ipairs(MockPlayerGui:GetChildren()) do if g.Name == "AfterskyDeath" then n = n + 1 end end return n end)() == 1)
RS.Remotes.Respawn:FireServer() check("server refuses an early respawn", CHARACTERS == 1, CHARACTERS)
MockAdvance(3)
click("Rise", "AfterskyDeath") MockAdvance(1)
check("respawned once", CHARACTERS == 2 and state() == "Play", CHARACTERS .. " " .. state())
check("protected after respawn", MockPlayer.Character:FindFirstChild("AfterskyShield") ~= nil)
Session.EndProtection(MockPlayer) check("attacking ends protection", MockPlayer.Character:FindFirstChild("AfterskyShield") == nil)
MockPlayer.Character.Humanoid.Died:Fire() MockAdvance(25)
check("rises alone after 20 s", CHARACTERS == 3 and state() == "Play", CHARACTERS .. " " .. state())

-- notices: at most three, same text counts up, held back in scenes
local Toasts = require(ui.Toasts)
for _ = 1, 3 do Toasts.Push("Saved") end
for i = 1, 6 do Toasts.Push({ Text = "Item " .. i, Kind = "Good" }) end
local function toasts() local n = 0 for _, d in ipairs(MockPlayerGui.AfterskyToasts:GetDescendants()) do if d.Name == "Toast" then n = n + 1 end end return n end
check("three notices at most", toasts() == 3, toasts())
MockAdvance(15) check("notices clear", toasts() == 0, toasts())
MockPlayer:SetAttribute("HoldToasts", true) Toasts.Push("Later") check("held in a scene", toasts() == 0)
MockPlayer:SetAttribute("HoldToasts", false) check("shown after", toasts() == 1)

-- title: refused in a fight, allowed after
MockPlayer:SetAttribute("InCombat", true)
act("Pause", "Begin") MockAdvance(0.5) click("Title", "AfterskyPause")
check("no way out of a fight", state() == "Menu" and not MockPlayerGui:FindFirstChild("AfterskyDialog"))
check("the server refuses too", RS.Remotes.ReturnToTitle:InvokeServer() == false)
MockPlayer:SetAttribute("InCombat", false)
click("Title", "AfterskyPause") click("Yes", "AfterskyDialog") MockAdvance(3)
check("title again", state() == "Title" and MockPlayer:GetAttribute("InMenu") == true, state())
check("returning player sees Continue", find("Play", "GuiButton", MockPlayerGui.AfterskyTitle).Text == "Continue")
check("traveler card", find("Traveler", nil, MockPlayerGui.AfterskyTitle) ~= nil)
click("Play", "AfterskyTitle") MockAdvance(3)
check("play again", state() == "Play" and MockPlayer:GetAttribute("InMenu") == false and hudGui.Enabled, state())
-- stuck
act("Pause", "Begin") MockAdvance(0.5) click("Stuck", "AfterskyPause") click("Yes", "AfterskyDialog") MockAdvance(6)
check("unstuck protects", MockPlayer:GetAttribute("Protected") == true)
-- leftovers
for _, g in ipairs(MockPlayerGui:GetChildren()) do
	check("no screen left behind: " .. g.Name, g == hudGui or g.Name == "AfterskyToasts" or g.Name == "AfterskyDamage" or g.Name == "AfterskyMenuButton")
end
local K = require(ui.UIKit)
MockPlayer:SetAttribute("S_NumberStyle", "Short")
check("short numbers", K.Number(12500) == "12.5K" and K.Number(1000000) == "1M" and K.Number(999) == "999", K.Number(12500))
MockPlayer:SetAttribute("S_NumberStyle", "Full") check("full numbers", K.Number(1234567) == "1,234,567" and K.Number(100) == "100", K.Number(1234567))
print(checks .. " checks, " .. bad .. " failed, " .. #ERRORS .. " script errors, " .. #WARNINGS .. " warnings" .. (TOUCH and " (touch)" or ""))
for i = 1, math.min(#ERRORS, 8) do print("  ERROR " .. ERRORS[i]:sub(1, 420)) end
for i = 1, math.min(#WARNINGS, 12) do print("  warn  " .. WARNINGS[i]:sub(1, 200)) end
