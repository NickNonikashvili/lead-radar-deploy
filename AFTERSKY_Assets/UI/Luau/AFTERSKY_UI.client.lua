--[[
	AFTERSKY UI · bootstrap (LocalScript)
	Drag the AFTERSKY_UI model into StarterPlayer > StarterPlayerScripts (or StarterGui) and press Play.
	With the mock DataProvider it runs on an empty Baseplate:
	  - the HUD, menu bar and control hints appear (Movement hints)
	  - press 1-4, Z X C V, F, H (or D-pad / L2 + face buttons / Y on a pad, or tap the touch arcs) to see cooldown sweeps
	  - click / R1 to "draw your weapon": Combat hints, a target frame, posture building to Exposed
	  - walk to the glowing post next to you: an Interact prompt and a "Nearby" hint appear
	  - I P K N Y J B U O open the menus (gamepad: Select opens the menu wheel)
	Set DEMO = false once DataProvider is hooked to real data.
]]

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local StarterGui = game:GetService("StarterGui")
local UserInputService = game:GetService("UserInputService")
local Workspace = game:GetService("Workspace")

local root = script
local Theme = require(root.Theme)
local Util = require(root.Util)
local NumberFormat = require(root.NumberFormat)
local Input = require(root.Input)
local DataProvider = require(root.DataProvider)
local ControlHints = require(root.ControlHints)
local HUD = require(root.HUD)
local Router = require(root.Router)

local Menus = root.Menus
local menus = {
	stats = require(Menus.StatsMenu),
	skills = require(Menus.SkillTreeMenu),
	shop = require(Menus.StarShopMenu),
	inventory = require(Menus.InventoryMenu),
	constellations = require(Menus.ConstellationsMenu),
	titles = require(Menus.TitlesMenu),
	journal = require(Menus.JournalMenu),
	forge = require(Menus.ForgeMenu),
	settings = require(Menus.SettingsMenu),
}

local DEMO = DataProvider.IsMock

-- the custom hotbar and bars replace Roblox's backpack and health bar
pcall(function()
	StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.Backpack, false)
	StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.Health, false)
end)

local ctx = { DataProvider = DataProvider, Theme = Theme, Util = Util, NumberFormat = NumberFormat, Input = Input, ControlHints = ControlHints }
ctx.Toast = function(text, ok)
	if ctx.Router then
		ctx.Router.Toast(text, ok)
	end
end

Input.Start()
HUD.Start(ctx)
ctx.HUD = HUD
Router.Start(ctx, menus)

-- ------------------------------------------------------------------ default hint contexts
local function setMovementHints()
	ControlHints:Clear("Combat")
	ControlHints:Set("Movement", {
		{ id = "Sprint" }, { id = "Jump" }, { id = "Slide" }, { id = "Grapple" }, { id = "DrawWeapon" },
	}, { title = "Movement", priority = 10 })
end

local function setCombatHints(exposed)
	ControlHints:Clear("Movement")
	local list = {}
	if exposed then
		table.insert(list, { action = "Exposed: next hit is critical", id = "Heavy", highlight = true, sub = "" })
	end
	for _, id in ipairs({ "LightAttack", "Heavy", "Block", "Sidestep", "Grab", "LockOn", "Flask" }) do
		table.insert(list, { id = id })
	end
	ControlHints:Set("Combat", list, { title = "Combat", priority = 50 })
	if exposed then
		ControlHints:Set("Exposed", { action = "Exposed: next hit is critical", id = "Heavy", highlight = true }, { title = "Target", priority = 90, essential = true })
	else
		ControlHints:Clear("Exposed")
	end
end

setMovementHints()

-- ------------------------------------------------------------------ hotbar input -> cooldowns (DEMO)
-- In the real game the combat client calls HUD.StartCooldown(key, seconds) when the server confirms a cast.
local SKILL_CD = { ["1"] = 6, ["2"] = 9, ["3"] = 12, ["4"] = 24 }
local function powerCooldown(key)
	local cons = DataProvider.Get("Constellations")
	local kit = cons.Powers[cons.Channeled] or {}
	for _, p in ipairs(kit) do
		if p.Key == key then
			return p.Cooldown
		end
	end
	return nil
end

local combat = { drawn = false, lastAction = 0, posture = 0, targetHp = 1 }

