--[[
	AFTERSKY LocomotionController (ModuleScript, client)

	Optional replacement for Roblox's default Animate script that drives the AFTERSKY Locomotion set from the
	Humanoid's state through a DataAnimator. Run it on every client for every character (it only reads
	replicated state: HumanoidStateType, velocity, health).

	  local Loco = require(ReplicatedStorage.AFTERSKY_Animations.LocomotionController)
	  local ctl = Loco.new(character, { DisableAnimate = true })   -- uses / creates a DataAnimator
	  ctl:SetSprinting(true)          -- local player: sprint input; remote characters: speed threshold
	  ctl:SetCrouching(true)
	  ctl:Destroy()

	Parkour, wall-run, slide, grapple, glide, ledge and sidestep anims are triggered by the movement system
	(they need game state the Humanoid doesn't have); play them with DataAnimator:Play / AnimationReplication.
	Mounted and riding loops (chariot, elephant, horse...) are keyed in place like every loop: the mount's seat
	attachment (Weld or RigidConstraint to the rider's HumanoidRootPart) positions the rider and DataAnimator
	plays the riding loop as normal; pause this controller (ctl:SetEnabled(false)) while mounted.
]]

local DataAnimator = require(script.Parent:WaitForChild("DataAnimator"))

local Loco = {}
Loco.__index = Loco

Loco.Defaults = {
	WalkSpeedRef = 10,       -- studs/s at which Walk plays at speed 1
	RunSpeedRef = 18,
	SprintSpeedRef = 26,
	RunThreshold = 12,       -- above: Run
	SprintThreshold = 22,    -- above (or SetSprinting): Sprint
	LowHealth = 0.25,        -- fraction of MaxHealth for Idle_LowHealth
	HardLandSpeed = 60,      -- GDD 14.2: fall damage starts at 60 studs/s
	Fade = 0.15,
	Idles = { "Idle_1", "Idle_1", "Idle_2" },
}

function Loco.new(character, options)
	options = options or {}
	local self = setmetatable({}, Loco)
	self.Character = character
	self.Humanoid = character:WaitForChild("Humanoid")
	self.Root = character:WaitForChild("HumanoidRootPart")
	self.Config = setmetatable(options.Config or {}, { __index = Loco.Defaults })
	self.Animator = options.Animator or DataAnimator.new(character)
	if options.DisableAnimate ~= false then
		DataAnimator.DisableDefaultAnimate(character)
	end
	self.Enabled = true
	self.Sprinting = false
	self.Crouching = false
	self._current = nil
	self._currentName = nil
	self._fallSpeed = 0
	self._conns = {}
	table.insert(self._conns, self.Humanoid.StateChanged:Connect(function(old, new)
		self:_onState(old, new)
	end))
	table.insert(self._conns, game:GetService("RunService").Heartbeat:Connect(function()
		self:_update()
	end))
	return self
end

function Loco:SetEnabled(on)
	self.Enabled = on
	if not on and self._current then
		self._current:Stop(self.Config.Fade)
		self._current, self._currentName = nil, nil
	end
end

function Loco:SetSprinting(on)
	self.Sprinting = on
end

function Loco:SetCrouching(on)
	self.Crouching = on
end

function Loco:_set(name, speed)
	if self._currentName == name then
		if speed and self._current then
			self._current:AdjustSpeed(speed)
		end
		return
	end
	if self._current then
		self._current:Stop(self.Config.Fade)
	end
	self._currentName = name
	self._current = self.Animator:Play(name, { fadeTime = self.Config.Fade, speed = speed or 1, restart = false })
end

function Loco:_oneShot(name)
	self.Animator:Play(name, { fadeTime = 0.05 })
end

function Loco:_onState(_, new)
	if not self.Enabled then
		return
	end
	local S = Enum.HumanoidStateType
	if new == S.Jumping then
		self:_oneShot("Jump_Start")
		self:_set("Jump_Air")
	elseif new == S.Freefall then
		self:_set("Fall")
	elseif new == S.Landed then
		if self._fallSpeed >= self.Config.HardLandSpeed then
			self:_oneShot("Land_Hard")
		else
			self:_oneShot("Land_Soft")
		end
		self._fallSpeed = 0
	elseif new == S.Climbing then
		self:_set("Climb")
	elseif new == S.Seated then
		self:_set("Sit")
	end
end

function Loco:_update()
	if not self.Enabled or not self.Root.Parent then
		return
	end
	local S = Enum.HumanoidStateType
	local state = self.Humanoid:GetState()
	local v = self.Root.AssemblyLinearVelocity
	local planar = Vector3.new(v.X, 0, v.Z).Magnitude
	local cfg = self.Config
	if state == S.Freefall then
		self._fallSpeed = math.max(self._fallSpeed, -v.Y)
		if v.Y > 0 and self._currentName ~= "Jump_Air" then
			self:_set("Jump_Air")
		elseif v.Y <= 0 then
			self:_set("Fall")
		end
		return
	end
	if state == S.Swimming then
		if planar > 2 then
			self:_set("Swim_Stroke", math.clamp(planar / 12, 0.6, 1.6))
		else
			self:_set("Swim_Idle")
		end
		return
	end
	if state == S.Climbing then
		self:_set("Climb", math.clamp(math.abs(v.Y) / 8, 0.3, 1.5))
		return
	end
	if state == S.Seated or state == S.Jumping or state == S.Dead or state == S.Physics then
		return
	end
	if planar < 0.5 then
		if self.Crouching then
			self:_set("Crouch_Idle")
		elseif self.Humanoid.Health < self.Humanoid.MaxHealth * cfg.LowHealth then
			self:_set("Idle_LowHealth")
		elseif not (self._currentName and string.sub(self._currentName, 1, 5) == "Idle_") then
			self:_set(cfg.Idles[math.random(1, #cfg.Idles)])
		end
	elseif self.Crouching then
		self:_set("Crouch_Walk", math.clamp(planar / 6, 0.5, 1.6))
	elseif self.Sprinting or planar >= cfg.SprintThreshold then
		self:_set("Sprint", math.clamp(planar / cfg.SprintSpeedRef, 0.7, 1.4))
	elseif planar >= cfg.RunThreshold then
		self:_set("Run", math.clamp(planar / cfg.RunSpeedRef, 0.7, 1.4))
	else
		self:_set("Walk", math.clamp(planar / cfg.WalkSpeedRef, 0.4, 1.4))
	end
end

function Loco:Destroy()
	for _, c in ipairs(self._conns) do
		c:Disconnect()
	end
	self._conns = {}
	if self._current then
		self._current:Stop(0.1)
	end
end

return Loco
