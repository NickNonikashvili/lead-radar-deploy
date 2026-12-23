-- AFTERSKY Feel (ModuleScript, StarterPlayerScripts.AfterskyUI.Feel)
-- Connects the settings to the effects, hit-stop and sound modules, and draws damage numbers and vibration.
-- The heavy lifting stays where it is: PowerHitstop freezes, PowerVFX shakes and flashes, PowerSFX plays impacts.
--   Feel.Start()                                   once, from AfterskyBoot
--   Feel.Damage(target, 1250, "Crit", true)        kinds: Normal, Crit, Blocked, Weak, Taken, Heal. mine = dealt or taken by you
--   Feel.Vibrate("Heavy")                          Light, Medium, Heavy, Ultimate
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local SoundService = game:GetService("SoundService")
local HapticService = game:GetService("HapticService")
local K = require(script.Parent.UIKit)
local Theme = require(RS:WaitForChild("Shared"):WaitForChild("Theme"))
local player = Players.LocalPlayer
local Feel = {}

Feel.MaxNumbers = 24
Feel.MergeTime = 0.25                       -- fast hits on one target add up in one number instead of piling
local DETAIL = { Full = 1, Reduced = 0.55, Minimal = 0.25 }
local KIND = {
	Normal = { Color3.fromRGB(255, 255, 255), 22 }, Crit = { Theme.Colors.Gold, 32 }, Blocked = { Color3.fromRGB(150, 170, 190), 18 },
	Weak = { Color3.fromRGB(150, 150, 155), 16 }, Taken = { Color3.fromRGB(255, 90, 90), 22 }, Heal = { Color3.fromRGB(120, 230, 140), 20 },
}

local function setting(id, default)
	local v = player:GetAttribute("S_" .. id)
	if v == nil then
		return default
	end
	return v
end

-- ------------------------------------------------------------------------------------------- settings -> modules
local modules = {}
local function load(name)
	if modules[name] == nil then
		local pack = RS:FindFirstChild("AFTERSKY_Animations")
		local m = pack and pack:FindFirstChild(name)
		local ok, result = pcall(function()
			return m and require(m)
		end)
		modules[name] = ok and result or false
	end
	return modules[name]
end

function Feel.Apply()
	local calm = K.ReducedMotion()
	local shake = calm and 0 or setting("CameraShake", 100) / 100
	local vfx, stop, sfx = load("PowerVFX"), load("PowerHitstop"), load("PowerSFX")
	if vfx then
		vfx.Quality = DETAIL[setting("EffectsDetail", "Full")] or 1
		vfx.OthersQuality = DETAIL[setting("OthersEffects", "Full")] or 1
		vfx.ShakeScale = shake
		vfx.FlashScale = setting("ReduceFlashes", false) and 0.25 or 1
	end
	if stop then
		stop.CameraShake = shake > 0.3
	end
	if sfx and not sfx.SoundGroup then
		sfx.SoundGroup = SoundService:FindFirstChild("Effects", true)
	end
end

function Feel.Shake(amount, seconds)
	local vfx = load("PowerVFX")
	if vfx and vfx.Shake then
		vfx.Shake(amount, seconds)
	end
end

-- ------------------------------------------------------------------------------------------- damage numbers
local pool, live = {}, {}

local function take()
	local n = table.remove(pool)
	if n then
		return n
	end
	local g = Instance.new("BillboardGui")
	g.Name = "AfterskyDamage"
	g.Size = UDim2.fromOffset(160, 50)
	g.AlwaysOnTop = true
	g.LightInfluence = 0
	g.MaxDistance = 180
	g.ResetOnSpawn = false
	local t = K.Text(g, "", "Number", { Size = UDim2.fromScale(1, 1), TextXAlignment = Enum.TextXAlignment.Center, TextStrokeColor3 = Color3.fromRGB(0, 0, 0), TextStrokeTransparency = 0.4 })
	return { Gui = g, Label = t }
end