local function useSlot(key)
	if not DEMO then
		return
	end
	if not HUD.Hotbar:IsReady(key) then
		return
	end
	if key == "F" then
		local cons = DataProvider.Get("Constellations")
		local kit = cons.Powers[cons.Channeled] or {}
		if not kit.Ultimate then
			ctx.Toast("Only God Tier and ??? constellations have an ultimate", false)
			return
		end
		if cons.Resonance < 1 then
			ctx.Toast(string.format("Resonance %d%%: land hits and parries to charge your ultimate", math.floor(cons.Resonance * 100)))
			return
		end
		cons.Resonance = 0
		DataProvider.Notify("Constellations")
		return
	end
	if key == "Flask" then
		local hb = DataProvider.Get("Hotbar")
		if hb.Flask.Charges <= 0 then
			return
		end
		hb.Flask.Charges = hb.Flask.Charges - 1
		local v = DataProvider.Get("Vitals")
		DataProvider.SetVitals({ Health = math.min(v.MaxHealth, v.Health + v.MaxHealth * 0.35) })
		DataProvider.Notify("Constellations")
		HUD.StartCooldown("Flask", 3)
		return
	end
	local cd = SKILL_CD[key] or powerCooldown(key)
	if cd then
		HUD.StartCooldown(key, cd)
	end
end

local KEYMAP = {
	[Enum.KeyCode.One] = "1", [Enum.KeyCode.Two] = "2", [Enum.KeyCode.Three] = "3", [Enum.KeyCode.Four] = "4",
	[Enum.KeyCode.Z] = "Z", [Enum.KeyCode.X] = "X", [Enum.KeyCode.C] = "C", [Enum.KeyCode.V] = "V",
	[Enum.KeyCode.F] = "F", [Enum.KeyCode.H] = "Flask",
	[Enum.KeyCode.DPadUp] = "Z", [Enum.KeyCode.DPadRight] = "X", [Enum.KeyCode.DPadDown] = "C", [Enum.KeyCode.DPadLeft] = "V",
}
local PAD_SKILL = { [Enum.KeyCode.ButtonX] = "1", [Enum.KeyCode.ButtonY] = "2", [Enum.KeyCode.ButtonB] = "3", [Enum.KeyCode.ButtonA] = "4" }

local target = nil
local function lightAttack()
	if not DEMO then
		return
	end
	combat.lastAction = os.clock()
	if not combat.drawn then
		combat.drawn = true
		local v = DataProvider.Get("Vitals")
		v.WeaponDrawn = true
		target = { Name = "Hollowed Scavenger", Level = DataProvider.Get("Player").Level, Tag = "Rift-scaled", Health = 1, Posture = 0, Exposed = false }
		DataProvider.SetTarget(target)
		setCombatHints(false)
		return
	end
	local crit = target.Exposed
	local dmg = math.floor((crit and 18512 or 4207) * (0.9 + math.random() * 0.2))
	local cam = Workspace.CurrentCamera
	HUD.ShowDamage(Vector2.new(cam.ViewportSize.X * 0.55, cam.ViewportSize.Y * 0.5), dmg, crit)
	target.Health = math.max(0, target.Health - (crit and 0.25 or 0.07))
	if crit then
		target.Exposed = false
		target.Posture = 0
	else
		target.Posture = math.min(1, target.Posture + 0.22)
		target.Exposed = target.Posture >= 1
	end
	local cons = DataProvider.Get("Constellations")
	cons.Resonance = math.min(1, cons.Resonance + 0.04)
	HUD.Hotbar:SetCharge(cons.Resonance)
	if target.Health <= 0 then
		DataProvider.PushLoot({ Text = "+ " .. NumberFormat.commas(1412), Sub = "Star Dust", Icon = "stardust", Color = "StarDust" })
		DataProvider.PushLoot({ Text = "Glassedge", Sub = "Rare \194\183 Lv 1,280", Rarity = "Rare" })
		DataProvider.PushLoot({ Text = "+ 168.3K XP", Color = "Lantern" })
		local cur = DataProvider.Get("Currency")
		cur.Carried = cur.Carried + 1412
		DataProvider.Notify("Currency")
		target = { Name = "Hollowed Husk", Level = 1280, Tag = "Rift-scaled", Health = 1, Posture = 0, Exposed = false }
	end
	DataProvider.SetTarget(target)
	setCombatHints(target.Exposed)
end

