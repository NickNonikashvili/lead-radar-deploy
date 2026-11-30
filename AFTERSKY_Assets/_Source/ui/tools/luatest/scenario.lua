-- Scenario driven by run.js
local root = MockBuildTree({ __MODULES__ })
local ok, err = pcall(MockRunScript, "AFTERSKY_UI.client.lua", root)
if not ok then table.insert(ERRORS, "BOOT: " .. tostring(err)) end
local Router = require(root.Router)
local HUD = require(root.HUD)
local Input = require(root.Input)
local D = require(root.DataProvider)
local CH = require(root.ControlHints)
local function beat(n) for _ = 1, n or 5 do MockHeartbeat:Fire(0.016) end end
local function runDelayed()
	local list = MockDelayed
	MockDelayed = {}
	for _, d in ipairs(list) do local ok2, e = pcall(d.fn, table.unpack(d.args)) if not ok2 then table.insert(ERRORS, "delay: " .. tostring(e)) end end
end
local function key(code, uit)
	MockUIS.began:Fire({ KeyCode = code or Enum.KeyCode.Unknown, UserInputType = uit or Enum.UserInputType.Keyboard }, false)
	MockUIS.ended:Fire({ KeyCode = code or Enum.KeyCode.Unknown, UserInputType = uit or Enum.UserInputType.Keyboard }, false)
end
local function pressAll(limit)
	local list = {}
	for _, d in ipairs(MockPlayerGui:GetDescendants()) do
		if d:IsA("GuiButton") then table.insert(list, d) end
	end
	local n = 0
	for _, b in ipairs(list) do
		if n >= (limit or 400) then break end
		n = n + 1
		b.MouseEnter:Fire()
		b.SelectionGained:Fire()
		b.Activated:Fire({}, 1)
		b.MouseLeave:Fire()
		b.SelectionLost:Fire()
		b.InputBegan:Fire({ UserInputType = Enum.UserInputType.Touch })
		b.InputEnded:Fire({ UserInputType = Enum.UserInputType.Touch })
		b.MouseButton2Click:Fire()
	end
	return n
end
local counts = {}
beat(10)
runDelayed()
for _, mode in ipairs({ { "KeyboardMouse", Enum.UserInputType.Keyboard }, { "Gamepad", Enum.UserInputType.Gamepad1 }, { "Touch", Enum.UserInputType.Touch } }) do
	MockUIS.last:Fire(mode[2])
	assert(Input.Mode == mode[1], "mode switch to " .. mode[1] .. " got " .. tostring(Input.Mode))
	beat(3)
	-- HUD keys
	for _, c in ipairs({ "One", "Two", "Three", "Four", "Z", "X", "C", "V", "F", "H", "DPadUp", "ButtonY" }) do key(Enum.KeyCode[c]) end
	for _ = 1, 8 do key(nil, Enum.UserInputType.MouseButton1) beat(1) end
	beat(80)
	CH:Set("Test", { action = "Talk", keycode = Enum.KeyCode.E, gamepad = Enum.KeyCode.ButtonX, touch = "t_interact" }, { title = "Nearby", essential = true })
	CH:SetPrompt(MockNewInstance("Part"), { verb = "Talk", target = "The Collector" })
	CH:Clear("Test")
	CH:ClearPrompt()
	counts[mode[1] .. "_hud"] = pressAll(60)
	print("hud ok " .. mode[1] .. " errors so far " .. #ERRORS)
	for _, id in ipairs(Router.Order) do
		Router.Open(id)
		beat(2)
		counts[mode[1] .. "_" .. id] = pressAll(PRESS or 40)
		print("  menu " .. id .. " errors so far " .. #ERRORS)
		beat(2)
	end
	-- menu keys through ContextActionService
	for name, a in pairs(MockActions) do
		local ok3, e3 = pcall(a.fn, name, Enum.UserInputState.Begin, {})
		if not ok3 then table.insert(ERRORS, "action " .. name .. ": " .. tostring(e3)) end
	end
	Router.Close()
	Router.OpenWheel()
	pressAll(50)
	Router.Close()
	runDelayed()
end
-- settings round-trip
D.SetSetting("ControlHints", false)
D.SetSetting("BigNumbers", "Full")
D.SetSetting("HintGlyphs", "Gamepad")
D.SetSetting("HudScale", 1.3)
D.SetSetting("ControlHints", true)
D.SetSetting("HintGlyphs", "Auto")
beat(5)
-- NumberFormat spot checks
local NF = require(root.NumberFormat)
local checks = { { NF.short(12500), "12.5K" }, { NF.short(3400000), "3.4M" }, { NF.short(482690), "482.6K" }, { NF.short(999999999), "999.9M" }, { NF.short(1.2e9), "1.2B" }, { NF.short(4.5e12), "4.5T" }, { NF.short(7.25e15), "7.2Qa" }, { NF.commas(1284), "1,284" }, { NF.short(999), "999" }, { NF.short(1000), "1K" }, { NF.percent(0.0712), "7.1%" }, { NF.clock(1300), "21:40" } }
for _, c in ipairs(checks) do if c[1] ~= c[2] then table.insert(ERRORS, "NumberFormat: got " .. tostring(c[1]) .. " want " .. c[2]) end end
local total = 0
for _, v in pairs(counts) do total = total + v end
print("buttons pressed: " .. total)
local seen, uniq = {}, {}
for _, e in ipairs(ERRORS) do if not seen[e] then seen[e] = true table.insert(uniq, e) end end
print("errors: " .. #uniq .. " unique (" .. #ERRORS .. " total)")
for i, e in ipairs(uniq) do if i <= 60 then print("  " .. e) end end