local function finish(n)
	for i, x in ipairs(live) do
		if x == n then
			table.remove(live, i)
			break
		end
	end
	n.Gui.Enabled = false
	n.Gui.Adornee = nil
	n.Target = nil
	table.insert(pool, n)
end

function Feel.Damage(target, amount, kind, mine)
	local show = setting("DamageNumbers", "Mine")
	if show == "Off" or (show == "Mine" and not mine) or not target then
		return
	end
	local style = KIND[kind] or KIND.Normal
	local part = target:IsA("BasePart") and target or target:FindFirstChild("HumanoidRootPart") or target:FindFirstChildWhichIsA("BasePart", true)
	if not part then
		return
	end
	local n
	for _, x in ipairs(live) do
		if x.Target == part and x.Kind == kind and os.clock() - x.Last < Feel.MergeTime then
			n = x
			break
		end
	end
	if n then
		n.Amount = n.Amount + amount
	else
		if #live >= Feel.MaxNumbers then
			finish(live[1])
		end
		n = take()
		n.Target, n.Kind, n.Amount = part, kind, amount
		n.Gui.Adornee = part
		n.Gui.StudsOffsetWorldSpace = Vector3.new((math.random() - 0.5) * 3, part.Size.Y / 2 + 2, (math.random() - 0.5) * 3)
		n.Gui.Enabled = true
		n.Gui.Parent = player:WaitForChild("PlayerGui")
		table.insert(live, n)
	end
	n.Last = os.clock()
	local mark = {}
	n.Mark = mark
	n.Label.Text = (kind == "Heal" and "+" or "") .. K.Number(math.max(math.floor(n.Amount + 0.5), 1)) .. (kind == "Weak" and "  TOO STRONG" or "")
	n.Label.TextColor3 = style[1]
	n.Label.TextTransparency = 0
	n.Label.TextStrokeTransparency = 0.4
	n.Label.TextSize = K.ReducedMotion() and style[2] or style[2] * 1.35
	K.Tween(n.Label, 0.12, { TextSize = style[2] })
	task.delay(0.55, function()
		if n.Mark ~= mark then
			return
		end
		K.Tween(n.Label, 0.25, { TextTransparency = 1, TextStrokeTransparency = 1 })
		task.wait(0.27)
		if n.Mark == mark then
			finish(n)
		end
	end)
end

-- ------------------------------------------------------------------------------------------- vibration
local PULSE = { Light = { 0.25, 0.06 }, Medium = { 0.45, 0.09 }, Heavy = { 0.75, 0.13 }, Ultimate = { 1, 0.22 } }
function Feel.Vibrate(tier)
	if not setting("Vibration", true) then
		return
	end
	local p = PULSE[tier] or PULSE.Light
	pcall(function()
		local pad = Enum.UserInputType.Gamepad1
		if HapticService:IsVibrationSupported(pad) then
			HapticService:SetMotor(pad, Enum.VibrationMotor.Large, p[1])
			task.delay(p[2], function()
				HapticService:SetMotor(pad, Enum.VibrationMotor.Large, 0)
			end)
		end
	end)
end

function Feel.Start()
	Feel.Apply()
	for _, id in ipairs({ "CameraShake", "EffectsDetail", "OthersEffects", "ReduceFlashes", "ReduceMotion" }) do
		player:GetAttributeChangedSignal("S_" .. id):Connect(Feel.Apply)
	end
	local stop = load("PowerHitstop")
	if stop and stop.OnLanded then
		stop.OnLanded(function(attacker, victims, tier)
			local me = player.Character
			if not me then
				return
			end
			local mine = attacker == me
			for _, v in ipairs(victims or {}) do
				mine = mine or v == me
			end
			if mine then
				Feel.Vibrate(tier)
			end
		end)
	end
	local r = RS:WaitForChild("Remotes"):WaitForChild("DamageShown", 10)
	if r then
		r.OnClientEvent:Connect(Feel.Damage)   -- the server sends (target, amount, kind, mine) after it has decided the hit
	end
end

return Feel
