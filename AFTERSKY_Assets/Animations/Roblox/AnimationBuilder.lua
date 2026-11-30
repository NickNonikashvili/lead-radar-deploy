--[[
	AFTERSKY AnimationBuilder (ModuleScript)

	Turns an AFTERSKY animation table (see _Source/animation/FORMAT.md; generated as ModuleScripts under
	AFTERSKY_Animations/Data by json2luau.py) into a Roblox KeyframeSequence for the Animation Editor and
	for publishing.

	  local Builder = require(ReplicatedStorage.AFTERSKY_Animations.AnimationBuilder)
	  local kfs = Builder.Build(animTable)                      -- KeyframeSequence (unparented)
	  Builder.SaveToAnimSaves(kfs, "AFTERSKY_Rig")              -- ServerStorage.RBX_ANIMSAVES.AFTERSKY_Rig
	  local id = Builder.Register(kfs)                          -- "active://..." temporary id (Studio only)
	  local track = Builder.LoadTrack(humanoid.Animator, "Sword_Light_1")  -- build + register + load
	  Builder.InstallAll({ RigName = "AFTERSKY_Rig" })          -- every animation in the index

	Structure written:
	  KeyframeSequence (Name, Loop, Priority)
	    Keyframe (Time)
	      Pose "HumanoidRootPart"  (Weight 0, structural)
	        Pose "LowerTorso"
	          Pose "UpperTorso" > Pose "Head", Pose "RightUpperArm" > "RightLowerArm" > "RightHand", Left*
	          Pose "RightUpperLeg" > "RightLowerLeg" > "RightFoot", Left*
	      KeyframeMarker (Name = marker name, Value = marker value or "")
	  * Pose.CFrame = CFrame.new(p) * CFrame.Angles(rad(rx), rad(ry), rad(rz))
	  * Each keyed Pose carries its key's EasingStyle / EasingDirection (motion into the next key).
	  * Parent poses that are not keyed at that time are structural: Weight 0, identity CFrame.
	  * Markers at a time with no key get an empty Keyframe; a Keyframe is always written at `length`.

	Easing note: Roblox's legacy PoseEasingDirection is reversed relative to TweenService for Cubic, Elastic
	and Bounce. The JSON uses TweenService meaning (In = slow start), like the previews and DataAnimator.
	Options.EasingCompat = "auto" (default) writes CubicV2 for Cubic when the enum exists and swaps In/Out for
	the legacy styles; "swap" always swaps; "none" writes the values verbatim.
]]

local AnimationBuilder = {}

AnimationBuilder.Options = {
	EasingCompat = "auto",
	RigName = "AFTERSKY_Rig",
}

local PARENT = {
	LowerTorso = "HumanoidRootPart",
	UpperTorso = "LowerTorso",
	Head = "UpperTorso",
	RightUpperArm = "UpperTorso",
	RightLowerArm = "RightUpperArm",
	RightHand = "RightLowerArm",
	LeftUpperArm = "UpperTorso",
	LeftLowerArm = "LeftUpperArm",
	LeftHand = "LeftLowerArm",
	RightUpperLeg = "LowerTorso",
	RightLowerLeg = "RightUpperLeg",
	RightFoot = "RightLowerLeg",
	LeftUpperLeg = "LowerTorso",
	LeftLowerLeg = "LeftUpperLeg",
	LeftFoot = "LeftLowerLeg",
}
AnimationBuilder.PARENT = PARENT

local TIME_EPS = 1e-4

local function enumItem(enumType, name)
	local ok, item = pcall(function()
		return enumType[name]
	end)
	if ok then
		return item
	end
	return nil
end

local function roundTime(t)
	return math.floor(t / TIME_EPS + 0.5) * TIME_EPS
end

local function poseCFrame(entry)
	local p = entry.p or { 0, 0, 0 }
	local r = entry.r or { 0, 0, 0 }
	return CFrame.new(p[1] or 0, p[2] or 0, p[3] or 0)
		* CFrame.Angles(math.rad(r[1] or 0), math.rad(r[2] or 0), math.rad(r[3] or 0))
end
AnimationBuilder.PoseCFrame = poseCFrame

local SWAP = { In = "Out", Out = "In", InOut = "InOut" }

-- Returns Enum.PoseEasingStyle, Enum.PoseEasingDirection for a JSON ease/dir pair.
function AnimationBuilder.Easing(ease, dir, compat)
	compat = compat or AnimationBuilder.Options.EasingCompat
	ease = ease or "Linear"
	dir = dir or "Out"
	if ease == "Linear" or ease == "Constant" then
		return enumItem(Enum.PoseEasingStyle, ease) or Enum.PoseEasingStyle.Linear, Enum.PoseEasingDirection.In
	end
	local style = enumItem(Enum.PoseEasingStyle, ease)
	local outDir = dir
	if compat == "auto" then
		local v2 = ease == "Cubic" and enumItem(Enum.PoseEasingStyle, "CubicV2") or nil
		if v2 then
			style = v2
		else
			outDir = SWAP[dir] or dir
		end
	elseif compat == "swap" then
		outDir = SWAP[dir] or dir
	end
	if not style then
		-- styles the Animation Editor does not support (e.g. Sine/Quad from TweenService) fall back to Cubic
		style = enumItem(Enum.PoseEasingStyle, "CubicV2") or Enum.PoseEasingStyle.Cubic
	end
	return style, enumItem(Enum.PoseEasingDirection, outDir) or Enum.PoseEasingDirection.Out
