--!nocheck
-- Appended after rbxmock.lua, the DATA table and RigSetup.lua: checks the rig RigSetup made and plays the
-- walk keyframes through it the way Roblox does (Part1 = Part0 * C0 * Transform * C1:Inverse()).

local kit = SELECTION[1]
local out = { body = DATA.body, variant = DATA.variant }
if DATA.expectFail then
	out.ok = kit:GetAttribute("Rigged") ~= true and #WARNINGS > 0
	out.warning = WARNINGS[1]
	print("RESULT " .. DATA.body .. " " .. DATA.variant .. " ok=" .. tostring(out.ok) .. " (refused: "
		.. tostring(WARNINGS[1]) .. ")")
	return
end
assert(kit:GetAttribute("Rigged") == true, "RigSetup did not finish: " .. tostring(WARNINGS[1]))
local root = kit.PrimaryPart
assert(root and root.Name == "Rig_Root", "PrimaryPart is not Rig_Root")

local motors, welds, parts = {}, {}, {}
for _, d in ipairs(kit:GetDescendants()) do
	if d.ClassName == "Motor6D" then
		table.insert(motors, d)
	elseif d.ClassName == "Weld" then
		table.insert(welds, d)
	elseif d:IsA("BasePart") then
		table.insert(parts, d)
	end
end
local anchored, named = 0, 0
for _, p in ipairs(parts) do
	if p.Anchored then anchored += 1 end
	if string.find(p.Name, "@", 1, true) then named += 1 end
end
assert(anchored == 1, "anchored parts: " .. anchored)
assert(named == 0, named .. " parts still have @ in their name")
assert(#motors == DATA.nbones, ("motors %d, bones %d"):format(#motors, DATA.nbones))
assert(#WARNINGS == 0, "warnings: " .. tostring(WARNINGS[1]))
local core = 0
for _, p in ipairs(parts) do
	if p:GetAttribute("RigCore") then core += 1 end
end
assert(core == 1, "RigCore parts: " .. core)

local saves = game:GetService("ServerStorage"):FindFirstChild("RBX_ANIMSAVES")
local slot = saves and saves:FindFirstChild(kit.Name)
assert(slot and slot.Value == kit and slot:FindFirstChild("Walk_" .. DATA.body), "walk not saved for the Animation Editor")

local rest = {}
for _, p in ipairs(parts) do rest[p] = p.CFrame end

local function solve(kf, rootCF)
	local cfs = { [root] = rootCF }
	local done, left = {}, #motors
	while left > 0 do
		local progress = false
		for _, m in ipairs(motors) do
			if not done[m] and cfs[m.Part0] then
				local T = CFrame.identity
				local pose = kf and kf.poses[m.Part1.Name]
				if kf then
					assert(pose, "no pose for " .. m.Part1.Name)
					assert(pose.parent == m.Part0.Name, ("pose %s sits under %s, its Motor6D's Part0 is %s"):format(
						m.Part1.Name, pose.parent, m.Part0.Name))
					T = CFrame.new(table.unpack(pose.cf))
				end
				cfs[m.Part1] = cfs[m.Part0] * m.C0 * T * m.C1:Inverse()
				done[m] = true
				left -= 1
				progress = true
			end
		end
		assert(progress, "the Motor6D tree does not reach every joint from Rig_Root")
	end
	for _, w in ipairs(welds) do
		cfs[w.Part1] = cfs[w.Part0] * w.C0 * w.C1:Inverse()
	end
	return cfs
end

-- rest pose: every part where the import put it
local cfs = solve(nil, rest[root])
local restErr = 0
for _, p in ipairs(parts) do
	restErr = math.max(restErr, (cfs[p].Position - rest[p].Position).Magnitude)
end
assert(restErr < 1e-4, "rest pose moved a part by " .. restErr)

-- walk: the root moves forward at the natural speed; planted feet must stay put
local fwd = Vector3.new(table.unpack(DATA.forward))
local feet = {}
for _, f in ipairs(DATA.feet) do
	local bp = kit:FindFirstChild("Rig_" .. f.bone, true)
	assert(bp, "no joint part Rig_" .. f.bone)
	table.insert(feet, { bone = f.bone, part = bp, loc = rest[bp]:PointToObjectSpace(Vector3.new(table.unpack(f.pt))), tr = {} })
end
local n = #DATA.kfs
for i, kf in ipairs(DATA.kfs) do
	local rc = rest[root] + fwd * (DATA.speed * kf.t)
	local c = solve(kf, rc)
	for _, f in ipairs(feet) do
		f.tr[i] = c[f.part]:PointToWorldSpace(f.loc)
	end
end
local worst, worstBone, lift = 0, "-", 0
for _, f in ipairs(feet) do
	local lo, hi = math.huge, -math.huge
	for i = 1, n do
		lo = math.min(lo, f.tr[i].Y)
		hi = math.max(hi, f.tr[i].Y)
	end
	lift = math.max(lift, hi - lo)
	for i = 1, n - 1 do
		local a, b = f.tr[i], f.tr[i + 1]
		if a.Y < lo + 0.001 and b.Y < lo + 0.001 then
			local d = Vector3.new(b.X - a.X, 0, b.Z - a.Z).Magnitude
			local travel = DATA.speed * (DATA.kfs[i + 1].t - DATA.kfs[i].t)
			local s = d / travel
			if s > worst then
				worst, worstBone = s, f.bone
			end
		end
	end
end
-- the head leads: it should be ahead of the root along the walking direction
local head = kit:FindFirstChild("Rig_Head", true)
local lead = head and (rest[head].Position - rest[root].Position):Dot(fwd) or 0
if DATA.debug then for _, f in ipairs(feet) do local s = f.bone for i = 1, n do s = s .. (" %.3f/%.3f"):format(f.tr[i].Z, f.tr[i].Y) end print(s) end end
print(("RESULT %s %s ok=true joints=%d welds=%d keys=%d feet=%d slip=%.1f%% (%s) footLift=%.2f headAhead=%.2f"):format(
	DATA.body, DATA.variant, #motors, #welds, n, #feet, worst * 100, worstBone, lift, lead))