local skillLayer = false
UserInputService.InputBegan:Connect(function(io, processed)
	if processed or Router.IsOpen() then
		return
	end
	if io.KeyCode == Enum.KeyCode.ButtonL2 then
		skillLayer = true
		return
	end
	if skillLayer and PAD_SKILL[io.KeyCode] then
		useSlot(PAD_SKILL[io.KeyCode])
		return
	end
	if skillLayer and io.KeyCode == Enum.KeyCode.ButtonR1 then
		useSlot("Flask")
		return
	end
	if io.KeyCode == Enum.KeyCode.ButtonY then
		useSlot("F")
		return
	end
	local key = KEYMAP[io.KeyCode]
	if key then
		useSlot(key)
		return
	end
	if io.UserInputType == Enum.UserInputType.MouseButton1 or io.KeyCode == Enum.KeyCode.ButtonR1 then
		lightAttack()
	end
end)
UserInputService.InputEnded:Connect(function(io)
	if io.KeyCode == Enum.KeyCode.ButtonL2 then
		skillLayer = false
	end
end)

HUD.Hotbar.Activated:Connect(useSlot)
HUD.Touch.Pressed:Connect(function(action, state, key)
	if state ~= "Begin" then
		return
	end
	if action == "LightAttack" then
		lightAttack()
	elseif key == "Flask" or key == "F" or key == "Z" or key == "X" or key == "C" or key == "V" or SKILL_CD[key] then
		useSlot(key)
	elseif action == "Interact" then
		ctx.Toast("The Collector: \"Everything here is a known thing. No surprises.\"")
	end
end)

-- ------------------------------------------------------------------ demo world: an interactable post near spawn
local demoPost = nil
local function makeDemoPost(character)
	if not DEMO then
		return
	end
	local hrp = character:WaitForChild("HumanoidRootPart", 10)
	if not hrp then
		return
	end
	if demoPost then
		demoPost:Destroy()
	end
	demoPost = Instance.new("Part")
	demoPost.Name = "AFTERSKY_DemoCollector"
	demoPost.Anchored = true
	demoPost.CanCollide = false
	demoPost.Size = Vector3.new(1, 6, 1)
	demoPost.Material = Enum.Material.Neon
	demoPost.Color = Theme.Colors.Lantern
	demoPost.CFrame = hrp.CFrame * CFrame.new(8, 0, -10)
	demoPost.Parent = Workspace
	local light = Instance.new("PointLight")
	light.Color = Theme.Colors.Lantern
	light.Range = 14
	light.Parent = demoPost
end

local player = Players.LocalPlayer
if player.Character then
	task.spawn(makeDemoPost, player.Character)
end
player.CharacterAdded:Connect(makeDemoPost)

local near = false
RunService.Heartbeat:Connect(function()
	if not DEMO then
		return
	end
	-- interact prompt when close to the post (real game: your interaction system calls ControlHints)
	local char = player.Character
	local hrp = char and char:FindFirstChild("HumanoidRootPart")
	if demoPost and hrp then
		local close = (hrp.Position - demoPost.Position).Magnitude < 12
		if close ~= near then
			near = close
			if close then
				ControlHints:Set("Nearby", { action = "Talk to the Collector", id = "Interact" }, { title = "Nearby", priority = 100, essential = true })
				ControlHints:SetPrompt(demoPost, { verb = "Talk", target = "The Collector \194\183 Star Shop", id = "Interact" })
				HUD.Touch:SetInteract("Talk")
			else
				ControlHints:Clear("Nearby")
				ControlHints:ClearPrompt()
				HUD.Touch:SetInteract(nil)
			end
		end
	end
	-- sheathe after a while without attacking
	if combat.drawn and os.clock() - combat.lastAction > 10 then
		combat.drawn = false
		DataProvider.Get("Vitals").WeaponDrawn = false
		DataProvider.SetTarget(nil)
		ControlHints:Clear("Exposed")
		setMovementHints()
	end
	-- stamina regen / drain for the bar
	local v = DataProvider.Get("Vitals")
	local hum = char and char:FindFirstChildOfClass("Humanoid")
	if hum then
		local moving = hum.MoveDirection.Magnitude > 0.1
		local goal = moving and math.max(0, v.Stamina - 0.15) or math.min(v.MaxStamina, v.Stamina + 0.6)
		if math.abs(goal - v.Stamina) > 0.01 then
			v.Stamina = goal
			HUD.StaminaBar.Set(v.Stamina / v.MaxStamina)
		end
	end
end)

-- the mock journal starts with one unread line, so it fades in once at the left (Settings > Show new journal lines)
