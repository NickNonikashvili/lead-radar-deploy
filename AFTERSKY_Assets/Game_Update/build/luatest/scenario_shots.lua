--INCLUDE-SETUP
local cfg = require(loader.LoadingConfig)
cfg.Images = { KeyArt = "rbxassetid://0", KeyArt1 = "file:keyart1", KeyArt2 = "file:keyart2", KeyArt3 = "file:keyart3", KeyArt4 = "file:keyart4", KeyArt5 = "file:keyart5", KeyArt6 = "file:keyart6", Logo = "file:logo", Star = "file:star", Vignette = "rbxassetid://0" }
local P = { EntranceSeen = true, Level = 214, RaceName = "Starborn", StarName = "Joan of Arc", StarGrade = "Historical", CampfireName = "Lantern Square", PlayTime = 151200 }
MockRun(MockScript("Script", "AfterskyServer", SSS, "Server/AfterskyServer.server.lua"))
require(services.SessionService).GetProfile = function() return P end
MockPlayer:SetAttribute("FirstJoin", FIRST)
MockRun(loader)
MockRun(MockScript("LocalScript", "AfterskyBoot", ui, "Client/AfterskyBoot.client.lua"))
MockRun(MockScript("LocalScript", "InputController", ps, "Client/InputController.client.lua"))
local function act(name) MockActions[name].fn(name, Enum.UserInputState.Begin, { UserInputType = Enum.UserInputType.Keyboard }) MockAdvance(1) end
MockAdvance(3.2) MockDump(PRE .. "00_loading")
MockAdvance(7.4) MockDump(PRE .. "01_press_any_key")
key("Space") MockAdvance(3) MockDump(PRE .. "02_title")
if not FIRST then
	click("Settings", "AfterskyTitle") click("Graphics", "AfterskySettings") MockAdvance(1) MockDump(PRE .. "03_settings_graphics")
	click("Controls", "AfterskySettings") MockAdvance(1)
	MockDump(PRE .. "04_settings_controls")
	find("List", "ScrollingFrame", MockPlayerGui.AfterskySettings).CanvasPosition = Vector2.new(0, PRE == "" and 560 or 420) MockDump(PRE .. "05_settings_buttons")
	click("Accessibility", "AfterskySettings") MockAdvance(1) MockDump(PRE .. "06_settings_accessibility")
	click("Done", "AfterskySettings") click("News", "AfterskyTitle") MockAdvance(1) MockDump(PRE .. "07_whats_new") click("Back", "AfterskyNews")
	click("Codes", "AfterskyTitle") MockAdvance(1) MockDump(PRE .. "08_code") click("No", "AfterskyDialog")
	click("Play", "AfterskyTitle") MockAdvance(10)
	act("Pause") MockDump(PRE .. "09_pause", { AfterskyPause = true })
	click("Title", "AfterskyPause") MockAdvance(1) MockDump(PRE .. "10_question", { AfterskyPause = true, AfterskyDialog = true })
	click("No", "AfterskyDialog") click("Resume", "AfterskyPause")
	require(services.SessionService).OnDeath = function() return { By = "Ash Wolf", Level = 214, Dropped = 12850, Banked = 1240000, Campfire = "Lantern Square" } end
	MockPlayer.Character.Humanoid.Died:Fire() MockAdvance(4.5) MockDump(PRE .. "11_death", { AfterskyDeath = true })
	click("Rise", "AfterskyDeath") MockAdvance(1)
	local T, Theme = require(ui.Toasts), require(shared.Theme)
	T.Push({ Text = "Rare drop: Lantern Blade", Kind = "Good", Color = Theme.Rarity.Rare }) T.Push({ Text = "Ash Hide", Kind = "Info" }) T.Push({ Text = "Ash Hide", Kind = "Info" }) T.Push({ Text = "Level 215", Kind = "Info" })
	MockAdvance(0.5) MockDump(PRE .. "12_notices", { AfterskyToasts = true, AfterskyMenuButton = TOUCH })
end
print("shots done, " .. #ERRORS .. " errors " .. (ERRORS[1] or ""))