end

-- Collect keyed joints per time: { [t] = { [joint] = {cf=, ease=, dir=} } }
local function collect(anim)
	local byTime = {}
	local times = {}
	local function slot(t)
		t = roundTime(t)
		if not byTime[t] then
			byTime[t] = {}
			table.insert(times, t)
		end
		return byTime[t], t
	end
	for _, key in ipairs(anim.keys or {}) do
		local s = slot(key.t or 0)
		for joint, entry in pairs(key.pose or {}) do
			if PARENT[joint] then
				s[joint] = { cf = poseCFrame(entry), ease = key.ease, dir = key.dir }
			else
				warn(("[AnimationBuilder] %s: unknown joint '%s' ignored"):format(tostring(anim.name), tostring(joint)))
			end
		end
	end
	for _, m in ipairs(anim.markers or {}) do
		slot(m.t or 0)
	end
	slot(0)
	slot(anim.length or 0)
	table.sort(times)
	return byTime, times
end

function AnimationBuilder.Build(anim, options)
	options = options or {}
	assert(type(anim) == "table" and anim.keys, "AnimationBuilder.Build: expected an animation table")
	local compat = options.EasingCompat or AnimationBuilder.Options.EasingCompat
	local kfs = Instance.new("KeyframeSequence")
	kfs.Name = options.Name or anim.name or "Animation"
	kfs.Loop = anim.loop == true
	kfs.Priority = enumItem(Enum.AnimationPriority, anim.priority or "Action") or Enum.AnimationPriority.Action
	kfs:SetAttribute("AFTERSKY_Group", anim.group or "")
	kfs:SetAttribute("AFTERSKY_Mask", anim.mask or "full")
	kfs:SetAttribute("AFTERSKY_Weapon", anim.weapon or "none")
	kfs:SetAttribute("AFTERSKY_Style", anim.style or "")

	local byTime, times = collect(anim)
	local keyframes = {}
	for _, t in ipairs(times) do
		local kf = Instance.new("Keyframe")
		kf.Time = t
		keyframes[t] = kf
		local poses = {}
		local function getPose(joint)
			if poses[joint] then
				return poses[joint]
			end
			local pose = Instance.new("Pose")
			pose.Name = joint
			pose.Weight = 0
			pose.CFrame = CFrame.new()
			local parentName = PARENT[joint]
			if parentName then
				pose.Parent = getPose(parentName)
			else
				pose.Parent = kf
			end
			poses[joint] = pose
			return pose
		end
		for joint, k in pairs(byTime[t]) do
			local pose = getPose(joint)
			pose.Weight = 1
			pose.CFrame = k.cf
			local style, direction = AnimationBuilder.Easing(k.ease, k.dir, compat)
			pose.EasingStyle = style
			pose.EasingDirection = direction
		end
		kf.Parent = kfs
	end

	for _, m in ipairs(anim.markers or {}) do
		local kf = keyframes[roundTime(m.t or 0)]
		local marker = Instance.new("KeyframeMarker")
		marker.Name = m.name
		marker.Value = m.value ~= nil and tostring(m.value) or ""
		marker.Parent = kf
	end
	return kfs
end

-- ServerStorage.RBX_ANIMSAVES/<RigName>: the folder the Animation Editor's "Load" menu reads.
-- rigOrName: a rig Model (its Name is used and the ObjectValue points at it) or a rig name string.
function AnimationBuilder.GetAnimSavesFolder(rigOrName)
	local ServerStorage = game:GetService("ServerStorage")
	local rigName = rigOrName
	local rig = nil
	if typeof(rigOrName) == "Instance" then
		rig = rigOrName
		rigName = rig.Name
	end
	rigName = rigName or AnimationBuilder.Options.RigName
	local saves = ServerStorage:FindFirstChild("RBX_ANIMSAVES")
	if not saves then
		saves = Instance.new("Model")
		saves.Name = "RBX_ANIMSAVES"
		saves.Parent = ServerStorage
	end
	local holder = saves:FindFirstChild(rigName)
	if not holder then
		holder = Instance.new("ObjectValue")
		holder.Name = rigName
		holder.Parent = saves
	end
	if holder:IsA("ObjectValue") then
		if rig == nil then
			rig = workspace:FindFirstChild(rigName, true)
		end
		if rig and rig:IsA("Model") then
			holder.Value = rig
		end
	end
	return holder
