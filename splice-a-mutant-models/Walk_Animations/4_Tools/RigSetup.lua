--[[
	Grow a Mutant - RigSetup  (one-time Studio asset prep for the walking kits)

	Run once on the rigged kits from 2_Rigged_Kits, after importing them with the 3D Importer
	and running ImportFixup on them:
	  1. Optional: File > Insert from File > 3_Animations/MutantWalks.rbxmx first. If that folder is
	     in the place, each kit's Walk_<Body> is also saved for the Animation Editor
	     (ServerStorage > RBX_ANIMSAVES > Kit_<Body>), ready to load and publish.
	  2. Select the imported Kit_<Body> models in the Explorer (one or all 32, or the folder holding them).
	  3. Paste this whole file into the Command Bar (View > Command Bar) and press Enter.
	  4. Read the Output: one "[RigSetup] Kit_<Body>: ok" line per kit. Fix any warning before going on.

	The Blender export cut each kit at its joints and left tiny marker cubes in it:
	  Rig_Root              the kit's pivot, bottom centre
	  Rig_<Bone>@<Parent>   one per joint (Body@Root, Head@Body, LegL1@Body, ...)
	  Rig_Front@Root        1 stud in front of the creature
	  Rig_Left@Root         1 stud to its left (catches a mirrored import)
	and named every visible part <Group>@<Bone>, e.g. Body@LegL1, Trait_Horns@Head, Body@Head__Neon_Star.

	What this does to each kit:
	  * turns the markers into invisible joint parts Rig_<Bone>, all turned to face the creature's front
	    (+Z = forward, +Y = up, +X = the creature's left: the frame the walk animations are written in)
	  * joins them with Motor6Ds named after the bone (Part0 = the parent's Rig part, Part1 = the bone's)
	  * welds every visible part to its bone and removes "@<Bone>" from its name, so the parts have the
	    usual kit names again (Body, Trait_Horns, Body__Neon_Star, ...) and the kit build still finds them
	  * marks the creature's main body part with the attribute RigCore = true
	  * adds AnimationController > Animator, sets PrimaryPart = Rig_Root (the only anchored part)
	  * deletes Rig_Front and Rig_Left, and sets the kit attribute Rigged = true
	A kit that already has Rigged = true is skipped, so running it twice is safe.
]]

local Selection = game:GetService("Selection")

local JOINT_SIZE = Vector3.new(0.2, 0.2, 0.2)

local function baseName(inst)
	return (string.gsub(inst.Name, "%.%d+$", "")) -- ignore Blender-style ".001" suffixes
end

local function findWalks()
	for _, svc in ipairs({ game:GetService("ServerStorage"), game:GetService("ReplicatedStorage"), workspace }) do
		local f = svc:FindFirstChild("MutantWalks", true)
		if f then
			return f
		end
	end
	return nil
end

local function hideJoint(p, anchored)
	p.Transparency = 1
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
	p.Anchored = anchored
	p.Massless = not anchored
	p.Size = JOINT_SIZE
	if p:IsA("MeshPart") then
		p.TextureID = ""
	end
end

local function setup(kit, walks)
	if not kit:IsA("Model") then
		warn("[RigSetup] " .. kit:GetFullName() .. " is not a Model: select the imported Kit_<Body> models")
		return false
	end
	if kit:GetAttribute("Rigged") then
		print("[RigSetup] " .. kit.Name .. ": already set up, skipped")
		return true
	end

	-- 1. sort the parts: markers and visible parts
	local root, front, left
	local joints, order, visible = {}, {}, {}
	for _, d in ipairs(kit:GetDescendants()) do
		if d:IsA("BasePart") then
			local n = baseName(d)
			if n == "Rig_Root" then
				root = d
			elseif n == "Rig_Front@Root" then
				front = d
			elseif n == "Rig_Left@Root" then
				left = d
			else
				local bone, parent = string.match(n, "^Rig_(%w+)@(%w+)$")
				if bone then
					joints[bone] = { part = d, parent = parent }
					table.insert(order, bone)
				else
					table.insert(visible, d)
				end
			end
		end
	end
	if not (root and front) then
		warn("[RigSetup] " .. kit.Name .. ": no Rig_Root / Rig_Front@Root. Import the kit from 2_Rigged_Kits "
			.. "(the kits in fbx/MutantKits have no joints)")
		return false
	end

	-- 2. the creature's frame, with checks on how the importer brought the kit in
	local toFront = front.Position - root.Position
	local scale = toFront.Magnitude
	if math.abs(scale - 1) > 0.05 then
		warn(("[RigSetup] %s: imported at scale %.3f (the marker should be 1 stud ahead). Re-import at "
			.. "scale 1 (1 Blender unit = 1 stud), or the walk steps will not match the legs"):format(kit.Name, scale))
		return false
	end
	if math.abs(toFront.Y) > 0.05 then
		warn("[RigSetup] " .. kit.Name .. ": imported tilted (the front marker is not level). Re-import with Y up")
		return false
	end
	local forward = Vector3.new(toFront.X, 0, toFront.Z).Unit
	local rot = CFrame.lookAt(Vector3.zero, -forward) -- +Z = forward, +Y = up, +X = up x forward = left
	if left and (left.Position - root.Position):Dot(rot.XVector) < 0 then
		warn("[RigSetup] " .. kit.Name .. ": imported MIRRORED (left and right swapped). The walks would play "
			.. "mirrored. Re-import without a negative scale and run this again")
		return false
	end
	for _, bone in ipairs(order) do
		local parent = joints[bone].parent
		if parent ~= "Root" and not joints[parent] then
			warn("[RigSetup] " .. kit.Name .. ": joint " .. bone .. " has no parent " .. parent)
			return false
		end
	end

	-- 3. joint parts and Motor6Ds
	root.Name = "Rig_Root"
	root.CFrame = CFrame.new(root.Position) * rot
	hideJoint(root, true)
	for _, bone in ipairs(order) do
		local j = joints[bone]
		j.part.Name = "Rig_" .. bone
		j.part.CFrame = CFrame.new(j.part.Position) * rot
		hideJoint(j.part, false)
	end
	for _, bone in ipairs(order) do
		local j = joints[bone]
		local p0 = j.parent == "Root" and root or joints[j.parent].part
		local m = Instance.new("Motor6D")
		m.Name = bone
		m.Part0 = p0
		m.Part1 = j.part
		m.C0 = p0.CFrame:ToObjectSpace(j.part.CFrame)
		m.C1 = CFrame.identity
		m.Parent = p0
	end

	-- 4. visible parts: weld to their bone, drop "@<Bone>" from the name
	local main, mainVolume = nil, -1
	local orphans = 0
	for _, p in ipairs(visible) do
		local bone = string.match(p.Name, "@(%w+)")
		local p0 = root
		if bone and bone ~= "Root" then
			if joints[bone] then
				p0 = joints[bone].part
			else
				orphans += 1
			end
		end
		local w = Instance.new("Weld")
		w.Name = "RigWeld"
		w.Part0 = p0
		w.Part1 = p
		w.C0 = p0.CFrame:ToObjectSpace(p.CFrame)
		w.C1 = CFrame.identity
		w.Parent = p
		p.Anchored = false
		local clean = (string.gsub(p.Name, "@%w+", ""))
		p.Name = clean
		-- the main body: the biggest painted Body part (the torso, or the Ouroboros ring)
		if baseName(p) == "Body" then
			local v = p.Size.X * p.Size.Y * p.Size.Z
			if v > mainVolume then
				main, mainVolume = p, v
			end
		end
	end
	if main then
		main:SetAttribute("RigCore", true)
	end

	-- 5. animation controller, pivot, clean-up
	local ac = kit:FindFirstChildOfClass("AnimationController") or Instance.new("AnimationController")
	ac.Parent = kit
	if not ac:FindFirstChildOfClass("Animator") then
		Instance.new("Animator").Parent = ac
	end
	kit.PrimaryPart = root
	front:Destroy()
	if left then
		left:Destroy()
	end
	kit:SetAttribute("Rigged", true)

	local body = string.match(kit.Name, "^Kit_(%w+)")
	local walk = walks and body and walks:FindFirstChild("Walk_" .. body)
	local note = ""
	if walk then
		-- where the Animation Editor keeps saved animations (ServerStorage, so the kits stay clean)
		local ss = game:GetService("ServerStorage")
		local saves = ss:FindFirstChild("RBX_ANIMSAVES") or Instance.new("Model")
		saves.Name = "RBX_ANIMSAVES"
		saves.Parent = ss
		local slot = saves:FindFirstChild(kit.Name)
		if not slot then
			slot = Instance.new("ObjectValue")
			slot.Name = kit.Name
			slot.Parent = saves
		end
		slot.Value = kit
		local old = slot:FindFirstChild(walk.Name)
		if old then
			old:Destroy()
		end
		walk:Clone().Parent = slot
		note = ", Walk_" .. body .. " ready in the Animation Editor"
	end
	if orphans > 0 then
		warn(("[RigSetup] %s: %d parts named a joint the kit does not have; welded to Rig_Root"):format(kit.Name, orphans))
	end
	print(("[RigSetup] %s: ok (%d joints, %d parts%s)"):format(kit.Name, #order, #visible, note))
	return true
end

local walks = findWalks()
local done, failed = 0, 0
local picked = {}
for _, inst in ipairs(Selection:Get()) do
	if inst:IsA("Folder") then -- a folder of kits works too
		for _, c in ipairs(inst:GetChildren()) do
			if c:IsA("Model") then
				table.insert(picked, c)
			end
		end
	else
		table.insert(picked, inst)
	end
end
for _, inst in ipairs(picked) do
	if setup(inst, walks) then
		done += 1
	else
		failed += 1
	end
end
print(("[RigSetup] %d kit(s) ready, %d with warnings"):format(done, failed))