end

function AnimationBuilder.SaveToAnimSaves(kfs, rigOrName, replace)
	local holder = AnimationBuilder.GetAnimSavesFolder(rigOrName)
	local existing = holder:FindFirstChild(kfs.Name)
	if existing and replace ~= false then
		existing:Destroy()
	end
	kfs.Parent = holder
	return kfs
end

-- Temporary "active://" content id for in-Studio testing (valid only in the DataModel that registered it:
-- register on the client to play on a client Animator).
function AnimationBuilder.Register(kfs)
	local provider = game:GetService("KeyframeSequenceProvider")
	return provider:RegisterKeyframeSequence(kfs)
end

local function resolve(animOrName)
	if type(animOrName) == "table" then
		return animOrName
	end
	local root = script.Parent
	local indexModule = root and root:FindFirstChild("AnimationIndex")
	assert(indexModule, "AnimationBuilder: AnimationIndex not found next to the builder")
	return require(indexModule).Get(animOrName)
end
AnimationBuilder.Resolve = resolve

function AnimationBuilder.CreateAnimation(animOrName, options)
	local anim = resolve(animOrName)
	local kfs = AnimationBuilder.Build(anim, options)
	local animation = Instance.new("Animation")
	animation.Name = kfs.Name
	animation.AnimationId = AnimationBuilder.Register(kfs)
	return animation, kfs
end

-- Build, register and load an AnimationTrack on a real Animator (Studio testing of the published path).
function AnimationBuilder.LoadTrack(animator, animOrName, options)
	local animation = AnimationBuilder.CreateAnimation(animOrName, options)
	return animator:LoadAnimation(animation)
end

--[[ InstallAll(options)
	options.RigName / options.Rig      target rig (default "AFTERSKY_Rig"; a Workspace model of that name is
	                                   linked automatically)
	options.SaveToAnimSaves (true)     parent every KeyframeSequence under ServerStorage.RBX_ANIMSAVES/<Rig>
	options.Register (false)           also register each one and write Animation objects (AnimationId =
	                                   active://...) into <root>.RegisteredAnimations/<Group>/ for testing
	options.Groups                     optional list of group prefixes, e.g. {"Weapons/Sword", "Locomotion"}
	options.Replace (true)             replace existing saves with the same name
	options.Yield (false)              task.wait() every 25 animations (use when running as a Script)
	Returns { built = n, failed = n, names = {...} }.
]]
function AnimationBuilder.InstallAll(options)
	options = options or {}
	local root = options.Root or script.Parent
	local Index = require(root:WaitForChild("AnimationIndex"))
	local rigOrName = options.Rig or options.RigName or AnimationBuilder.Options.RigName
	local saveToAnimSaves = options.SaveToAnimSaves ~= false
	local registeredRoot = nil
	if options.Register then
		registeredRoot = root:FindFirstChild("RegisteredAnimations")
		if not registeredRoot then
			registeredRoot = Instance.new("Folder")
			registeredRoot.Name = "RegisteredAnimations"
			registeredRoot.Parent = root
		end
	end
	local seen = {}
	local result = { built = 0, failed = 0, names = {} }
	for i, entry in ipairs(Index.Entries) do
		local wanted = true
		if options.Groups then
			wanted = false
			for _, prefix in ipairs(options.Groups) do
				if string.sub(entry.group, 1, #prefix) == prefix then
					wanted = true
				end
			end
		end
		if wanted then
			local ok, err = pcall(function()
				local anim = Index.Get(entry.path)
				-- the Animation Editor lists saves flat: disambiguate duplicate names with the group
				local saveName = entry.name
				if seen[saveName] or Index.ByName[entry.name] == false then
					saveName = (string.gsub(entry.group, "/", "_")) .. "__" .. entry.name
				end
				seen[saveName] = true
				local kfs = AnimationBuilder.Build(anim, { Name = saveName })
				if registeredRoot then
					local folder = registeredRoot
					for part in string.gmatch(entry.group, "[^/]+") do
						local child = folder:FindFirstChild(part)
						if not child then
							child = Instance.new("Folder")
							child.Name = part
							child.Parent = folder
						end
						folder = child
					end
					local animation = folder:FindFirstChild(entry.name) or Instance.new("Animation")
					animation.Name = entry.name
					animation.AnimationId = AnimationBuilder.Register(kfs)
					animation.Parent = folder
				end
				if saveToAnimSaves then
					AnimationBuilder.SaveToAnimSaves(kfs, rigOrName, options.Replace)
				else
					kfs:Destroy()
				end
				table.insert(result.names, saveName)
			end)
			if ok then
				result.built = result.built + 1
			else
				result.failed = result.failed + 1
				warn(("[AnimationBuilder] %s failed: %s"):format(entry.path, tostring(err)))
			end
			if options.Yield and i % 25 == 0 then
				task.wait()
			end
		end
	end
	return result
end

return AnimationBuilder
